# Live scraper checks

**101/215 tests passed** across 80 site suites.

Each site shows its most recent full suite. Dates are UTC. DHL is excluded. The last attempt determines each test result. CDP_UNAVAILABLE means a required temporary browser session could not be created. NO_RESULT means no result was recorded.

32 failed · 24 partial · 24 passed

## Results by final attempt

| Result | Tests |
| --- | ---: |
| `PASS` | 101 |
| `TARGET_BLOCKED` | 79 |
| `ERR_PROXY_AUTH_REQUESTED` | 10 |
| `ASSERTION` | 6 |
| `TARGET_RATE_LIMIT` | 6 |
| `ACTION_FAILED` | 4 |
| `DATA_MISSING` | 3 |
| `EXCEPTION` | 2 |
| `API_ERROR` | 1 |
| `VALUE_ERROR` | 1 |
| `TIMEOUT` | 1 |
| `ERR_TUNNEL_CONNECTION_FAILED` | 1 |

`TARGET_BLOCKED` indicates a site refusal or verification page. `TARGET_RATE_LIMIT` records a target HTTP 429. Older reports use `RATE_LIMIT` for both API and target throttling. A successful CDP probe only confirms browser availability.

## airbnb-scraper

2026-12-28 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52227548445/job/161507816271) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/e1e317bedfa70694e00db07cd27091c3808b3691/airbnb-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | `PASS` |
| `test_property_scraping` | [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/airbnb-scraper/test.py#L29) → [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/airbnb-scraper/test.py#L29) |

## airfrance-scraper

2026-12-28 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52227548445/job/161507816330) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/e1e317bedfa70694e00db07cd27091c3808b3691/airfrance-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_flights` | [`EXCEPTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/airfrance-scraper/airfrance.py#L297) → [`EXCEPTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/airfrance-scraper/airfrance.py#L297) |

## aliexpress-scraper

2026-12-28 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52227548445/job/161507816216) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/e1e317bedfa70694e00db07cd27091c3808b3691/aliexpress-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`ERR_PROXY_AUTH_REQUESTED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/aliexpress-scraper/aliexpress.py#L198) |
| `test_search_scraping` | [`ERR_PROXY_AUTH_REQUESTED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/aliexpress-scraper/aliexpress.py#L78) |
| `test_review_scraping` | [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/aliexpress-scraper/test.py#L136) → [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/aliexpress-scraper/test.py#L136) |
| `test_category_scraping` | `PASS` |

## allegro-scraper

2026-12-28 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52227548445/job/161507816217) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/e1e317bedfa70694e00db07cd27091c3808b3691/allegro-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/allegro-scraper/allegro.py#L196) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/allegro-scraper/allegro.py#L196) |

## amazon-scraper

2026-12-28 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52227548445/job/161507816182) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/e1e317bedfa70694e00db07cd27091c3808b3691/amazon-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/amazon-scraper/test.py#L34) → [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/amazon-scraper/test.py#L34) |
| `test_search_scraping` | `PASS` |
| `test_review_scraping` | [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/amazon-scraper/test.py#L112) → [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/amazon-scraper/test.py#L112) |

## app-store-scraper

2026-12-28 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52227548445/job/161507816199) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/e1e317bedfa70694e00db07cd27091c3808b3691/app-store-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_app_scraping` | `PASS` |
| `test_reviews_scraping` | `PASS` |

## autoscout24-scraper

2026-12-28 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52227548445/job/161507816230) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/e1e317bedfa70694e00db07cd27091c3808b3691/autoscout24-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_listings_scraping` | `PASS` |
| `test_car_details_scraping` | [`ERR_PROXY_AUTH_REQUESTED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/autoscout24-scraper/autoscout24.py#L171) |

## bestbuy-scraper

2026-12-28 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52227548445/job/161507816221) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/e1e317bedfa70694e00db07cd27091c3808b3691/bestbuy-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | `PASS` |
| `test_sitemap_scraping` | `PASS` |
| `test_review_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |

## bing-scraper

2026-12-28 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52227548445/job/161507816319) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/e1e317bedfa70694e00db07cd27091c3808b3691/bing-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_serp_scraping` | `PASS` |
| `test_keyword_scraping` | `PASS` |

## bookingcom-scraper

2026-12-28 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52227548445/job/161507816284) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/e1e317bedfa70694e00db07cd27091c3808b3691/bookingcom-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | `PASS` |
| `test_hotel_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/bookingcom-scraper/bookingcom.py#L574) |
| `test_hotel_reviews_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/bookingcom-scraper/bookingcom.py#L713) |

## capterra-scraper

2026-12-28 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52227548445/job/161507816244) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/e1e317bedfa70694e00db07cd27091c3808b3691/capterra-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_category_scraping` | `PASS` |
| `test_review_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/capterra-scraper/capterra.py#L295) |

## chatgpt-scraper

2026-12-28 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52227548445/job/161507816283) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/e1e317bedfa70694e00db07cd27091c3808b3691/chatgpt-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_conversation` | `PASS` |

## crunchbase-scraper

2026-12-28 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52227548445/job/161507816450) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/e1e317bedfa70694e00db07cd27091c3808b3691/crunchbase-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_company_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/crunchbase-scraper/crunchbase.py#L65) |
| `test_person_scraping` | [`ERR_TUNNEL_CONNECTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/crunchbase-scraper/crunchbase.py#L72) → [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/crunchbase-scraper/crunchbase.py#L72) |

## digikey-scraper

2026-12-28 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52227548445/job/161507816360) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/e1e317bedfa70694e00db07cd27091c3808b3691/digikey-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/digikey-scraper/digikey.py#L276) |
| `test_category_scraping` | [`ERR_PROXY_AUTH_REQUESTED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/digikey-scraper/digikey.py#L292) |
| `test_search_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/digikey-scraper/digikey.py#L378) |

## domaincom-scraper

2026-12-28 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52227548445/job/161507816374) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/e1e317bedfa70694e00db07cd27091c3808b3691/domaincom-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_properties_scraping` | [`DATA_MISSING`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/domaincom-scraper/domaincom.py#L48) → [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/domaincom-scraper/domaincom.py#L151) |
| `test_search_scraping` | [`DATA_MISSING`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/domaincom-scraper/domaincom.py#L38) → [`DATA_MISSING`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/domaincom-scraper/domaincom.py#L38) |

## ebay-scraper

2026-12-28 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52227548445/job/161507816420) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/e1e317bedfa70694e00db07cd27091c3808b3691/ebay-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/ebay-scraper/ebay.py#L119) |
| `test_product_variants_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/ebay-scraper/ebay.py#L119) |
| `test_search_scraping` | `TIMEOUT` → [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/ebay-scraper/ebay.py#L119) |

## emirates-scraper

2026-12-28 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52227548445/job/161507816399) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/e1e317bedfa70694e00db07cd27091c3808b3691/emirates-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_flights` | `PASS` |

## etsy-scraper

2026-12-28 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52227548445/job/161507816349) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/e1e317bedfa70694e00db07cd27091c3808b3691/etsy-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/etsy-scraper/etsy.py#L88) |
| `test_shop_scraping` | [`BROWSER_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/etsy-scraper/etsy.py#L78) → [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/etsy-scraper/etsy.py#L88) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/etsy-scraper/etsy.py#L88) |

## expedia-scraper

2026-12-28 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52227548445/job/161507816317) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/e1e317bedfa70694e00db07cd27091c3808b3691/expedia-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_hotel_search` | [`TARGET_RATE_LIMIT` (HTTP_429)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/expedia-scraper/expedia.py#L257) |
| `test_scrape_flight_search` | [`TARGET_RATE_LIMIT` (HTTP_429)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/expedia-scraper/expedia.py#L304) |

## facebook-scraper

2026-12-28 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52227548445/job/161507816408) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/e1e317bedfa70694e00db07cd27091c3808b3691/facebook-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_page_scraping` | `PASS` |
| `test_marketplace_scraping` | `PASS` |
| `test_events_scraping` | `PASS` |
| `test_group_posts_scraping` | `PASS` |

## fashionphile-scraper

2026-12-28 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52227548445/job/161507816369) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/e1e317bedfa70694e00db07cd27091c3808b3691/fashionphile-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |

## g2-scraper

2026-12-28 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52227548445/job/161507816571) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/e1e317bedfa70694e00db07cd27091c3808b3691/g2-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_review_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/g2-scraper/g2.py#L223) |
| `test_search_scraping` | `PASS` |
| `test_alternative_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/g2-scraper/g2.py#L316) |

## glassdoor-scraper

2026-12-28 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52227548445/job/161507818380) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/e1e317bedfa70694e00db07cd27091c3808b3691/glassdoor-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_find_companies` | `PASS` |
| `test_job_scraping` | `PASS` |
| `test_salary_scraping` | `PASS` |
| `test_review_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/glassdoor-scraper/glassdoor.py#L146) |

## goat-scraper

2026-12-28 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52227548445/job/161507818442) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/e1e317bedfa70694e00db07cd27091c3808b3691/goat-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`ERR_PROXY_AUTH_REQUESTED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/goat-scraper/goat.py#L41) |
| `test_search_scraping` | `PASS` |

## goibibo-scraper

2026-12-28 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52227548445/job/161507818493) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/e1e317bedfa70694e00db07cd27091c3808b3691/goibibo-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_hotel_search_scraping` | `PASS` |
| `test_flight_search_scraping` | [`EXCEPTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/goibibo-scraper/goibibo.py#L699) → [`EXCEPTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/goibibo-scraper/goibibo.py#L699) |

## goodreads-scraper

2026-12-28 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52227548445/job/161507818976) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/e1e317bedfa70694e00db07cd27091c3808b3691/goodreads-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_book_scraping` | `PASS` |
| `test_review_scraping` | [`SERVER_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/goodreads-scraper/goodreads.py#L37) → [`SERVER_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/goodreads-scraper/goodreads.py#L37) → `PASS` |
| `test_search_scraping` | `PASS` |
| `test_list_scraping` | `PASS` |

## google-flights-scraper

2026-12-28 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52227548445/job/161507818747) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/e1e317bedfa70694e00db07cd27091c3808b3691/google-flights-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_flights` | [`ERR_TUNNEL_CONNECTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/google-flights-scraper/google_flights.py#L401) → [`ACTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/google-flights-scraper/google_flights.py#L401) |
| `test_scrape_price_insights` | `PASS` |

## google-jobs-scraper

2026-12-28 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52227548445/job/161507818735) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/e1e317bedfa70694e00db07cd27091c3808b3691/google-jobs-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/google-jobs-scraper/google_jobs.py#L176) |

## google-play-scraper

2026-12-28 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52227548445/job/161507818713) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/e1e317bedfa70694e00db07cd27091c3808b3691/google-play-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_app_scraping` | `PASS` |
| `test_reviews_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |

## google-scraper

2026-12-28 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52227548445/job/161507818853) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/e1e317bedfa70694e00db07cd27091c3808b3691/google-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_serp_scraping` | [`SELECTOR_NOT_FOUND`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/google-scraper/google.py#L371) → [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/google-scraper/google.py#L185) |
| `test_keyword_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/google-scraper/google.py#L185) |
| `test_place_url_scraping` | `PASS` |
| `test_place_scraping` | [`ACTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/google-scraper/google.py#L90) → [`ACTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/google-scraper/google.py#L90) |
| `test_ai_mode_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/google-scraper/google.py#L185) |

## homegate-scraper

2026-12-28 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52227548445/job/161507818691) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/e1e317bedfa70694e00db07cd27091c3808b3691/homegate-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_properties_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/homegate-scraper/homegate.py#L81) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/homegate-scraper/homegate.py#L81) |

## idealista-scraper

2026-12-28 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52227548445/job/161507818817) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/e1e317bedfa70694e00db07cd27091c3808b3691/idealista-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_idealista_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/idealista-scraper/test.py#L95) |
| `test_provinces_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/idealista-scraper/idealista.py#L114) |
| `test_search_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/idealista-scraper/idealista.py#L264) |

## idealo-scraper

2026-12-28 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52227548445/job/161507820164) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/e1e317bedfa70694e00db07cd27091c3808b3691/idealo-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |
| `test_manufacturer_scraping` | [`ERR_PROXY_AUTH_REQUESTED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/idealo-scraper/idealo.py#L55) |
| `test_price_history_scraping` | [`API_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/idealo-scraper/idealo.py#L55) → [`API_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/idealo-scraper/idealo.py#L55) |

## imdb-scraper

2026-12-28 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52227548445/job/161507820353) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/e1e317bedfa70694e00db07cd27091c3808b3691/imdb-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_title_scraping` | `PASS` |
| `test_review_scraping` | `PASS` |
| `test_search_scraping` | [`ERR_PROXY_AUTH_REQUESTED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/imdb-scraper/imdb.py#L228) |
| `test_chart_scraping` | `PASS` |
| `test_person_scraping` | `PASS` |

## immobilienscout24-scraper

2026-12-28 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52227548445/job/161507820389) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/e1e317bedfa70694e00db07cd27091c3808b3691/immobilienscout24-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_properties_scraping` | [`TARGET_BLOCKED` (HTTP_401)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/immobilienscout24-scraper/immobilienscout24.py#L161) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_401)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/immobilienscout24-scraper/immobilienscout24.py#L161) |

## immoscout24-scraper

2026-12-28 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52227548445/job/161507820369) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/e1e317bedfa70694e00db07cd27091c3808b3691/immoscout24-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_properties_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/immoscout24-scraper/immoscout24.py#L98) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/immoscout24-scraper/immoscout24.py#L98) |

## immowelt-scraper

2026-12-28 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52227548445/job/161507820625) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/e1e317bedfa70694e00db07cd27091c3808b3691/immowelt-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_properties_scraping` | `PASS` |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/immowelt-scraper/immowelt.py#L132) |

## imovelweb-scraper

2026-12-28 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52227548445/job/161507820600) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/e1e317bedfa70694e00db07cd27091c3808b3691/imovelweb-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | `PASS` |
| `test_property_scraping` | `PASS` |

## indeed-scraper

2026-12-28 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52227548445/job/161507820572) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/e1e317bedfa70694e00db07cd27091c3808b3691/indeed-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_401)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/indeed-scraper/indeed.py#L54) |
| `test_job_scraping` | [`TARGET_BLOCKED` (HTTP_401)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/indeed-scraper/indeed.py#L114) |

## instagram-scraper

2026-12-28 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52227548445/job/161507820720) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/e1e317bedfa70694e00db07cd27091c3808b3691/instagram-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_user_scraping` | `PASS` |
| `test_post_scraping` | `PASS` |
| `test_user_post_scraping` | [`TARGET_BLOCKED` (HTTP_401)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/instagram-scraper/instagram.py#L276) |
| `test_post_comments_scraping` | `PASS` |

## kayak-scraper

2026-12-28 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52227548445/job/161507820736) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/e1e317bedfa70694e00db07cd27091c3808b3691/kayak-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_roundtrip` | `PASS` |

## leboncoin-scraper

2026-12-28 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52227548445/job/161507820871) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/e1e317bedfa70694e00db07cd27091c3808b3691/leboncoin-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | `PASS` |
| `test_ad_scraping` | `PASS` |

## linkedin-scraper

2026-12-28 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52227548445/job/161507821787) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/e1e317bedfa70694e00db07cd27091c3808b3691/linkedin-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_profile_scraping` | `PASS` |
| `test_company_scraping` | `PASS` |
| `test_job_search_scraping` | `PASS` |
| `test_job_page_scraping` | `PASS` |
| `test_article_scraping` | `PASS` |

## loopnet-scraper

2026-12-28 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52227548445/job/161507822095) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/e1e317bedfa70694e00db07cd27091c3808b3691/loopnet-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_listing_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/loopnet-scraper/loopnet.py#L141) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/loopnet-scraper/loopnet.py#L201) |

## lowes-scraper

2026-12-28 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52227548445/job/161507822162) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/e1e317bedfa70694e00db07cd27091c3808b3691/lowes-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/lowes-scraper/lowes.py#L133) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/lowes-scraper/lowes.py#L190) |
| `test_store_locations_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/lowes-scraper/lowes.py#L257) |

## maersk-scraper

2026-12-28 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52227548445/job/161507822435) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/e1e317bedfa70694e00db07cd27091c3808b3691/maersk-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_tracking` | `PASS` |
| `test_scrape_schedule_search` | [`TIMEOUT`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/maersk-scraper/maersk.py#L288) → `PASS` |

## marriott-scraper

2026-12-28 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52227548445/job/161507822421) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/e1e317bedfa70694e00db07cd27091c3808b3691/marriott-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/marriott-scraper/marriott.py#L274) |
| `test_hotel_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/marriott-scraper/marriott.py#L157) |

## mouser-scraper

2026-12-28 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52227548445/job/161507822414) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/e1e317bedfa70694e00db07cd27091c3808b3691/mouser-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/mouser-scraper/mouser.py#L241) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/mouser-scraper/mouser.py#L241) |

## naver-scraper

2026-12-28 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52227548445/job/161507822395) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/e1e317bedfa70694e00db07cd27091c3808b3691/naver-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_web_search_scraping` | `PASS` |
| `test_image_search_scraping` | `PASS` |
| `test_blog_post_scraping` | `PASS` |
| `test_news_article_scraping` | `PASS` |

## nordstorm-scraper

2026-12-28 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52227548445/job/161507822514) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/e1e317bedfa70694e00db07cd27091c3808b3691/nordstorm-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`DATA_MISSING`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/nordstorm-scraper/nordstorm.py#L104) → [`DATA_MISSING`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/nordstorm-scraper/nordstorm.py#L104) |
| `test_search_scraping` | [`DATA_MISSING`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/nordstorm-scraper/nordstorm.py#L104) → [`DATA_MISSING`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/nordstorm-scraper/nordstorm.py#L104) |

## perplexity-scraper

2026-12-28 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52227548445/job/161507822562) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/e1e317bedfa70694e00db07cd27091c3808b3691/perplexity-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_answer` | [`VALUE_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/perplexity-scraper/perplexity.py#L200) → [`VALUE_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/perplexity-scraper/perplexity.py#L200) |

## pinterest-scraper

2026-12-28 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52227548445/job/161507822836) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/e1e317bedfa70694e00db07cd27091c3808b3691/pinterest-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | `PASS` |
| `test_board_scraping` | [`ERR_PROXY_AUTH_REQUESTED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/pinterest-scraper/pinterest.py#L402) |
| `test_profile_scraping` | `PASS` |
| `test_pin_scraping` | `PASS` |
| `test_download_images` | [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/pinterest-scraper/test.py#L125) → [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/pinterest-scraper/test.py#L125) |

## realestatecom-scraper

2026-12-28 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52227548445/job/161507823598) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/e1e317bedfa70694e00db07cd27091c3808b3691/realestatecom-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_properties_scraping` | [`TARGET_RATE_LIMIT` (HTTP_429)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/realestatecom-scraper/realestate.py#L108) |
| `test_search_scraping` | [`API_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/realestatecom-scraper/realestate.py#L108) → [`ERR_TUNNEL_CONNECTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/realestatecom-scraper/realestate.py#L108) → [`TARGET_RATE_LIMIT` (HTTP_429)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/realestatecom-scraper/realestate.py#L108) |

## realtorcom-scraper

2026-12-28 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52227548445/job/161507823764) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/e1e317bedfa70694e00db07cd27091c3808b3691/realtorcom-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_property_scraping` | [`TARGET_RATE_LIMIT` (HTTP_429)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/realtorcom-scraper/realtorcom.py#L93) |
| `test_search_scraping` | [`TARGET_RATE_LIMIT` (HTTP_429)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/realtorcom-scraper/realtorcom.py#L249) |
| `test_feed_scraping` | `PASS` |

## reddit-scraper

2026-12-28 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52227548445/job/161507823897) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/e1e317bedfa70694e00db07cd27091c3808b3691/reddit-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_subreddit_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/reddit-scraper/reddit.py#L182) |
| `test_post_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/reddit-scraper/reddit.py#L281) |
| `test_user_post_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/reddit-scraper/reddit.py#L94) |
| `test_user_comment_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/reddit-scraper/reddit.py#L94) |

## redfin-scraper

2026-12-28 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52227548445/job/161507824194) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/e1e317bedfa70694e00db07cd27091c3808b3691/redfin-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_properties_for_sale_scraping` | `PASS` |
| `test_properties_for_rent_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |

## rightmove-scraper

2026-12-28 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52227548445/job/161507824135) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/e1e317bedfa70694e00db07cd27091c3808b3691/rightmove-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | `PASS` |
| `test_properties_scraping` | `PASS` |

## rs-online-scraper

2026-12-28 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52227548445/job/161507824168) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/e1e317bedfa70694e00db07cd27091c3808b3691/rs-online-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/rs-online-scraper/rs_online.py#L214) |
| `test_category_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/rs-online-scraper/rs_online.py#L229) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/rs-online-scraper/rs_online.py#L256) |

## seloger-scraper

2026-12-28 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52227548445/job/161507824139) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/e1e317bedfa70694e00db07cd27091c3808b3691/seloger-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/seloger-scraper/seloger.py#L151) |
| `test_property_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/seloger-scraper/seloger.py#L180) |

## shopify-scraper

2026-12-28 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52227548445/job/161507824277) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/e1e317bedfa70694e00db07cd27091c3808b3691/shopify-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_preflight_scraping` | `PASS` |
| `test_catalog_scraping` | `PASS` |
| `test_collection_scraping` | `PASS` |
| `test_product_page_scraping` | `PASS` |
| `test_product_urls_scraping` | `PASS` |

## similarweb-scraper

2026-12-28 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52227548445/job/161507824327) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/e1e317bedfa70694e00db07cd27091c3808b3691/similarweb-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_website_scraping` | `PASS` |
| `test_website_compare_scraping` | `PASS` |
| `test_trend_scraping` | `PASS` |
| `test_sitemap_scraping` | `PASS` |

## skyscanner-scraper

2026-12-28 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52227548445/job/161507824747) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/e1e317bedfa70694e00db07cd27091c3808b3691/skyscanner-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_flights_oneway` | [`TIMEOUT`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/skyscanner-scraper/skyscanner.py#L239) → [`TIMEOUT`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/skyscanner-scraper/skyscanner.py#L239) → [`TIMEOUT`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/skyscanner-scraper/skyscanner.py#L239) |

## stockx-scraper

2026-12-28 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52227548445/job/161507825217) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/e1e317bedfa70694e00db07cd27091c3808b3691/stockx-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/stockx-scraper/stockx.py#L71) |
| `test_search_scraping` | `PASS` |

## target-scraper

2026-12-28 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52227548445/job/161507825373) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/e1e317bedfa70694e00db07cd27091c3808b3691/target-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED` (HTTP_435)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/target-scraper/target.py#L59) |
| `test_search_scraping` | [`ERR_PROXY_AUTH_REQUESTED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/target-scraper/target.py#L412) |
| `test_availability_scraping` | [`TARGET_BLOCKED` (HTTP_435)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/target-scraper/target.py#L59) |
| `test_store_locations_sitemap` | `PASS` |
| `test_store_locations` | [`TIMEOUT`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/target-scraper/target.py#L308) → [`TARGET_BLOCKED` (HTTP_435)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/target-scraper/target.py#L59) |

## threads-scraper

2026-12-28 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52227548445/job/161507825565) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/e1e317bedfa70694e00db07cd27091c3808b3691/threads-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_thread_scraping` | `PASS` |
| `test_user_scraping` | `PASS` |

## ticketmaster-scraper

2026-12-28 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52227548445/job/161507825724) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/e1e317bedfa70694e00db07cd27091c3808b3691/ticketmaster-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_artist_scraping` | [`ERR_TUNNEL_CONNECTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/ticketmaster-scraper/ticketmaster.py#L202) → [`ERR_TUNNEL_CONNECTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/ticketmaster-scraper/ticketmaster.py#L202) → [`ERR_TUNNEL_CONNECTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/ticketmaster-scraper/ticketmaster.py#L202) |
| `test_discovery_scraping` | `PASS` |

## tiktok-scraper

2026-12-28 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52227548445/job/161507825882) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/e1e317bedfa70694e00db07cd27091c3808b3691/tiktok-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_comment_scraping` | `PASS` |
| `test_post_scraping` | `PASS` |
| `test_profile_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |
| `test_channel_scraping` | [`ACTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/tiktok-scraper/tiktok.py#L260) → [`ACTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/tiktok-scraper/tiktok.py#L260) |

## tripadvisor-scraper

2026-12-28 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52227548445/job/161507825885) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/e1e317bedfa70694e00db07cd27091c3808b3691/tripadvisor-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_hotel_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/tripadvisor-scraper/tripadvisor.py#L282) |
| `test_location_data_scraping` | [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/tripadvisor-scraper/test.py#L82) → [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/tripadvisor-scraper/test.py#L82) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/tripadvisor-scraper/tripadvisor.py#L167) |

## trustpilot-scraper

2026-12-28 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52227548445/job/161507825893) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/e1e317bedfa70694e00db07cd27091c3808b3691/trustpilot-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_company_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/trustpilot-scraper/trustpilot.py#L50) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/trustpilot-scraper/trustpilot.py#L63) |
| `test_review_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/trustpilot-scraper/trustpilot.py#L89) |

## twitter-scraper

2026-12-28 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52227548445/job/161507825877) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/e1e317bedfa70694e00db07cd27091c3808b3691/twitter-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_tweet_scraping` | [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/twitter-scraper/test.py#L40) → `PASS` |
| `test_user_scraping` | `PASS` |

## vestiairecollective-scraper

2026-12-28 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52227548445/job/161507825868) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/e1e317bedfa70694e00db07cd27091c3808b3691/vestiairecollective-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`ERR_PROXY_AUTH_REQUESTED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/vestiairecollective-scraper/vestiairecollective.py#L88) |
| `test_search_scraping` | [`VALUE_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/vestiairecollective-scraper/vestiairecollective.py#L44) → `PASS` |

## walmart-scraper

2026-12-28 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52227548445/job/161507826304) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/e1e317bedfa70694e00db07cd27091c3808b3691/walmart-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | `PASS` |
| `test_search_scraping` | [`TIMEOUT`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/walmart-scraper/walmart.py#L154) → [`TIMEOUT`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/walmart-scraper/walmart.py#L154) → `PASS` |

## wellfound-scraper

2026-12-28 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52227548445/job/161507826736) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/e1e317bedfa70694e00db07cd27091c3808b3691/wellfound-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_company_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |

## yellowpages-scraper

2026-12-28 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52227548445/job/161507826902) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/e1e317bedfa70694e00db07cd27091c3808b3691/yellowpages-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_page_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/yellowpages-scraper/yellowpages.py#L136) |
| `test_search_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/yellowpages-scraper/yellowpages.py#L123) |

## yelp-scraper

2026-12-28 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52227548445/job/161507826999) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/e1e317bedfa70694e00db07cd27091c3808b3691/yelp-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_review_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/yelp-scraper/yelp.py#L84) |
| `test_page_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/yelp-scraper/yelp.py#L84) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/yelp-scraper/yelp.py#L84) |

## youtube-scraper

2026-12-28 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52227548445/job/161507827191) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/e1e317bedfa70694e00db07cd27091c3808b3691/youtube-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_video_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/youtube-scraper/youtube.py#L165) |
| `test_comment_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/youtube-scraper/youtube.py#L165) |
| `test_channel_scraping` | [`ACTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/youtube-scraper/youtube.py#L381) → [`ERR_TUNNEL_CONNECTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/youtube-scraper/youtube.py#L381) → [`ACTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/youtube-scraper/youtube.py#L381) |
| `test_channel_videos_scraping` | `PASS` |
| `test_search_scraping` | [`ERR_TIMED_OUT`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/youtube-scraper/youtube.py#L113) → `PASS` |
| `test_shorts_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/youtube-scraper/youtube.py#L165) |
| `test_transcript_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/youtube-scraper/youtube.py#L165) |

## zillow-scraper

2026-12-28 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52227548445/job/161507827344) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/e1e317bedfa70694e00db07cd27091c3808b3691/zillow-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | `PASS` |
| `test_property_scraping` | `PASS` |

## zoominfo-scraper

2026-12-28 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52227548445/job/161507827337) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/e1e317bedfa70694e00db07cd27091c3808b3691/zoominfo-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_company_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/zoominfo-scraper/zoominfo.py#L73) |
| `test_directory_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/zoominfo-scraper/zoominfo.py#L109) |
| `test_faq_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/zoominfo-scraper/zoominfo.py#L137) |

## zoopla-scraper

2026-12-28 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52227548445/job/161507827362) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/e1e317bedfa70694e00db07cd27091c3808b3691/zoopla-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/zoopla-scraper/zoopla.py#L218) |
| `test_properties_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/zoopla-scraper/zoopla.py#L154) |

## zoro-scraper

2026-12-28 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/52227548445/job/161507827327) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/e1e317bedfa70694e00db07cd27091c3808b3691/zoro-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/zoro-scraper/zoro.py#L439) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/e1e317bedfa70694e00db07cd27091c3808b3691/zoro-scraper/zoro.py#L439) |
