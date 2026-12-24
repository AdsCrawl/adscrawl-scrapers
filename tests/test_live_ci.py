import json
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import AsyncMock

import pytest
from adscrawl import AdsCrawlAPIError
from adscrawl_scrapers import Request, ScrapeError, ScraperClient

ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture
def ci(monkeypatch):
    monkeypatch.syspath_prepend(str(ROOT / "scripts"))
    import live_ci
    return live_ci


@pytest.mark.parametrize("status,body,reason", [
    (401, "", "HTTP_401"), (403, "<p>Forbidden</p>", "HTTP_403"), (429, "", "HTTP_429"),
    (403, "<title>Just a moment...</title>", "VERIFICATION_PAGE"),
    (403, '<form id="captcha-form"></form>', "HUMAN_CHECK"),
])
def test_access_evidence_is_allowlisted(ci, status, body, reason):
    import publish_live as publish
    from adscrawl_scrapers import Response
    exc = ScrapeError("private", code="HTTP_ERROR", response=Response("https://example.com", body, status))
    code = ci.classify(exc)
    assert ci.access_reason(exc, code) == reason
    row = {"code": code, "location": None}
    assert publish.validate([{**row, "reason": reason}])[0]["reason"] == reason
    assert publish.validate([{**row, "reason": "private"}]) == [row]


def test_plan_excludes_offline_cases_and_dhl(ci):
    suites = ci.discover()
    assert len(suites) == len(json.loads((ROOT / "docs/catalog.json").read_text())) - 1
    assert "dhl-scraper" not in suites
    assert "test_page_url" not in suites["autoscout24-scraper"]
    selected = ci.select(suites, "amazon,google-play-scraper")
    assert set(selected) == {"amazon-scraper", "google-play-scraper"}
    for name in ("../../etc", "dhl", "amazon,-k", "amazon;false"):
        with pytest.raises(ValueError):
            ci.select(suites, name)
    with pytest.raises(ValueError):
        ci.select(suites, "amazon", "test_product")


@pytest.mark.parametrize("codes,delays", [
    (["TIMEOUT", "CONNECT_FAILED", "PASS"], [10, 30]),
    (["ASSERTION", "ASSERTION"], [10]),
    (["CDP_UNAVAILABLE"], []), (["AUTH"], []), (["CLEANUP_FAILED"], []),
])
def test_retry_limits(ci, monkeypatch, codes, delays):
    stream = iter(codes)
    sleeps = []
    monkeypatch.setattr(ci, "execute", lambda *_: (next(stream), None))
    monkeypatch.setattr(ci.time, "sleep", sleeps.append)
    rows = ci.run_case("site", "case")
    assert sleeps == delays
    assert [row["code"] for row in rows] == codes


def test_public_report_filter_and_evidence(ci, monkeypatch, tmp_path):
    import publish_live as publish
    monkeypatch.setattr(publish, "REPORTS", tmp_path)
    for name, value in dict(SITES="amazon", TESTS="", GITHUB_SHA="a" * 40, GITHUB_RUN_ID=123,
                            GITHUB_STEP_SUMMARY=tmp_path / "summary", ADSCRAWL_CDP_STATUS="unavailable",
                            RESULTS=tmp_path).items():
        monkeypatch.setenv(name, str(value))
    (tmp_path / "jobs.tsv").write_text("amazon-scraper\t12345\n")
    tests = ci.discover()["amazon-scraper"]
    results = {test: [{"code": "CDP_UNAVAILABLE", "location": None, "message": "private"}] for test in tests}
    assert publish.outcome(results) == "blocked"
    results[tests[0]] = [{"code": "TIMEOUT", "location": "test.py:22"}, {"code": "PASS", "location": None}]
    assert publish.outcome(results) == "partial"
    (tmp_path / "amazon-scraper.json").write_text(json.dumps(results))
    publish.main()
    report = tmp_path / "latest.md"
    assert "/runs/123/job/12345" in report.read_text() and "test.py#L22" in report.read_text()
    assert f"1/{len(tests)} tests passed" in report.read_text()
    assert "| `PASS` | 1 |" in report.read_text()
    assert "| `TIMEOUT`" not in report.read_text()
    evidence = (tmp_path / "latest.json").read_text()
    assert "private" not in evidence
    monkeypatch.setenv("TESTS", tests[0])
    publish.main()
    assert (tmp_path / "latest.json").read_text() == evidence
    with pytest.raises(ValueError):
        publish.validate([{"code": "PASS", "location": "https://example.org/"}])
    with pytest.raises(ValueError):
        publish.validate([{"code": "private", "location": None}])


async def test_document_fallback_only_for_creation_404(monkeypatch):
    monkeypatch.delenv("ADSCRAWL_CDP_STATUS", raising=False)
    monkeypatch.setenv("ADSCRAWL_DEFAULT_COUNTRY", "US")
    create = AsyncMock(side_effect=AdsCrawlAPIError(404, {"error": "Not found"}, {}))
    sdk = SimpleNamespace(cdp=SimpleNamespace(create=create), html=AsyncMock(return_value="<p>Hello</p>"))
    client = ScraperClient(sdk=sdk)
    response = await client.fetch(Request("https://example.org"))
    params = sdk.html.await_args.args[0]
    assert params["maxAge"] == 0 and not params["storeInCache"] and params["countryCode"] == "US"
    assert response.status_code == 0 and response.diagnostics["transport"] == "html"
    create.side_effect = AdsCrawlAPIError(401, {"error": "private"}, {})
    with pytest.raises(ScrapeError) as error:
        await client.fetch(Request("https://example.org"))
    assert error.value.code != "CDP_UNAVAILABLE" and sdk.html.await_count == 1


async def test_unavailable_cdp_keeps_actions_and_refuses_unsupported_operations(monkeypatch):
    monkeypatch.setenv("ADSCRAWL_CDP_STATUS", "unavailable")
    extract = AsyncMock(return_value={"data": {"document": "<p>hi</p>"}, "page": {"url": "https://example.org/"}})
    sdk = SimpleNamespace(spa=SimpleNamespace(extract=extract))
    client = ScraperClient(sdk=sdk)
    page = await client.fetch(Request("https://example.org", waitMs=400))
    assert page.diagnostics["transport"] == "spa"
    assert extract.await_args.args[0]["actions"] == [{"type": "wait", "milliseconds": 400}]
    for options in ({"binary": True}, {"session": "a"}, {"method": "POST"}, {"waitForResponse": "/data"},
                    {"javascript": "42"}, {"headers": {"a": "b"}}, {"actions": [{"type": "evaluate"}]}):
        with pytest.raises(ScrapeError) as error:
            await client.fetch(Request("https://example.org", **options))
        assert error.value.code == "CDP_UNAVAILABLE"
    assert extract.await_count == 1


def test_json_viewer_only_unwraps_whole_valid_payloads():
    from adscrawl_scrapers.runtime import _document_content
    html = '<html><body><pre>{&quot;data&quot;: [1,2]}</pre><div class="json-formatter-container"></div></body></html>'
    assert json.loads(_document_content(html)) == {"data": [1, 2]}
    assert _document_content("<pre>{}&amp;&amp;[42]</pre>") == "{}&&[42]"
    for value in ('<pre>invalid</pre>', '<main><pre>[1]</pre></main>', '<p>Example</p><pre>[1]</pre>'):
        assert _document_content(value) == value


async def test_html_upstream_errors_are_distinct_from_cdp_errors(monkeypatch):
    monkeypatch.setenv("ADSCRAWL_CDP_STATUS", "unavailable")
    sdk = SimpleNamespace(html=AsyncMock(side_effect=AdsCrawlAPIError(
        502, {"code": "TARGET_HTTP_ERROR", "upstreamStatus": 404}, {})))
    client = ScraperClient(sdk=sdk)
    page = await client.fetch(Request("https://example.org", raiseOnHttpError=False))
    assert page.status_code == 404
    with pytest.raises(ScrapeError) as error:
        await client.fetch(Request("https://example.org"))
    assert error.value.code == "HTTP_ERROR" and error.value.response.status_code == 404
    with pytest.raises(ScrapeError, match="CDP_UNAVAILABLE"):
        await client.fetch(Request("https://example.org", requireNetwork=True))
    assert sdk.html.await_count == 2


async def test_document_selector_and_locale_cookie(monkeypatch):
    monkeypatch.setenv("ADSCRAWL_CDP_STATUS", "unavailable")
    extract = AsyncMock(return_value={"data": {"document": "<script id='x'>42</script>"},
                                     "page": {"url": "https://example.org"}})
    client = ScraperClient(sdk=SimpleNamespace(spa=SimpleNamespace(extract=extract)))
    await client.fetch(Request("https://example.org", headers={"Cookie": "region=US"}, waitForSelector="script#x"))
    assert extract.await_args.args[0]["cookies"] == [{"name": "region", "domain": "example.org", "value": "US"}]
    with pytest.raises(ScrapeError, match="SELECTOR_NOT_FOUND"):
        await client.fetch(Request("https://example.org", waitForSelector="div#missing"))


def test_shopify_documents_keep_unknown_http_status():
    import shopify
    from adscrawl_scrapers import Response
    page = Response("https://example.org", '{"products": [{"id": 1}]}', status_code=0, diagnostics={"transport": "html"})
    assert shopify.classify_catalog_response(page)[0] == "shopify_catalog"
    page.status_code = 404
    assert shopify.classify_catalog_response(page)[0] == "unavailable"


async def test_naver_rendered_search_and_post_frame(monkeypatch):
    import naver
    from adscrawl_scrapers import Response
    url = "https://blog.naver.com/test/123"
    page = Response(url, f"""<div data-meta-ssuid="review">
        <a href="{url}" data-heatmap-target=".link">A <b>title</b></a>
        <a href="{url}" data-heatmap-target=".link">Preview</a></div>
        <div data-meta-ssuid="ads"><a href="https://example.org" data-heatmap-target=".link">Ad</a></div>""")
    rows = naver.parse_web_search(page)["results"]
    assert len(rows) == 1 and rows[0]["title"] == "A title" and rows[0]["snippet"] == "Preview"
    shell = Response(url, '<iframe id="mainFrame" src="/PostView.naver?logNo=123"></iframe>', request_url=url)
    async def batch(_):
        yield shell
    monkeypatch.setattr(naver.CLIENT, "fetch_many", batch)
    fetch = AsyncMock(return_value=Response(url, '<div class="se-title-text">Article</div>'))
    monkeypatch.setattr(naver.CLIENT, "fetch", fetch)
    post, = await naver.scrape_blog_post([url])
    assert post["title"] == "Article" and post["url"] == url
    assert fetch.await_args.args[0].url == "https://blog.naver.com/PostView.naver?logNo=123"


@pytest.mark.parametrize("status,expected", [(404, "unavailable"), (401, "configuration_error")])
def test_session_probe_identifies_downtime_and_auth_without_recursion(ci, status, expected):
    import cdp_check
    from unittest.mock import Mock
    create = Mock(side_effect=AdsCrawlAPIError(status, {"error": "secret"}, {}))
    client = SimpleNamespace(cdp=SimpleNamespace(create=create))
    assert cdp_check.probe(client) == expected
    assert create.call_count == 1 and create.call_args.args[0]["browserSettings"]["countryCode"] == "US"


def test_cdp_release_only_considers_owned_sessions(ci, monkeypatch, tmp_path):
    from unittest.mock import Mock
    import adscrawl
    closer = Mock()
    listing = Mock(return_value={"data": [{"sessionId": "unrelated"}]})
    monkeypatch.setattr(adscrawl, "AdsCrawl", lambda: SimpleNamespace(cdp=SimpleNamespace(close=closer, list=listing)))
    (tmp_path / "opened").write_text("a\nb\n")
    (tmp_path / "closed").write_text("a\n")
    assert ci.release(tmp_path)
    closer.assert_called_once_with("b", timeout_ms=20_000)
    listing.return_value["data"].append({"sessionId": "b"})
    assert not ci.release(tmp_path)


def test_indeed_handles_multiple_scripts_and_expired_jobs():
    import indeed
    from adscrawl_scrapers import Response
    model = {"metaData": {"mosaicProviderJobCardsModel": {"results": [{"jobkey": "A"}]}}}
    html = 'window.mosaic.providerData["mosaic-provider-jobcards"] = ' + json.dumps(model) + '; other = {};'
    assert indeed.parse_search_page(Response("https://example.org", html))["results"] == [{"jobkey": "A"}]
    with pytest.raises(ScrapeError, match="DATA_MISSING"):
        indeed.parse_job_page(Response("https://example.org", 'window._rootProps = {"preloadedVJData":null};'))
    with pytest.raises(ScrapeError, match="DATA_MISSING"):
        indeed.parse_search_page(Response("https://example.org", "<p>Unavailable</p>"))


def test_bestbuy_extracts_complete_objects_with_javascript_values():
    import bestbuy
    assert bestbuy.extract_json('x.push({"title":"} undefined", "value":undefined});') == {
        "title": "} undefined", "value": None,
    }
    assert bestbuy.extract_json("x.push({") == {}


async def test_bestbuy_propagates_failure_if_all_products_failed(monkeypatch):
    import bestbuy
    monkeypatch.setattr(bestbuy, "_fetch_product", AsyncMock(side_effect=ScrapeError("Offline", code="TIMEOUT")))
    with pytest.raises(ScrapeError, match="TIMEOUT"):
        await bestbuy.scrape_products(["https://example.org/product"])


@pytest.mark.parametrize("status, code", [(410, "TARGET_GONE"), (404, "TARGET_NOT_FOUND"), (403, "TARGET_BLOCKED"), (429, "TARGET_RATE_LIMIT")])
def test_terminal_target_responses(ci, status, code):
    error = ScrapeError("HTTP error", code="HTTP_ERROR", response=SimpleNamespace(status_code=status))
    assert ci.classify(error) == code and code in ci.STOP


@pytest.mark.parametrize("path, parser", [("plp_search_v2", "parse_search"), ("store_location_v1", "_extract_redsky_credentials")])
def test_target_keeps_subrequest_denials_distinct_from_page_status(ci, path, parser):
    import target
    from adscrawl_scrapers import Response
    page = Response("https://www.target.com/s", "<html></html>", network=[{
        "url": f"https://redsky.target.com/web/{path}", "response": {"status": 435},
    }])
    with pytest.raises(ScrapeError) as caught:
        getattr(target, parser)(page)
    assert caught.value.response.status_code == 200
    assert ci.classify(caught.value) == "TARGET_BLOCKED"


def test_rate_limit_source(ci):
    assert ci.classify(ScrapeError("Limit", code="API_HTTP_429")) == "RATE_LIMIT"
    assert "RATE_LIMIT" in ci.TRANSIENT and "TARGET_RATE_LIMIT" in ci.STOP
