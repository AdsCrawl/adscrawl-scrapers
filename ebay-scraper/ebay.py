# Adapted by AdsCrawl from scrapfly/scrapfly-scrapers. See NOTICE.
"""
This is an example web scraper for Ebay.com adapted from the upstream Scrapfly example:
https://scrapfly.io/blog/how-to-scrape-ebay/

To run this scraper set env variable $ADSCRAWL_API_KEY with your AdsCrawl API key:
$ export ADSCRAWL_API_KEY="your key from https://app.adscrawl.net/dashboard/keys/"
"""
from adscrawl_scrapers import managed

import json
import math
import os
import re
import uuid
from collections import defaultdict
from typing import Dict, List, Optional
from urllib.parse import parse_qsl, urlencode, urlparse, urlunparse

import dateutil
from nested_lookup import nested_lookup
from loguru import logger as log
from adscrawl_scrapers import Response, Request, ScraperClient, ScrapeError

CLIENT = ScraperClient()
BASE_CONFIG = {
    # change country for geo details like currency and shipping
    "countryCode": "US",
    "locale": "en-US",
    # Cold item and search navigations are HTTP 403. The SDK fingerprint is
    # this desktop OS; there is no further stealth switch. The homepage in the
    # same browser still runs first.
    "userAgentOs": "windows",
    "render": True,
}
_HOME = "https://www.ebay.com/"
_DOCUMENT_HEADERS = {
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.9",
    "Upgrade-Insecure-Requests": "1",
}
_RETRYABLE = {
    "HTTP_ERROR",
    "SELECTOR_NOT_FOUND",
    "ERR_TUNNEL_CONNECTION_FAILED",
    "ERR_CONNECTION_CLOSED",
    "ERR_HTTP2_PROTOCOL_ERROR",
    "CONNECT_FAILED",
    "BROWSER_ERROR",
    "TIMEOUT",
}


def _challenge(response: Response) -> bool:
    title = " ".join(response.selector.css("title::text").getall()).strip().lower()
    if any(phrase in title for phrase in (
        "access denied", "just a moment", "attention required",
        "pardon our interruption", "robot check", "error page | ebay",
    )):
        return True
    url = (response.url or "").lower()
    return "captcha-delivery" in url or "/blocked" in url or "splashui/challenge" in url


# Applied only after the probe. On a 403 page, wait_for_selector would sit until
# timeoutMs and the same-session reload would never run.
_READY = {"waitForSelector", "autoScroll", "actions", "waitForResponse", "javascript"}


def _usable(response: Response) -> bool:
    """A solved interstitial keeps the original 403 on the navigation response.

    runtime records that status and does not update it when the document is
    rewritten. Require storefront elements before accepting that response.
    """
    if _challenge(response):
        return False
    if response.status_code < 400:
        return True
    # The current generic 403 error page is 1.9 KB and has a title. Size alone
    # misclassified it as a solved challenge and the search parser crashed.
    return bool(response.selector.css(".x-item-title, ul.srp-results, .srp-controls__count-heading"))


async def _navigate(session: str, url: str, referer: str = None, **extra) -> Response:
    """Open a document and let a 403 interstitial run.

    The fetch raises HTTP_ERROR at the navigation status, before waitMs, when
    raiseOnHttpError stays on. The homepage warm-up still returned 403 live
    because the challenge script never ran. Opt out, wait, and reload once in
    this session. A 200 page is returned as-is, which is the product path that
    already passed.
    """
    headers = dict(_DOCUMENT_HEADERS)
    if referer:
        headers["Referer"] = referer
    probe = {key: value for key, value in extra.items() if key not in _READY}
    wait_ms = probe.pop("waitMs", 4_000)
    timeout_ms = probe.pop("timeoutMs", 60_000)

    async def load(**more) -> Response:
        return await CLIENT.fetch(Request(
            url,
            session=session,
            headers=headers,
            raiseOnHttpError=False,
            waitMs=wait_ms,
            timeoutMs=timeout_ms,
            **BASE_CONFIG,
            **probe,
            **more,
        ))

    page = await load()
    if not _usable(page):
        log.info(f"reloading {url} once in the same session after HTTP {page.status_code}")
        page = await load()
    if not _usable(page):
        raise ScrapeError(
            f"Target returned HTTP {page.status_code}",
            response=page,
            code="HTTP_ERROR",
        )
    if not _READY.intersection(extra):
        return page
    ready = await CLIENT.fetch(Request(
        url,
        session=session,
        headers=headers,
        raiseOnHttpError=False,
        timeoutMs=timeout_ms,
        **BASE_CONFIG,
        **extra,
    ))
    if not _usable(ready):
        raise ScrapeError(
            f"Target returned HTTP {ready.status_code}",
            response=ready,
            code="HTTP_ERROR",
        )
    return ready


async def _fetch_document(url: str, **extra) -> Response:
    """Homepage, then the document, in one named session. Closed before a retry."""
    last = None
    for attempt in range(2):
        session = f"ebay-{uuid.uuid4().hex}"
        try:
            try:
                await _navigate(session, _HOME)
            except ScrapeError as warmup:
                if warmup.code != "HTTP_ERROR":
                    raise
                # A denied homepage does not imply that the item/search URL
                # is denied. Keep the browser, but validate the target itself.
                log.warning("eBay homepage warm-up was denied; checking the requested document")
            return await _navigate(session, url, referer=_HOME, **extra)
        except ScrapeError as error:
            last = error
            if error.code not in _RETRYABLE or attempt == 1:
                raise
            log.warning(f"retrying {url} once after {error.code}")
        finally:
            await CLIENT.close_session(session)
    raise last


def _find_json_objects(text: str, decoder=json.JSONDecoder()):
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


def parse_variants(result: Response) -> dict:
    """
    Parse variant data from Ebay's listing page of a product with variants.
    This data is located in a js variable MSKU hidden in a <script> element.
    """
    script = result.selector.xpath('//script[contains(., "MSKU")]/text()').get()
    if not script:
        return []
    all_data = list(_find_json_objects(script))
    msku_data = nested_lookup("MSKU", all_data)
    if not msku_data:
        return []  # No variants found for this product
    data = msku_data[0]

    # First retrieve names for all selection options (e.g. Model, Color)
    selection_names = {}
    for menu in data["selectMenus"]:
        for id_ in menu["menuItemValueIds"]:
            selection_names[id_] = menu["displayLabel"]
    # example selection name entry:
    # {0: 'Model', 1: 'Color', ...}

    # Then, find all selection combinations:
    selections = []
    for v in data["menuItemMap"].values():
        selections.append(
            {
                "name": v["valueName"],
                "variants": v["matchingVariationIds"],
                "label": selection_names[v["valueId"]],
            }
        )
    # example selection entry:
    # {'name': 'Gold', 'variants': [662315637181, 662315637177, 662315637173], 'label': 'Color'}

    # Build ordered unique image list from URLs embedded in the MSKU script block
    seen_ids: dict = {}
    for url in re.findall(r"https://i\.ebayimg\.com/images/g/[^\"]+", script):
        m = re.search(r"images/g/([^/]+)/", url)
        if m:
            img_id = m.group(1)
            if img_id not in seen_ids:
                seen_ids[img_id] = f"https://i.ebayimg.com/images/g/{img_id}/s-l1600.jpg"
    ordered_images = list(seen_ids.values())

    pic_index_map = data.get("menuItemPictureIndexMap", {})
    variant_images: dict = {}
    for idx_str, img_indices in pic_index_map.items():
        menu_item = data["menuItemMap"].get(idx_str, {})
        imgs = [ordered_images[i] for i in img_indices if i < len(ordered_images)]
        for vid in menu_item.get("matchingVariationIds", []):
            variant_images.setdefault(str(vid), []).extend(imgs)


    # Finally, extract variants and apply selection details to each
    results = []
    variant_data = nested_lookup("variationsMap", data)[0]
    for id_, variant in variant_data.items():
        item: dict = {"id": id_}
        for selection in selections:
            if int(id_) in selection["variants"]:
                item[selection["label"]] = selection["name"]
        price_val = variant["binModel"]["price"]["value"]
        item["price_original"] = price_val.get("convertedFromValue", price_val.get("value"))
        item["price_original_currency"] = price_val.get("convertedFromCurrency", price_val.get("currency"))
        item["price_converted"] = price_val.get("value")
        item["price_converted_currency"] = price_val.get("currency")
        qty = variant.get("quantity", {})
        item["out_of_stock"] = qty.get("outOfStock", True)
        if not item["out_of_stock"]:
            validations = qty.get("quantityInput", {}).get("validations", [])
            max_val = next(
                (v.get("maxValue") for v in validations if v.get("_type") == "NumberValidation"),
                None,
            )
            item["quantity_available"] = int(max_val) if max_val is not None else None
        item["images"] = variant_images.get(id_, [])
        results.append(item)
    # example variant entry:
    # {
    #     'id': '477101697616',
    #     'Color': 'Deep Blue',
    #     'price_original': 2199,
    #     'price_original_currency': 'USD',
    #     'price_converted': 2199,
    #     'price_converted_currency': 'USD',
    #     'out_of_stock': False
    #     'quantity_available': 10,
    #     'images': ['https://i.ebayimg.com/images/g/3QMAAeSwqdxo1XOt/s-l1600.jpg', 'https://i.ebayimg.com/images/g/3QMAAeSwqdxo1XOt/s-l1600.jpg']
    # }
    return results


def parse_product(result: Response):
    """Parse Ebay's product listing page for core product data"""
    sel = result.selector
    css_join = lambda css: "".join(sel.css(css).getall()).strip()  # join all selected elements
    css = lambda css: sel.css(css).get("").strip()  # take first selected element and strip of leading/trailing spaces

    item = {}
    item["url"] = css('link[rel="canonical"]::attr(href)')
    if "/itm/" not in item["url"]:
        raise ScrapeError("eBay listing URL is missing", response=result, code="DATA_MISSING")
    item["id"] = item["url"].split("/itm/", 1)[1].split("?")[0]
    item["price_original"] = css(".x-price-primary .ux-textspans::text")  # the price text sits in a nested span now
    item["price_converted"] = css(".x-price-approx__price ::text")  # ebay automatically converts price for some regions

    item["name"] = css_join("h1 span ::text")
    seller = sel.css('[data-testid=x-sellercard-atf] a[href*="/str/"]')
    item["seller_name"] = seller.css("span::text").get("").strip()
    seller_url = seller.css("::attr(href)").get("")
    item["seller_url"] = seller_url.split("?")[0] if seller_url else None
    item["photos"] = []
    for img in sel.css(".ux-image-filmstrip-carousel-item.image img, .ux-image-carousel-item.image img"):
        src = img.attrib.get("data-zoom-src") or img.attrib.get("data-src") or img.attrib.get("src")
        if src and not src.startswith("data:") and src not in item["photos"]:
            item["photos"].append(src)
    # description is an iframe (independant page). We can keep it as an URL or scrape it later.
    item["description_url"] = css("iframe#desc_ifr::attr(src)")
    # feature details from the description table:
    feature_table = sel.css("div.ux-layout-section--features")
    features = {}
    for dt in feature_table.css("dt.ux-labels-values__labels"):
        label = "".join(dt.css("::text").getall()).strip(":\n ")
        value = "".join(dt.xpath("following-sibling::dd[1]//text()").getall()).strip(":\n ")
        if label:
            features[label] = value
    item["features"] = features
    return item


@managed
async def scrape_product(url: str) -> Dict:
    """Scrape ebay.com product listing page for product data"""
    page = await _fetch_document(url)
    return parse_product(page)

@managed
async def scrape_product_variants(url: str) -> List[Dict]:
    """Scrape ebay.com product listing page for variant data (price, stock, quantity, images)"""
    page = await _fetch_document(url)
    return parse_variants(page)

def parse_search(result: Response) -> List[Dict]:
    """Parse ebay.com search result page for product previews"""
    previews = []

    for box in result.selector.css("ul.srp-results > li"):
        def css(selector):
            return box.css(selector).get("").strip() or None

        price = css(".s-card__price::text, .s-item__price::text, .su-item-card__price::text")
        url = css("a.s-card__link::attr(href), a.su-link::attr(href), a.s-item__link::attr(href)")
        if not price or not url:
            continue
        location = box.xpath(".//*[contains(text(),'Located in ')]/text()").get()
        subtitles = box.css(".s-card__subtitle, .su-item-card__subtitle")
        rating = box.xpath(".//span[contains(text(), 'positive')]/text()").get("")
        count = re.search(r"\(([\d,]+(?:\.\d+)?)([KM]?)\)", rating)
        rating_count = None
        if count:
            value, unit = count.groups()
            rating_count = round(float(value.replace(",", "")) * {"": 1, "K": 1000, "M": 1_000_000}[unit])

        item = {
            "url": url.split("?")[0] if url else None,
            "title": css(".s-card__title span:not(.s-card__new-listing)::text, .su-item-card__title span::text, .s-item__title span::text"),
            "price": price,
            "shipping": box.xpath(".//*[contains(text(),'delivery')]/text()").get(),
            "location": location.partition("Located in ")[2] if location else None,
            "subtitles": subtitles[-1:].css("span::text").get("").strip() or None,
            "photo": css("img::attr(data-src)") or css("img::attr(src)"),
            "rating": re.search(r'[\d.]+%', rating).group() if rating and re.search(r'[\d.]+%', rating) else None,
            "rating_count": rating_count,
        }
        previews.append(item)
    return previews


def _get_url_parameter(url: str, param: str, default=None) -> Optional[str]:
    """get url parameter value"""
    query_params = dict(parse_qsl(urlparse(url).query))
    return query_params.get(param) or default


def _update_url_param(url: str, **params):
    """adds url parameters or replaces them with new values"""
    parsed_url = urlparse(url)
    query_params = dict(parse_qsl(parsed_url.query))
    query_params.update(params)
    updated_url = parsed_url._replace(query=urlencode(query_params))
    return urlunparse(updated_url)


@managed
async def scrape_search(url: str, max_pages: Optional[int] = None) -> List[Dict]:
    """Scrape Ebay's search for product preview data for given"""
    log.info("Scraping search for {}", url)

    first_page = await _fetch_document(url)
    results = parse_search(first_page)
    # find total amount of results for concurrent pagination
    total_results = first_page.selector.css(".srp-controls__count-heading>span::text").get()
    count = re.search(r"[\d][\d,.]*", total_results or "")
    if not count:
        raise ScrapeError("eBay search result count is missing", response=first_page, code="DATA_MISSING")
    total_results = int(re.sub(r"[,.]", "", count.group()))
    items_per_page = int(_get_url_parameter(first_page.url, "_ipg", default=60))
    total_pages = math.ceil(total_results / items_per_page)
    if max_pages and total_pages > max_pages:
        total_pages = max_pages
    other_pages = [_update_url_param(first_page.url, _pgn=i) for i in range(2, total_pages + 1)]
    log.info("Scraping search pagination of {} total pages for {}", len(other_pages), url)
    for page_url in other_pages:
        try:
            result = await _fetch_document(page_url)
            results.extend(parse_search(result))
        except Exception as e:
            log.error(f"failed to scrape search page {page_url}: {e}")
    return results
