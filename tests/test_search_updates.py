"""Regression fixtures for pagination and site markup changes. No network access."""
import base64
import json
from types import SimpleNamespace
from unittest.mock import AsyncMock
from urllib.parse import parse_qs, parse_qsl, urlsplit

import pytest

import amazon
import app_store
import bestbuy
import bing
import bookingcom
import ebay
import etsy
import google
import google_flights
import google_jobs
import google_play
import homegate
import immobilienscout24
import immoscout24
import realestate
import stockx
import trustpilot
import zoominfo
from adscrawl import AdsCrawlAPIError
from adscrawl_scrapers import Request, Response, ScrapeError, ScraperClient
from adscrawl_scrapers.urls import page_url


def test_page_url_replaces_only_page_without_losing_filters():
    url = page_url("https://example.org/q?q=C%2B%2B&tag=a&tag=b&page=8&empty=&page=9#list", 2)
    assert parse_qsl(urlsplit(url).query, keep_blank_values=True) == [
        ("q", "C++"), ("tag", "a"), ("tag", "b"), ("empty", ""), ("page", "2")
    ]
    assert url.endswith("#list")
    assert page_url("https://example.org/q", 2) == "https://example.org/q?page=2"


@pytest.mark.parametrize("module,key", [(homegate, "ep"), (immoscout24, "pn")])
async def test_property_pagination_uses_page_count_and_preserves_filters(monkeypatch, module, key):
    url = "https://example.org/search?rent=1000&rooms=3"
    monkeypatch.setattr(module.CLIENT, "fetch", AsyncMock(return_value=Response(url)))
    result = {"pageCount": 2, "resultCount": 51, "listings": [{"id": 1}]}
    monkeypatch.setattr(module, "parse_next_data", lambda _: {"resultList": {"search": {"fullSearch": {"result": dict(result, listings=list(result["listings"]))}}}})
    requests = []

    async def pages(items):
        for request in items:
            requests.append(request)
            yield Response(request.url)

    monkeypatch.setattr(module.CLIENT, "fetch_many", pages)
    await module.scrape_search(url, scrape_all_pages=True)
    assert [parse_qs(urlsplit(r.url).query) for r in requests] == [{"rent": ["1000"], "rooms": ["3"], key: ["2"]}]


async def test_stockx_filters_ads_and_keeps_one_product_per_id(monkeypatch):
    url = "https://stockx.com/sneakers"
    monkeypatch.setattr(stockx.CLIENT, "fetch", AsyncMock(return_value=Response(url)))
    first = {"results": {"pageInfo": {"pageCount": 2}, "edges": [{"isAd": True}, {"node": {"id": 1}}]}}
    second = {"results": {"edges": [{"node": {"id": 1}}, {"node": {"id": 2}}, {"node": {"id": 2}}]}}
    monkeypatch.setattr(stockx, "parse_nextjs", lambda page: first if page.url == url else second)

    async def pages(items):
        assert [r.url for r in items] == [url + "?page=2"]
        yield Response(items[0].url)

    monkeypatch.setattr(stockx.CLIENT, "fetch_many", pages)
    assert await stockx.scrape_search(url) == [{"id": 1}, {"id": 2}]


async def test_trustpilot_review_url_uses_only_the_company_slug(monkeypatch):
    url = "https://www.trustpilot.com/review/example.org/?stars=5#top"
    page = Response(url, '<script id="__NEXT_DATA__">{"buildId":"abc"}</script>')
    monkeypatch.setattr(trustpilot.CLIENT, "fetch", AsyncMock(return_value=page))
    api = urlsplit(await trustpilot.get_reviews_api_url(url))
    assert api.path.endswith("/review/example.org.json")
    assert parse_qs(api.query)["businessUnit"] == ["example.org"]


async def test_booking_count_response_is_also_review_page_one(monkeypatch):
    meta = {"hotel_id": 1, "ufi": 2, "hotel_score": 8, "country_code": "gb"}
    monkeypatch.setattr(bookingcom, "_extract_hotel_meta", lambda _: meta)
    offsets = []

    async def fetch(request):
        if request.method == "GET":
            assert parse_qs(urlsplit(request.url).query)["lang"] == ["en"]
            return Response(request.url, "b_csrf_token: 'test'")
        offset = json.loads(request.body)["variables"]["input"]["skip"]
        offsets.append(offset)
        data = {"reviewsCount": 25, "reviewCard": [{"offset": offset}]}
        return Response(request.url, json.dumps({"data": {"reviewListFrontend": data}}))

    async def pages(items):
        for request in items:
            yield await fetch(request)

    monkeypatch.setattr(bookingcom.CLIENT, "fetch", fetch)
    monkeypatch.setattr(bookingcom.CLIENT, "fetch_many", pages)
    reviews = await bookingcom.scrape_hotel_reviews("https://booking.com/hotel/example?lang=en", max_pages=2)
    assert offsets == [0, 10]
    assert reviews == [{"offset": 0}, {"offset": 10}]


async def test_google_default_requests_first_page_and_reads_offset_with_other_parameters(monkeypatch):
    async def pages(requests):
        assert len(requests) == 1
        assert parse_qs(urlsplit(requests[0].url).query)["start"] == ["0"]
        yield Response(requests[0].url + "&hl=en", """
            <h1>Search Results</h1><div id="search"><div><div><div>
            <a href="https://example.com"><h3>Example</h3></a></div></div></div></div>""")

    monkeypatch.setattr(google.CLIENT, "fetch_many", pages)
    results = await google.scrape_serp("start here")
    assert results[0]["position"] == 1


def test_short_related_searches_exclude_pagination():
    page = Response("https://www.google.com/search", """
        <div><span>People also search for</span></div><div>
        <a href="/search?q=Paris">Paris</a><a href="/search?q=New+York">New York</a>
        <a href="/search?q=City&amp;start=10">Next</a></div>""")
    assert google.parse_keywords(page)["related_search"] == ["Paris", "New York"]


async def test_bing_defaults_to_one_page_and_extracts_actual_destination(monkeypatch):
    destination = "https://www.example.org/news?q=1"
    token = base64.urlsafe_b64encode(destination.encode()).decode().rstrip("=")
    page = Response("https://www.bing.com/search", f"""
        <li class="b_algo"><h2><a href="https://www.bing.com/ck/a?u=a1{token}">News</a></h2>
        <div><p>A <b>short</b> summary <a class="b_algoReadMore">Read more</a></p></div></li>""")
    fetch = AsyncMock(return_value=page)
    monkeypatch.setattr(bing.CLIENT, "fetch", fetch)
    result, = await bing.scrape_search("test")
    assert fetch.await_count == 1
    assert (result["url"], result["domain"], result["description"]) == (destination, "example.org", "A short summary")


def test_google_jobs_special_characters_and_collapsed_text():
    url = google_jobs.build_search_url("C++ R&D", "San Francisco, CA")
    assert parse_qs(urlsplit(url).query)["q"] == ["C++ R&D job near San Francisco, CA"]
    card = """<div class="EimVGf" data-share-url="?htidocid=job1">
      <h3 class="tNxQIb PUpOsf">Engineer</h3><div class="wHYlTd FqK3wc MKCbgd">San   Jose •   via Board</div>
      <span class="OOyDTc">Engi</span><span class="ejCXj">neering<br>Team</span></div>"""
    job, = google_jobs.parse_job_cards(Response(url, card * 2))
    assert job["location"] == "San Jose" and job["source_board"] == "Board"
    assert job["description"] == "Engineering\nTeam"


async def test_bestbuy_encodes_user_query_only_once(monkeypatch):
    fetch = AsyncMock(return_value=Response("https://www.bestbuy.com/", "<html/>"))
    monkeypatch.setattr(bestbuy.CLIENT, "fetch", fetch)
    monkeypatch.setattr(bestbuy, "parse_search", lambda _: {"data": [], "total_pages": 1})
    await bestbuy.scrape_search("USB C & C++")
    assert parse_qs(urlsplit(fetch.call_args.args[0].url).query)["st"] == ["USB C & C++"]


def test_ebay_new_cards_compact_counts_and_gallery():
    page = Response("https://www.ebay.com/", """<ul class="srp-results"><li>
        <a class="su-link" href="/itm/1?src=search"></a>
        <div class="su-item-card__title"><span>Camera</span></div>
        <span class="su-item-card__price">$9</span><span>99% positive (1.2M)</span>
        <ul><li><span class="s-card__price">$15</span></li></ul></li></ul>""")
    item, = ebay.parse_search(page)
    assert (item["title"], item["rating_count"], item["price"]) == ("Camera", 1_200_000, "$9")
    with pytest.raises(ScrapeError, match="DATA_MISSING"):
        ebay.parse_product(page)
    details = Response(page.url, """<link rel="canonical" href="https://www.ebay.com/itm/42">
        <h1><span>Cam<wbr>era</span></h1>
        <div class="ux-image-carousel-item image"><img src="data:placeholder" data-zoom-src="full.jpg">
        <img src="full.jpg"><img src="data:placeholder"></div>""")
    product = ebay.parse_product(details)
    assert product["name"] == "Camera" and product["photos"] == ["full.jpg"]


def test_etsy_images_and_amazon_ratings_are_scoped_to_each_card():
    cards = "".join(f'<li><div data-appears-component-name><img data-listing-card-listing-image src="{i}.jpg"></div></li>' for i in (1, 2))
    html = '<script type="application/ld+json">{"numberOfItems":2}</script><div data-search-results-lg><ul>' + cards + "</ul></div>"
    assert [row["productImage"] for row in etsy.parse_search(Response("https://etsy.com", html))["search_data"]] == ["1.jpg", "2.jpg"]
    items = "".join(f"""<div class="s-result-item" data-component-type="s-search-result">
        <div><a href="/dp/{i}"><h2 aria-label="Sponsored Ad - Camera"></h2></a></div>
        <div data-cy="reviews-block"><a aria-label="{i} out of 5"></a></div></div>""" for i in (3, 4))
    results = amazon.parse_search(Response("https://amazon.com", items))
    assert [(row["title"], row["rating"]) for row in results] == [("Camera", 3), ("Camera", 4)]


def test_flights_keep_missing_prices_and_airport_changes():
    page = Response("https://www.google.com/travel/flights", """
        <li class="pIav2d"><div role="link" aria-label="Total price is unavailable"></div>
        <div jsname="XxAJue"><div class="tvtJdb">Transfer from LHR to LGW</div></div></li>
        <li class="pIav2d"><div role="link" aria-label="From 1,234 euros"></div></li>""")
    one, two = google_flights.parse_flights(page, currency="EUR")
    assert two["currency"] == "EUR"
    assert one["price"] is None and two["price"] == "1,234"
    assert one["layovers"][0]["airport"] == "LHR"
    grid = json.dumps([None, [["2027-01-01", "2027-01-10", [[None, 150]]]]])
    call = {"url": "/GetCalendarGrid", "response": {"body": json.dumps([["wrb.fr", None, grid]])}}
    page.network = [call, call]
    assert len(google_flights.parse_price_insights(page)["calendar_grid"]) == 1


def test_google_play_exact_match_can_appear_alone_or_again_in_cards(monkeypatch):
    section = [None] * 24
    section[23] = [None] * 16 + [[None, None, [["Top app"]]], [[[None] * 4 + [[None, None, "/store/apps/details?id=top"]]]]]
    dataset = {"ds:4": [[None, [section]]]}
    monkeypatch.setattr(google_play, "_parse_af_init_data", lambda _: dataset)
    page = Response("https://play.google.com/store/search")
    assert [item["title"] for item in google_play.parse_search(page)] == ["Top app"]
    section[22] = [[[[["top"]]], [[["other"]]]]]
    assert [item["appId"] for item in google_play.parse_search(page)] == ["top", "other"]
    assert google_play._comments({"ds:10": [[["id", ["Author"], 4, None, "Great"]]]}) == ["Great"]


def test_zoominfo_keeps_legacy_entry_point():
    assert zoominfo.scrape_companies is zoominfo.scrape_comapnies


async def test_app_store_uses_listing_only_when_session_creation_is_unavailable(monkeypatch):
    create = AsyncMock(side_effect=AdsCrawlAPIError(404, {"error": "Not found"}, {}))
    client = ScraperClient(sdk=SimpleNamespace(cdp=SimpleNamespace(create=create)))
    monkeypatch.setattr(app_store, "CLIENT", client)
    html = AsyncMock(return_value=(
        '<script id="software-application" type="application/ld+json">'
        '{"@type":"SoftwareApplication","name":"Example","offers":{"price":"0.00"}}</script>'
    ))
    monkeypatch.setattr(app_store, "AsyncAdsCrawl", lambda: SimpleNamespace(html=html))
    app = await app_store.scrape_app_metadata("123")
    assert (app["appId"], app["title"], app["price"], app["free"]) == ("123", "Example", 0.0, True)
    html.assert_awaited_once()
    params = html.await_args.args[0]
    assert params["url"] == "https://apps.apple.com/us/app/id123"
    assert params["countryCode"] == "US"
    assert not client._sessions


async def test_cdp_auth_error_does_not_retry_or_expose_credentials(monkeypatch):
    create = AsyncMock(side_effect=AdsCrawlAPIError(401, {"error": "private-value"}, {}))
    client = ScraperClient(sdk=SimpleNamespace(cdp=SimpleNamespace(create=create)))
    monkeypatch.setattr(app_store, "CLIENT", client)
    monkeypatch.setattr(app_store, "AsyncAdsCrawl", lambda: pytest.fail("unexpected fallback"))
    with pytest.raises(ScrapeError, match="HTTP 401") as exc:
        await app_store.scrape_app_metadata("123")
    assert "private-value" not in str(exc.value)
    assert not client._sessions


@pytest.mark.parametrize("module", [immobilienscout24, realestate])
async def test_listing_pages_keep_filters_and_path(monkeypatch, module):
    url = "https://example.org/listings/city/list-1?price=900&rooms=3#map"
    monkeypatch.setattr(module.CLIENT, "fetch", AsyncMock(return_value=Response(url)))
    seen = []

    async def pages(items):
        for request in items:
            seen.append(request.url)
            yield Response(request.url)

    monkeypatch.setattr(module.CLIENT, "fetch_many", pages)
    if module is realestate:
        monkeypatch.setattr(module, "parse_hidden_data", lambda page: page.url)
        monkeypatch.setattr(module, "parse_search_data", lambda link: {"max_search_pages": 2, "search_data": [link]})
        result = await module.scrape_search(url)
        expected = url.replace("/list-1", "/list-2")
    else:
        monkeypatch.setattr(module, "parse_search", lambda page: {"max_pages": 2, "search_data": [page.url]})
        result = await module.scrape_search(url, scrape_all_pages=True)
        expected = url.replace("#map", "&pagenumber=2#map")
    assert seen == [expected]
    assert result == [url, expected]


async def test_document_fallback_does_not_retry_reviews_or_target_errors(monkeypatch):
    error = ScrapeError("Target returned HTTP 404", code="HTTP_ERROR")
    fetch = AsyncMock(side_effect=error)
    monkeypatch.setattr(app_store.CLIENT, "fetch", fetch)
    monkeypatch.setattr(app_store, "AsyncAdsCrawl", lambda: pytest.fail("unexpected fallback"))
    with pytest.raises(ScrapeError) as exc:
        await app_store.scrape_app_metadata("123")
    assert exc.value is error
    fetch.assert_awaited_once()

    unavailable = ScrapeError("Session creation returned HTTP 404", code="CDP_UNAVAILABLE")
    fetch = AsyncMock(side_effect=unavailable)
    monkeypatch.setattr(google_play.CLIENT, "fetch", fetch)
    monkeypatch.setattr(google_play, "AsyncAdsCrawl", lambda: pytest.fail("unexpected fallback"))
    with pytest.raises(ScrapeError) as exc:
        await google_play._fetch(Request("https://play.google.com/", method="POST", binary=True))
    assert exc.value is unavailable
    fetch.assert_awaited_once()
