# Live scraper checks

**106/215 tests passed** across 80 site suites.

Each site shows its most recent full suite. Dates are UTC. DHL is excluded. The last attempt determines each test result. CDP_UNAVAILABLE means a required temporary browser session could not be created. NO_RESULT means no result was recorded.

33 failed · 25 partial · 22 passed

## Results by final attempt

| Result | Tests |
| --- | ---: |
| `PASS` | 106 |
| `TARGET_BLOCKED` | 77 |
| `TARGET_RATE_LIMIT` | 9 |
| `ASSERTION` | 7 |
| `API_ERROR` | 4 |
| `ACTION_FAILED` | 3 |
| `EXCEPTION` | 2 |
| `VALUE_ERROR` | 2 |
| `DATA_MISSING` | 2 |
| `BROWSER_ERROR` | 1 |
| `TARGET_NOT_FOUND` | 1 |
| `TIMEOUT` | 1 |

`TARGET_BLOCKED` indicates a site refusal or verification page. `TARGET_RATE_LIMIT` records a target HTTP 429. Older reports use `RATE_LIMIT` for both API and target throttling. A successful CDP probe only confirms browser availability.

## airbnb-scraper

2026-12-31 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52906231607/job/163792885385) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/46405d7ca39363ec5bdd3532737f8a65d722b361/airbnb-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | `PASS` |
| `test_property_scraping` | [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/airbnb-scraper/test.py#L29) → [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/airbnb-scraper/test.py#L29) |

## airfrance-scraper

2026-12-31 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52906231607/job/163792885315) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/46405d7ca39363ec5bdd3532737f8a65d722b361/airfrance-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_flights` | [`EXCEPTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/airfrance-scraper/airfrance.py#L297) → [`EXCEPTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/airfrance-scraper/airfrance.py#L297) |

## aliexpress-scraper

2026-12-31 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52906231607/job/163792885254) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/46405d7ca39363ec5bdd3532737f8a65d722b361/aliexpress-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |
| `test_review_scraping` | [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/aliexpress-scraper/test.py#L136) → [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/aliexpress-scraper/test.py#L136) |
| `test_category_scraping` | `PASS` |

## allegro-scraper

2026-12-31 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52906231607/job/163792885246) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/46405d7ca39363ec5bdd3532737f8a65d722b361/allegro-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/allegro-scraper/allegro.py#L196) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/allegro-scraper/allegro.py#L196) |

## amazon-scraper

2026-12-31 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52906231607/job/163792885261) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/46405d7ca39363ec5bdd3532737f8a65d722b361/amazon-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`VALUE_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/amazon-scraper/amazon.py#L1075) → [`VALUE_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/amazon-scraper/amazon.py#L1075) |
| `test_search_scraping` | `PASS` |
| `test_review_scraping` | [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/amazon-scraper/test.py#L112) → [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/amazon-scraper/test.py#L112) |

## app-store-scraper

2026-12-31 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52906231607/job/163792885233) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/46405d7ca39363ec5bdd3532737f8a65d722b361/app-store-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_app_scraping` | `PASS` |
| `test_reviews_scraping` | `PASS` |

## autoscout24-scraper

2026-12-31 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52906231607/job/163792885274) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/46405d7ca39363ec5bdd3532737f8a65d722b361/autoscout24-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_listings_scraping` | `PASS` |
| `test_car_details_scraping` | `PASS` |

## bestbuy-scraper

2026-12-31 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52906231607/job/163792885277) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/46405d7ca39363ec5bdd3532737f8a65d722b361/bestbuy-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | `PASS` |
| `test_sitemap_scraping` | `PASS` |
| `test_review_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |

## bing-scraper

2026-12-31 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52906231607/job/163792885262) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/46405d7ca39363ec5bdd3532737f8a65d722b361/bing-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_serp_scraping` | [`BROWSER_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/bing-scraper/bing.py#L100) → [`BROWSER_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/bing-scraper/bing.py#L111) → [`BROWSER_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/bing-scraper/bing.py#L111) |
| `test_keyword_scraping` | [`API_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/bing-scraper/bing.py#L125) → `PASS` |

## bookingcom-scraper

2026-12-31 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52906231607/job/163792885205) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/46405d7ca39363ec5bdd3532737f8a65d722b361/bookingcom-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | [`VALUE_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/bookingcom-scraper/bookingcom.py#L112) → [`API_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/bookingcom-scraper/bookingcom.py#L333) |
| `test_hotel_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/bookingcom-scraper/bookingcom.py#L574) |
| `test_hotel_reviews_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/bookingcom-scraper/bookingcom.py#L713) |

## capterra-scraper

2026-12-31 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52906231607/job/163792885281) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/46405d7ca39363ec5bdd3532737f8a65d722b361/capterra-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_category_scraping` | `PASS` |
| `test_review_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/capterra-scraper/capterra.py#L295) |

## chatgpt-scraper

2026-12-31 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52906231607/job/163792885266) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/46405d7ca39363ec5bdd3532737f8a65d722b361/chatgpt-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_conversation` | `PASS` |

## crunchbase-scraper

2026-12-31 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52906231607/job/163792885367) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/46405d7ca39363ec5bdd3532737f8a65d722b361/crunchbase-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_company_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/crunchbase-scraper/crunchbase.py#L65) |
| `test_person_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/crunchbase-scraper/crunchbase.py#L72) |

## digikey-scraper

2026-12-31 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52906231607/job/163792885356) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/46405d7ca39363ec5bdd3532737f8a65d722b361/digikey-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/digikey-scraper/digikey.py#L276) |
| `test_category_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/digikey-scraper/digikey.py#L292) |
| `test_search_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/digikey-scraper/digikey.py#L378) |

## domaincom-scraper

2026-12-31 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52906231607/job/163792885391) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/46405d7ca39363ec5bdd3532737f8a65d722b361/domaincom-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_properties_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/domaincom-scraper/domaincom.py#L151) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/domaincom-scraper/domaincom.py#L163) |

## ebay-scraper

2026-12-31 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52906231607/job/163792885400) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/46405d7ca39363ec5bdd3532737f8a65d722b361/ebay-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | `PASS` |
| `test_product_variants_scraping` | `PASS` |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/ebay-scraper/ebay.py#L119) |

## emirates-scraper

2026-12-31 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52906231607/job/163792885306) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/46405d7ca39363ec5bdd3532737f8a65d722b361/emirates-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_flights` | [`API_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/emirates-scraper/emirates.py#L375) → [`API_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/emirates-scraper/emirates.py#L375) |

## etsy-scraper

2026-12-31 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52906231607/job/163792885250) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/46405d7ca39363ec5bdd3532737f8a65d722b361/etsy-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/etsy-scraper/etsy.py#L88) |
| `test_shop_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/etsy-scraper/etsy.py#L88) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/etsy-scraper/etsy.py#L88) |

## expedia-scraper

2026-12-31 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52906231607/job/163792885255) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/46405d7ca39363ec5bdd3532737f8a65d722b361/expedia-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_hotel_search` | [`TARGET_RATE_LIMIT` (HTTP_429)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/expedia-scraper/expedia.py#L257) |
| `test_scrape_flight_search` | [`TARGET_RATE_LIMIT` (HTTP_429)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/expedia-scraper/expedia.py#L304) |

## facebook-scraper

2026-12-31 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52906231607/job/163792885366) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/46405d7ca39363ec5bdd3532737f8a65d722b361/facebook-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_page_scraping` | `PASS` |
| `test_marketplace_scraping` | `PASS` |
| `test_events_scraping` | `PASS` |
| `test_group_posts_scraping` | `PASS` |

## fashionphile-scraper

2026-12-31 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52906231607/job/163792885331) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/46405d7ca39363ec5bdd3532737f8a65d722b361/fashionphile-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |

## g2-scraper

2026-12-31 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52906231607/job/163792885360) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/46405d7ca39363ec5bdd3532737f8a65d722b361/g2-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_review_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/g2-scraper/g2.py#L223) |
| `test_search_scraping` | [`TARGET_NOT_FOUND`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/g2-scraper/g2.py#L124) |
| `test_alternative_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/g2-scraper/g2.py#L316) |

## glassdoor-scraper

2026-12-31 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52906231607/job/163792887268) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/46405d7ca39363ec5bdd3532737f8a65d722b361/glassdoor-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_find_companies` | `PASS` |
| `test_job_scraping` | `PASS` |
| `test_salary_scraping` | `PASS` |
| `test_review_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/glassdoor-scraper/glassdoor.py#L146) |

## goat-scraper

2026-12-31 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52906231607/job/163792887775) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/46405d7ca39363ec5bdd3532737f8a65d722b361/goat-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TYPE_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/goat-scraper/goat.py#L55) → `PASS` |
| `test_search_scraping` | `PASS` |

## goibibo-scraper

2026-12-31 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52906231607/job/163792887565) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/46405d7ca39363ec5bdd3532737f8a65d722b361/goibibo-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_hotel_search_scraping` | `PASS` |
| `test_flight_search_scraping` | [`EXCEPTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/goibibo-scraper/goibibo.py#L699) → [`EXCEPTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/goibibo-scraper/goibibo.py#L699) |

## goodreads-scraper

2026-12-31 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52906231607/job/163792887671) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/46405d7ca39363ec5bdd3532737f8a65d722b361/goodreads-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_book_scraping` | `PASS` |
| `test_review_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |
| `test_list_scraping` | `PASS` |

## google-flights-scraper

2026-12-31 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52906231607/job/163792887741) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/46405d7ca39363ec5bdd3532737f8a65d722b361/google-flights-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_flights` | [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/google-flights-scraper/test.py#L83) → [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/google-flights-scraper/test.py#L83) |
| `test_scrape_price_insights` | `PASS` |

## google-jobs-scraper

2026-12-31 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52906231607/job/163792887904) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/46405d7ca39363ec5bdd3532737f8a65d722b361/google-jobs-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/google-jobs-scraper/google_jobs.py#L176) |

## google-play-scraper

2026-12-31 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52906231607/job/163792887836) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/46405d7ca39363ec5bdd3532737f8a65d722b361/google-play-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_app_scraping` | `PASS` |
| `test_reviews_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |

## google-scraper

2026-12-31 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52906231607/job/163792887798) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/46405d7ca39363ec5bdd3532737f8a65d722b361/google-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_serp_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/google-scraper/google.py#L185) |
| `test_keyword_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/google-scraper/google.py#L185) |
| `test_place_url_scraping` | `PASS` |
| `test_place_scraping` | [`ACTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/google-scraper/google.py#L90) → [`ACTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/google-scraper/google.py#L90) |
| `test_ai_mode_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/google-scraper/google.py#L185) |

## homegate-scraper

2026-12-31 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52906231607/job/163792887812) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/46405d7ca39363ec5bdd3532737f8a65d722b361/homegate-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_properties_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/homegate-scraper/homegate.py#L81) |
| `test_search_scraping` | [`API_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/homegate-scraper/homegate.py#L81) → [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/homegate-scraper/homegate.py#L81) |

## idealista-scraper

2026-12-31 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52906231607/job/163792887813) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/46405d7ca39363ec5bdd3532737f8a65d722b361/idealista-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_idealista_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/idealista-scraper/test.py#L95) |
| `test_provinces_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/idealista-scraper/idealista.py#L114) |
| `test_search_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/idealista-scraper/idealista.py#L188) |

## idealo-scraper

2026-12-31 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52906231607/job/163792888922) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/46405d7ca39363ec5bdd3532737f8a65d722b361/idealo-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/idealo-scraper/idealo.py#L55) |
| `test_search_scraping` | `PASS` |
| `test_manufacturer_scraping` | `PASS` |
| `test_price_history_scraping` | [`API_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/idealo-scraper/idealo.py#L55) → [`API_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/idealo-scraper/idealo.py#L55) |

## imdb-scraper

2026-12-31 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52906231607/job/163792889180) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/46405d7ca39363ec5bdd3532737f8a65d722b361/imdb-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_title_scraping` | `PASS` |
| `test_review_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |
| `test_chart_scraping` | [`API_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/imdb-scraper/imdb.py#L265) → [`API_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/imdb-scraper/imdb.py#L265) |
| `test_person_scraping` | `PASS` |

## immobilienscout24-scraper

2026-12-31 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52906231607/job/163792889365) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/46405d7ca39363ec5bdd3532737f8a65d722b361/immobilienscout24-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_properties_scraping` | [`API_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/immobilienscout24-scraper/immobilienscout24.py#L161) → [`TARGET_BLOCKED` (HTTP_401)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/immobilienscout24-scraper/immobilienscout24.py#L161) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_401)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/immobilienscout24-scraper/immobilienscout24.py#L161) |

## immoscout24-scraper

2026-12-31 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52906231607/job/163792889524) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/46405d7ca39363ec5bdd3532737f8a65d722b361/immoscout24-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_properties_scraping` | [`API_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/immoscout24-scraper/immoscout24.py#L98) → [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/immoscout24-scraper/immoscout24.py#L98) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/immoscout24-scraper/immoscout24.py#L98) |

## immowelt-scraper

2026-12-31 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52906231607/job/163792889686) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/46405d7ca39363ec5bdd3532737f8a65d722b361/immowelt-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_properties_scraping` | `PASS` |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/immowelt-scraper/immowelt.py#L132) |

## imovelweb-scraper

2026-12-31 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52906231607/job/163792889664) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/46405d7ca39363ec5bdd3532737f8a65d722b361/imovelweb-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | `PASS` |
| `test_property_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/imovelweb-scraper/imovelweb.py#L114) |

## indeed-scraper

2026-12-31 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52906231607/job/163792889727) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/46405d7ca39363ec5bdd3532737f8a65d722b361/indeed-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | `PASS` |
| `test_job_scraping` | `PASS` |

## instagram-scraper

2026-12-31 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52906231607/job/163792889630) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/46405d7ca39363ec5bdd3532737f8a65d722b361/instagram-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_user_scraping` | `PASS` |
| `test_post_scraping` | [`API_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/instagram-scraper/instagram.py#L208) → `PASS` |
| `test_user_post_scraping` | [`TARGET_BLOCKED` (HTTP_401)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/instagram-scraper/instagram.py#L276) |
| `test_post_comments_scraping` | `PASS` |

## kayak-scraper

2026-12-31 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52906231607/job/163792889725) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/46405d7ca39363ec5bdd3532737f8a65d722b361/kayak-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_roundtrip` | [`INDEX_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/kayak-scraper/kayak.py#L132) → [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/kayak-scraper/test.py#L42) |

## leboncoin-scraper

2026-12-31 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52906231607/job/163792889833) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/46405d7ca39363ec5bdd3532737f8a65d722b361/leboncoin-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | `PASS` |
| `test_ad_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/leboncoin-scraper/leboncoin.py#L61) |

## linkedin-scraper

2026-12-31 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52906231607/job/163792890742) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/46405d7ca39363ec5bdd3532737f8a65d722b361/linkedin-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_profile_scraping` | `PASS` |
| `test_company_scraping` | `PASS` |
| `test_job_search_scraping` | [`TARGET_RATE_LIMIT` (HTTP_429)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/linkedin-scraper/linkedin.py#L61) |
| `test_job_page_scraping` | [`TARGET_RATE_LIMIT` (HTTP_429)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/linkedin-scraper/linkedin.py#L61) |
| `test_article_scraping` | `PASS` |

## loopnet-scraper

2026-12-31 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52906231607/job/163792891091) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/46405d7ca39363ec5bdd3532737f8a65d722b361/loopnet-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_listing_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/loopnet-scraper/loopnet.py#L141) |
| `test_search_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/loopnet-scraper/loopnet.py#L201) |

## lowes-scraper

2026-12-31 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52906231607/job/163792891200) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/46405d7ca39363ec5bdd3532737f8a65d722b361/lowes-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/lowes-scraper/lowes.py#L133) |
| `test_search_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/lowes-scraper/lowes.py#L190) |
| `test_store_locations_scraping` | [`TARGET_RATE_LIMIT` (HTTP_429)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/lowes-scraper/lowes.py#L257) |

## maersk-scraper

2026-12-31 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52906231607/job/163792891559) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/46405d7ca39363ec5bdd3532737f8a65d722b361/maersk-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_tracking` | `PASS` |
| `test_scrape_schedule_search` | `PASS` |

## marriott-scraper

2026-12-31 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52906231607/job/163792891711) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/46405d7ca39363ec5bdd3532737f8a65d722b361/marriott-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/marriott-scraper/marriott.py#L274) |
| `test_hotel_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/marriott-scraper/marriott.py#L157) |

## mouser-scraper

2026-12-31 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52906231607/job/163792891652) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/46405d7ca39363ec5bdd3532737f8a65d722b361/mouser-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/mouser-scraper/mouser.py#L241) |
| `test_search_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/mouser-scraper/mouser.py#L241) |

## naver-scraper

2026-12-31 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52906231607/job/163792891804) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/46405d7ca39363ec5bdd3532737f8a65d722b361/naver-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_web_search_scraping` | [`API_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/naver-scraper/naver.py#L450) → `PASS` |
| `test_image_search_scraping` | `PASS` |
| `test_blog_post_scraping` | `PASS` |
| `test_news_article_scraping` | `PASS` |

## nordstorm-scraper

2026-12-31 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52906231607/job/163792891897) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/46405d7ca39363ec5bdd3532737f8a65d722b361/nordstorm-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`DATA_MISSING`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/nordstorm-scraper/nordstorm.py#L104) → [`DATA_MISSING`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/nordstorm-scraper/nordstorm.py#L104) |
| `test_search_scraping` | [`DATA_MISSING`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/nordstorm-scraper/nordstorm.py#L104) → [`DATA_MISSING`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/nordstorm-scraper/nordstorm.py#L104) |

## perplexity-scraper

2026-12-31 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52906231607/job/163792891854) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/46405d7ca39363ec5bdd3532737f8a65d722b361/perplexity-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_answer` | [`VALUE_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/perplexity-scraper/perplexity.py#L200) → [`VALUE_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/perplexity-scraper/perplexity.py#L200) |

## pinterest-scraper

2026-12-31 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52906231607/job/163792891846) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/46405d7ca39363ec5bdd3532737f8a65d722b361/pinterest-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | `PASS` |
| `test_board_scraping` | `PASS` |
| `test_profile_scraping` | `PASS` |
| `test_pin_scraping` | `PASS` |
| `test_download_images` | [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/pinterest-scraper/test.py#L125) → [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/pinterest-scraper/test.py#L125) |

## realestatecom-scraper

2026-12-31 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52906231607/job/163792892719) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/46405d7ca39363ec5bdd3532737f8a65d722b361/realestatecom-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_properties_scraping` | [`TARGET_RATE_LIMIT` (HTTP_429)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/realestatecom-scraper/realestate.py#L108) |
| `test_search_scraping` | [`TARGET_RATE_LIMIT` (HTTP_429)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/realestatecom-scraper/realestate.py#L108) |

## realtorcom-scraper

2026-12-31 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52906231607/job/163792893095) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/46405d7ca39363ec5bdd3532737f8a65d722b361/realtorcom-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_property_scraping` | [`TARGET_RATE_LIMIT` (HTTP_429)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/realtorcom-scraper/realtorcom.py#L93) |
| `test_search_scraping` | [`TARGET_RATE_LIMIT` (HTTP_429)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/realtorcom-scraper/realtorcom.py#L249) |
| `test_feed_scraping` | `PASS` |

## reddit-scraper

2026-12-31 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52906231607/job/163792893249) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/46405d7ca39363ec5bdd3532737f8a65d722b361/reddit-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_subreddit_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/reddit-scraper/reddit.py#L182) |
| `test_post_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/reddit-scraper/reddit.py#L281) |
| `test_user_post_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/reddit-scraper/reddit.py#L94) |
| `test_user_comment_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/reddit-scraper/reddit.py#L94) |

## redfin-scraper

2026-12-31 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52906231607/job/163792893478) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/46405d7ca39363ec5bdd3532737f8a65d722b361/redfin-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_properties_for_sale_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/redfin-scraper/redfin.py#L253) |
| `test_properties_for_rent_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |

## rightmove-scraper

2026-12-31 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52906231607/job/163792893674) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/46405d7ca39363ec5bdd3532737f8a65d722b361/rightmove-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | `PASS` |
| `test_properties_scraping` | `PASS` |

## rs-online-scraper

2026-12-31 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52906231607/job/163792893708) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/46405d7ca39363ec5bdd3532737f8a65d722b361/rs-online-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/rs-online-scraper/rs_online.py#L214) |
| `test_category_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/rs-online-scraper/rs_online.py#L229) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/rs-online-scraper/rs_online.py#L256) |

## seloger-scraper

2026-12-31 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52906231607/job/163792893980) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/46405d7ca39363ec5bdd3532737f8a65d722b361/seloger-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/seloger-scraper/seloger.py#L151) |
| `test_property_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/seloger-scraper/seloger.py#L180) |

## shopify-scraper

2026-12-31 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52906231607/job/163792894115) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/46405d7ca39363ec5bdd3532737f8a65d722b361/shopify-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_preflight_scraping` | [`API_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/shopify-scraper/shopify.py#L180) → `PASS` |
| `test_catalog_scraping` | `PASS` |
| `test_collection_scraping` | `PASS` |
| `test_product_page_scraping` | `PASS` |
| `test_product_urls_scraping` | `PASS` |

## similarweb-scraper

2026-12-31 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52906231607/job/163792894148) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/46405d7ca39363ec5bdd3532737f8a65d722b361/similarweb-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_website_scraping` | `PASS` |
| `test_website_compare_scraping` | `PASS` |
| `test_trend_scraping` | `PASS` |
| `test_sitemap_scraping` | `PASS` |

## skyscanner-scraper

2026-12-31 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52906231607/job/163792894168) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/46405d7ca39363ec5bdd3532737f8a65d722b361/skyscanner-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_flights_oneway` | [`TIMEOUT`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/skyscanner-scraper/skyscanner.py#L239) → [`TIMEOUT`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/skyscanner-scraper/skyscanner.py#L239) → [`TIMEOUT`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/skyscanner-scraper/skyscanner.py#L239) |

## stockx-scraper

2026-12-31 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52906231607/job/163792894725) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/46405d7ca39363ec5bdd3532737f8a65d722b361/stockx-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/stockx-scraper/stockx.py#L71) |
| `test_search_scraping` | [`API_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/stockx-scraper/stockx.py#L123) → `PASS` |

## target-scraper

2026-12-31 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52906231607/job/163792895652) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/46405d7ca39363ec5bdd3532737f8a65d722b361/target-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED` (HTTP_435)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/target-scraper/target.py#L59) |
| `test_search_scraping` | `PASS` |
| `test_availability_scraping` | [`TARGET_BLOCKED` (HTTP_435)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/target-scraper/target.py#L59) |
| `test_store_locations_sitemap` | `PASS` |
| `test_store_locations` | [`TARGET_BLOCKED` (HTTP_435)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/target-scraper/target.py#L59) |

## threads-scraper

2026-12-31 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52906231607/job/163792895496) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/46405d7ca39363ec5bdd3532737f8a65d722b361/threads-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_thread_scraping` | `PASS` |
| `test_user_scraping` | `PASS` |

## ticketmaster-scraper

2026-12-31 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52906231607/job/163792895669) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/46405d7ca39363ec5bdd3532737f8a65d722b361/ticketmaster-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_artist_scraping` | `PASS` |
| `test_discovery_scraping` | `PASS` |

## tiktok-scraper

2026-12-31 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52906231607/job/163792895968) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/46405d7ca39363ec5bdd3532737f8a65d722b361/tiktok-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_comment_scraping` | `PASS` |
| `test_post_scraping` | `PASS` |
| `test_profile_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |
| `test_channel_scraping` | [`ACTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/tiktok-scraper/tiktok.py#L260) → [`ACTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/tiktok-scraper/tiktok.py#L260) |

## tripadvisor-scraper

2026-12-31 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52906231607/job/163792895906) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/46405d7ca39363ec5bdd3532737f8a65d722b361/tripadvisor-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_hotel_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/tripadvisor-scraper/tripadvisor.py#L282) |
| `test_location_data_scraping` | [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/tripadvisor-scraper/test.py#L82) → [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/tripadvisor-scraper/test.py#L82) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/tripadvisor-scraper/tripadvisor.py#L167) |

## trustpilot-scraper

2026-12-31 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52906231607/job/163792896055) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/46405d7ca39363ec5bdd3532737f8a65d722b361/trustpilot-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_company_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/trustpilot-scraper/trustpilot.py#L50) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/trustpilot-scraper/trustpilot.py#L63) |
| `test_review_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/trustpilot-scraper/trustpilot.py#L89) |

## twitter-scraper

2026-12-31 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52906231607/job/163792896139) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/46405d7ca39363ec5bdd3532737f8a65d722b361/twitter-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_tweet_scraping` | [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/twitter-scraper/test.py#L40) → `PASS` |
| `test_user_scraping` | [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/twitter-scraper/test.py#L14) → `PASS` |

## vestiairecollective-scraper

2026-12-31 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52906231607/job/163792896087) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/46405d7ca39363ec5bdd3532737f8a65d722b361/vestiairecollective-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |

## walmart-scraper

2026-12-31 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52906231607/job/163792896241) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/46405d7ca39363ec5bdd3532737f8a65d722b361/walmart-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |

## wellfound-scraper

2026-12-31 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52906231607/job/163792896535) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/46405d7ca39363ec5bdd3532737f8a65d722b361/wellfound-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_company_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |

## yellowpages-scraper

2026-12-31 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52906231607/job/163792897341) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/46405d7ca39363ec5bdd3532737f8a65d722b361/yellowpages-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_page_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/yellowpages-scraper/yellowpages.py#L136) |
| `test_search_scraping` | `PASS` |

## yelp-scraper

2026-12-31 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52906231607/job/163792897459) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/46405d7ca39363ec5bdd3532737f8a65d722b361/yelp-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_review_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/yelp-scraper/yelp.py#L84) |
| `test_page_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/yelp-scraper/yelp.py#L84) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/yelp-scraper/yelp.py#L84) |

## youtube-scraper

2026-12-31 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52906231607/job/163792897684) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/46405d7ca39363ec5bdd3532737f8a65d722b361/youtube-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_video_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/youtube-scraper/youtube.py#L165) |
| `test_comment_scraping` | `PASS` |
| `test_channel_scraping` | [`ACTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/youtube-scraper/youtube.py#L381) → [`ACTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/youtube-scraper/youtube.py#L381) |
| `test_channel_videos_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |
| `test_shorts_scraping` | `PASS` |
| `test_transcript_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/youtube-scraper/youtube.py#L165) |

## zillow-scraper

2026-12-31 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52906231607/job/163792897574) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/46405d7ca39363ec5bdd3532737f8a65d722b361/zillow-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | `PASS` |
| `test_property_scraping` | `PASS` |

## zoominfo-scraper

2026-12-31 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52906231607/job/163792897748) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/46405d7ca39363ec5bdd3532737f8a65d722b361/zoominfo-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_company_scraping` | [`API_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/zoominfo-scraper/zoominfo.py#L73) → [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/zoominfo-scraper/zoominfo.py#L73) |
| `test_directory_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/zoominfo-scraper/zoominfo.py#L109) |
| `test_faq_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/zoominfo-scraper/zoominfo.py#L137) |

## zoopla-scraper

2026-12-31 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52906231607/job/163792897770) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/46405d7ca39363ec5bdd3532737f8a65d722b361/zoopla-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/zoopla-scraper/zoopla.py#L218) |
| `test_properties_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/zoopla-scraper/zoopla.py#L154) |

## zoro-scraper

2026-12-31 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52906231607/job/163792897915) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/46405d7ca39363ec5bdd3532737f8a65d722b361/zoro-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/zoro-scraper/zoro.py#L439) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/46405d7ca39363ec5bdd3532737f8a65d722b361/zoro-scraper/zoro.py#L439) |
