"""Run the live matrix. Public artifacts contain only test identifiers and fixed result codes."""
from __future__ import annotations

import ast
import json
import os
from pathlib import Path
import re
import signal
import subprocess
import sys
import tempfile
import time

ROOT = Path(__file__).resolve().parents[1]
OFFLINE = {
    "autoscout24-scraper": {"test_page_url"},
    "glassdoor-scraper": {"test_glassdoor_url", "test_salary_range_parsing"},
}
STOP = {"PASS", "CDP_UNAVAILABLE", "CLEANUP_FAILED", "AUTH", "QUOTA", "CONFIG", "SKIP",
        "COLLECTION", "TARGET_BLOCKED", "NO_RESULT", "INVALID_REQUEST", "TARGET_GONE",
        "TARGET_NOT_FOUND", "ERR_PROXY_AUTH_REQUESTED", "TARGET_RATE_LIMIT"}
TRANSIENT = {"TIMEOUT", "CONNECT_FAILED", "RATE_LIMIT", "SERVER_ERROR", "BROWSER_ERROR",
             "QUEUE_FULL", "QUEUE_WAIT_TIMEOUT", "TASK_TIMEOUT", "NAVIGATION_TIMEOUT",
             "PROXY_CONNECTION_TIMEOUT", "PROXY_UNREACHABLE", "ERR_HTTP2_PROTOCOL_ERROR",
             "ERR_TUNNEL_CONNECTION_FAILED", "ERR_CONNECTION_CLOSED", "ERR_CONNECTION_RESET",
             "ERR_TIMED_OUT", "ERR_NAME_NOT_RESOLVED", "ERR_PROXY_CONNECTION_FAILED", "ERR_ABORTED"}
CODES = STOP | TRANSIENT | {
    "DATA_MISSING", "INVALID_RESPONSE", "SELECTOR_NOT_FOUND", "ACTION_FAILED", "HTTP_ERROR",
    "TARGET_HTTP_ERROR", "TASK_RESULT_TOO_LARGE", "SPA_REQUIRED_FIELDS_MISSING",
    "TASK_RETRY_EXHAUSTED", "TASK_FAILED", "INVALID_PAYLOAD", "EMPTY_ANSWER", "CONDITION_FAILED", "SESSION_LIMIT", "SCRAPE_FAILED", "API_ERROR",
    "ASSERTION", "KEY_ERROR", "TYPE_ERROR", "INDEX_ERROR", "VALUE_ERROR", "ATTRIBUTE_ERROR",
    "JSON_ERROR", "EXCEPTION", "TEARDOWN",
}


def discover():
    suites = {}
    for entry in json.loads((ROOT / "docs/catalog.json").read_text()):
        site = entry["directory"]
        if site == "dhl-scraper":
            continue
        if not re.fullmatch(r"[a-z0-9-]+-scraper", site) or site in suites:
            raise ValueError("Invalid or duplicated catalog directory")
        tree = ast.parse((ROOT / site / "test.py").read_text())
        tests = [node.name for node in tree.body
                 if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
                 and node.name.startswith("test_") and node.name not in OFFLINE.get(site, ())]
        if not tests or len(tests) != len(set(tests)):
            raise ValueError(f"Missing or duplicated tests in {site}")
        suites[site] = tests
    return suites


def select(suites, sites="", tests=""):
    names = {name.strip() for name in sites.split(",")} if sites.strip() not in {"", "all"} else set(suites)
    names = {name if name.endswith("-scraper") else name + "-scraper" for name in names}
    if not names <= suites.keys():
        raise ValueError("Unknown or excluded site")
    selected = {site: suite for site, suite in suites.items() if site in names}
    if tests.strip():
        requested = {name.strip() for name in tests.split(",")}
        if not requested <= {name for suite in selected.values() for name in suite}:
            raise ValueError("Unknown test for selected sites")
        selected = {site: [test for test in suite if test in requested]
                    for site, suite in selected.items() if requested.intersection(suite)}
    return selected


def selection():
    return select(discover(), os.getenv("SITES", ""), os.getenv("TESTS", ""))


def classify(exc):
    if exc.__cause__ and getattr(exc.__cause__, "code", None) == "CDP_UNAVAILABLE":
        return "CDP_UNAVAILABLE"
    code = getattr(exc, "code", None)
    if code == "HTTP_ERROR":
        response = getattr(exc, "response", None)
        diagnostics = getattr(response, "diagnostics", {})
        upstream = diagnostics.get("target_data_status", getattr(response, "status_code", 0))
        if upstream == 435:
            from urllib.parse import urlsplit
            host = urlsplit(getattr(response, "url", "")).hostname or ""
            if "target_data_status" in diagnostics or host == "target.com" or host.endswith(".target.com"):
                return "TARGET_BLOCKED"
        if upstream in {404, 410}:
            return "TARGET_GONE" if upstream == 410 else "TARGET_NOT_FOUND"
        if upstream == 429:
            # Respect target throttling. The next daily run will check again.
            return "TARGET_RATE_LIMIT"
        if upstream in {401, 403}:
            return "TARGET_BLOCKED"
        if upstream in {500, 502, 503, 504}:
            return "SERVER_ERROR"
    if isinstance(code, str) and code in CODES - {"PASS"}:
        return code
    status = getattr(exc, "status", None)
    if isinstance(code, str) and re.fullmatch(r"API_HTTP_\d{3}", code):
        status = int(code[-3:])
    if isinstance(code, str) and type(exc).__name__ in {"ScrapeError", "AdsCrawlAPIError"} and not status:
        return "API_ERROR"
    if isinstance(status, int):
        if status >= 500:
            return "SERVER_ERROR"
        return {400: "INVALID_REQUEST", 401: "AUTH", 402: "QUOTA", 403: "AUTH", 429: "RATE_LIMIT"}.get(
            status, "API_ERROR")
    return {
        "AssertionError": "ASSERTION", "Failed": "ASSERTION", "KeyError": "KEY_ERROR",
        "IndexError": "INDEX_ERROR", "ValueError": "VALUE_ERROR", "TypeError": "TYPE_ERROR",
        "JSONDecodeError": "JSON_ERROR", "AttributeError": "ATTRIBUTE_ERROR",
        "TimeoutError": "TIMEOUT", "AdsCrawlTimeoutError": "TIMEOUT", "Skipped": "SKIP",
    }.get(type(exc).__name__, "EXCEPTION")


ACCESS_REASONS = {"HTTP_401", "HTTP_403", "HTTP_429", "HTTP_435", "VERIFICATION_PAGE",
                  "HUMAN_CHECK", "LOGIN_REQUIRED"}


def access_reason(exc, code):
    """Keep only allowlisted evidence. A 403 alone does not establish a CAPTCHA."""
    if code not in {"TARGET_BLOCKED", "TARGET_RATE_LIMIT"}:
        return None
    response = getattr(exc, "response", None)
    diagnostics = getattr(response, "diagnostics", {})
    reason = diagnostics.get("access_reason")
    if reason in ACCESS_REASONS:
        return reason
    status = diagnostics.get("target_data_status", getattr(response, "status_code", 0))
    html = (getattr(response, "content", "") or "")[:200_000].lower()
    if any(text in html for text in ("verify you are human", "verify you are a human",
                                     "prove your humanity", "confirm you're not a bot",
                                     'id="captcha-form"')):
        return "HUMAN_CHECK"
    if any(text in html for text in ('id="challenge-form"', '<title>just a moment...',
                                     'captcha-delivery.com/captcha/', "var chlgeid")):
        return "VERIFICATION_PAGE"
    return f"HTTP_{status}" if status in {401, 403, 429, 435} else None


class Collector:
    result = "COLLECTION"
    location = None
    reason = None

    def pytest_runtest_makereport(self, item, call):
        if call.excinfo is not None:
            self.result = classify(call.excinfo.value) if call.when != "teardown" else "TEARDOWN"
            self.reason = access_reason(call.excinfo.value, self.result)
            for frame in call.excinfo.traceback:
                path = Path(str(frame.path))
                if path.parent == item.path.parent and re.fullmatch(r"[\w-]+\.py", path.name):
                    self.location = f"{path.name}:{frame.lineno + 1}"

    def pytest_runtest_logreport(self, report):
        if report.skipped:
            self.result = "SKIP"
        elif report.when == "call" and report.passed:
            self.result = "PASS"


def attempt(site, test, directory):
    import pytest
    from adscrawl import AdsCrawl

    # Record only sessions this process creates. The SDK's async API delegates
    # to the sync CDP implementation. A killed test cannot run its own finally.
    cdp = type(AdsCrawl().cdp)
    create, close = cdp.create, cdp.close

    def tracked_create(self, *args, **kwargs):
        result = create(self, *args, **kwargs)
        with (directory / "opened").open("a") as stream:
            print(result["sessionId"], file=stream)
        return result

    def tracked_close(self, session_id, **kwargs):
        result = close(self, session_id, **kwargs)
        if result.get("closed"):
            with (directory / "closed").open("a") as stream:
                print(session_id, file=stream)
        return result

    cdp.create, cdp.close = tracked_create, tracked_close
    report = Collector()
    rc = pytest.main([f"{site}/test.py::{test}", "-q", "--tb=no", "--reruns=0", "-p", "no:cacheprovider"],
                     plugins=[report])
    if rc and report.result == "PASS":
        report.result = "EXCEPTION"
    (directory / "result").write_text(json.dumps([report.result, report.location, report.reason]))


def release(directory):
    def ids(name):
        path = directory / name
        return set(path.read_text().splitlines()) if path.exists() else set()

    remaining = ids("opened") - ids("closed")
    if not remaining:
        return True
    from adscrawl import AdsCrawl
    cdp = AdsCrawl().cdp
    for session_id in remaining:
        try:
            cdp.close(session_id, timeout_ms=20_000)
        except Exception:
            pass
    try:
        return remaining.isdisjoint(row["sessionId"] for row in cdp.list(timeout_ms=20_000)["data"])
    except Exception:
        return False


def execute(site, test):
    with tempfile.TemporaryDirectory() as temp:
        directory = Path(temp)
        # Raw pytest logs can contain request headers, session URLs and scraped data.
        with subprocess.Popen([sys.executable, __file__, "attempt", site, test, temp],
                              stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, cwd=ROOT) as proc:
            try:
                rc = proc.wait(timeout=300)
            except subprocess.TimeoutExpired:
                proc.send_signal(signal.SIGINT)
                try:
                    proc.wait(timeout=45)
                except subprocess.TimeoutExpired:
                    proc.kill()
                    proc.wait()
                rc = None
        if not release(directory):
            return ["CLEANUP_FAILED", None]
        if rc is None:
            return ["TIMEOUT", None]
        if rc or not (directory / "result").exists():
            return ["NO_RESULT", None]
        return json.loads((directory / "result").read_text())


def run_case(site, test):
    attempts = []
    for delay in (0, 10, 30):
        if delay:
            time.sleep(delay)
        code, location, *extra = execute(site, test)
        print(site, test, len(attempts) + 1, code, location or "", flush=True)
        attempt = {"code": code, "location": location}
        if extra and extra[0] in ACCESS_REASONS:
            attempt["reason"] = extra[0]
        attempts.append(attempt)
        if code in STOP or (code not in TRANSIENT and len(attempts) >= 2):
            break
    return attempts


def run():
    if not os.getenv("ADSCRAWL_API_KEY", "").strip():
        raise SystemExit("Missing ADSCRAWL_API_KEY")
    site = os.environ["SITE"]
    suite = selection()[site]
    path = Path(os.environ["RESULTS"]) / f"{site}.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    results = {}
    for test in suite:
        results[test] = run_case(site, test)
        path.write_text(json.dumps(results))
        if results[test][-1]["code"] in {"CLEANUP_FAILED", "AUTH", "QUOTA"}:
            break
    return int(len(results) != len(suite) or any(row[-1]["code"] != "PASS" for row in results.values()))


if __name__ == "__main__":
    command = sys.argv[1]
    if command == "plan":
        selected = selection()
        print(f"{len(selected)} sites, {sum(map(len, selected.values()))} live tests")
        with open(os.environ["GITHUB_OUTPUT"], "a") as output:
            print("sites=" + json.dumps(list(selected)), file=output)
    elif command == "attempt":
        attempt(sys.argv[2], sys.argv[3], Path(sys.argv[4]))
    elif command == "run":
        sys.exit(run())
    else:
        raise SystemExit("Unknown live command")
