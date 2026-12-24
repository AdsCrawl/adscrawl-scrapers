"""Offline checks for product search, detail pages, and explicit CDP routes."""
import asyncio
import json
from types import SimpleNamespace
from unittest.mock import AsyncMock
from urllib.parse import parse_qs, urlsplit

import pytest
from adscrawl import AdsCrawlAPIError
from adscrawl_scrapers import Request, Response, ScrapeError, ScraperClient

import g2
import google
import indeed
import reddit
import seloger

URL = "https://example.org/"


@pytest.fixture
def proxy_env(monkeypatch):
    monkeypatch.setenv("ADSCRAWL_CDP_STATUS", "available")
    monkeypatch.setenv("ADSCRAWL_PROXY_SERVER", "socks5://proxy.example:1080")
    monkeypatch.setenv("ADSCRAWL_PROXY_USERNAME", "test")
    monkeypatch.setenv("ADSCRAWL_PROXY_PASSWORD", "private")


async def test_custom_proxy_never_falls_back_to_a_different_route(proxy_env, monkeypatch):
    create = AsyncMock(side_effect=AdsCrawlAPIError(404, {}, {}))
    sdk = SimpleNamespace(cdp=SimpleNamespace(create=create), html=AsyncMock())
    client = ScraperClient(sdk=sdk)
    req = Request(URL, countryCode="GB", preferDocument=True, documentOnConnectionError=True)
    with pytest.raises(ScrapeError, match="CDP_UNAVAILABLE"):
        await client.fetch(req)
    settings = create.await_args.args[0]["browserSettings"]
    assert "countryCode" not in settings
    assert settings["proxy"] == {"server": "socks5://proxy.example:1080", "username": "test", "password": "private"}
    assert "private" not in repr(Request(URL, proxy=settings["proxy"]))
    monkeypatch.setenv("ADSCRAWL_CDP_STATUS", "unavailable")
    with pytest.raises(ScrapeError, match="CDP_UNAVAILABLE"):
        await client.fetch(req)
    sdk.html.assert_not_awaited()


@pytest.mark.parametrize("server", ["https://private@host:443", "socks5://host:123:a:private", "http://host", ""])
def test_proxy_rejects_incomplete_or_embedded_credentials(proxy_env, monkeypatch, server):
    monkeypatch.setenv("ADSCRAWL_PROXY_SERVER", server)
    with pytest.raises(ValueError) as err:
        Request(URL).browser_settings()
    assert "private" not in str(err.value)


async def test_product_json_uses_uncached_document_without_cdp(monkeypatch):
    monkeypatch.setenv("ADSCRAWL_CDP_STATUS", "available")
    sdk = SimpleNamespace(html=AsyncMock(return_value='{"results": []}'))
    result = await ScraperClient(sdk=sdk).fetch(g2._search_request("A & B", 30))
    params = sdk.html.await_args.args[0]
    assert parse_qs(urlsplit(params["url"]).query) == {
        "q": ["A & B"], "limit": ["30"], "offset": ["30"], "type": ["product"]
    }
    assert not params["storeInCache"] and params["maxAge"] == 0
    assert result.json() == {"results": []}


async def test_product_search_pagination_and_zero_values(monkeypatch):
    def page(name):
        item = {"type": "product", "title": name, "url": "/products/" + name,
                "review_count": 0, "rating": "0", "categories": [" Sales "]}
        return Response(URL, json.dumps({"typeCounts": {"product": 400}, "results": [item]}))
    fetch = AsyncMock(side_effect=[page("A"), page("B")])
    monkeypatch.setattr(g2.CLIENT, "fetch", fetch)
    data = await g2.scrape_search(URL + "?query=Software", max_scrape_pages=2)
    assert [item["name"] for item in data] == ["A", "B"]
    assert data[0]["link"] == "https://www.g2.com/products/A"
    assert data[0]["reviewsNumber"] == data[0]["rate"] == 0
    assert data[0]["categories"] == ["Sales"]
    assert "offset=30" in fetch.await_args.args[0].url
    assert g2.parse_search_results(Response(URL, '{"typeCounts":{"product":0},"results":[]}')) == ([], 0)
    for shell in ("<html></html>", "{}", '{"typeCounts":{"product":2},"results":[]}'):
        with pytest.raises(ScrapeError, match="DATA_MISSING"):
            g2.parse_search_results(Response(URL, shell))


@pytest.mark.parametrize("body", [
    '<meta http-equiv="refresh" content="0;url=/sorry/index">',
    '<script>location.replace("https://www.google.com/sorry/index");</script>',
    '<form action="/sorry/index"></form>',
])
def test_google_verification_redirect_is_not_a_missing_result(body):
    with pytest.raises(ScrapeError, match="TARGET_BLOCKED") as exc:
        google.parse_serp(Response(URL, body))
    assert exc.value.response.diagnostics["access_reason"] == "VERIFICATION_PAGE"


async def test_google_classifies_a_challenge_on_selector_timeout(monkeypatch):
    async def pages(requests):
        assert requests[0].selectorTimeoutMs < requests[0].timeoutMs
        raise ScrapeError("wait", code="SELECTOR_NOT_FOUND", response=Response("https://www.google.com/sorry/"))
        yield

    monkeypatch.setenv("ADSCRAWL_CDP_STATUS", "ready")
    monkeypatch.setattr(google.CLIENT, "fetch_many", pages)
    with pytest.raises(ScrapeError, match="TARGET_BLOCKED"):
        await google.scrape_serp("query")
    with pytest.raises(ValueError):
        Request(URL, timeoutMs=30, selectorTimeoutMs=50)


def test_google_keywords_read_current_related_search_and_question_labels():
    response = Response(URL, """<div id="bres"><a href="/search?q=a">One</a>
        <a href="/search?q=b&start=10">Next</a></div>
        <div class="related-question-pair" data-q="First question?"></div>
        <div class="related-question-pair"><span class="CSkcDe">Second <b>question?</b></span></div>""")
    assert google.parse_keywords(response) == {"related_search": ["One"],
                                               "people_ask_for": ["First question?", "Second question?"]}
    with pytest.raises(ScrapeError, match="TARGET_BLOCKED"):
        google.parse_keywords(Response(URL, '<form id="captcha-form"></form>'))


async def test_redirect_returns_before_destination_load():
    source = "https://www.google.com/goto?url=opaque"
    handlers = {}
    page = SimpleNamespace(main_frame=object(), on=handlers.__setitem__, remove_listener=lambda event, cb: handlers.pop(event))
    cancelled = asyncio.Event()

    async def goto(url, **kwargs):
        assert url == source and kwargs["wait_until"] == "commit"
        req = SimpleNamespace(frame=page.main_frame, redirected_from=SimpleNamespace(redirected_from=None),
                              is_navigation_request=lambda: True, url=URL)
        handlers["request"](req)
        try:
            await asyncio.Future()
        finally:
            cancelled.set()

    page.goto = goto
    response = await asyncio.wait_for(ScraperClient._redirect(page, Request(source, redirectOnly=True)), 1)
    assert response.url == URL and response.request_url == source
    assert cancelled.is_set() and not handlers
    with pytest.raises(ValueError):
        Request(source, redirectOnly=True, method="POST")


async def test_google_uses_one_session_and_rejects_challenge_destinations(monkeypatch):
    source = "https://www.google.com/goto?url=opaque"
    unrelated = "https://example.org/goto?url=opaque"
    destination = "https://www.google.com/sorry/index"

    async def pages(requests):
        assert len(requests) == 1 and requests[0].url == source
        assert requests[0].session == "google-serp" and requests[0].redirectOnly
        yield Response(destination, request_url=source)

    monkeypatch.setattr(google.CLIENT, "fetch_many", pages)
    results = [{"url": source}, {"url": source}, {"url": unrelated}]
    with pytest.raises(ScrapeError, match="TARGET_BLOCKED"):
        await google.resolve_goto_redirects(results)
    destination = URL
    resolved = await google.resolve_goto_redirects(results)
    assert [row["url"] for row in resolved] == [URL, URL, unrelated]
    assert resolved[0]["domain"] == "example.org"


def test_indeed_does_not_return_a_different_job():
    job = {"sanitizedJobDescription": "Work", "structuredDataJobSummaryModel": {"jobKey": "A"}}
    body = {"jobInfoWrapperModel": {"jobInfoModel": job}}
    data = {"autoOpenTwoPaneViewjobResponse": {"body": body}}
    html = 'window._rootProps = {}; window._initialData = ' + json.dumps(data) + '; extra();'
    assert indeed.parse_job_page(Response(URL + "?vjk=A", html))["description"] == "Work"
    for key in ("B", None):
        job["structuredDataJobSummaryModel"]["jobKey"] = key
        response = Response(URL + "?vjk=B", "window._initialData=" + json.dumps(data), request_url=URL + "?vjk=A")
        with pytest.raises(ScrapeError, match="DATA_MISSING"):
            indeed.parse_job_page(response)


def test_seloger_decode_keeps_unicode_and_ignores_neighboring_scripts():
    prop = {"label": 'Appartement "Étoile" à Bordeaux'}
    data = json.dumps({"app_cldp": {"data": {"classified": prop}}}, ensure_ascii=False)
    html = ('<script>window["__UFRN_LIFECYCLE_SERVERREQUEST__"] = JSON.parse( '
            + json.dumps(data, ensure_ascii=False) + '); other("tail");</script>')
    assert seloger.parse_property_page(Response(URL, html)) == prop


def test_reddit_rail_is_same_origin_only():
    def rail(url):
        return reddit._rail_url(Response(URL, f'<faceplate-partial id="subreddit-right-rail__partial" src="{url}"/>'))
    assert rail("/svc/shreddit/rail") == "https://www.reddit.com/svc/shreddit/rail"
    assert rail("//other.example/svc/shreddit/rail") is None
    assert rail("https://www.reddit.com/login") is None
    assert rail("http://www.reddit.com/svc/shreddit/rail") is None
