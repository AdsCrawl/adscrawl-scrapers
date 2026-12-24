# Adapted by AdsCrawl from scrapfly/scrapfly-scrapers. See NOTICE.
"""
This is an example web scraper for immowelt.de.

To run this scraper set env variable $ADSCRAWL_API_KEY with your AdsCrawl API key:
$ export ADSCRAWL_API_KEY="your key from https://app.adscrawl.net/dashboard/keys/"
"""
from adscrawl_scrapers import managed
from urllib.parse import urljoin, urlsplit
import json
import math

import re
from typing import Dict, List
from pathlib import Path
from loguru import logger as log
from adscrawl_scrapers import Request, ScraperClient, Response, ScrapeError
from lzstring import LZString

CLIENT = ScraperClient()

BASE_CONFIG = {
    'countryCode': "DE",
}

output = Path(__file__).parent / "results"
output.mkdir(exist_ok=True)


def _page_state(response: Response, marker: str) -> Dict:
    """Read one JSON.parse string at a time, preserving non-ASCII characters."""
    scripts = response.selector.xpath("//script[contains(., $marker)]/text()", marker=marker)
    for script in scripts.getall():
        for match in re.finditer(r'JSON\.parse\(\s*(?=")', script):
            payload, _ = json.JSONDecoder().raw_decode(script, match.end())
            state = json.loads(payload)
            if isinstance(state, dict) and ("app_demand_referral_cldp" in state or marker in payload):
                return state
    raise ScrapeError("Missing Immowelt page state", code="DATA_MISSING", response=response)


def listing_urls(results: List[Dict]) -> List[str]:
    """Keep only Immowelt property links from the live search."""
    urls = []
    for row in results:
        url = urljoin("https://www.immowelt.de/", row.get("url") or "")
        parts = urlsplit(url)
        if parts.scheme == "https" and parts.netloc in {"www.immowelt.de", "immowelt.de"} and parts.path.startswith("/expose/"):
            urls.append(url)
    return list(dict.fromkeys(urls))


def parse_property_pages(response: Response) -> Dict:
    """Parse a current listing from its application state."""
    property_data = _page_state(response, "UFRN_LIFECYCLE_SERVERREQUEST")
    page_data = property_data["app_demand_referral_cldp"]["data"]
    if page_data.get("error") or not page_data.get("classified", {}).get("sections"):
        raise ScrapeError("Missing Immowelt listing details", code="DATA_MISSING", response=response)
    # remove web app related keys
    parsed = {
        key: value
        for key, value in page_data["classified"].items()
        if key
        in [
            "sections",
            "id",
            "brand",
            "tags",
            "contactSections",
        ]
    }
    # listing photos and floorplans moved out of "sections" into "domains.medias", put them back where they used to be
    medias = (page_data["classified"].get("domains") or {}).get("medias") or {}
    gallery = {key: medias[key] for key in ("images", "floorplans") if medias.get(key)}
    if gallery and "sections" in parsed:
        parsed["sections"]["gallery"] = gallery
    return parsed


@managed
async def scrape_properties(urls: List[str]) -> List[Dict]:
    """scrape listings data from property pages"""
    to_scrape = [Request(url, raiseOnHttpError=False, **BASE_CONFIG) for url in urls]
    properties = []
    expired = None
    async for response in CLIENT.fetch_many(to_scrape):
        if response.status_code in (404, 410):
            expired = response
            continue
        if response.status_code >= 400:
            raise ScrapeError("Immowelt property request failed", code="HTTP_ERROR", response=response)
        properties.append(parse_property_pages(response))
    if not properties and expired is not None:
        raise ScrapeError("All requested Immowelt listings expired", code="HTTP_ERROR", response=expired)
    log.success(f"scraped {len(properties)} property listings")
    return properties


def find_json_objects(text: str, decoder=json.JSONDecoder()):
    """Find JSON objects in text, and generate decoded JSON data"""
    pos = 0
    while True:
        match = text.find("{", pos)
        if match == -1:
            break
        try:
            result, index = decoder.raw_decode(text[match:])
            yield result
            pos = match + index
        except ValueError:
            pos = match + 1


def parse_search_pages(response: Response) -> Dict:
    """Parse search data from script tags using LZ-String decompression."""
    outer_data = _page_state(response, "classified-serp-init-data")
    compressed_data = outer_data["data"]["classified-serp-init-data"]
    lz = LZString()
    decompressed_string = lz.decompressFromBase64(compressed_data)
    data = json.loads(decompressed_string)
    classifieds_data = data["pageProps"]["classifiedsData"]
    search_data = list(classifieds_data.values())
    total_count = data["pageProps"]["totalCount"]
    max_pages = math.ceil(total_count / len(search_data)) if search_data else 1
    return {"search_data": search_data, "max_pages": max_pages}


@managed
async def scrape_search(url: str, max_scrape_pages: int = None) -> List[Dict]:
    """scrape search pages from XHR call responses"""
    log.info("scraping first search page")
    first_page = await CLIENT.fetch(Request(url, **BASE_CONFIG))
    data = parse_search_pages(first_page)
    search_data = data["search_data"]
    max_pages = data["max_pages"]

    # get the total number of pages to scrape
    if max_scrape_pages and max_scrape_pages < max_pages:
        max_pages = max_scrape_pages
    log.info(f"scraping search pagination, remaining ({max_pages - 1}) more pages")

    # scrape the remaining search pages concurrently
    to_scrape = [Request(url + f"&page={page}", **BASE_CONFIG) for page in range(2, max_pages + 1)]
    async for response in CLIENT.fetch_many(to_scrape):
        search_data.extend(parse_search_pages(response)["search_data"])
    log.success(f"scraped {len(search_data)} properties from search")
    return search_data
