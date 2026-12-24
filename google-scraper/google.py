# Adapted by AdsCrawl from scrapfly/scrapfly-scrapers. See NOTICE.
"""
This is an example web scraper for google.com.

To run this scraper set env variable $ADSCRAWL_API_KEY with your AdsCrawl API key:
$ export ADSCRAWL_API_KEY="your key from https://app.adscrawl.net/dashboard/keys/"
"""
from adscrawl_scrapers import managed

import os
import re
import operator
from datetime import datetime, timezone
from urllib.parse import parse_qs, quote, urljoin, urlparse
from loguru import logger as log
from typing import Dict, List, TypedDict
from adscrawl_scrapers import Request, ScraperClient, Response, ScrapeError


CLIENT = ScraperClient()

BASE_CONFIG = {
    'countryCode': "US",
    'render': True,
}


class NoResults(Exception):
    "Raised when requesting pagination without results"
    pass


# Google no longer embeds destination URLs in the SERP HTML. Each organic result
# now links to an opaque redirect: /goto?url=<encrypted token>. The token can't be
# decoded locally, so the only way to get the real URL is to request the redirect.
GOTO_PREFIX = "/goto?url="


def parse_place(response: Response) -> Dict:
    """parse Google Maps place"""

    def aria_with_label(label):
        """gets aria element as is"""
        return selector.css(f"*[aria-label*='{label}']::attr(aria-label)")

    def aria_no_label(label):
        """gets aria element as text with label stripped off (None when the place has no such label, e.g. no phone)"""
        text = aria_with_label(label).get("")
        return text.split(label, 1)[1].strip() if label in text else None

    selector = response.selector
    result = {
        "name": "".join(selector.css("h1::text").getall()).strip(),
        "category": selector.xpath(
            "//button[contains(@jsaction, 'category')]/text()"
        ).get(),
        # most of the data can be extracted through accessibility labels:
        "address": aria_no_label("Address: "),
        "website": aria_no_label("Website: "),
        "phone": aria_no_label("Phone: "),
        "review_count": aria_with_label(" reviews").get(),
        # to extract star numbers from text we can use regex pattern for numbers: "\d+"
        "stars": aria_with_label(" stars").re(r"\d+.*\d+")[0],
        "5_stars": aria_with_label("5 stars").re(r"(\d+) review")[0],
        "4_stars": aria_with_label("4 stars").re(r"(\d+) review")[0],
        "3_stars": aria_with_label("3 stars").re(r"(\d+) review")[0],
        "2_stars": aria_with_label("2 stars").re(r"(\d+) review")[0],
        "1_stars": aria_with_label("1 stars").re(r"(\d+) review")[0],
    }
    return result


@managed
async def scrape_google_map_places(urls: List[str]) -> List[Dict]:
    """scrape google map place pages"""
    data = []
    js = [
        {"type": 'click', 'selector': "button[aria-label='Search']"},
        {"type": 'waitForSelector', 'selector': "//button[contains(@jsaction, 'reviewlegaldisclosure')]"}
    ]
    to_scrape = [
        Request(
            url=url,
            **BASE_CONFIG,
            actions=js
        )
        for url in urls
    ]
    log.info(f"scraping {len(to_scrape)} google map place pages")
    async for response in CLIENT.fetch_many(to_scrape):
        # a failed request comes back as an error object: log it and skip the page
        if isinstance(response, ScrapeError):
            log.error(f"failed to scrape a google map place page: {response}")
            continue
        data.append(parse_place(response))
    return data


@managed
async def find_google_map_places(query: str) -> List[Dict]:
    script = """
        function waitCss(selector, n=1, require=false, timeout=5000) {
            console.log(selector, n, require, timeout);
            var start = Date.now();
            while (Date.now() - start < timeout){
                if (document.querySelectorAll(selector).length >= n){
                    return document.querySelectorAll(selector);
                }
            }
            if (require){
                throw new Error(`selector "${selector}" timed out in ${Date.now() - start} ms`);
            } else {
                return document.querySelectorAll(selector);
            }
        }

        var results = waitCss("div[aria-label*='Results for'] div a", 10, false);
        return Array.from(results).map((el) => el.getAttribute("href"));
    """
    log.info(f"scraping google map place pages for query: {query}")
    response = await CLIENT.fetch(
        Request(
            url=f"https://www.google.com/maps/search/{query.replace(' ', '+')}/?hl=en",
            render=True,
            javascript=script,
            waitForSelector="//div[contains(@aria-label, 'Results for')]//div/a",
            countryCode="US",
        )
    )
    urls = response.javascript
    # keep only place links and make relative ones absolute: the Scrapfly API rejects URLs without http(s)
    urls = [urljoin("https://www.google.com", url) for url in urls if url and "/maps/place/" in url]
    return urls


def parse_rich_snippets(response: Response):
    selector = response.selector
    snippet = selector.xpath(
        "//h2[re:test(.,'complementary results','i')]/following-sibling::div[1]"
    )
    data = {
        "title": snippet.xpath(".//*[@data-attrid='title']//text()").get(),
        "subtitle": snippet.xpath(".//*[@data-attrid='subtitle']//text()").get(),
        "website": snippet.xpath(
            ".//a[@data-attrid='visit_official_site']/@href"
        ).get(),
        "description": snippet.xpath(
            ".//div[@data-attrid='description']//span//text()"
        ).get(),
        "description_more_link": snippet.xpath(
            ".//div[@data-attrid='description']//@href"
        ).get(),
    }
    # get summary info rows
    data["info"] = {}
    for row in snippet.xpath(".//div[@data-md]/div/div/div[span]"):
        label = row.xpath(".//span/text()").get()
        value = row.xpath(".//a/text()").get()
        data["info"][label] = value
    # get social media links
    data["socials"] = {}
    for profile in snippet.xpath(
        ".//div[@data-attrid='kc:/common/topic:social media presence']//g-link/a"
    ):
        label = profile.xpath(".//text()").get()
        url = profile.xpath(".//@href").get()
        data["socials"][label] = url
    return data


def _check_google_page(response: Response) -> None:
    """Keep challenges distinct from empty results, including intermediate redirects."""
    selector = response.selector
    if selector.css("form#captcha-form, #recaptcha"):
        reason = "HUMAN_CHECK"
    elif (urlparse(response.url).path.startswith("/sorry/")
          or selector.css("form[action^='/sorry/'], meta[http-equiv='refresh'][content*='/sorry/']")
          or (not selector.css("#search h3") and re.search(
              r"""(?:location(?:\.href)?\s*=|location\.(?:assign|replace)\()\s*["'](?:https://www\.google\.com)?/sorry/""",
              response.content))):
        reason = "VERIFICATION_PAGE"
    else:
        return
    response.diagnostics["access_reason"] = reason
    raise ScrapeError("Google returned a verification page", code="TARGET_BLOCKED", response=response)


def parse_keywords(response: Response) -> Dict[str, List[str]]:
    """parse keywords from google search pages"""
    selector = response.selector
    _check_google_page(response)
    related_search = []

    for suggestion in selector.xpath(
        "//div[.//span[contains(text(), 'search for') or contains(text(), 'Related searches')]]"
        "/following-sibling::div//a[contains(@href, '/search')]"
        " | //*[@id='bres']//a[starts-with(@href, '/search?')]"
    ):
        params = parse_qs(urlparse(suggestion.attrib["href"]).query)
        text = "".join(suggestion.xpath(".//text()").getall()).strip()
        if text and "start" not in params and text not in related_search:
            related_search.append(text)


    people_ask_for = []
    for pair in selector.css(".related-question-pair"):
        question = pair.attrib.get("data-q") or "".join(pair.css(".CSkcDe").xpath(".//text()").getall())
        if question.strip() and question.strip() not in people_ask_for:
            people_ask_for.append(question.strip())
    return {"related_search": related_search, "people_ask_for": people_ask_for}


# AI Mode markup changes frequently. Override these selectors after inspecting
# the current page in your locale; missing answer markup raises an error.
AI_ANSWER_SELECTOR = os.getenv("ADSCRAWL_GOOGLE_AI_ANSWER_SELECTOR", '[data-container-id="main-col"]')
AI_SOURCES_SELECTOR = os.getenv("ADSCRAWL_GOOGLE_AI_SOURCES_SELECTOR", '[data-container-id="rhs-col"] a[href^="http"]')


class AiModeSource(TypedDict):
    title: str
    url: str
    snippet: str | None


class AiModeResult(TypedDict):
    query: str
    answer: str
    sources: List[AiModeSource]
    captured_at: str


@managed
async def scrape_keywords(query: str) -> Dict[str, List[str]]:
    """request google search page for keyword data"""
    response = await CLIENT.fetch(
        Request(
            f"https://www.google.com/search?hl=en&q={quote(query)}", **BASE_CONFIG
        )
    )
    data = parse_keywords(response)
    log.success(
        f"scraped {len(data['related_search'])} related search kws and {len(data['people_ask_for'])} FAQs"
    )
    return data


def parse_serp(response: Response) -> List[Dict]:
    """parse search results from google search page"""
    results = []
    selector = response.selector
    _check_google_page(response)
    has_data = selector.xpath("//h1[contains(text(),'Search Results')]").get()
    if not has_data:
        raise NoResults("No search results found")

    position = int(parse_qs(urlparse(response.url).query).get("start", ["0"])[0])

    for box in selector.xpath(
        "//div[@id='search']/div/div/div"
    ):
        title = box.xpath(".//h3/text()").get()
        url = box.xpath(".//h3/../@href").get()
        description = "".join(box.xpath(".//div[@data-sncf]//text()").getall())
        if not title or not url:
            continue

        if url.startswith("/"):
            url = "https://www.google.com" + url
        position += 1
        results.append(
            {
                "position": position,
                "title": title,
                "url": url,
                "origin": box.xpath(".//div[*[cite]]/div/span/text()").get(),
                "domain": parse_domain(url),
                "description": description.split(" — ")[-1] if description else None,
                "date": parse_date(box),
            }
        )
    results.sort(key=lambda x: x["position"])
    return results


def parse_domain(url: str) -> str:
    """get the bare domain of a URL"""
    return urlparse(url).netloc.replace("www.", "")


# either an absolute date ("Sep 10, 2026") or a relative one ("2 years ago")
DATE_PATTERN = re.compile(
    r"[A-Z][a-z]{2,8} \d{1,2}, \d{4}"
    r"|\d+ (?:second|minute|hour|day|week|month|year)s? ago"
)


def parse_date(box) -> str:
    """parse the publication date of a search result, if it shows one"""
    # most results put the date in front of the snippet: "Sep 10, 2026 — ..."
    date = box.xpath(".//span[contains(text(),' —')]/span/text()").get()
    if date:
        return date
    # video results show it next to the view count: "3.2K+ views · 2 years ago"
    meta = "".join(box.xpath(".//div[*[cite]]//text()").getall())
    match = DATE_PATTERN.search(meta)
    return match.group(0) if match else None


@managed
async def resolve_goto_redirects(results: List[Dict]) -> List[Dict]:
    """resolve Google's /goto?url= redirects into the real destination URLs"""

    # Resolve only Google's own redirect links. Use one browser for the batch.
    resolved = {}
    for result in results:
        url = result["url"]
        parsed = urlparse(url)
        if (parsed.scheme == "https" and parsed.netloc == "www.google.com"
                and parsed.path == "/goto" and "url" in parse_qs(parsed.query)):
            resolved[url] = None
    if not resolved:
        return results
    requests = [
        Request(url, **BASE_CONFIG, session="google-serp", redirectOnly=True, timeoutMs=15_000)
        for url in resolved
    ]
    async for response in CLIENT.fetch_many(requests):
        destination = response.url
        parsed = urlparse(destination)
        if parsed.hostname in {"www.google.com", "google.com", "consent.google.com", "accounts.google.com"}:
            if parsed.path.startswith("/sorry/"):
                response.diagnostics["access_reason"] = "VERIFICATION_PAGE"
                raise ScrapeError("Google returned a verification page", code="TARGET_BLOCKED", response=response)
            continue
        if parsed.scheme in {"https", "http"} and parsed.hostname:
            resolved[response.request_url] = destination

    for result in results:
        destination = resolved.get(result["url"])
        if destination:
            result["url"] = destination
            result["domain"] = parse_domain(destination)
    log.success(f"resolved {sum(1 for url in resolved.values() if url)}/{len(resolved)} goto URLs")
    return results


@managed
async def scrape_serp(query: str, max_pages: int = None, resolve_goto_urls: bool = True) -> List[Dict]:
    """query google search for serp results"""
    results = []
    results_per_page = 10
    offset = (1 if max_pages is None else max_pages) * results_per_page
    config = dict(BASE_CONFIG)
    if os.getenv("ADSCRAWL_CDP_STATUS") != "unavailable":
        # Wait for results or a challenge instead of unrelated subresources on a slow route.
        config.update(
            session="google-serp", waitUntil="commit", selectorTimeoutMs=25_000,
            waitForSelector=("#search h3, form#captcha-form, #recaptcha, #topstuff, "
                             "form[action^='/sorry/'], meta[http-equiv='refresh'][content*='/sorry/']"),
        )
    to_scrape = [
        Request(
            f"https://www.google.com/search?hl=en&q={quote(query)}&start={cursor}",
            **config,
        )
        for cursor in range(0, offset, 10)
    ]

    log.info(f"scraping {len(to_scrape)} search pages for the query: {query}")
    try:
        async for response in CLIENT.fetch_many(to_scrape):
            try:
                results.extend(parse_serp(response))
            except NoResults:
                log.warning("Encountered a search page without results")
    except ScrapeError as error:
        if error.code == "SELECTOR_NOT_FOUND" and error.response is not None:
            _check_google_page(error.response)
        raise
    log.success(f"scraped {len(results)} SERP results of the query: {query}")
    if resolve_goto_urls:
        results = await resolve_goto_redirects(results)
    results.sort(key=operator.itemgetter("position"))
    return results

@managed
async def scrape_ai_mode(query: str, hl: str = "en", gl: str = "US") -> AiModeResult:
    """Wait for an AI Mode answer or an explicit Google verification page."""
    url = f"https://www.google.com/search?q={quote(query)}&udm=50&hl={hl}&gl={gl}"
    response = await CLIENT.fetch(Request(
        url, countryCode=gl.upper(), waitForSelector=f"{AI_ANSWER_SELECTOR}, form#captcha-form, #recaptcha",
        waitMs=4500,
    ))
    selector = response.selector
    _check_google_page(response)
    answer = " ".join(selector.css(AI_ANSWER_SELECTOR).xpath(
        ".//text()[normalize-space() and not(ancestor::script or ancestor::style)]"
    ).getall()).strip()
    if not answer:
        raise ScrapeError("Missing Google AI Mode answer", code="EMPTY_ANSWER", response=response)
    sources, seen = [], set()
    for link in selector.css(AI_SOURCES_SELECTOR):
        url = link.attrib.get("href", "")
        if not url.startswith(("https://", "http://")) or url in seen:
            continue
        seen.add(url)
        title = link.xpath("normalize-space(.)").get("")
        sources.append({"title": title, "url": url, "snippet": None})
    return {"query": query, "answer": answer, "sources": sources,
            "captured_at": datetime.now(timezone.utc).isoformat()}
