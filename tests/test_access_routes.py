"""Offline checks for product search, detail pages, and explicit CDP routes."""
import json
from types import SimpleNamespace
from unittest.mock import AsyncMock
from urllib.parse import parse_qs, urlsplit

import pytest
from adscrawl import AdsCrawlAPIError
from adscrawl_scrapers import Request, Response, ScrapeError, ScraperClient

import g2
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
