# Live scraper checks

**108/215 tests passed** across 80 site suites.

Each site shows its most recent full suite. Dates are UTC. DHL is excluded. The last attempt determines each test result. CDP_UNAVAILABLE means a required temporary browser session could not be created. NO_RESULT means no result was recorded.

30 failed · 27 partial · 23 passed

## Results by final attempt

| Result | Tests |
| --- | ---: |
| `PASS` | 108 |
| `TARGET_BLOCKED` | 76 |
| `ASSERTION` | 8 |
| `TARGET_RATE_LIMIT` | 7 |
| `ERR_PROXY_AUTH_REQUESTED` | 6 |
| `ACTION_FAILED` | 3 |
| `DATA_MISSING` | 2 |
| `BROWSER_ERROR` | 1 |
| `EXCEPTION` | 1 |
| `API_ERROR` | 1 |
| `VALUE_ERROR` | 1 |
| `TIMEOUT` | 1 |

`TARGET_BLOCKED` indicates a site refusal or verification page. `TARGET_RATE_LIMIT` records a target HTTP 429. Older reports use `RATE_LIMIT` for both API and target throttling. A successful CDP probe only confirms browser availability.

## airbnb-scraper

2026-12-29 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52460772809/job/162289150767) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2f592719cc67691d05f184a461cb28b9fba8c070/airbnb-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | `PASS` |
| `test_property_scraping` | [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/airbnb-scraper/test.py#L29) → [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/airbnb-scraper/test.py#L29) |

## airfrance-scraper

2026-12-29 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52460772809/job/162289150790) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2f592719cc67691d05f184a461cb28b9fba8c070/airfrance-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_flights` | [`EXCEPTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/airfrance-scraper/airfrance.py#L297) → `PASS` |

## aliexpress-scraper

2026-12-29 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52460772809/job/162289150744) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2f592719cc67691d05f184a461cb28b9fba8c070/aliexpress-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |
| `test_review_scraping` | [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/aliexpress-scraper/test.py#L136) → [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/aliexpress-scraper/test.py#L136) |
| `test_category_scraping` | `PASS` |

## allegro-scraper

2026-12-29 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52460772809/job/162289150663) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2f592719cc67691d05f184a461cb28b9fba8c070/allegro-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/allegro-scraper/allegro.py#L196) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/allegro-scraper/allegro.py#L196) |

## amazon-scraper

2026-12-29 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52460772809/job/162289150743) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2f592719cc67691d05f184a461cb28b9fba8c070/amazon-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`VALUE_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/amazon-scraper/amazon.py#L1075) → [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/amazon-scraper/test.py#L34) |
| `test_search_scraping` | `PASS` |
| `test_review_scraping` | [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/amazon-scraper/test.py#L112) → [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/amazon-scraper/test.py#L112) |

## app-store-scraper

2026-12-29 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52460772809/job/162289150779) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2f592719cc67691d05f184a461cb28b9fba8c070/app-store-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_app_scraping` | `PASS` |
| `test_reviews_scraping` | [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/app-store-scraper/test.py#L56) → [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/app-store-scraper/test.py#L56) |

## autoscout24-scraper

2026-12-29 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52460772809/job/162289150701) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2f592719cc67691d05f184a461cb28b9fba8c070/autoscout24-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_listings_scraping` | `PASS` |
| `test_car_details_scraping` | [`ERR_PROXY_AUTH_REQUESTED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/autoscout24-scraper/autoscout24.py#L171) |

## bestbuy-scraper

2026-12-29 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52460772809/job/162289150874) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2f592719cc67691d05f184a461cb28b9fba8c070/bestbuy-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`ERR_PROXY_AUTH_REQUESTED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/bestbuy-scraper/bestbuy.py#L390) |
| `test_sitemap_scraping` | `PASS` |
| `test_review_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |

## bing-scraper

2026-12-29 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52460772809/job/162289150762) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2f592719cc67691d05f184a461cb28b9fba8c070/bing-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_serp_scraping` | [`BROWSER_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/bing-scraper/bing.py#L111) → [`BROWSER_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/bing-scraper/bing.py#L111) → [`BROWSER_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/bing-scraper/bing.py#L111) |
| `test_keyword_scraping` | `PASS` |

## bookingcom-scraper

2026-12-29 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52460772809/job/162289150753) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2f592719cc67691d05f184a461cb28b9fba8c070/bookingcom-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | [`ACTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/bookingcom-scraper/bookingcom.py#L81) → `PASS` |
| `test_hotel_scraping` | `PASS` |
| `test_hotel_reviews_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/bookingcom-scraper/bookingcom.py#L713) |

## capterra-scraper

2026-12-29 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52460772809/job/162289150850) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2f592719cc67691d05f184a461cb28b9fba8c070/capterra-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_category_scraping` | `PASS` |
| `test_review_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/capterra-scraper/capterra.py#L295) |

## chatgpt-scraper

2026-12-29 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52460772809/job/162289150764) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2f592719cc67691d05f184a461cb28b9fba8c070/chatgpt-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_conversation` | `PASS` |

## crunchbase-scraper

2026-12-29 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52460772809/job/162289150857) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2f592719cc67691d05f184a461cb28b9fba8c070/crunchbase-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_company_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/crunchbase-scraper/crunchbase.py#L65) |
| `test_person_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/crunchbase-scraper/crunchbase.py#L72) |

## digikey-scraper

2026-12-29 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52460772809/job/162289150867) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2f592719cc67691d05f184a461cb28b9fba8c070/digikey-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/digikey-scraper/digikey.py#L276) |
| `test_category_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/digikey-scraper/digikey.py#L292) |
| `test_search_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/digikey-scraper/digikey.py#L378) |

## domaincom-scraper

2026-12-29 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52460772809/job/162289150840) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2f592719cc67691d05f184a461cb28b9fba8c070/domaincom-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_properties_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/domaincom-scraper/domaincom.py#L151) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/domaincom-scraper/domaincom.py#L163) |

## ebay-scraper

2026-12-29 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52460772809/job/162289151209) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2f592719cc67691d05f184a461cb28b9fba8c070/ebay-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | `PASS` |
| `test_product_variants_scraping` | `PASS` |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/ebay-scraper/ebay.py#L119) |

## emirates-scraper

2026-12-29 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52460772809/job/162289150823) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2f592719cc67691d05f184a461cb28b9fba8c070/emirates-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_flights` | [`ERR_PROXY_AUTH_REQUESTED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/emirates-scraper/emirates.py#L375) |

## etsy-scraper

2026-12-29 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52460772809/job/162289150820) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2f592719cc67691d05f184a461cb28b9fba8c070/etsy-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/etsy-scraper/etsy.py#L88) |
| `test_shop_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/etsy-scraper/etsy.py#L88) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/etsy-scraper/etsy.py#L88) |

## expedia-scraper

2026-12-29 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52460772809/job/162289150862) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2f592719cc67691d05f184a461cb28b9fba8c070/expedia-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_hotel_search` | [`TARGET_RATE_LIMIT` (HTTP_429)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/expedia-scraper/expedia.py#L257) |
| `test_scrape_flight_search` | [`TARGET_RATE_LIMIT` (HTTP_429)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/expedia-scraper/expedia.py#L304) |

## facebook-scraper

2026-12-29 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52460772809/job/162289150892) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2f592719cc67691d05f184a461cb28b9fba8c070/facebook-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_page_scraping` | `PASS` |
| `test_marketplace_scraping` | `PASS` |
| `test_events_scraping` | `PASS` |
| `test_group_posts_scraping` | `PASS` |

## fashionphile-scraper

2026-12-29 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52460772809/job/162289150955) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2f592719cc67691d05f184a461cb28b9fba8c070/fashionphile-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |

## g2-scraper

2026-12-29 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52460772809/job/162289150896) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2f592719cc67691d05f184a461cb28b9fba8c070/g2-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_review_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/g2-scraper/g2.py#L223) |
| `test_search_scraping` | `PASS` |
| `test_alternative_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/g2-scraper/g2.py#L316) |

## glassdoor-scraper

2026-12-29 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52460772809/job/162289153870) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2f592719cc67691d05f184a461cb28b9fba8c070/glassdoor-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_find_companies` | `PASS` |
| `test_job_scraping` | `PASS` |
| `test_salary_scraping` | `PASS` |
| `test_review_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/glassdoor-scraper/glassdoor.py#L146) |

## goat-scraper

2026-12-29 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52460772809/job/162289153699) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2f592719cc67691d05f184a461cb28b9fba8c070/goat-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |

## goibibo-scraper

2026-12-29 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52460772809/job/162289153744) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2f592719cc67691d05f184a461cb28b9fba8c070/goibibo-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_hotel_search_scraping` | `PASS` |
| `test_flight_search_scraping` | [`EXCEPTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/goibibo-scraper/goibibo.py#L699) → [`EXCEPTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/goibibo-scraper/goibibo.py#L699) |

## goodreads-scraper

2026-12-29 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52460772809/job/162289153715) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2f592719cc67691d05f184a461cb28b9fba8c070/goodreads-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_book_scraping` | `PASS` |
| `test_review_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |
| `test_list_scraping` | `PASS` |

## google-flights-scraper

2026-12-29 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52460772809/job/162289154099) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2f592719cc67691d05f184a461cb28b9fba8c070/google-flights-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_flights` | `PASS` |
| `test_scrape_price_insights` | [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/google-flights-scraper/test.py#L96) → [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/google-flights-scraper/test.py#L96) |

## google-jobs-scraper

2026-12-29 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52460772809/job/162289154151) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2f592719cc67691d05f184a461cb28b9fba8c070/google-jobs-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/google-jobs-scraper/google_jobs.py#L176) |

## google-play-scraper

2026-12-29 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52460772809/job/162289153949) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2f592719cc67691d05f184a461cb28b9fba8c070/google-play-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_app_scraping` | `PASS` |
| `test_reviews_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |

## google-scraper

2026-12-29 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52460772809/job/162289153982) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2f592719cc67691d05f184a461cb28b9fba8c070/google-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_serp_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/google-scraper/google.py#L185) |
| `test_keyword_scraping` | `PASS` |
| `test_place_url_scraping` | `PASS` |
| `test_place_scraping` | [`TIMEOUT`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/google-scraper/google.py#L90) → [`ACTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/google-scraper/google.py#L90) |
| `test_ai_mode_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/google-scraper/google.py#L185) |

## homegate-scraper

2026-12-29 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52460772809/job/162289153994) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2f592719cc67691d05f184a461cb28b9fba8c070/homegate-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_properties_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/homegate-scraper/homegate.py#L81) |
| `test_search_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/homegate-scraper/homegate.py#L81) |

## idealista-scraper

2026-12-29 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52460772809/job/162289154107) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2f592719cc67691d05f184a461cb28b9fba8c070/idealista-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_idealista_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/idealista-scraper/test.py#L95) |
| `test_provinces_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/idealista-scraper/idealista.py#L114) |
| `test_search_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/idealista-scraper/idealista.py#L188) |

## idealo-scraper

2026-12-29 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52460772809/job/162289155867) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2f592719cc67691d05f184a461cb28b9fba8c070/idealo-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`ERR_PROXY_AUTH_REQUESTED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/idealo-scraper/idealo.py#L55) |
| `test_search_scraping` | `PASS` |
| `test_manufacturer_scraping` | [`ERR_TUNNEL_CONNECTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/idealo-scraper/idealo.py#L55) → `PASS` |
| `test_price_history_scraping` | [`API_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/idealo-scraper/idealo.py#L55) → [`API_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/idealo-scraper/idealo.py#L55) |

## imdb-scraper

2026-12-29 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52460772809/job/162289156053) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2f592719cc67691d05f184a461cb28b9fba8c070/imdb-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_title_scraping` | `PASS` |
| `test_review_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |
| `test_chart_scraping` | `PASS` |
| `test_person_scraping` | `PASS` |

## immobilienscout24-scraper

2026-12-29 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52460772809/job/162289156089) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2f592719cc67691d05f184a461cb28b9fba8c070/immobilienscout24-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_properties_scraping` | [`TARGET_BLOCKED` (HTTP_401)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/immobilienscout24-scraper/immobilienscout24.py#L161) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_401)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/immobilienscout24-scraper/immobilienscout24.py#L161) |

## immoscout24-scraper

2026-12-29 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52460772809/job/162289156007) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2f592719cc67691d05f184a461cb28b9fba8c070/immoscout24-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_properties_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/immoscout24-scraper/immoscout24.py#L98) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/immoscout24-scraper/immoscout24.py#L98) |

## immowelt-scraper

2026-12-29 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52460772809/job/162289156209) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2f592719cc67691d05f184a461cb28b9fba8c070/immowelt-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_properties_scraping` | `PASS` |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/immowelt-scraper/immowelt.py#L132) |

## imovelweb-scraper

2026-12-29 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52460772809/job/162289156357) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2f592719cc67691d05f184a461cb28b9fba8c070/imovelweb-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | `PASS` |
| `test_property_scraping` | `PASS` |

## indeed-scraper

2026-12-29 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52460772809/job/162289156232) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2f592719cc67691d05f184a461cb28b9fba8c070/indeed-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_401)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/indeed-scraper/indeed.py#L54) |
| `test_job_scraping` | [`TARGET_BLOCKED` (HTTP_401)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/indeed-scraper/indeed.py#L114) |

## instagram-scraper

2026-12-29 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52460772809/job/162289156207) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2f592719cc67691d05f184a461cb28b9fba8c070/instagram-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_user_scraping` | `PASS` |
| `test_post_scraping` | `PASS` |
| `test_user_post_scraping` | [`TARGET_BLOCKED` (HTTP_401)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/instagram-scraper/instagram.py#L276) |
| `test_post_comments_scraping` | `PASS` |

## kayak-scraper

2026-12-29 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52460772809/job/162289156422) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2f592719cc67691d05f184a461cb28b9fba8c070/kayak-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_roundtrip` | `PASS` |

## leboncoin-scraper

2026-12-29 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52460772809/job/162289156407) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2f592719cc67691d05f184a461cb28b9fba8c070/leboncoin-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | `PASS` |
| `test_ad_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/leboncoin-scraper/leboncoin.py#L91) |

## linkedin-scraper

2026-12-29 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52460772809/job/162289158056) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2f592719cc67691d05f184a461cb28b9fba8c070/linkedin-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_profile_scraping` | `PASS` |
| `test_company_scraping` | `PASS` |
| `test_job_search_scraping` | `PASS` |
| `test_job_page_scraping` | `PASS` |
| `test_article_scraping` | `PASS` |

## loopnet-scraper

2026-12-29 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52460772809/job/162289158225) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2f592719cc67691d05f184a461cb28b9fba8c070/loopnet-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_listing_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/loopnet-scraper/loopnet.py#L141) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/loopnet-scraper/loopnet.py#L201) |

## lowes-scraper

2026-12-29 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52460772809/job/162289158229) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2f592719cc67691d05f184a461cb28b9fba8c070/lowes-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/lowes-scraper/lowes.py#L133) |
| `test_search_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/lowes-scraper/lowes.py#L190) |
| `test_store_locations_scraping` | [`TARGET_RATE_LIMIT` (HTTP_429)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/lowes-scraper/lowes.py#L257) |

## maersk-scraper

2026-12-29 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52460772809/job/162289158504) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2f592719cc67691d05f184a461cb28b9fba8c070/maersk-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_tracking` | [`TIMEOUT`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/maersk-scraper/maersk.py#L303) → `PASS` |
| `test_scrape_schedule_search` | `PASS` |

## marriott-scraper

2026-12-29 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52460772809/job/162289158546) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2f592719cc67691d05f184a461cb28b9fba8c070/marriott-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/marriott-scraper/marriott.py#L274) |
| `test_hotel_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/marriott-scraper/marriott.py#L157) |

## mouser-scraper

2026-12-29 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52460772809/job/162289158510) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2f592719cc67691d05f184a461cb28b9fba8c070/mouser-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/mouser-scraper/mouser.py#L241) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/mouser-scraper/mouser.py#L241) |

## naver-scraper

2026-12-29 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52460772809/job/162289158535) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2f592719cc67691d05f184a461cb28b9fba8c070/naver-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_web_search_scraping` | `PASS` |
| `test_image_search_scraping` | `PASS` |
| `test_blog_post_scraping` | `PASS` |
| `test_news_article_scraping` | `PASS` |

## nordstorm-scraper

2026-12-29 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52460772809/job/162289158808) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2f592719cc67691d05f184a461cb28b9fba8c070/nordstorm-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`DATA_MISSING`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/nordstorm-scraper/nordstorm.py#L104) → [`DATA_MISSING`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/nordstorm-scraper/nordstorm.py#L104) |
| `test_search_scraping` | [`DATA_MISSING`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/nordstorm-scraper/nordstorm.py#L104) → [`DATA_MISSING`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/nordstorm-scraper/nordstorm.py#L104) |

## perplexity-scraper

2026-12-29 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52460772809/job/162289158835) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2f592719cc67691d05f184a461cb28b9fba8c070/perplexity-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_answer` | [`VALUE_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/perplexity-scraper/perplexity.py#L200) → [`VALUE_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/perplexity-scraper/perplexity.py#L200) |

## pinterest-scraper

2026-12-29 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52460772809/job/162289158965) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2f592719cc67691d05f184a461cb28b9fba8c070/pinterest-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | `PASS` |
| `test_board_scraping` | `PASS` |
| `test_profile_scraping` | `PASS` |
| `test_pin_scraping` | `PASS` |
| `test_download_images` | [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/pinterest-scraper/test.py#L125) → [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/pinterest-scraper/test.py#L125) |

## realestatecom-scraper

2026-12-29 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52460772809/job/162289160453) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2f592719cc67691d05f184a461cb28b9fba8c070/realestatecom-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_properties_scraping` | [`TARGET_RATE_LIMIT` (HTTP_429)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/realestatecom-scraper/realestate.py#L108) |
| `test_search_scraping` | [`TARGET_RATE_LIMIT` (HTTP_429)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/realestatecom-scraper/realestate.py#L108) |

## realtorcom-scraper

2026-12-29 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52460772809/job/162289160611) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2f592719cc67691d05f184a461cb28b9fba8c070/realtorcom-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_property_scraping` | [`TARGET_RATE_LIMIT` (HTTP_429)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/realtorcom-scraper/realtorcom.py#L93) |
| `test_search_scraping` | [`TARGET_RATE_LIMIT` (HTTP_429)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/realtorcom-scraper/realtorcom.py#L249) |
| `test_feed_scraping` | `PASS` |

## reddit-scraper

2026-12-29 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52460772809/job/162289160568) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2f592719cc67691d05f184a461cb28b9fba8c070/reddit-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_subreddit_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/reddit-scraper/reddit.py#L182) |
| `test_post_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/reddit-scraper/reddit.py#L281) |
| `test_user_post_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/reddit-scraper/reddit.py#L94) |
| `test_user_comment_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/reddit-scraper/reddit.py#L94) |

## redfin-scraper

2026-12-29 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52460772809/job/162289160872) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2f592719cc67691d05f184a461cb28b9fba8c070/redfin-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_properties_for_sale_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/redfin-scraper/redfin.py#L253) |
| `test_properties_for_rent_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |

## rightmove-scraper

2026-12-29 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52460772809/job/162289160987) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2f592719cc67691d05f184a461cb28b9fba8c070/rightmove-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | `PASS` |
| `test_properties_scraping` | [`ERR_TUNNEL_CONNECTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/rightmove-scraper/rightmove.py#L174) → `PASS` |

## rs-online-scraper

2026-12-29 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52460772809/job/162289160992) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2f592719cc67691d05f184a461cb28b9fba8c070/rs-online-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/rs-online-scraper/rs_online.py#L214) |
| `test_category_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/rs-online-scraper/rs_online.py#L229) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/rs-online-scraper/rs_online.py#L256) |

## seloger-scraper

2026-12-29 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52460772809/job/162289160944) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2f592719cc67691d05f184a461cb28b9fba8c070/seloger-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/seloger-scraper/seloger.py#L151) |
| `test_property_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/seloger-scraper/seloger.py#L180) |

## shopify-scraper

2026-12-29 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52460772809/job/162289161103) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2f592719cc67691d05f184a461cb28b9fba8c070/shopify-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_preflight_scraping` | `PASS` |
| `test_catalog_scraping` | `PASS` |
| `test_collection_scraping` | `PASS` |
| `test_product_page_scraping` | `PASS` |
| `test_product_urls_scraping` | `PASS` |

## similarweb-scraper

2026-12-29 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52460772809/job/162289161375) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2f592719cc67691d05f184a461cb28b9fba8c070/similarweb-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_website_scraping` | `PASS` |
| `test_website_compare_scraping` | `PASS` |
| `test_trend_scraping` | `PASS` |
| `test_sitemap_scraping` | `PASS` |

## skyscanner-scraper

2026-12-29 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52460772809/job/162289161354) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2f592719cc67691d05f184a461cb28b9fba8c070/skyscanner-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_flights_oneway` | [`ERR_PROXY_AUTH_REQUESTED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/skyscanner-scraper/skyscanner.py#L239) |

## stockx-scraper

2026-12-29 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52460772809/job/162289162576) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2f592719cc67691d05f184a461cb28b9fba8c070/stockx-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/stockx-scraper/stockx.py#L71) |
| `test_search_scraping` | `PASS` |

## target-scraper

2026-12-29 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52460772809/job/162289162956) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2f592719cc67691d05f184a461cb28b9fba8c070/target-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED` (HTTP_435)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/target-scraper/target.py#L59) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_435)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/target-scraper/target.py#L59) |
| `test_availability_scraping` | [`TARGET_BLOCKED` (HTTP_435)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/target-scraper/target.py#L59) |
| `test_store_locations_sitemap` | `PASS` |
| `test_store_locations` | [`TARGET_BLOCKED` (HTTP_435)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/target-scraper/target.py#L59) |

## threads-scraper

2026-12-29 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52460772809/job/162289162831) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2f592719cc67691d05f184a461cb28b9fba8c070/threads-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_thread_scraping` | `PASS` |
| `test_user_scraping` | `PASS` |

## ticketmaster-scraper

2026-12-29 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52460772809/job/162289163138) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2f592719cc67691d05f184a461cb28b9fba8c070/ticketmaster-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_artist_scraping` | `PASS` |
| `test_discovery_scraping` | `PASS` |

## tiktok-scraper

2026-12-29 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52460772809/job/162289163113) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2f592719cc67691d05f184a461cb28b9fba8c070/tiktok-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_comment_scraping` | `PASS` |
| `test_post_scraping` | `PASS` |
| `test_profile_scraping` | `PASS` |
| `test_search_scraping` | [`TIMEOUT`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/tiktok-scraper/tiktok.py#L205) → [`TIMEOUT`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/tiktok-scraper/tiktok.py#L205) → [`TIMEOUT`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/tiktok-scraper/tiktok.py#L205) |
| `test_channel_scraping` | [`ACTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/tiktok-scraper/tiktok.py#L260) → [`ACTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/tiktok-scraper/tiktok.py#L260) |

## tripadvisor-scraper

2026-12-29 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52460772809/job/162289163323) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2f592719cc67691d05f184a461cb28b9fba8c070/tripadvisor-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_hotel_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/tripadvisor-scraper/tripadvisor.py#L282) |
| `test_location_data_scraping` | [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/tripadvisor-scraper/test.py#L82) → [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/tripadvisor-scraper/test.py#L82) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/tripadvisor-scraper/tripadvisor.py#L167) |

## trustpilot-scraper

2026-12-29 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52460772809/job/162289163297) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2f592719cc67691d05f184a461cb28b9fba8c070/trustpilot-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_company_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/trustpilot-scraper/trustpilot.py#L50) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/trustpilot-scraper/trustpilot.py#L63) |
| `test_review_scraping` | [`ERR_PROXY_AUTH_REQUESTED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/trustpilot-scraper/trustpilot.py#L89) |

## twitter-scraper

2026-12-29 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52460772809/job/162289163282) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2f592719cc67691d05f184a461cb28b9fba8c070/twitter-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_tweet_scraping` | `PASS` |
| `test_user_scraping` | `PASS` |

## vestiairecollective-scraper

2026-12-29 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52460772809/job/162289163619) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2f592719cc67691d05f184a461cb28b9fba8c070/vestiairecollective-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/vestiairecollective-scraper/vestiairecollective.py#L88) |
| `test_search_scraping` | `PASS` |

## walmart-scraper

2026-12-29 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52460772809/job/162289163702) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2f592719cc67691d05f184a461cb28b9fba8c070/walmart-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |

## wellfound-scraper

2026-12-29 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52460772809/job/162289164875) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2f592719cc67691d05f184a461cb28b9fba8c070/wellfound-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_company_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |

## yellowpages-scraper

2026-12-29 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52460772809/job/162289165054) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2f592719cc67691d05f184a461cb28b9fba8c070/yellowpages-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_page_scraping` | `PASS` |
| `test_search_scraping` | [`SERVER_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/yellowpages-scraper/yellowpages.py#L100) → `PASS` |

## yelp-scraper

2026-12-29 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52460772809/job/162289165189) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2f592719cc67691d05f184a461cb28b9fba8c070/yelp-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_review_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/yelp-scraper/yelp.py#L84) |
| `test_page_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/yelp-scraper/yelp.py#L84) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/yelp-scraper/yelp.py#L84) |

## youtube-scraper

2026-12-29 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52460772809/job/162289165285) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2f592719cc67691d05f184a461cb28b9fba8c070/youtube-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_video_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/youtube-scraper/youtube.py#L165) |
| `test_comment_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/youtube-scraper/youtube.py#L165) |
| `test_channel_scraping` | [`ACTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/youtube-scraper/youtube.py#L381) → [`ACTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/youtube-scraper/youtube.py#L381) |
| `test_channel_videos_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |
| `test_shorts_scraping` | `PASS` |
| `test_transcript_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/youtube-scraper/youtube.py#L165) |

## zillow-scraper

2026-12-29 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52460772809/job/162289165294) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2f592719cc67691d05f184a461cb28b9fba8c070/zillow-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | `PASS` |
| `test_property_scraping` | `PASS` |

## zoominfo-scraper

2026-12-29 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52460772809/job/162289165544) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2f592719cc67691d05f184a461cb28b9fba8c070/zoominfo-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_company_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/zoominfo-scraper/zoominfo.py#L73) |
| `test_directory_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/zoominfo-scraper/zoominfo.py#L109) |
| `test_faq_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/zoominfo-scraper/zoominfo.py#L137) |

## zoopla-scraper

2026-12-29 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52460772809/job/162289165515) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2f592719cc67691d05f184a461cb28b9fba8c070/zoopla-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/zoopla-scraper/zoopla.py#L218) |
| `test_properties_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/zoopla-scraper/zoopla.py#L154) |

## zoro-scraper

2026-12-29 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52460772809/job/162289165641) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2f592719cc67691d05f184a461cb28b9fba8c070/zoro-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/zoro-scraper/zoro.py#L439) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2f592719cc67691d05f184a461cb28b9fba8c070/zoro-scraper/zoro.py#L439) |
