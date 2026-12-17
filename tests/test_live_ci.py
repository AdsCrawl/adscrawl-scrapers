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
    response = await client.fetch(Request("https://example.org", waitForSelector="p"))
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
