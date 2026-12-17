"""Exercise AdsCrawl session creation, CDP navigation and confirmed release without logging credentials."""
import os
import sys

from adscrawl import AdsCrawl, AdsCrawlAPIError
from playwright.sync_api import sync_playwright


def probe(client):
    try:
        session = client.cdp.create({
            "browserSettings": {"countryCode": "US"},
            "idleTimeoutMs": 60_000,
            "maxSessionMs": 180_000,
        })
    except AdsCrawlAPIError as exc:
        print(f"CDP creation returned HTTP {exc.status} before target navigation", flush=True)
        if exc.status == 404:
            return "unavailable"
        if exc.status in {400, 401, 402, 403}:
            return "configuration_error"
        raise
    try:
        with sync_playwright() as pw:
            browser = pw.chromium.connect_over_cdp(session["cdpBaseUrl"], timeout=30_000)
            try:
                page = browser.contexts[0].new_page()
                response = page.goto("https://example.com", wait_until="domcontentloaded", timeout=45_000)
                if not response or response.status != 200 or page.title() != "Example Domain":
                    raise RuntimeError("Unexpected test document")
                print("CDP connected and US navigation passed")
            finally:
                browser.close()
    finally:
        session_id = session["sessionId"]
        closed = client.cdp.close(session_id, timeout_ms=30_000)
        if not closed.get("closed") and any(
            row["sessionId"] == session_id for row in client.cdp.list(timeout_ms=30_000)["data"]
        ):
            raise RuntimeError("CDP cleanup unconfirmed")
        print("CDP session released")
    return "ready"


def main():
    if not os.getenv("ADSCRAWL_API_KEY", "").strip():
        print("Missing ADSCRAWL_API_KEY")
        return 2
    try:
        status = probe(AdsCrawl())
    except Exception as error:
        print(f"CDP check failed ({type(error).__name__})")
        return 1
    if status == "configuration_error":
        return 2
    if output := os.getenv("GITHUB_OUTPUT"):
        with open(output, "a", encoding="utf-8") as stream:
            print(f"cdp={status}", file=stream)
    return 0 if status == "ready" else 3


if __name__ == "__main__":
    sys.exit(main())
