# Live scraper checks

**110/215 tests passed** across 80 site suites.

Each site shows its most recent full suite. Dates are UTC. DHL is excluded. The last attempt determines each test result. CDP_UNAVAILABLE means a required temporary browser session could not be created. NO_RESULT means no result was recorded.

30 failed · 24 partial · 26 passed

## Results by final attempt

| Result | Tests |
| --- | ---: |
| `PASS` | 110 |
| `TARGET_BLOCKED` | 78 |
| `ASSERTION` | 6 |
| `TARGET_RATE_LIMIT` | 6 |
| `VALUE_ERROR` | 3 |
| `ACTION_FAILED` | 3 |
| `DATA_MISSING` | 2 |
| `BROWSER_ERROR` | 1 |
| `TARGET_NOT_FOUND` | 1 |
| `EXCEPTION` | 1 |
| `SELECTOR_NOT_FOUND` | 1 |
| `API_ERROR` | 1 |
| `TIMEOUT` | 1 |
| `TYPE_ERROR` | 1 |

`TARGET_BLOCKED` indicates a site refusal or verification page. `TARGET_RATE_LIMIT` records a target HTTP 429. Older reports use `RATE_LIMIT` for both API and target throttling. A successful CDP probe only confirms browser availability.

## airbnb-scraper

2026-12-30 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52683682140/job/163043902607) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/airbnb-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | `PASS` |
| `test_property_scraping` | [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/airbnb-scraper/test.py#L29) → [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/airbnb-scraper/test.py#L29) |

## airfrance-scraper

2026-12-30 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52683682140/job/163043902717) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/airfrance-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_flights` | `PASS` |

## aliexpress-scraper

2026-12-30 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52683682140/job/163043902705) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/aliexpress-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`DATA_MISSING`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/aliexpress-scraper/aliexpress.py#L145) → [`TIMEOUT`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/aliexpress-scraper/aliexpress.py#L198) → `PASS` |
| `test_search_scraping` | `PASS` |
| `test_review_scraping` | [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/aliexpress-scraper/test.py#L136) → [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/aliexpress-scraper/test.py#L136) |
| `test_category_scraping` | `PASS` |

## allegro-scraper

2026-12-30 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52683682140/job/163043902709) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/allegro-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/allegro-scraper/allegro.py#L196) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/allegro-scraper/allegro.py#L196) |

## amazon-scraper

2026-12-30 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52683682140/job/163043902771) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/amazon-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/amazon-scraper/test.py#L34) → [`VALUE_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/amazon-scraper/amazon.py#L1075) |
| `test_search_scraping` | `PASS` |
| `test_review_scraping` | [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/amazon-scraper/test.py#L112) → [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/amazon-scraper/test.py#L112) |

## app-store-scraper

2026-12-30 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52683682140/job/163043902681) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/app-store-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_app_scraping` | `PASS` |
| `test_reviews_scraping` | `PASS` |

## autoscout24-scraper

2026-12-30 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52683682140/job/163043902657) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/autoscout24-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_listings_scraping` | `PASS` |
| `test_car_details_scraping` | `PASS` |

## bestbuy-scraper

2026-12-30 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52683682140/job/163043902662) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/bestbuy-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | `PASS` |
| `test_sitemap_scraping` | `PASS` |
| `test_review_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |

## bing-scraper

2026-12-30 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52683682140/job/163043902809) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/bing-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_serp_scraping` | [`BROWSER_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/bing-scraper/bing.py#L111) → [`BROWSER_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/bing-scraper/bing.py#L111) → [`BROWSER_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/bing-scraper/bing.py#L111) |
| `test_keyword_scraping` | `PASS` |

## bookingcom-scraper

2026-12-30 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52683682140/job/163043902674) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/bookingcom-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | [`ACTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/bookingcom-scraper/bookingcom.py#L81) → `PASS` |
| `test_hotel_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/bookingcom-scraper/bookingcom.py#L574) |
| `test_hotel_reviews_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/bookingcom-scraper/bookingcom.py#L713) |

## capterra-scraper

2026-12-30 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52683682140/job/163043902687) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/capterra-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_category_scraping` | `PASS` |
| `test_review_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/capterra-scraper/capterra.py#L308) |

## chatgpt-scraper

2026-12-30 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52683682140/job/163043902697) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/chatgpt-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_conversation` | [`TIMEOUT`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/chatgpt-scraper/chatgpt.py#L477) → `PASS` |

## crunchbase-scraper

2026-12-30 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52683682140/job/163043902694) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/crunchbase-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_company_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/crunchbase-scraper/crunchbase.py#L65) |
| `test_person_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/crunchbase-scraper/crunchbase.py#L72) |

## digikey-scraper

2026-12-30 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52683682140/job/163043902846) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/digikey-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/digikey-scraper/digikey.py#L276) |
| `test_category_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/digikey-scraper/digikey.py#L292) |
| `test_search_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/digikey-scraper/digikey.py#L378) |

## domaincom-scraper

2026-12-30 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52683682140/job/163043902704) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/domaincom-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_properties_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/domaincom-scraper/domaincom.py#L151) |
| `test_search_scraping` | [`DATA_MISSING`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/domaincom-scraper/domaincom.py#L38) → [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/domaincom-scraper/domaincom.py#L163) |

## ebay-scraper

2026-12-30 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52683682140/job/163043902741) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/ebay-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | `PASS` |
| `test_product_variants_scraping` | `PASS` |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/ebay-scraper/ebay.py#L119) |

## emirates-scraper

2026-12-30 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52683682140/job/163043902746) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/emirates-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_flights` | [`VALUE_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/emirates-scraper/emirates.py#L409) → [`VALUE_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/emirates-scraper/emirates.py#L409) |

## etsy-scraper

2026-12-30 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52683682140/job/163043902801) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/etsy-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/etsy-scraper/etsy.py#L88) |
| `test_shop_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/etsy-scraper/etsy.py#L88) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/etsy-scraper/etsy.py#L88) |

## expedia-scraper

2026-12-30 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52683682140/job/163043902797) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/expedia-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_hotel_search` | [`KEY_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/expedia-scraper/expedia.py#L145) → [`TARGET_RATE_LIMIT` (HTTP_429)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/expedia-scraper/expedia.py#L257) |
| `test_scrape_flight_search` | [`API_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/expedia-scraper/expedia.py#L304) → [`TARGET_RATE_LIMIT` (HTTP_429)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/expedia-scraper/expedia.py#L304) |

## facebook-scraper

2026-12-30 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52683682140/job/163043902884) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/facebook-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_page_scraping` | `PASS` |
| `test_marketplace_scraping` | `PASS` |
| `test_events_scraping` | `PASS` |
| `test_group_posts_scraping` | [`API_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/facebook-scraper/facebook.py#L453) → `PASS` |

## fashionphile-scraper

2026-12-30 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52683682140/job/163043902781) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/fashionphile-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |

## g2-scraper

2026-12-30 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52683682140/job/163043902847) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/g2-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_review_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/g2-scraper/g2.py#L223) |
| `test_search_scraping` | [`TARGET_NOT_FOUND`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/g2-scraper/g2.py#L124) |
| `test_alternative_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/g2-scraper/g2.py#L316) |

## glassdoor-scraper

2026-12-30 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52683682140/job/163043905106) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/glassdoor-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_find_companies` | `PASS` |
| `test_job_scraping` | `PASS` |
| `test_salary_scraping` | [`TIMEOUT`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/glassdoor-scraper/glassdoor.py#L288) → `PASS` |
| `test_review_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/glassdoor-scraper/glassdoor.py#L146) |

## goat-scraper

2026-12-30 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52683682140/job/163043905387) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/goat-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |

## goibibo-scraper

2026-12-30 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52683682140/job/163043905213) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/goibibo-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_hotel_search_scraping` | `PASS` |
| `test_flight_search_scraping` | [`EXCEPTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/goibibo-scraper/goibibo.py#L699) → [`EXCEPTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/goibibo-scraper/goibibo.py#L699) |

## goodreads-scraper

2026-12-30 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52683682140/job/163043905297) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/goodreads-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_book_scraping` | `PASS` |
| `test_review_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |
| `test_list_scraping` | `PASS` |

## google-flights-scraper

2026-12-30 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52683682140/job/163043905317) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/google-flights-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_flights` | [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/google-flights-scraper/test.py#L83) → [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/google-flights-scraper/test.py#L83) |
| `test_scrape_price_insights` | `PASS` |

## google-jobs-scraper

2026-12-30 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52683682140/job/163043905319) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/google-jobs-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | `PASS` |

## google-play-scraper

2026-12-30 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52683682140/job/163043905296) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/google-play-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_app_scraping` | `PASS` |
| `test_reviews_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |

## google-scraper

2026-12-30 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52683682140/job/163043905425) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/google-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_serp_scraping` | [`SELECTOR_NOT_FOUND`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/google-scraper/google.py#L371) → [`SELECTOR_NOT_FOUND`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/google-scraper/google.py#L371) |
| `test_keyword_scraping` | [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/google-scraper/test.py#L124) → [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/google-scraper/google.py#L185) |
| `test_place_url_scraping` | `PASS` |
| `test_place_scraping` | [`ACTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/google-scraper/google.py#L90) → [`ACTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/google-scraper/google.py#L90) |
| `test_ai_mode_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/google-scraper/google.py#L185) |

## homegate-scraper

2026-12-30 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52683682140/job/163043905497) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/homegate-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_properties_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/homegate-scraper/homegate.py#L81) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/homegate-scraper/homegate.py#L81) |

## idealista-scraper

2026-12-30 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52683682140/job/163043905298) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/idealista-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_idealista_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/idealista-scraper/test.py#L95) |
| `test_provinces_scraping` | `PASS` |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/idealista-scraper/idealista.py#L188) |

## idealo-scraper

2026-12-30 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52683682140/job/163043907092) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/idealo-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |
| `test_manufacturer_scraping` | `PASS` |
| `test_price_history_scraping` | [`API_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/idealo-scraper/idealo.py#L55) → [`API_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/idealo-scraper/idealo.py#L55) |

## imdb-scraper

2026-12-30 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52683682140/job/163043907372) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/imdb-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_title_scraping` | `PASS` |
| `test_review_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |
| `test_chart_scraping` | `PASS` |
| `test_person_scraping` | `PASS` |

## immobilienscout24-scraper

2026-12-30 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52683682140/job/163043907480) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/immobilienscout24-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_properties_scraping` | [`TARGET_BLOCKED` (HTTP_401)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/immobilienscout24-scraper/immobilienscout24.py#L161) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_401)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/immobilienscout24-scraper/immobilienscout24.py#L161) |

## immoscout24-scraper

2026-12-30 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52683682140/job/163043907436) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/immoscout24-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_properties_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/immoscout24-scraper/immoscout24.py#L98) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/immoscout24-scraper/immoscout24.py#L98) |

## immowelt-scraper

2026-12-30 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52683682140/job/163043907407) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/immowelt-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_properties_scraping` | `PASS` |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/immowelt-scraper/immowelt.py#L132) |

## imovelweb-scraper

2026-12-30 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52683682140/job/163043907401) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/imovelweb-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | `PASS` |
| `test_property_scraping` | `PASS` |

## indeed-scraper

2026-12-30 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52683682140/job/163043907812) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/indeed-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_401)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/indeed-scraper/indeed.py#L54) |
| `test_job_scraping` | [`TARGET_BLOCKED` (HTTP_401)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/indeed-scraper/indeed.py#L114) |

## instagram-scraper

2026-12-30 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52683682140/job/163043907784) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/instagram-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_user_scraping` | `PASS` |
| `test_post_scraping` | `PASS` |
| `test_user_post_scraping` | [`TARGET_BLOCKED` (HTTP_401)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/instagram-scraper/instagram.py#L276) |
| `test_post_comments_scraping` | `PASS` |

## kayak-scraper

2026-12-30 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52683682140/job/163043907754) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/kayak-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_roundtrip` | `PASS` |

## leboncoin-scraper

2026-12-30 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52683682140/job/163043907821) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/leboncoin-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/leboncoin-scraper/leboncoin.py#L61) |
| `test_ad_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/leboncoin-scraper/leboncoin.py#L61) |

## linkedin-scraper

2026-12-30 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52683682140/job/163043909149) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/linkedin-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_profile_scraping` | `PASS` |
| `test_company_scraping` | `PASS` |
| `test_job_search_scraping` | `PASS` |
| `test_job_page_scraping` | `PASS` |
| `test_article_scraping` | `PASS` |

## loopnet-scraper

2026-12-30 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52683682140/job/163043909477) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/loopnet-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_listing_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/loopnet-scraper/loopnet.py#L141) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/loopnet-scraper/loopnet.py#L201) |

## lowes-scraper

2026-12-30 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52683682140/job/163043909637) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/lowes-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/lowes-scraper/lowes.py#L133) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/lowes-scraper/lowes.py#L190) |
| `test_store_locations_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/lowes-scraper/lowes.py#L257) |

## maersk-scraper

2026-12-30 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52683682140/job/163043909650) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/maersk-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_tracking` | [`TIMEOUT`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/maersk-scraper/maersk.py#L303) → `PASS` |
| `test_scrape_schedule_search` | `PASS` |

## marriott-scraper

2026-12-30 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52683682140/job/163043909630) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/marriott-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/marriott-scraper/marriott.py#L274) |
| `test_hotel_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/marriott-scraper/marriott.py#L157) |

## mouser-scraper

2026-12-30 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52683682140/job/163043909748) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/mouser-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/mouser-scraper/mouser.py#L241) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/mouser-scraper/mouser.py#L241) |

## naver-scraper

2026-12-30 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52683682140/job/163043909710) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/naver-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_web_search_scraping` | `PASS` |
| `test_image_search_scraping` | `PASS` |
| `test_blog_post_scraping` | `PASS` |
| `test_news_article_scraping` | `PASS` |

## nordstorm-scraper

2026-12-30 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52683682140/job/163043909963) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/nordstorm-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`DATA_MISSING`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/nordstorm-scraper/nordstorm.py#L104) → [`DATA_MISSING`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/nordstorm-scraper/nordstorm.py#L104) |
| `test_search_scraping` | [`DATA_MISSING`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/nordstorm-scraper/nordstorm.py#L104) → [`DATA_MISSING`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/nordstorm-scraper/nordstorm.py#L104) |

## perplexity-scraper

2026-12-30 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52683682140/job/163043909915) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/perplexity-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_answer` | [`VALUE_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/perplexity-scraper/perplexity.py#L200) → [`VALUE_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/perplexity-scraper/perplexity.py#L200) |

## pinterest-scraper

2026-12-30 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52683682140/job/163043910107) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/pinterest-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | `PASS` |
| `test_board_scraping` | `PASS` |
| `test_profile_scraping` | `PASS` |
| `test_pin_scraping` | `PASS` |
| `test_download_images` | [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/pinterest-scraper/test.py#L125) → [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/pinterest-scraper/test.py#L125) |

## realestatecom-scraper

2026-12-30 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52683682140/job/163043911220) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/realestatecom-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_properties_scraping` | [`TARGET_RATE_LIMIT` (HTTP_429)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/realestatecom-scraper/realestate.py#L108) |
| `test_search_scraping` | [`TARGET_RATE_LIMIT` (HTTP_429)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/realestatecom-scraper/realestate.py#L108) |

## realtorcom-scraper

2026-12-30 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52683682140/job/163043911750) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/realtorcom-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_property_scraping` | [`TARGET_RATE_LIMIT` (HTTP_429)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/realtorcom-scraper/realtorcom.py#L93) |
| `test_search_scraping` | [`TARGET_RATE_LIMIT` (HTTP_429)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/realtorcom-scraper/realtorcom.py#L249) |
| `test_feed_scraping` | [`API_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/realtorcom-scraper/realtorcom.py#L279) → `PASS` |

## reddit-scraper

2026-12-30 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52683682140/job/163043912507) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/reddit-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_subreddit_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/reddit-scraper/reddit.py#L182) |
| `test_post_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/reddit-scraper/reddit.py#L281) |
| `test_user_post_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/reddit-scraper/reddit.py#L94) |
| `test_user_comment_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/reddit-scraper/reddit.py#L94) |

## redfin-scraper

2026-12-30 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52683682140/job/163043912166) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/redfin-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_properties_for_sale_scraping` | `PASS` |
| `test_properties_for_rent_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |

## rightmove-scraper

2026-12-30 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52683682140/job/163043912076) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/rightmove-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | `PASS` |
| `test_properties_scraping` | `PASS` |

## rs-online-scraper

2026-12-30 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52683682140/job/163043912145) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/rs-online-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/rs-online-scraper/rs_online.py#L214) |
| `test_category_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/rs-online-scraper/rs_online.py#L229) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/rs-online-scraper/rs_online.py#L256) |

## seloger-scraper

2026-12-30 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52683682140/job/163043912627) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/seloger-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/seloger-scraper/seloger.py#L151) |
| `test_property_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/seloger-scraper/seloger.py#L180) |

## shopify-scraper

2026-12-30 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52683682140/job/163043912329) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/shopify-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_preflight_scraping` | `PASS` |
| `test_catalog_scraping` | `PASS` |
| `test_collection_scraping` | `PASS` |
| `test_product_page_scraping` | `PASS` |
| `test_product_urls_scraping` | `PASS` |

## similarweb-scraper

2026-12-30 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52683682140/job/163043912264) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/similarweb-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_website_scraping` | `PASS` |
| `test_website_compare_scraping` | `PASS` |
| `test_trend_scraping` | `PASS` |
| `test_sitemap_scraping` | `PASS` |

## skyscanner-scraper

2026-12-30 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52683682140/job/163043912479) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/skyscanner-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_flights_oneway` | [`TIMEOUT`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/skyscanner-scraper/skyscanner.py#L239) → [`TIMEOUT`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/skyscanner-scraper/skyscanner.py#L239) → [`TIMEOUT`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/skyscanner-scraper/skyscanner.py#L239) |

## stockx-scraper

2026-12-30 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52683682140/job/163043913296) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/stockx-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/stockx-scraper/stockx.py#L71) |
| `test_search_scraping` | `PASS` |

## target-scraper

2026-12-30 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52683682140/job/163043913936) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/target-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED` (HTTP_435)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/target-scraper/target.py#L59) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_435)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/target-scraper/target.py#L59) |
| `test_availability_scraping` | [`TARGET_BLOCKED` (HTTP_435)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/target-scraper/target.py#L59) |
| `test_store_locations_sitemap` | `PASS` |
| `test_store_locations` | [`TARGET_BLOCKED` (HTTP_435)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/target-scraper/target.py#L59) |

## threads-scraper

2026-12-30 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52683682140/job/163043914141) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/threads-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_thread_scraping` | [`API_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/threads-scraper/threads.py#L197) → `PASS` |
| `test_user_scraping` | `PASS` |

## ticketmaster-scraper

2026-12-30 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52683682140/job/163043914226) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/ticketmaster-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_artist_scraping` | `PASS` |
| `test_discovery_scraping` | [`API_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/ticketmaster-scraper/ticketmaster.py#L286) → `PASS` |

## tiktok-scraper

2026-12-30 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52683682140/job/163043914272) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/tiktok-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_comment_scraping` | `PASS` |
| `test_post_scraping` | `PASS` |
| `test_profile_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |
| `test_channel_scraping` | [`ACTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/tiktok-scraper/tiktok.py#L260) → [`ACTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/tiktok-scraper/tiktok.py#L260) |

## tripadvisor-scraper

2026-12-30 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52683682140/job/163043914480) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/tripadvisor-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_hotel_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/tripadvisor-scraper/tripadvisor.py#L282) |
| `test_location_data_scraping` | [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/tripadvisor-scraper/test.py#L82) → [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/tripadvisor-scraper/test.py#L82) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/tripadvisor-scraper/tripadvisor.py#L167) |

## trustpilot-scraper

2026-12-30 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52683682140/job/163043914592) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/trustpilot-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_company_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/trustpilot-scraper/trustpilot.py#L50) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/trustpilot-scraper/trustpilot.py#L63) |
| `test_review_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/trustpilot-scraper/trustpilot.py#L89) |

## twitter-scraper

2026-12-30 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52683682140/job/163043914654) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/twitter-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_tweet_scraping` | `PASS` |
| `test_user_scraping` | `PASS` |

## vestiairecollective-scraper

2026-12-30 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52683682140/job/163043914786) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/vestiairecollective-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/vestiairecollective-scraper/vestiairecollective.py#L88) |
| `test_search_scraping` | `PASS` |

## walmart-scraper

2026-12-30 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52683682140/job/163043914836) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/walmart-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | `PASS` |
| `test_search_scraping` | [`TYPE_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/walmart-scraper/walmart.py#L66) → [`TYPE_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/walmart-scraper/walmart.py#L66) |

## wellfound-scraper

2026-12-30 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52683682140/job/163043915342) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/wellfound-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_company_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |

## yellowpages-scraper

2026-12-30 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52683682140/job/163043915885) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/yellowpages-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_page_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/yellowpages-scraper/yellowpages.py#L136) |
| `test_search_scraping` | `PASS` |

## yelp-scraper

2026-12-30 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52683682140/job/163043916300) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/yelp-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_review_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/yelp-scraper/yelp.py#L84) |
| `test_page_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/yelp-scraper/yelp.py#L84) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/yelp-scraper/yelp.py#L84) |

## youtube-scraper

2026-12-30 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52683682140/job/163043916593) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/youtube-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_video_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/youtube-scraper/youtube.py#L165) |
| `test_comment_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/youtube-scraper/youtube.py#L165) |
| `test_channel_scraping` | [`ACTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/youtube-scraper/youtube.py#L381) → [`ACTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/youtube-scraper/youtube.py#L381) |
| `test_channel_videos_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |
| `test_shorts_scraping` | `PASS` |
| `test_transcript_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/youtube-scraper/youtube.py#L165) |

## zillow-scraper

2026-12-30 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52683682140/job/163043916610) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/zillow-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | `PASS` |
| `test_property_scraping` | `PASS` |

## zoominfo-scraper

2026-12-30 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52683682140/job/163043916687) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/zoominfo-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_company_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/zoominfo-scraper/zoominfo.py#L73) |
| `test_directory_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/zoominfo-scraper/zoominfo.py#L109) |
| `test_faq_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/zoominfo-scraper/zoominfo.py#L137) |

## zoopla-scraper

2026-12-30 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52683682140/job/163043916771) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/zoopla-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/zoopla-scraper/zoopla.py#L218) |
| `test_properties_scraping` | [`API_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/zoopla-scraper/zoopla.py#L154) → [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/zoopla-scraper/zoopla.py#L154) |

## zoro-scraper

2026-12-30 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52683682140/job/163043916768) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/zoro-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/zoro-scraper/zoro.py#L439) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/f6c2fd58ae85e7d4369e0aa394d8162a14a056c5/zoro-scraper/zoro.py#L439) |
