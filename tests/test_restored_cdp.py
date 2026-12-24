"""Regression cases for the December CDP recheck. No credentials or live traffic."""
import json
from types import SimpleNamespace
from unittest.mock import AsyncMock

import pytest

import g2
import goodreads
import google
import idealo
import immowelt
import leboncoin
import reddit
from adscrawl_scrapers import Request, Response, ScrapeError, ScraperClient
from adscrawl_scrapers.runtime import _check_verification

URL = "https://example.org/"


@pytest.mark.parametrize("card, title", [
    ('class="sr-resultList__item"', 'class="sr-productSummary__title"'),
    ('data-testid="result-item"', 'data-testid="product-summary-title"'),
])
def test_idealo_cards(card, title):
    page = Response(URL, f"""
        <div {card}><a href="/preisvergleich/OffersOfProduct/123.html">
        <span {title}>Solar <b>glasses</b></span></a></div>
        <div data-testid="pagination"><button>2</button></div>
    """)
    result = idealo.parse_search(page)
    assert result["total_pages"] == 2
    item, = result["results"]
    assert item["product_id"] == "123" and item["name"] == "Solar glasses"


@pytest.mark.parametrize("site,call", [
    (idealo, lambda: idealo.scrape_search("example", 1)),
    (g2, lambda: g2.scrape_alternatives("example")),
])
async def test_preserve_denials(site, call, monkeypatch):
    error = ScrapeError("HTTP 403", code="HTTP_ERROR", response=Response(URL, status_code=403))
    fetch = AsyncMock(side_effect=error)
    monkeypatch.setattr(site.CLIENT, "fetch", fetch)
    with pytest.raises(ScrapeError) as caught:
        await call()
    assert caught.value is error and fetch.await_count == 1


async def test_goodreads_waits_for_each_search_page(monkeypatch):
    page = Response(URL, '<div data-testid="pagination-label">Page <b>1</b> of <b>3</b></div>')
    fetch = AsyncMock(return_value=page)
    monkeypatch.setattr(goodreads.CLIENT, "fetch", fetch)
    await goodreads.scrape_search("test", max_pages=2)
    assert fetch.await_count == 2
    assert all(arg.args[0].waitForSelector == goodreads.SEARCH_READY for arg in fetch.await_args_list)


async def test_ai_mode_preserves_source_pairs_and_rejects_verification(monkeypatch):
    page = Response(URL, """
        <div data-container-id="main-col">Answer <b>text</b><script>hidden</script></div>
        <div data-container-id="rhs-col"><a href="https://source.org/">Source</a>
        <a href="https://source.org/">Duplicate</a></div>
    """)
    fetch = AsyncMock(side_effect=[page, Response(URL, '<form id="captcha-form"></form>')])
    monkeypatch.setattr(google.CLIENT, "fetch", fetch)
    result = await google.scrape_ai_mode("query")
    assert result["sources"] == [{"title": "Source", "url": "https://source.org/", "snippet": None}]
    assert result["answer"].split() == ["Answer", "text"]
    with pytest.raises(ScrapeError, match="TARGET_BLOCKED"):
        await google.scrape_ai_mode("query")


async def test_reddit_challenge_stops_before_selector_timeout():
    page = SimpleNamespace(
        url=URL, on=lambda *_: None, remove_listener=lambda *_: None, close=AsyncMock(),
        goto=AsyncMock(return_value=None), title=AsyncMock(return_value="Reddit - Prove your humanity"),
        wait_for_selector=AsyncMock(), set_extra_http_headers=AsyncMock(),
    )
    session = SimpleNamespace(context=SimpleNamespace(new_page=AsyncMock(return_value=page)))
    req = Request(URL, waitForSelector="//shreddit-post", **reddit.BASE_CONFIG)
    with pytest.raises(ScrapeError, match="TARGET_BLOCKED") as caught:
        await ScraperClient(sdk=object())._fetch_page(session, req)
    assert caught.value.response.diagnostics["access_reason"] == "HUMAN_CHECK"
    page.wait_for_selector.assert_not_awaited()
    page.close.assert_awaited_once()
    _check_verification(req, Response(URL, "<title>Reddit</title><shreddit-post/>"))
    with pytest.raises(ScrapeError, match="TARGET_BLOCKED"):
        _check_verification(req, Response(URL, "<title>Reddit - Prove your humanity</title>"))


def test_immowelt_current_links_only():
    assert immowelt.listing_urls([
        {"url": "/expose/current"}, {"url": "/expose/current"},
        {"url": "https://unrelated.example/expose/other"}, {"url": "/help"}, {},
    ]) == ["https://www.immowelt.de/expose/current"]


@pytest.mark.parametrize("status", [403, 410, 200])
async def test_immowelt_mixed_batch(monkeypatch, status):
    data = {"classified": {"id": "a", "sections": {"city": "München"}}}
    payload = json.dumps({"app_demand_referral_cldp": {"data": data}}, ensure_ascii=False)
    html = f'<script>UFRN_LIFECYCLE_SERVERREQUEST=JSON.parse({json.dumps(payload, ensure_ascii=False)});</script>'

    async def responses(requests):
        assert all(not request.raiseOnHttpError for request in requests)
        yield Response(URL, status_code=410)
        yield Response(URL, html, status_code=status)

    monkeypatch.setattr(immowelt.CLIENT, "fetch_many", responses)
    if status == 200:
        assert await immowelt.scrape_properties([URL, URL]) == [data["classified"]]
    else:
        with pytest.raises(ScrapeError) as caught:
            await immowelt.scrape_properties([URL, URL])
        assert caught.value.response.status_code == status


async def test_leboncoin_returns_the_retry_and_propagates_denials(monkeypatch):
    monkeypatch.delenv("GITHUB_ACTIONS", raising=False)
    payload = {"props": {"pageProps": {"ad": {"list_id": 7}}}}
    page = Response(URL, f'<script id="__NEXT_DATA__">{json.dumps(payload)}</script>')
    fetch = AsyncMock(side_effect=[
        ScrapeError("Closed", code="ERR_CONNECTION_CLOSED"), page,
        ScrapeError("Denied", code="TARGET_BLOCKED"),
    ])
    monkeypatch.setattr(leboncoin.CLIENT, "fetch", fetch)
    assert await leboncoin.scrape_ad(URL) == {"list_id": 7}
    with pytest.raises(ScrapeError, match="TARGET_BLOCKED"):
        await leboncoin.scrape_ad(URL)
    assert fetch.await_count == 3


def test_g2_empty_shell_differs_from_a_real_zero_count():
    form = '<form id="new_identity" action="/identities/start_login"></form>'
    with pytest.raises(ScrapeError, match="DATA_MISSING"):
        g2.parse_search_page(Response(URL, form))
    empty = form + "<span>Products</span><span>(0)</span>"
    assert g2.parse_search_page(Response(URL, empty))["search_data"] == []


@pytest.mark.parametrize("operation", [
    lambda: idealo.scrape_products([URL, URL]),
    lambda: idealo.scrape_search("query", max_pages=2),
])
async def test_idealo_partial_batches_fail_closed(operation, monkeypatch):
    page = Response(URL, '<div data-testid="pagination"><button>2</button></div>')
    fetch = AsyncMock(side_effect=[page, ScrapeError("Denied", code="TARGET_BLOCKED")])
    monkeypatch.setattr(idealo.CLIENT, "fetch", fetch)
    with pytest.raises(ScrapeError, match="TARGET_BLOCKED"):
        await operation()


async def test_document_fallback_is_explicit_and_only_for_transport_errors(monkeypatch):
    monkeypatch.delenv("ADSCRAWL_CDP_STATUS", raising=False)
    sdk = SimpleNamespace(html=AsyncMock(return_value="<p>document</p>"))
    client = ScraperClient(sdk=sdk)
    failure = ScrapeError("Disconnected", code="ERR_CONNECTION_CLOSED")
    client._fetch = AsyncMock(side_effect=failure)
    for req in [
        Request(URL), Request(URL, documentOnConnectionError=True, method="POST"),
        Request(URL, documentOnConnectionError=True, requireNetwork=True),
        Request(URL, documentOnConnectionError=True, actions=[{"type": "click", "selector": "#submit"}]),
    ]:
        with pytest.raises(ScrapeError) as caught:
            await client.fetch(req)
        assert caught.value is failure
    request = Request(URL, documentOnConnectionError=True, countryCode="US")
    for code in ("HTTP_ERROR", "TARGET_BLOCKED", "ERR_PROXY_AUTH_REQUESTED", "AUTH", "RATE_LIMIT"):
        client._fetch.side_effect = ScrapeError("Denied", code=code)
        with pytest.raises(ScrapeError) as caught:
            await client.fetch(request)
        assert caught.value.code == code
    sdk.html.assert_not_awaited()
    client._fetch.side_effect = failure
    assert (await client.fetch(request)).content == "<p>document</p>"
    assert sdk.html.await_count == 1 and sdk.html.await_args.args[0]["countryCode"] == "US"


def test_bing_nonempty_related_search_links():
    import bing
    page = Response(URL, """
        <li class="b_ans"><div><ul><li><a href="/search?q=a"><div>first <b>query</b></div></a></li></ul></div></li>
        <div id="b_results"><div class="b_rs"><a>other query</a><a>other query</a><a></a></div></div>
    """)
    assert bing.parse_keywords(page) == ["first query", "other query"]
