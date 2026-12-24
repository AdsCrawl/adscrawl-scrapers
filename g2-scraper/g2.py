# Adapted by AdsCrawl from scrapfly/scrapfly-scrapers. See NOTICE.
"""
This is an example web scraper for g2.com.

To run this scraper set env variable $ADSCRAWL_API_KEY with your AdsCrawl API key:
$ export ADSCRAWL_API_KEY="your key from https://app.adscrawl.net/dashboard/keys/"
"""
from adscrawl_scrapers import managed

import os
import re
import math
from adscrawl_scrapers import Request, ScraperClient, Response, ScrapeError
from typing import Dict, List, Literal
from loguru import logger as log
from urllib.parse import parse_qs, urlencode, urljoin, urlsplit

CLIENT = ScraperClient()

BASE_CONFIG = {
    # bypass G2 web scraping blocking
    'render'  : True,

}


def parse_search_page(response: Response):
    """Parse company data from search pages with updated selectors."""
    selector = response.selector

    data = []

    # Extract total results count
    total_results_text = selector.xpath("//span[normalize-space(text())='Products']/following-sibling::span[1]/text()").get()
    count = re.search(r"\(([\d,]+)\)", total_results_text or "")
    total_results = int(count.group(1).replace(",", "")) if count else 0

    _search_page_size = 20
    total_pages = math.ceil(total_results / _search_page_size) if total_results else 0

    # Main selector for each product card
    for result in selector.xpath("//section[.//a[contains(@href, '/products/')]]"):
        name = result.xpath(".//div[contains(@class, 'elv-text-lg')]/text()").get()

        relative_link = result.xpath(".//div[contains(@class, 'elv-text-lg')]/parent::a/@href").get()
        link = urljoin(response.url, relative_link)

        image = result.xpath(".//img[@alt='Product Avatar Image']/@src").get()

        raw_rate = result.xpath(".//span[contains(@class, 'elv-star-wrapper__desc__rating')]/text()").get()
        rate = float(raw_rate.split("/")[0]) if raw_rate else None

        raw_reviews = result.xpath(".//span[contains(@class, 'elv-star-wrapper__desc__count')]/text()").get()
        reviews_number = int(raw_reviews.strip("()").replace(",", "")) if raw_reviews else None

        description_parts = result.xpath(".//div[div[contains(text(), 'Product Description')]]/p//text()").getall()
        description = "".join(description_parts).strip() if description_parts else None

        categories = result.css("a[data-controller=elv--chip-controller] div::text").getall()

        if not name:
            continue

        data.append(
            {
                "name": name.strip() if name else None,
                "link": link,
                "image": image,
                "rate": rate,
                "reviewsNumber": reviews_number,
                "description": description if description else None,
                "categories": [cat.strip() for cat in categories],
            }
        )

    if not data and not count and not selector.css('a[href*="/products/"]') and selector.css(
        'form#new_identity[action*="/identities/start_login"]'
    ):
        raise ScrapeError("G2 returned navigation without search data", response=response, code="DATA_MISSING")
    return {"search_data": data, "total_pages": total_pages}


PAGE_SIZE = 30
MAX_PRODUCTS = 220


def _search_request(query: str, offset: int) -> Request:
    params = urlencode({"q": query, "limit": PAGE_SIZE, "offset": offset, "type": "product"})
    return Request("https://search.apps.g2.com/api/search?" + params, preferDocument=True)


def parse_search_results(response: Response) -> tuple[list[dict], int]:
    """Read the product data used by G2's embedded search, including true zero counts."""
    try:
        payload = response.json()
        total = int(payload["typeCounts"]["product"])
        items = payload["results"]
        if total < 0 or not isinstance(items, list):
            raise ValueError
    except (ValueError, KeyError, TypeError):
        raise ScrapeError("Missing G2 product results", response=response, code="DATA_MISSING") from None
    products = []
    for item in items:
        if item.get("type") != "product" or not item.get("title") or not item.get("url"):
            continue
        products.append({
            "name": item["title"].strip(),
            "link": urljoin("https://www.g2.com/", item["url"]),
            "image": item.get("image"),
            "rate": float(item["rating"]) if item.get("rating") is not None else None,
            "reviewsNumber": int(item["review_count"]) if item.get("review_count") is not None else None,
            "description": (item.get("description") or "").strip() or None,
            "categories": [cat.strip() for cat in item.get("categories") or []],
        })
    if total and not products:
        raise ScrapeError("G2 returned no product rows", response=response, code="DATA_MISSING")
    return products, total


@managed
async def scrape_search(url: str, max_scrape_pages: int = None) -> List[Dict]:
    """Fetch products in search rank order. Propagate failed pages."""
    query = parse_qs(urlsplit(url).query).get("query", [""])[0]
    first = await CLIENT.fetch(_search_request(query, 0))
    products, total = parse_search_results(first)
    limit = min(total, MAX_PRODUCTS)
    if max_scrape_pages:
        limit = min(limit, max_scrape_pages * PAGE_SIZE)
    for offset in range(PAGE_SIZE, limit, PAGE_SIZE):
        response = await CLIENT.fetch(_search_request(query, offset))
        page, _ = parse_search_results(response)
        products.extend(page)
    return list({item["link"]: item for item in products}.values())[:limit]


def parse_review_page(response: Response):
    """parse reviews data from G2 company pages"""
    selector = response.selector

    total_reviews_text = selector.xpath("//a[contains(@href, '/reviews#reviews') and contains(text(), 'reviews')]/text()").get()
    if total_reviews_text:
        total_reviews = int(total_reviews_text.split()[2].replace(",", ""))  # "See all 13,880 Notion reviews"
        # Updated: The page now shows 10 reviews, not 25
        _review_page_size = 10
        total_pages = math.ceil(total_reviews / _review_page_size)
    else:
        total_reviews = None
        total_pages = 0

    data = []
    # main review container selector, scoped to the reviews section's article cards;
    # the reviews_and_filters fragment (pages 2+) has the same article cards without the section
    for review in selector.xpath("//section[@id='reviews']//article") or selector.xpath("//article"):
        author_container = review.xpath(".//div[contains(@class, 'avatar')]/parent::a/following-sibling::div[1]")
        author_name = author_container.xpath(
            ".//div[contains(@class, 'elv-text-base') and contains(@class, 'elv-font-bold')]/text()"
        ).get()
        author_profile = review.xpath(".//div[contains(@class, 'avatar')]/parent::a/@href").get()

        # Author details have a new, less structured format
        author_details = author_container.xpath(".//div[contains(@class, 'elv-text-subtle')]/text()").getall()
        author_position = author_details[0] if author_details and len(author_details) > 0 else None
        author_company_size = next((detail for detail in author_details if "emp." in detail), None)

        # selector for review tags
        review_tags = review.xpath(
            ".//div[contains(@class, 'gap-3') and contains(@class, 'flex-wrap')]//label/text()"
        ).getall()

        review_date = review.xpath(".//span[contains(@class, 'elv-status-badge')]/preceding-sibling::meta[1]/@content").get()
        # selector for review rate using the star rating widget
        raw_review_rate = review.xpath(".//span[contains(@class, 'elv-star-wrapper__desc__rating')]/text()").get()
        review_rate = raw_review_rate.split("/")[0] if raw_review_rate else None
        review_title = review.xpath(
            ".//div[contains(@class, 'elv-text-lg') and contains(@class, 'elv-font-bold')]/text()"
        ).get()

        # selectors for review likes and dislikes
        review_likes_parts = review.xpath(
            ".//section[div[contains(text(), 'What do you like best')]]/p//text()"
        ).getall()
        review_likes = "".join(review_likes_parts).replace("Review collected by and hosted on G2.com.", "").strip()

        review_dislikes_parts = review.xpath(
            ".//section[div[contains(text(), 'What do you dislike')]]/p//text()"
        ).getall()
        review_dislikes = (
            "".join(review_dislikes_parts).replace("Review collected by and hosted on G2.com.", "").strip()
        )

        data.append(
            {
                "author": {
                    "authorName": author_name.strip() if author_name else None,
                    "authorProfile": author_profile,
                    "authorPosition": (author_position.strip() if author_position else None),
                    "authorCompanySize": (author_company_size.strip() if author_company_size else None),
                },
                "review": {
                    "reviewTags": [tag.strip() for tag in review_tags if tag.strip()],
                    "reviewData": review_date,
                    "reviewRate": float(review_rate) if review_rate else None,
                    "reviewTitle": (review_title.replace('"', "").strip() if review_title else None),
                    "reviewLikes": review_likes,
                    "reviewDislikes": review_dislikes,
                },
            }
        )

    return {"total_pages": total_pages, "reviews_data": data}


@managed
async def scrape_reviews(url: str, max_review_pages: int = None) -> List[Dict]:
    """scrape company reviews from G2 review pages"""
    log.info(f"scraping first review page from company URL {url}")
    # Enhanced config
    enhanced_config = {
        **BASE_CONFIG,
        'autoScroll': True,
        'waitForSelector': "//section[@id='reviews']//article",
    }
    first_page = await CLIENT.fetch(Request(url, **enhanced_config))
    data = parse_review_page(first_page)
    reviews_data = data["reviews_data"]
    total_pages = data["total_pages"]

    # get the number of total review pages to scrape
    if max_review_pages and max_review_pages < total_pages:
        total_pages = max_review_pages

    # scrape the remaining review pages: the site answers "?page=N" on the page URL with the first page again,
    # so the following pages are read from the reviews fragment the page itself loads (no rendering needed)
    log.info(f"scraping reviews pagination, remaining ({total_pages - 1}) more pages")
    remaining_urls = [url.rstrip("/") + f"_and_filters?page={page_number}" for page_number in range(2, total_pages + 1)]
    to_scrape = [Request(url, **{**BASE_CONFIG, 'render': False}) for url in remaining_urls]
    async for response in CLIENT.fetch_many(to_scrape):
        try:
            data = parse_review_page(response)
            reviews_data.extend(data["reviews_data"])
        except Exception as e:  # catch any exception
            log.error(f"Error encountered: {e}")
            continue

    log.success(f"scraped {len(reviews_data)} company reviews from G2 review pages with the URL {url}")
    return reviews_data


def parse_alternatives(response: Response):
    """parse G2 alternative pages"""
    selector = response.selector

    data = []

    # The correct selector for individual product cards
    for ranking, alt in enumerate(selector.xpath("//div[@data-ordered-events-item='products']"), start=1):
        # Check for sponsored content - skip it
        sponsored = alt.xpath(".//span[text()='Sponsored']").get()
        if sponsored:
            continue

        # Extract product name
        name = alt.xpath(".//div[contains(@class, 'elv-text-lg') and contains(@class, 'elv-font-bold')]/text()").get()

        # Extract product link
        link = alt.xpath(".//a[contains(@href, '/products/')]/@href").get()
        if link and not link.startswith('http'):
            link = f"https://www.g2.com{link}"

        # Extract rating and number of reviews
        rating_text = alt.xpath(".//span[contains(@class, 'elv-star-wrapper__desc__rating')]/text()").get()
        reviews_text = alt.xpath(".//span[contains(@class, 'elv-star-wrapper__desc__count')]/text()").get()

        # Clean up the reviews count
        number_of_reviews = None
        if reviews_text:
            # Remove parentheses and commas, then convert to int
            clean_reviews = reviews_text.strip('()').replace(',', '')
            try:
                number_of_reviews = int(clean_reviews)
            except ValueError:
                pass

        # Clean up rating
        rate = None
        if rating_text:
            try:
                rate = float(rating_text.split('/')[0])
            except (ValueError, IndexError):
                pass

        # Extract description
        description = alt.xpath(".//p[contains(@class, 'elv-text-default')]/text()").get()

        # Only add if we have at least a name
        if name:
            data.append({
                "name": name.strip(),
                "link": link,
                "ranking": ranking,
                "numberOfReviews": number_of_reviews,
                "rate": rate,
                "description": description.strip() if description else None,
            })

    return data

@managed
async def scrape_alternatives(
    product: str,
    alternatives: Literal["small-business", "mid-market", "enterprise"] = "",
) -> Dict:
    """scrape product alternatives from G2 alternative pages"""
    # the default alternative is top 10, which takes to argument
    url = f"https://www.g2.com/products/{product}/competitors/alternatives/{alternatives}"
    response = await CLIENT.fetch(Request(url, **BASE_CONFIG))
    data = parse_alternatives(response)

    log.success(f"Scraped {len(data)} company alternatives from G2 alternative pages")
    return data
