# Live scraper checks

**106/215 tests passed** across 80 site suites.

Each site shows its most recent full suite. Dates are UTC. DHL is excluded. The last attempt determines each test result. CDP_UNAVAILABLE means a required temporary browser session could not be created. NO_RESULT means no result was recorded.

32 failed · 25 partial · 23 passed

## Results by final attempt

| Result | Tests |
| --- | ---: |
| `PASS` | 106 |
| `TARGET_BLOCKED` | 70 |
| `ERR_PROXY_AUTH_REQUESTED` | 9 |
| `ASSERTION` | 7 |
| `TARGET_RATE_LIMIT` | 6 |
| `VALUE_ERROR` | 5 |
| `ACTION_FAILED` | 4 |
| `DATA_MISSING` | 2 |
| `EXCEPTION` | 1 |
| `TASK_FAILED` | 1 |
| `BROWSER_ERROR` | 1 |
| `SELECTOR_NOT_FOUND` | 1 |
| `API_ERROR` | 1 |
| `TIMEOUT` | 1 |

`TARGET_BLOCKED` indicates a site refusal or verification page. `TARGET_RATE_LIMIT` records a target HTTP 429. Older reports use `RATE_LIMIT` for both API and target throttling. A successful CDP probe only confirms browser availability.

## airbnb-scraper

2026-12-25 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51726739942/job/159906314073) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/airbnb-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | `PASS` |
| `test_property_scraping` | [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/airbnb-scraper/test.py#L29) → [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/airbnb-scraper/test.py#L29) |

## airfrance-scraper

2026-12-25 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51726739942/job/159906314056) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/airfrance-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_flights` | [`EXCEPTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/airfrance-scraper/airfrance.py#L297) → [`EXCEPTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/airfrance-scraper/airfrance.py#L297) |

## aliexpress-scraper

2026-12-25 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51726739942/job/159906313991) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/aliexpress-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |
| `test_review_scraping` | [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/aliexpress-scraper/test.py#L136) → [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/aliexpress-scraper/test.py#L136) |
| `test_category_scraping` | `PASS` |

## allegro-scraper

2026-12-25 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51726739942/job/159906314055) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/allegro-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/allegro-scraper/allegro.py#L196) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/allegro-scraper/allegro.py#L196) |

## amazon-scraper

2026-12-25 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51726739942/job/159906314083) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/amazon-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`VALUE_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/amazon-scraper/amazon.py#L1075) → [`VALUE_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/amazon-scraper/amazon.py#L1075) |
| `test_search_scraping` | `PASS` |
| `test_review_scraping` | [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/amazon-scraper/test.py#L112) → [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/amazon-scraper/test.py#L112) |

## app-store-scraper

2026-12-25 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51726739942/job/159906314011) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/app-store-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_app_scraping` | `PASS` |
| `test_reviews_scraping` | `PASS` |

## autoscout24-scraper

2026-12-25 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51726739942/job/159906314042) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/autoscout24-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_listings_scraping` | [`TIMEOUT`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/autoscout24-scraper/autoscout24.py#L98) → [`ERR_PROXY_AUTH_REQUESTED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/autoscout24-scraper/autoscout24.py#L98) |
| `test_car_details_scraping` | [`ERR_PROXY_AUTH_REQUESTED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/autoscout24-scraper/autoscout24.py#L171) |

## bestbuy-scraper

2026-12-25 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51726739942/job/159906314110) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/bestbuy-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TASK_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/bestbuy-scraper/bestbuy.py#L159) → [`TASK_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/bestbuy-scraper/bestbuy.py#L159) |
| `test_sitemap_scraping` | `PASS` |
| `test_review_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |

## bing-scraper

2026-12-25 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51726739942/job/159906314031) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/bing-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_serp_scraping` | [`BROWSER_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/bing-scraper/bing.py#L111) → [`BROWSER_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/bing-scraper/bing.py#L100) → [`BROWSER_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/bing-scraper/bing.py#L111) |
| `test_keyword_scraping` | `PASS` |

## bookingcom-scraper

2026-12-25 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51726739942/job/159906314043) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/bookingcom-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | [`ACTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/bookingcom-scraper/bookingcom.py#L81) → [`ACTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/bookingcom-scraper/bookingcom.py#L81) |
| `test_hotel_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/bookingcom-scraper/bookingcom.py#L574) |
| `test_hotel_reviews_scraping` | [`TIMEOUT`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/bookingcom-scraper/bookingcom.py#L698) → `PASS` |

## capterra-scraper

2026-12-25 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51726739942/job/159906314037) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/capterra-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_category_scraping` | `PASS` |
| `test_review_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/capterra-scraper/capterra.py#L295) |

## chatgpt-scraper

2026-12-25 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51726739942/job/159906314028) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/chatgpt-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_conversation` | `PASS` |

## crunchbase-scraper

2026-12-25 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51726739942/job/159906313989) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/crunchbase-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_company_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/crunchbase-scraper/crunchbase.py#L65) |
| `test_person_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/crunchbase-scraper/crunchbase.py#L72) |

## digikey-scraper

2026-12-25 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51726739942/job/159906314234) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/digikey-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`ERR_PROXY_AUTH_REQUESTED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/digikey-scraper/digikey.py#L276) |
| `test_category_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/digikey-scraper/digikey.py#L292) |
| `test_search_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/digikey-scraper/digikey.py#L378) |

## domaincom-scraper

2026-12-25 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51726739942/job/159906314177) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/domaincom-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_properties_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/domaincom-scraper/domaincom.py#L151) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/domaincom-scraper/domaincom.py#L163) |

## ebay-scraper

2026-12-25 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51726739942/job/159906314156) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/ebay-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | `PASS` |
| `test_product_variants_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/ebay-scraper/ebay.py#L119) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/ebay-scraper/ebay.py#L119) |

## emirates-scraper

2026-12-25 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51726739942/job/159906314113) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/emirates-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_flights` | [`VALUE_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/emirates-scraper/emirates.py#L246) → [`VALUE_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/emirates-scraper/emirates.py#L409) |

## etsy-scraper

2026-12-25 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51726739942/job/159906314222) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/etsy-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/etsy-scraper/etsy.py#L88) |
| `test_shop_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/etsy-scraper/etsy.py#L88) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/etsy-scraper/etsy.py#L88) |

## expedia-scraper

2026-12-25 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51726739942/job/159906314236) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/expedia-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_hotel_search` | [`TARGET_RATE_LIMIT` (HTTP_429)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/expedia-scraper/expedia.py#L257) |
| `test_scrape_flight_search` | [`TARGET_RATE_LIMIT` (HTTP_429)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/expedia-scraper/expedia.py#L304) |

## facebook-scraper

2026-12-25 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51726739942/job/159906314103) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/facebook-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_page_scraping` | [`ERR_PROXY_AUTH_REQUESTED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/facebook-scraper/facebook.py#L303) |
| `test_marketplace_scraping` | `PASS` |
| `test_events_scraping` | [`ERR_TUNNEL_CONNECTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/facebook-scraper/facebook.py#L261) → [`ERR_TUNNEL_CONNECTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/facebook-scraper/facebook.py#L261) → [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/facebook-scraper/test.py#L162) |
| `test_group_posts_scraping` | `PASS` |

## fashionphile-scraper

2026-12-25 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51726739942/job/159906314134) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/fashionphile-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |

## g2-scraper

2026-12-25 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51726739942/job/159906314158) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/g2-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_review_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/g2-scraper/g2.py#L223) |
| `test_search_scraping` | `PASS` |
| `test_alternative_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/g2-scraper/g2.py#L316) |

## glassdoor-scraper

2026-12-25 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51726739942/job/159906316604) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/glassdoor-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_find_companies` | `PASS` |
| `test_job_scraping` | `PASS` |
| `test_salary_scraping` | `PASS` |
| `test_review_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/glassdoor-scraper/glassdoor.py#L146) |

## goat-scraper

2026-12-25 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51726739942/job/159906316532) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/goat-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |

## goibibo-scraper

2026-12-25 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51726739942/job/159906316507) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/goibibo-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_hotel_search_scraping` | `PASS` |
| `test_flight_search_scraping` | `PASS` |

## goodreads-scraper

2026-12-25 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51726739942/job/159906316597) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/goodreads-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_book_scraping` | `PASS` |
| `test_review_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |
| `test_list_scraping` | `PASS` |

## google-flights-scraper

2026-12-25 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51726739942/job/159906316813) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/google-flights-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_flights` | [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/google-flights-scraper/test.py#L83) → [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/google-flights-scraper/test.py#L83) |
| `test_scrape_price_insights` | `PASS` |

## google-jobs-scraper

2026-12-25 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51726739942/job/159906316835) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/google-jobs-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/google-jobs-scraper/google_jobs.py#L176) |

## google-play-scraper

2026-12-25 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51726739942/job/159906316830) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/google-play-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_app_scraping` | `PASS` |
| `test_reviews_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |

## google-scraper

2026-12-25 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51726739942/job/159906316872) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/google-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_serp_scraping` | [`ERR_TUNNEL_CONNECTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/google-scraper/google.py#L371) → [`SELECTOR_NOT_FOUND`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/google-scraper/google.py#L371) |
| `test_keyword_scraping` | `PASS` |
| `test_place_url_scraping` | `PASS` |
| `test_place_scraping` | [`ACTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/google-scraper/google.py#L90) → [`ACTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/google-scraper/google.py#L90) |
| `test_ai_mode_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/google-scraper/google.py#L185) |

## homegate-scraper

2026-12-25 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51726739942/job/159906316771) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/homegate-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_properties_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/homegate-scraper/homegate.py#L81) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/homegate-scraper/homegate.py#L81) |

## idealista-scraper

2026-12-25 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51726739942/job/159906316816) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/idealista-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_idealista_scraping` | `PASS` |
| `test_provinces_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |

## idealo-scraper

2026-12-25 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51726739942/job/159906318266) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/idealo-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |
| `test_manufacturer_scraping` | [`ERR_PROXY_AUTH_REQUESTED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/idealo-scraper/idealo.py#L55) |
| `test_price_history_scraping` | [`API_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/idealo-scraper/idealo.py#L55) → [`API_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/idealo-scraper/idealo.py#L55) |

## imdb-scraper

2026-12-25 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51726739942/job/159906318373) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/imdb-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_title_scraping` | `PASS` |
| `test_review_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |
| `test_chart_scraping` | `PASS` |
| `test_person_scraping` | `PASS` |

## immobilienscout24-scraper

2026-12-25 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51726739942/job/159906318390) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/immobilienscout24-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_properties_scraping` | [`TARGET_BLOCKED` (HTTP_401)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/immobilienscout24-scraper/immobilienscout24.py#L161) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_401)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/immobilienscout24-scraper/immobilienscout24.py#L161) |

## immoscout24-scraper

2026-12-25 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51726739942/job/159906318478) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/immoscout24-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_properties_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/immoscout24-scraper/immoscout24.py#L98) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/immoscout24-scraper/immoscout24.py#L98) |

## immowelt-scraper

2026-12-25 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51726739942/job/159906318503) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/immowelt-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_properties_scraping` | `PASS` |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/immowelt-scraper/immowelt.py#L132) |

## imovelweb-scraper

2026-12-25 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51726739942/job/159906318847) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/imovelweb-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | `PASS` |
| `test_property_scraping` | `PASS` |

## indeed-scraper

2026-12-25 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51726739942/job/159906319137) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/indeed-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_401)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/indeed-scraper/indeed.py#L54) |
| `test_job_scraping` | [`TARGET_BLOCKED` (HTTP_401)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/indeed-scraper/indeed.py#L114) |

## instagram-scraper

2026-12-25 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51726739942/job/159906318895) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/instagram-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_user_scraping` | `PASS` |
| `test_post_scraping` | `PASS` |
| `test_user_post_scraping` | [`TARGET_BLOCKED` (HTTP_401)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/instagram-scraper/instagram.py#L276) |
| `test_post_comments_scraping` | [`ERR_PROXY_AUTH_REQUESTED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/instagram-scraper/instagram.py#L325) |

## kayak-scraper

2026-12-25 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51726739942/job/159906318947) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/kayak-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_roundtrip` | [`ERR_TUNNEL_CONNECTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/kayak-scraper/kayak.py#L151) → `PASS` |

## leboncoin-scraper

2026-12-25 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51726739942/job/159906318945) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/leboncoin-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | `PASS` |
| `test_ad_scraping` | `PASS` |

## linkedin-scraper

2026-12-25 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51726739942/job/159906319818) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/linkedin-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_profile_scraping` | `PASS` |
| `test_company_scraping` | `PASS` |
| `test_job_search_scraping` | `PASS` |
| `test_job_page_scraping` | `PASS` |
| `test_article_scraping` | `PASS` |

## loopnet-scraper

2026-12-25 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51726739942/job/159906320047) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/loopnet-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_listing_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/loopnet-scraper/loopnet.py#L141) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/loopnet-scraper/loopnet.py#L201) |

## lowes-scraper

2026-12-25 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51726739942/job/159906320210) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/lowes-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/lowes-scraper/lowes.py#L133) |
| `test_search_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/lowes-scraper/lowes.py#L190) |
| `test_store_locations_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/lowes-scraper/lowes.py#L257) |

## maersk-scraper

2026-12-25 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51726739942/job/159906320237) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/maersk-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_tracking` | `PASS` |
| `test_scrape_schedule_search` | `PASS` |

## marriott-scraper

2026-12-25 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51726739942/job/159906320300) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/marriott-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | `PASS` |
| `test_hotel_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/marriott-scraper/marriott.py#L157) |

## mouser-scraper

2026-12-25 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51726739942/job/159906320606) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/mouser-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/mouser-scraper/mouser.py#L241) |
| `test_search_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/mouser-scraper/mouser.py#L241) |

## naver-scraper

2026-12-25 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51726739942/job/159906320763) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/naver-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_web_search_scraping` | `PASS` |
| `test_image_search_scraping` | `PASS` |
| `test_blog_post_scraping` | `PASS` |
| `test_news_article_scraping` | [`ERR_PROXY_AUTH_REQUESTED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/naver-scraper/naver.py#L653) |

## nordstorm-scraper

2026-12-25 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51726739942/job/159906320728) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/nordstorm-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`DATA_MISSING`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/nordstorm-scraper/nordstorm.py#L104) → [`DATA_MISSING`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/nordstorm-scraper/nordstorm.py#L104) |
| `test_search_scraping` | [`DATA_MISSING`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/nordstorm-scraper/nordstorm.py#L104) → [`DATA_MISSING`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/nordstorm-scraper/nordstorm.py#L104) |

## perplexity-scraper

2026-12-25 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51726739942/job/159906320757) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/perplexity-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_answer` | [`VALUE_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/perplexity-scraper/perplexity.py#L200) → [`VALUE_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/perplexity-scraper/perplexity.py#L200) |

## pinterest-scraper

2026-12-25 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51726739942/job/159906320956) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/pinterest-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | `PASS` |
| `test_board_scraping` | `PASS` |
| `test_profile_scraping` | `PASS` |
| `test_pin_scraping` | `PASS` |
| `test_download_images` | [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/pinterest-scraper/test.py#L125) → [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/pinterest-scraper/test.py#L125) |

## realestatecom-scraper

2026-12-25 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51726739942/job/159906321634) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/realestatecom-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_properties_scraping` | [`TARGET_RATE_LIMIT` (HTTP_429)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/realestatecom-scraper/realestate.py#L108) |
| `test_search_scraping` | [`TARGET_RATE_LIMIT` (HTTP_429)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/realestatecom-scraper/realestate.py#L108) |

## realtorcom-scraper

2026-12-25 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51726739942/job/159906321914) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/realtorcom-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_property_scraping` | [`TARGET_RATE_LIMIT` (HTTP_429)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/realtorcom-scraper/realtorcom.py#L93) |
| `test_search_scraping` | [`TARGET_RATE_LIMIT` (HTTP_429)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/realtorcom-scraper/realtorcom.py#L249) |
| `test_feed_scraping` | `PASS` |

## reddit-scraper

2026-12-25 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51726739942/job/159906322058) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/reddit-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_subreddit_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/reddit-scraper/reddit.py#L182) |
| `test_post_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/reddit-scraper/reddit.py#L281) |
| `test_user_post_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/reddit-scraper/reddit.py#L94) |
| `test_user_comment_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/reddit-scraper/reddit.py#L94) |

## redfin-scraper

2026-12-25 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51726739942/job/159906322202) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/redfin-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_properties_for_sale_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/redfin-scraper/redfin.py#L253) |
| `test_properties_for_rent_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |

## rightmove-scraper

2026-12-25 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51726739942/job/159906322253) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/rightmove-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | `PASS` |
| `test_properties_scraping` | `PASS` |

## rs-online-scraper

2026-12-25 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51726739942/job/159906322486) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/rs-online-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/rs-online-scraper/rs_online.py#L214) |
| `test_category_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/rs-online-scraper/rs_online.py#L229) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/rs-online-scraper/rs_online.py#L256) |

## seloger-scraper

2026-12-25 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51726739942/job/159906322503) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/seloger-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/seloger-scraper/seloger.py#L151) |
| `test_property_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/seloger-scraper/seloger.py#L180) |

## shopify-scraper

2026-12-25 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51726739942/job/159906322457) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/shopify-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_preflight_scraping` | `PASS` |
| `test_catalog_scraping` | `PASS` |
| `test_collection_scraping` | `PASS` |
| `test_product_page_scraping` | `PASS` |
| `test_product_urls_scraping` | `PASS` |

## similarweb-scraper

2026-12-25 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51726739942/job/159906322523) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/similarweb-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_website_scraping` | `PASS` |
| `test_website_compare_scraping` | `PASS` |
| `test_trend_scraping` | `PASS` |
| `test_sitemap_scraping` | `PASS` |

## skyscanner-scraper

2026-12-25 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51726739942/job/159906322703) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/skyscanner-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_flights_oneway` | [`TIMEOUT`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/skyscanner-scraper/skyscanner.py#L239) → [`TIMEOUT`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/skyscanner-scraper/skyscanner.py#L239) → [`TIMEOUT`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/skyscanner-scraper/skyscanner.py#L239) |

## stockx-scraper

2026-12-25 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51726739942/job/159906323301) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/stockx-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/stockx-scraper/stockx.py#L71) |
| `test_search_scraping` | [`ERR_PROXY_AUTH_REQUESTED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/stockx-scraper/stockx.py#L123) |

## target-scraper

2026-12-25 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51726739942/job/159906324052) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/target-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED` (HTTP_435)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/target-scraper/target.py#L59) |
| `test_search_scraping` | `PASS` |
| `test_availability_scraping` | [`TARGET_BLOCKED` (HTTP_435)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/target-scraper/target.py#L59) |
| `test_store_locations_sitemap` | `PASS` |
| `test_store_locations` | [`TARGET_BLOCKED` (HTTP_435)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/target-scraper/target.py#L59) |

## threads-scraper

2026-12-25 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51726739942/job/159906324179) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/threads-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_thread_scraping` | `PASS` |
| `test_user_scraping` | `PASS` |

## ticketmaster-scraper

2026-12-25 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51726739942/job/159906324392) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/ticketmaster-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_artist_scraping` | `PASS` |
| `test_discovery_scraping` | `PASS` |

## tiktok-scraper

2026-12-25 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51726739942/job/159906324369) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/tiktok-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_comment_scraping` | `PASS` |
| `test_post_scraping` | `PASS` |
| `test_profile_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |
| `test_channel_scraping` | [`ACTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/tiktok-scraper/tiktok.py#L260) → [`ACTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/tiktok-scraper/tiktok.py#L260) |

## tripadvisor-scraper

2026-12-25 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51726739942/job/159906324411) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/tripadvisor-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_hotel_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/tripadvisor-scraper/tripadvisor.py#L282) |
| `test_location_data_scraping` | [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/tripadvisor-scraper/test.py#L82) → [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/tripadvisor-scraper/test.py#L82) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/tripadvisor-scraper/tripadvisor.py#L167) |

## trustpilot-scraper

2026-12-25 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51726739942/job/159906324610) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/trustpilot-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_company_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/trustpilot-scraper/trustpilot.py#L50) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/trustpilot-scraper/trustpilot.py#L63) |
| `test_review_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/trustpilot-scraper/trustpilot.py#L89) |

## twitter-scraper

2026-12-25 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51726739942/job/159906324554) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/twitter-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_tweet_scraping` | `PASS` |
| `test_user_scraping` | `PASS` |

## vestiairecollective-scraper

2026-12-25 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51726739942/job/159906324547) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/vestiairecollective-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`EXCEPTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/vestiairecollective-scraper/vestiairecollective.py#L129) → [`VALUE_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/vestiairecollective-scraper/vestiairecollective.py#L44) |
| `test_search_scraping` | [`VALUE_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/vestiairecollective-scraper/vestiairecollective.py#L44) → [`VALUE_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/vestiairecollective-scraper/vestiairecollective.py#L44) |

## walmart-scraper

2026-12-25 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51726739942/job/159906324799) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/walmart-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |

## wellfound-scraper

2026-12-25 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51726739942/job/159906325134) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/wellfound-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_company_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |

## yellowpages-scraper

2026-12-25 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51726739942/job/159906325978) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/yellowpages-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_page_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/yellowpages-scraper/yellowpages.py#L136) |
| `test_search_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/yellowpages-scraper/yellowpages.py#L123) |

## yelp-scraper

2026-12-25 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51726739942/job/159906326077) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/yelp-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_review_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/yelp-scraper/yelp.py#L84) |
| `test_page_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/yelp-scraper/yelp.py#L84) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/yelp-scraper/yelp.py#L84) |

## youtube-scraper

2026-12-25 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51726739942/job/159906326261) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/youtube-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_video_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/youtube-scraper/youtube.py#L165) |
| `test_comment_scraping` | `PASS` |
| `test_channel_scraping` | [`ACTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/youtube-scraper/youtube.py#L381) → [`ACTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/youtube-scraper/youtube.py#L381) |
| `test_channel_videos_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |
| `test_shorts_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/youtube-scraper/youtube.py#L165) |
| `test_transcript_scraping` | [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/youtube-scraper/test.py#L306) → [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/youtube-scraper/youtube.py#L165) |

## zillow-scraper

2026-12-25 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51726739942/job/159906326425) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/zillow-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | [`ERR_PROXY_AUTH_REQUESTED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/zillow-scraper/zillow.py#L55) |
| `test_property_scraping` | `PASS` |

## zoominfo-scraper

2026-12-25 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51726739942/job/159906326409) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/zoominfo-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_company_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/zoominfo-scraper/zoominfo.py#L73) |
| `test_directory_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/zoominfo-scraper/zoominfo.py#L109) |
| `test_faq_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/zoominfo-scraper/zoominfo.py#L137) |

## zoopla-scraper

2026-12-25 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51726739942/job/159906326499) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/zoopla-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | `PASS` |
| `test_properties_scraping` | `PASS` |

## zoro-scraper

2026-12-25 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51726739942/job/159906326565) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/zoro-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/zoro-scraper/zoro.py#L439) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/4dac1a88e11a867b3754125b001a87cf9e9fd3a5/zoro-scraper/zoro.py#L439) |
