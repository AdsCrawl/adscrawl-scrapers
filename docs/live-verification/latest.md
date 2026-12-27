# Live scraper checks

**103/215 tests passed** across 80 site suites.

Each site shows its most recent full suite. Dates are UTC. DHL is excluded. The last attempt determines each test result. CDP_UNAVAILABLE means a required temporary browser session could not be created. NO_RESULT means no result was recorded.

30 failed · 29 partial · 21 passed

## Results by final attempt

| Result | Tests |
| --- | ---: |
| `PASS` | 103 |
| `TARGET_BLOCKED` | 76 |
| `ASSERTION` | 8 |
| `ERR_PROXY_AUTH_REQUESTED` | 8 |
| `TARGET_RATE_LIMIT` | 6 |
| `ACTION_FAILED` | 5 |
| `VALUE_ERROR` | 2 |
| `DATA_MISSING` | 2 |
| `EXCEPTION` | 1 |
| `BROWSER_ERROR` | 1 |
| `API_ERROR` | 1 |
| `HTTP_ERROR` | 1 |
| `TYPE_ERROR` | 1 |

`TARGET_BLOCKED` indicates a site refusal or verification page. `TARGET_RATE_LIMIT` records a target HTTP 429. Older reports use `RATE_LIMIT` for both API and target throttling. A successful CDP probe only confirms browser availability.

## airbnb-scraper

2026-12-27 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52056921393/job/160960996243) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/201de37fb41631e219aab05b744e79eb9cd8fcf2/airbnb-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | `PASS` |
| `test_property_scraping` | [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/airbnb-scraper/test.py#L29) → [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/airbnb-scraper/test.py#L29) |

## airfrance-scraper

2026-12-27 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52056921393/job/160960996190) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/201de37fb41631e219aab05b744e79eb9cd8fcf2/airfrance-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_flights` | [`EXCEPTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/airfrance-scraper/airfrance.py#L297) → [`EXCEPTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/airfrance-scraper/airfrance.py#L297) |

## aliexpress-scraper

2026-12-27 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52056921393/job/160960996206) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/201de37fb41631e219aab05b744e79eb9cd8fcf2/aliexpress-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |
| `test_review_scraping` | [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/aliexpress-scraper/test.py#L136) → [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/aliexpress-scraper/test.py#L136) |
| `test_category_scraping` | [`ERR_PROXY_AUTH_REQUESTED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/aliexpress-scraper/aliexpress.py#L296) |

## allegro-scraper

2026-12-27 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52056921393/job/160960996234) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/201de37fb41631e219aab05b744e79eb9cd8fcf2/allegro-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/allegro-scraper/allegro.py#L196) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/allegro-scraper/allegro.py#L196) |

## amazon-scraper

2026-12-27 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52056921393/job/160960996210) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/201de37fb41631e219aab05b744e79eb9cd8fcf2/amazon-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/amazon-scraper/test.py#L34) → [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/amazon-scraper/test.py#L34) |
| `test_search_scraping` | `PASS` |
| `test_review_scraping` | [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/amazon-scraper/test.py#L112) → [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/amazon-scraper/test.py#L112) |

## app-store-scraper

2026-12-27 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52056921393/job/160960996209) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/201de37fb41631e219aab05b744e79eb9cd8fcf2/app-store-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_app_scraping` | `PASS` |
| `test_reviews_scraping` | `PASS` |

## autoscout24-scraper

2026-12-27 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52056921393/job/160960996412) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/201de37fb41631e219aab05b744e79eb9cd8fcf2/autoscout24-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_listings_scraping` | `PASS` |
| `test_car_details_scraping` | `PASS` |

## bestbuy-scraper

2026-12-27 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52056921393/job/160960996227) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/201de37fb41631e219aab05b744e79eb9cd8fcf2/bestbuy-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | `PASS` |
| `test_sitemap_scraping` | `PASS` |
| `test_review_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |

## bing-scraper

2026-12-27 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52056921393/job/160960996313) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/201de37fb41631e219aab05b744e79eb9cd8fcf2/bing-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_serp_scraping` | [`BROWSER_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/bing-scraper/bing.py#L111) → [`BROWSER_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/bing-scraper/bing.py#L111) → [`BROWSER_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/bing-scraper/bing.py#L111) |
| `test_keyword_scraping` | `PASS` |

## bookingcom-scraper

2026-12-27 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52056921393/job/160960996214) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/201de37fb41631e219aab05b744e79eb9cd8fcf2/bookingcom-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | [`ACTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/bookingcom-scraper/bookingcom.py#L81) → [`ACTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/bookingcom-scraper/bookingcom.py#L81) |
| `test_hotel_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/bookingcom-scraper/bookingcom.py#L574) |
| `test_hotel_reviews_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/bookingcom-scraper/bookingcom.py#L713) |

## capterra-scraper

2026-12-27 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52056921393/job/160960996229) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/201de37fb41631e219aab05b744e79eb9cd8fcf2/capterra-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_category_scraping` | `PASS` |
| `test_review_scraping` | [`ERR_PROXY_AUTH_REQUESTED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/capterra-scraper/capterra.py#L295) |

## chatgpt-scraper

2026-12-27 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52056921393/job/160960996216) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/201de37fb41631e219aab05b744e79eb9cd8fcf2/chatgpt-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_conversation` | `PASS` |

## crunchbase-scraper

2026-12-27 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52056921393/job/160960996280) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/201de37fb41631e219aab05b744e79eb9cd8fcf2/crunchbase-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_company_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/crunchbase-scraper/crunchbase.py#L65) |
| `test_person_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/crunchbase-scraper/crunchbase.py#L72) |

## digikey-scraper

2026-12-27 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52056921393/job/160960996238) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/201de37fb41631e219aab05b744e79eb9cd8fcf2/digikey-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/digikey-scraper/digikey.py#L276) |
| `test_category_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/digikey-scraper/digikey.py#L292) |
| `test_search_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/digikey-scraper/digikey.py#L378) |

## domaincom-scraper

2026-12-27 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52056921393/job/160960996332) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/201de37fb41631e219aab05b744e79eb9cd8fcf2/domaincom-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_properties_scraping` | [`DATA_MISSING`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/domaincom-scraper/domaincom.py#L48) → [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/domaincom-scraper/domaincom.py#L151) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/domaincom-scraper/domaincom.py#L163) |

## ebay-scraper

2026-12-27 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52056921393/job/160960996260) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/201de37fb41631e219aab05b744e79eb9cd8fcf2/ebay-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | `PASS` |
| `test_product_variants_scraping` | `PASS` |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/ebay-scraper/ebay.py#L119) |

## emirates-scraper

2026-12-27 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52056921393/job/160960996236) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/201de37fb41631e219aab05b744e79eb9cd8fcf2/emirates-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_flights` | `PASS` |

## etsy-scraper

2026-12-27 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52056921393/job/160960996286) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/201de37fb41631e219aab05b744e79eb9cd8fcf2/etsy-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/etsy-scraper/etsy.py#L88) |
| `test_shop_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/etsy-scraper/etsy.py#L88) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/etsy-scraper/etsy.py#L88) |

## expedia-scraper

2026-12-27 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52056921393/job/160960996308) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/201de37fb41631e219aab05b744e79eb9cd8fcf2/expedia-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_hotel_search` | `PASS` |
| `test_scrape_flight_search` | [`TARGET_RATE_LIMIT` (HTTP_429)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/expedia-scraper/expedia.py#L304) |

## facebook-scraper

2026-12-27 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52056921393/job/160960996272) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/201de37fb41631e219aab05b744e79eb9cd8fcf2/facebook-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_page_scraping` | `PASS` |
| `test_marketplace_scraping` | `PASS` |
| `test_events_scraping` | `PASS` |
| `test_group_posts_scraping` | `PASS` |

## fashionphile-scraper

2026-12-27 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52056921393/job/160960996314) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/201de37fb41631e219aab05b744e79eb9cd8fcf2/fashionphile-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |

## g2-scraper

2026-12-27 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52056921393/job/160960996300) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/201de37fb41631e219aab05b744e79eb9cd8fcf2/g2-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_review_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/g2-scraper/g2.py#L223) |
| `test_search_scraping` | `PASS` |
| `test_alternative_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/g2-scraper/g2.py#L316) |

## glassdoor-scraper

2026-12-27 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52056921393/job/160960998275) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/201de37fb41631e219aab05b744e79eb9cd8fcf2/glassdoor-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_find_companies` | `PASS` |
| `test_job_scraping` | `PASS` |
| `test_salary_scraping` | [`ERR_PROXY_AUTH_REQUESTED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/glassdoor-scraper/glassdoor.py#L288) |
| `test_review_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/glassdoor-scraper/glassdoor.py#L146) |

## goat-scraper

2026-12-27 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52056921393/job/160960998233) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/201de37fb41631e219aab05b744e79eb9cd8fcf2/goat-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |

## goibibo-scraper

2026-12-27 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52056921393/job/160960998284) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/201de37fb41631e219aab05b744e79eb9cd8fcf2/goibibo-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_hotel_search_scraping` | `PASS` |
| `test_flight_search_scraping` | `PASS` |

## goodreads-scraper

2026-12-27 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52056921393/job/160960998241) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/201de37fb41631e219aab05b744e79eb9cd8fcf2/goodreads-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_book_scraping` | `PASS` |
| `test_review_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |
| `test_list_scraping` | `PASS` |

## google-flights-scraper

2026-12-27 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52056921393/job/160960998295) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/201de37fb41631e219aab05b744e79eb9cd8fcf2/google-flights-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_flights` | [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/google-flights-scraper/test.py#L83) → `PASS` |
| `test_scrape_price_insights` | [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/google-flights-scraper/test.py#L94) → [`ACTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/google-flights-scraper/google_flights.py#L423) |

## google-jobs-scraper

2026-12-27 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52056921393/job/160960998404) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/201de37fb41631e219aab05b744e79eb9cd8fcf2/google-jobs-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/google-jobs-scraper/google_jobs.py#L176) |

## google-play-scraper

2026-12-27 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52056921393/job/160960998410) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/201de37fb41631e219aab05b744e79eb9cd8fcf2/google-play-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_app_scraping` | `PASS` |
| `test_reviews_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |

## google-scraper

2026-12-27 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52056921393/job/160960998391) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/201de37fb41631e219aab05b744e79eb9cd8fcf2/google-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_serp_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/google-scraper/google.py#L185) |
| `test_keyword_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/google-scraper/google.py#L185) |
| `test_place_url_scraping` | `PASS` |
| `test_place_scraping` | [`ACTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/google-scraper/google.py#L90) → [`ACTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/google-scraper/google.py#L90) |
| `test_ai_mode_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/google-scraper/google.py#L185) |

## homegate-scraper

2026-12-27 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52056921393/job/160960998448) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/201de37fb41631e219aab05b744e79eb9cd8fcf2/homegate-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_properties_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/homegate-scraper/homegate.py#L81) |
| `test_search_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/homegate-scraper/homegate.py#L81) |

## idealista-scraper

2026-12-27 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52056921393/job/160960998415) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/201de37fb41631e219aab05b744e79eb9cd8fcf2/idealista-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_idealista_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/idealista-scraper/idealista.py#L172) |
| `test_provinces_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |

## idealo-scraper

2026-12-27 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52056921393/job/160960999717) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/201de37fb41631e219aab05b744e79eb9cd8fcf2/idealo-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`ERR_PROXY_AUTH_REQUESTED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/idealo-scraper/idealo.py#L55) |
| `test_search_scraping` | `PASS` |
| `test_manufacturer_scraping` | `PASS` |
| `test_price_history_scraping` | [`API_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/idealo-scraper/idealo.py#L55) → [`API_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/idealo-scraper/idealo.py#L55) |

## imdb-scraper

2026-12-27 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52056921393/job/160960999853) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/201de37fb41631e219aab05b744e79eb9cd8fcf2/imdb-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_title_scraping` | `PASS` |
| `test_review_scraping` | [`TIMEOUT`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/imdb-scraper/imdb.py#L193) → `PASS` |
| `test_search_scraping` | `PASS` |
| `test_chart_scraping` | `PASS` |
| `test_person_scraping` | `PASS` |

## immobilienscout24-scraper

2026-12-27 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52056921393/job/160960999879) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/201de37fb41631e219aab05b744e79eb9cd8fcf2/immobilienscout24-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_properties_scraping` | [`TARGET_BLOCKED` (HTTP_401)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/immobilienscout24-scraper/immobilienscout24.py#L161) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_401)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/immobilienscout24-scraper/immobilienscout24.py#L161) |

## immoscout24-scraper

2026-12-27 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52056921393/job/160961000045) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/201de37fb41631e219aab05b744e79eb9cd8fcf2/immoscout24-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_properties_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/immoscout24-scraper/immoscout24.py#L98) |
| `test_search_scraping` | [`ERR_PROXY_AUTH_REQUESTED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/immoscout24-scraper/immoscout24.py#L98) |

## immowelt-scraper

2026-12-27 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52056921393/job/160961000028) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/201de37fb41631e219aab05b744e79eb9cd8fcf2/immowelt-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_properties_scraping` | `PASS` |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/immowelt-scraper/immowelt.py#L132) |

## imovelweb-scraper

2026-12-27 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52056921393/job/160960999992) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/201de37fb41631e219aab05b744e79eb9cd8fcf2/imovelweb-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | `PASS` |
| `test_property_scraping` | `PASS` |

## indeed-scraper

2026-12-27 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52056921393/job/160961000043) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/201de37fb41631e219aab05b744e79eb9cd8fcf2/indeed-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_401)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/indeed-scraper/indeed.py#L54) |
| `test_job_scraping` | [`TARGET_BLOCKED` (HTTP_401)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/indeed-scraper/indeed.py#L114) |

## instagram-scraper

2026-12-27 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52056921393/job/160961000037) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/201de37fb41631e219aab05b744e79eb9cd8fcf2/instagram-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_user_scraping` | `PASS` |
| `test_post_scraping` | `PASS` |
| `test_user_post_scraping` | [`TARGET_BLOCKED` (HTTP_401)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/instagram-scraper/instagram.py#L276) |
| `test_post_comments_scraping` | [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/instagram-scraper/test.py#L122) → `PASS` |

## kayak-scraper

2026-12-27 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52056921393/job/160961000039) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/201de37fb41631e219aab05b744e79eb9cd8fcf2/kayak-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_roundtrip` | [`ERR_TUNNEL_CONNECTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/kayak-scraper/kayak.py#L151) → `PASS` |

## leboncoin-scraper

2026-12-27 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52056921393/job/160961000093) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/201de37fb41631e219aab05b744e79eb9cd8fcf2/leboncoin-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | `PASS` |
| `test_ad_scraping` | [`ERR_TUNNEL_CONNECTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/leboncoin-scraper/leboncoin.py#L61) → [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/leboncoin-scraper/leboncoin.py#L61) |

## linkedin-scraper

2026-12-27 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52056921393/job/160961001133) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/201de37fb41631e219aab05b744e79eb9cd8fcf2/linkedin-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_profile_scraping` | [`ERR_TUNNEL_CONNECTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/linkedin-scraper/linkedin.py#L93) → [`HTTP_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/linkedin-scraper/linkedin.py#L93) |
| `test_company_scraping` | `PASS` |
| `test_job_search_scraping` | [`TARGET_RATE_LIMIT` (HTTP_429)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/linkedin-scraper/linkedin.py#L61) |
| `test_job_page_scraping` | `PASS` |
| `test_article_scraping` | `PASS` |

## loopnet-scraper

2026-12-27 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52056921393/job/160961001271) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/201de37fb41631e219aab05b744e79eb9cd8fcf2/loopnet-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_listing_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/loopnet-scraper/loopnet.py#L141) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/loopnet-scraper/loopnet.py#L201) |

## lowes-scraper

2026-12-27 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52056921393/job/160961001485) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/201de37fb41631e219aab05b744e79eb9cd8fcf2/lowes-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/lowes-scraper/lowes.py#L133) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/lowes-scraper/lowes.py#L190) |
| `test_store_locations_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/lowes-scraper/lowes.py#L257) |

## maersk-scraper

2026-12-27 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52056921393/job/160961001644) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/201de37fb41631e219aab05b744e79eb9cd8fcf2/maersk-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_tracking` | [`VALUE_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/maersk-scraper/maersk.py#L191) → [`VALUE_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/maersk-scraper/maersk.py#L191) |
| `test_scrape_schedule_search` | `PASS` |

## marriott-scraper

2026-12-27 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52056921393/job/160961001653) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/201de37fb41631e219aab05b744e79eb9cd8fcf2/marriott-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/marriott-scraper/marriott.py#L274) |
| `test_hotel_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/marriott-scraper/marriott.py#L157) |

## mouser-scraper

2026-12-27 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52056921393/job/160961001679) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/201de37fb41631e219aab05b744e79eb9cd8fcf2/mouser-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/mouser-scraper/mouser.py#L241) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/mouser-scraper/mouser.py#L241) |

## naver-scraper

2026-12-27 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52056921393/job/160961001707) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/201de37fb41631e219aab05b744e79eb9cd8fcf2/naver-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_web_search_scraping` | `PASS` |
| `test_image_search_scraping` | `PASS` |
| `test_blog_post_scraping` | `PASS` |
| `test_news_article_scraping` | `PASS` |

## nordstorm-scraper

2026-12-27 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52056921393/job/160961001675) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/201de37fb41631e219aab05b744e79eb9cd8fcf2/nordstorm-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`DATA_MISSING`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/nordstorm-scraper/nordstorm.py#L104) → [`DATA_MISSING`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/nordstorm-scraper/nordstorm.py#L104) |
| `test_search_scraping` | [`DATA_MISSING`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/nordstorm-scraper/nordstorm.py#L104) → [`DATA_MISSING`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/nordstorm-scraper/nordstorm.py#L104) |

## perplexity-scraper

2026-12-27 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52056921393/job/160961001682) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/201de37fb41631e219aab05b744e79eb9cd8fcf2/perplexity-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_answer` | [`VALUE_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/perplexity-scraper/perplexity.py#L200) → [`VALUE_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/perplexity-scraper/perplexity.py#L200) |

## pinterest-scraper

2026-12-27 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52056921393/job/160961001797) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/201de37fb41631e219aab05b744e79eb9cd8fcf2/pinterest-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | `PASS` |
| `test_board_scraping` | `PASS` |
| `test_profile_scraping` | `PASS` |
| `test_pin_scraping` | `PASS` |
| `test_download_images` | [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/pinterest-scraper/test.py#L125) → [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/pinterest-scraper/test.py#L125) |

## realestatecom-scraper

2026-12-27 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52056921393/job/160961002551) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/201de37fb41631e219aab05b744e79eb9cd8fcf2/realestatecom-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_properties_scraping` | [`TARGET_RATE_LIMIT` (HTTP_429)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/realestatecom-scraper/realestate.py#L108) |
| `test_search_scraping` | [`TARGET_RATE_LIMIT` (HTTP_429)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/realestatecom-scraper/realestate.py#L108) |

## realtorcom-scraper

2026-12-27 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52056921393/job/160961002778) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/201de37fb41631e219aab05b744e79eb9cd8fcf2/realtorcom-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_property_scraping` | [`TARGET_RATE_LIMIT` (HTTP_429)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/realtorcom-scraper/realtorcom.py#L93) |
| `test_search_scraping` | [`TARGET_RATE_LIMIT` (HTTP_429)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/realtorcom-scraper/realtorcom.py#L249) |
| `test_feed_scraping` | `PASS` |

## reddit-scraper

2026-12-27 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52056921393/job/160961002921) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/201de37fb41631e219aab05b744e79eb9cd8fcf2/reddit-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_subreddit_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/reddit-scraper/reddit.py#L182) |
| `test_post_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/reddit-scraper/reddit.py#L281) |
| `test_user_post_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/reddit-scraper/reddit.py#L94) |
| `test_user_comment_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/reddit-scraper/reddit.py#L94) |

## redfin-scraper

2026-12-27 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52056921393/job/160961003049) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/201de37fb41631e219aab05b744e79eb9cd8fcf2/redfin-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_properties_for_sale_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/redfin-scraper/redfin.py#L253) |
| `test_properties_for_rent_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |

## rightmove-scraper

2026-12-27 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52056921393/job/160961003185) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/201de37fb41631e219aab05b744e79eb9cd8fcf2/rightmove-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | `PASS` |
| `test_properties_scraping` | `PASS` |

## rs-online-scraper

2026-12-27 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52056921393/job/160961003255) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/201de37fb41631e219aab05b744e79eb9cd8fcf2/rs-online-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/rs-online-scraper/rs_online.py#L214) |
| `test_category_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/rs-online-scraper/rs_online.py#L229) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/rs-online-scraper/rs_online.py#L256) |

## seloger-scraper

2026-12-27 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52056921393/job/160961003239) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/201de37fb41631e219aab05b744e79eb9cd8fcf2/seloger-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/seloger-scraper/seloger.py#L151) |
| `test_property_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/seloger-scraper/seloger.py#L180) |

## shopify-scraper

2026-12-27 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52056921393/job/160961003178) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/201de37fb41631e219aab05b744e79eb9cd8fcf2/shopify-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_preflight_scraping` | [`ERR_PROXY_AUTH_REQUESTED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/shopify-scraper/shopify.py#L180) |
| `test_catalog_scraping` | `PASS` |
| `test_collection_scraping` | `PASS` |
| `test_product_page_scraping` | `PASS` |
| `test_product_urls_scraping` | `PASS` |

## similarweb-scraper

2026-12-27 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52056921393/job/160961003163) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/201de37fb41631e219aab05b744e79eb9cd8fcf2/similarweb-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_website_scraping` | `PASS` |
| `test_website_compare_scraping` | `PASS` |
| `test_trend_scraping` | `PASS` |
| `test_sitemap_scraping` | `PASS` |

## skyscanner-scraper

2026-12-27 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52056921393/job/160961003245) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/201de37fb41631e219aab05b744e79eb9cd8fcf2/skyscanner-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_flights_oneway` | [`TIMEOUT`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/skyscanner-scraper/skyscanner.py#L239) → [`ERR_PROXY_AUTH_REQUESTED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/skyscanner-scraper/skyscanner.py#L239) |

## stockx-scraper

2026-12-27 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52056921393/job/160961003861) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/201de37fb41631e219aab05b744e79eb9cd8fcf2/stockx-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/stockx-scraper/stockx.py#L71) |
| `test_search_scraping` | `PASS` |

## target-scraper

2026-12-27 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52056921393/job/160961005130) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/201de37fb41631e219aab05b744e79eb9cd8fcf2/target-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED` (HTTP_435)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/target-scraper/target.py#L59) |
| `test_search_scraping` | `PASS` |
| `test_availability_scraping` | [`TARGET_BLOCKED` (HTTP_435)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/target-scraper/target.py#L59) |
| `test_store_locations_sitemap` | `PASS` |
| `test_store_locations` | [`TARGET_BLOCKED` (HTTP_435)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/target-scraper/target.py#L59) |

## threads-scraper

2026-12-27 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52056921393/job/160961005244) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/201de37fb41631e219aab05b744e79eb9cd8fcf2/threads-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_thread_scraping` | `PASS` |
| `test_user_scraping` | `PASS` |

## ticketmaster-scraper

2026-12-27 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52056921393/job/160961005250) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/201de37fb41631e219aab05b744e79eb9cd8fcf2/ticketmaster-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_artist_scraping` | `PASS` |
| `test_discovery_scraping` | `PASS` |

## tiktok-scraper

2026-12-27 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52056921393/job/160961005230) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/201de37fb41631e219aab05b744e79eb9cd8fcf2/tiktok-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_comment_scraping` | `PASS` |
| `test_post_scraping` | `PASS` |
| `test_profile_scraping` | `PASS` |
| `test_search_scraping` | [`TIMEOUT`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/tiktok-scraper/tiktok.py#L205) → `PASS` |
| `test_channel_scraping` | [`ACTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/tiktok-scraper/tiktok.py#L260) → [`ACTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/tiktok-scraper/tiktok.py#L260) |

## tripadvisor-scraper

2026-12-27 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52056921393/job/160961005240) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/201de37fb41631e219aab05b744e79eb9cd8fcf2/tripadvisor-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_hotel_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/tripadvisor-scraper/tripadvisor.py#L282) |
| `test_location_data_scraping` | [`ACTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/tripadvisor-scraper/tripadvisor.py#L72) → [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/tripadvisor-scraper/test.py#L82) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/tripadvisor-scraper/tripadvisor.py#L167) |

## trustpilot-scraper

2026-12-27 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52056921393/job/160961005251) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/201de37fb41631e219aab05b744e79eb9cd8fcf2/trustpilot-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_company_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/trustpilot-scraper/trustpilot.py#L50) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/trustpilot-scraper/trustpilot.py#L63) |
| `test_review_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/trustpilot-scraper/trustpilot.py#L89) |

## twitter-scraper

2026-12-27 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52056921393/job/160961005333) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/201de37fb41631e219aab05b744e79eb9cd8fcf2/twitter-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_tweet_scraping` | [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/twitter-scraper/test.py#L40) → [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/twitter-scraper/test.py#L40) |
| `test_user_scraping` | [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/twitter-scraper/test.py#L49) → [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/twitter-scraper/test.py#L49) |

## vestiairecollective-scraper

2026-12-27 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52056921393/job/160961005224) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/201de37fb41631e219aab05b744e79eb9cd8fcf2/vestiairecollective-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/vestiairecollective-scraper/vestiairecollective.py#L88) |
| `test_search_scraping` | `PASS` |

## walmart-scraper

2026-12-27 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52056921393/job/160961005284) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/201de37fb41631e219aab05b744e79eb9cd8fcf2/walmart-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | `PASS` |
| `test_search_scraping` | [`TYPE_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/walmart-scraper/walmart.py#L66) → [`TYPE_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/walmart-scraper/walmart.py#L66) |

## wellfound-scraper

2026-12-27 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52056921393/job/160961005487) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/201de37fb41631e219aab05b744e79eb9cd8fcf2/wellfound-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_company_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |

## yellowpages-scraper

2026-12-27 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52056921393/job/160961006681) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/201de37fb41631e219aab05b744e79eb9cd8fcf2/yellowpages-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_page_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/yellowpages-scraper/yellowpages.py#L136) |
| `test_search_scraping` | `PASS` |

## yelp-scraper

2026-12-27 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52056921393/job/160961006806) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/201de37fb41631e219aab05b744e79eb9cd8fcf2/yelp-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_review_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/yelp-scraper/yelp.py#L84) |
| `test_page_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/yelp-scraper/yelp.py#L84) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/yelp-scraper/yelp.py#L84) |

## youtube-scraper

2026-12-27 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52056921393/job/160961006841) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/201de37fb41631e219aab05b744e79eb9cd8fcf2/youtube-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_video_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/youtube-scraper/youtube.py#L165) |
| `test_comment_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/youtube-scraper/youtube.py#L165) |
| `test_channel_scraping` | [`ACTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/youtube-scraper/youtube.py#L381) → [`ACTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/youtube-scraper/youtube.py#L381) |
| `test_channel_videos_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |
| `test_shorts_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/youtube-scraper/youtube.py#L165) |
| `test_transcript_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/youtube-scraper/youtube.py#L165) |

## zillow-scraper

2026-12-27 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52056921393/job/160961006867) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/201de37fb41631e219aab05b744e79eb9cd8fcf2/zillow-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | `PASS` |
| `test_property_scraping` | `PASS` |

## zoominfo-scraper

2026-12-27 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52056921393/job/160961006784) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/201de37fb41631e219aab05b744e79eb9cd8fcf2/zoominfo-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_company_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/zoominfo-scraper/zoominfo.py#L73) |
| `test_directory_scraping` | [`ERR_PROXY_AUTH_REQUESTED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/zoominfo-scraper/zoominfo.py#L109) |
| `test_faq_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/zoominfo-scraper/zoominfo.py#L137) |

## zoopla-scraper

2026-12-27 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52056921393/job/160961006789) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/201de37fb41631e219aab05b744e79eb9cd8fcf2/zoopla-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/zoopla-scraper/zoopla.py#L218) |
| `test_properties_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/zoopla-scraper/zoopla.py#L154) |

## zoro-scraper

2026-12-27 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52056921393/job/160961006800) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/201de37fb41631e219aab05b744e79eb9cd8fcf2/zoro-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/zoro-scraper/zoro.py#L439) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/201de37fb41631e219aab05b744e79eb9cd8fcf2/zoro-scraper/zoro.py#L439) |
