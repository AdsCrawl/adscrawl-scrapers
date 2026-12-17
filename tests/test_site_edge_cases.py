"""Offline cases for empty results, removed items and changed page fields."""
import json
from unittest.mock import AsyncMock
from urllib.parse import parse_qs, urlsplit

import pytest

import airbnb
import expedia
import goodreads
import idealista
import leboncoin
import loopnet
import marriott
import naver
import nordstorm
import similarweb
import target
import tiktok
import walmart
import yellowpages
import zillow
import zoro
from adscrawl_scrapers import Response, ScrapeError

URL = "https://example.org/search"


def next_page(**data):
    payload = json.dumps({"props": {"pageProps": data}})
    return Response(URL, f'<script id="__NEXT_DATA__">{payload}</script>')


def responses(monkeypatch, module, *pages):
    async def fetch_many(requests):
        assert len(list(requests)) == len(pages)
        for page in pages:
            yield page

    monkeypatch.setattr(module.CLIENT, "fetch_many", fetch_many)


@pytest.mark.parametrize("module,operation,marker", [
    (idealista, idealista.scrape_search, "zero-results-container"),
    (idealista, idealista.crawl_search, "zero-results-container"),
    (yellowpages, yellowpages.scrape_search, "no-results"),
])
async def test_only_a_confirmed_empty_search_can_suppress_404(monkeypatch, module, operation, marker):
    html = f'<div id="{marker}"></div>'
    for status, body in [(404, html), (404, "missing page"), (403, html)]:
        error = ScrapeError("Failed", code="HTTP_ERROR", response=Response(URL, body, status))
        monkeypatch.setattr(module.CLIENT, "fetch", AsyncMock(side_effect=error))
        if status == 404 and body == html:
            assert await operation(URL) == []
        else:
            with pytest.raises(ScrapeError) as exc:
                await operation(URL)
            assert exc.value is error


async def test_leboncoin_zero_hits_need_no_ads_or_pagination(monkeypatch):
    page = next_page(searchData={"total": 0})
    fetch = AsyncMock(return_value=page)
    monkeypatch.setattr(leboncoin.CLIENT, "fetch", fetch)
    assert await leboncoin.scrape_search(URL, scrape_all_pages=True) == []
    fetch.assert_awaited_once()
    with pytest.raises(KeyError):
        leboncoin.parse_search(next_page(searchData={"total": 3}))


def test_idealista_preserves_word_boundaries_and_optional_description():
    page = Response(URL, """<h1 id="h1-container">Madrid: 2 houses</h1><section class="items-list">
        <article class="item"><div><a href="/1"></a></div>
        <div class="item-description"><p>Near
        park<br>and school</p></div></article>
        <article class="item"><div><a href="/2"></a></div></article></section>""")
    first, second = idealista.parse_search_data(page)["search_data"]
    assert first["description"] == "Near park and school"
    assert second["description"] is None


def test_expedia_cabin_options_and_invalid_class():
    args = ("lax", "sfo", "2027-01-15")
    for cabin, value in [("first", "first"), ("premium_economy", "premium"), ("business", "business")]:
        params = parse_qs(urlsplit(expedia.build_flight_search_url(*args, cabin_class=cabin)).query)
        assert params["options"] == [f"cabinclass:{value}"]
    assert "options" not in parse_qs(urlsplit(expedia.build_flight_search_url(*args)).query)
    with pytest.raises(ValueError, match="cabin_class"):
        expedia.build_flight_search_url(*args, cabin_class="invalid")


def test_airbnb_prefers_localized_listing_name(monkeypatch):
    items = [{"nameLocalized": {"localizedStringWithTranslationPreference": "Entire home"}, "subtitle": "Sea view"},
             {"subtitle": "Private room"}]
    monkeypatch.setattr(airbnb, "_parse_search_payloads", lambda _: [{"searchResults": items}])
    assert [r["room_type"] for r in airbnb.parse_search(Response(URL))] == ["Entire home", "Private room"]


def test_goodreads_missing_book_and_review_line_breaks():
    with pytest.raises(ScrapeError, match="DATA_MISSING"):
        goodreads.parse_book(Response(URL, "<h1>No book</h1>"))
    assert goodreads._plain_text("Very <i>good</i><BR/>Notes:<br>More") == "Very good Notes: More"


def test_naver_uses_list_text_and_full_blog_images():
    item = {"title": "Item", "href": URL, "list": {"contents": [{"text": "<mark>one</mark>"}, {"text": "two"}]}}
    payload = json.dumps({"data": {"state": {"items": [item]}}})
    page = Response(URL, f'''<div data-meta-ssuid="web" id="fdr-1"></div>
        <script>entry.bootstrap(document.getElementById("fdr-1"), {payload})</script>''')
    assert naver.parse_web_search(page)["results"][0]["snippet"] == "one two"
    post = Response(URL, '<div class="se-title-cover"><img data-lazy-src="big" src="blur"><img src="two"></div>')
    assert naver._parse_blog(post, URL)["images"] == ["big", "two"]


def test_zoro_dates_are_utc():
    assert zoro._timestamp_to_iso(0) == "1970-01-01T00:00:00"
    assert zoro._timestamp_to_iso(1704067200000) == "2024-01-01T00:00:00"


def test_catalog_tiles_exclude_ads_and_keep_legacy_products():
    page = next_page(initialData={"searchResult": {"itemStacks": [{
        "count": 2, "items": [{"__typename": "AdPlaceholder"}, {"__typename": "Product", "id": 1}, {"id": 2}]
    }]}})
    assert [p["id"] for p in walmart.parse_search(page)["results"]] == [1, 2]
    data = {"query": {"productStyleIds": {"organic": [2]}}, "productsById": {"1": "ad", "2": "organic"}}
    assert nordstorm._search_products(data) == ["organic"]
    data["query"]["productStyleIds"]["organic"] = []
    assert nordstorm._search_products(data) == []
    data["query"] = {}
    assert len(nordstorm._search_products(data)) == 2


async def test_walmart_missing_item_keeps_batch_and_account_failure_propagates(monkeypatch):
    error = ScrapeError("Gone", code="HTTP_ERROR", response=Response(URL, status_code=410))
    denied = ScrapeError("Denied", code="API_ERROR")
    fetch = AsyncMock(side_effect=[{"id": 1}, error, {"id": 3}, denied])
    monkeypatch.setattr(walmart, "_scrape_product_with_fallback", fetch)
    assert await walmart.scrape_products(["1", "2", "3"]) == [{"id": 1}, {"id": 3}]
    with pytest.raises(ScrapeError) as exc:
        await walmart.scrape_products(["4"])
    assert exc.value is denied


async def test_tiktok_skips_unknown_video_but_rejects_missing_data(monkeypatch):
    def page(detail):
        data = json.dumps({"__DEFAULT_SCOPE__": {"webapp.video-detail": detail}})
        return Response(URL, f'<script id="__UNIVERSAL_DATA_FOR_REHYDRATION__">{data}</script>')

    responses(monkeypatch, tiktok, page({"statusCode": 10204}), page({"itemInfo": {"itemStruct": {"id": "abc"}}}))
    result, = await tiktok.scrape_posts([URL, URL])
    assert result["id"] == "abc"
    with pytest.raises(ScrapeError, match="DATA_MISSING"):
        tiktok.parse_post(page({"statusCode": 403}))


async def test_marriott_skips_only_explicit_not_found(monkeypatch):
    monkeypatch.setattr(marriott, "_get_operation_signature", AsyncMock(return_value="fixture"))
    missing = {"data": {"property": None}, "errors": [{"extensions": {"code": "NOT_FOUND"}}]}
    valid = {"data": {"property": {"id": "ok", "basicInformation": {"name": "Hotel"}}}}
    responses(monkeypatch, marriott, Response(URL, json.dumps(missing)), Response(URL, json.dumps(valid)))
    hotel, = await marriott.scrape_hotels(["missing", "ok"])
    assert hotel["name"] == "Hotel"
    responses(monkeypatch, marriott, Response(URL, '{"errors":[]}'))
    with pytest.raises(ScrapeError, match="DATA_MISSING"):
        await marriott.scrape_hotels(["unknown"])


async def test_redirects_to_generic_pages_are_not_listing_data(monkeypatch):
    responses(monkeypatch, similarweb, Response("https://www.similarweb.com/website/?ref=a#info"))
    assert await similarweb.scrape_website(["example.com"]) == []
    calls = []
    monkeypatch.setattr(loopnet, "parse_listing", lambda page: calls.append(page.url) or {"id": 1})
    responses(monkeypatch, loopnet, Response("https://www.loopnet.com/listingnotfound/?ref=a"), Response(URL))
    assert await loopnet.scrape_listings([URL, URL]) == [{"id": 1}]
    assert calls == [URL]


def test_rejected_responses_keep_the_original_status():
    page = Response(URL, "<title>Access denied</title>", status_code=435)
    with pytest.raises(ValueError, match="HTTP 435"):
        target.parse_store_locations(page)
    with pytest.raises(ScrapeError, match="HTTP 435") as exc:
        zillow._load_search_api(page)
    assert exc.value.response is page
