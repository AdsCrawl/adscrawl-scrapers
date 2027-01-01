# Live scraper checks

**109/215 tests passed** across 80 site suites.

Each site shows its most recent full suite. Dates are UTC. DHL is excluded. The last attempt determines each test result. CDP_UNAVAILABLE means a required temporary browser session could not be created. NO_RESULT means no result was recorded.

32 failed · 23 partial · 25 passed

## Results by final attempt

| Result | Tests |
| --- | ---: |
| `PASS` | 109 |
| `TARGET_BLOCKED` | 78 |
| `TARGET_RATE_LIMIT` | 9 |
| `ASSERTION` | 6 |
| `ACTION_FAILED` | 3 |
| `VALUE_ERROR` | 2 |
| `API_ERROR` | 2 |
| `DATA_MISSING` | 2 |
| `EXCEPTION` | 1 |
| `BROWSER_ERROR` | 1 |
| `TARGET_NOT_FOUND` | 1 |
| `TYPE_ERROR` | 1 |

`TARGET_BLOCKED` indicates a site refusal or verification page. `TARGET_RATE_LIMIT` records a target HTTP 429. Older reports use `RATE_LIMIT` for both API and target throttling. A successful CDP probe only confirms browser availability.

## airbnb-scraper

2027-01-01 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53094915332/job/164414789472) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/224662d4d5bfb4fe6a27912afb715b42982c3f73/airbnb-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | `PASS` |
| `test_property_scraping` | [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/airbnb-scraper/test.py#L29) → [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/airbnb-scraper/test.py#L29) |

## airfrance-scraper

2027-01-01 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53094915332/job/164414789484) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/224662d4d5bfb4fe6a27912afb715b42982c3f73/airfrance-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_flights` | [`EXCEPTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/airfrance-scraper/airfrance.py#L297) → [`EXCEPTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/airfrance-scraper/airfrance.py#L297) |

## aliexpress-scraper

2027-01-01 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53094915332/job/164414789479) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/224662d4d5bfb4fe6a27912afb715b42982c3f73/aliexpress-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | `PASS` |
| `test_search_scraping` | [`INDEX_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/aliexpress-scraper/aliexpress.py#L49) → `PASS` |
| `test_review_scraping` | [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/aliexpress-scraper/test.py#L136) → [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/aliexpress-scraper/test.py#L136) |
| `test_category_scraping` | `PASS` |

## allegro-scraper

2027-01-01 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53094915332/job/164414789462) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/224662d4d5bfb4fe6a27912afb715b42982c3f73/allegro-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/allegro-scraper/allegro.py#L196) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/allegro-scraper/allegro.py#L196) |

## amazon-scraper

2027-01-01 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53094915332/job/164414789478) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/224662d4d5bfb4fe6a27912afb715b42982c3f73/amazon-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`VALUE_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/amazon-scraper/amazon.py#L1075) → [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/amazon-scraper/test.py#L34) |
| `test_search_scraping` | `PASS` |
| `test_review_scraping` | [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/amazon-scraper/test.py#L112) → [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/amazon-scraper/test.py#L112) |

## app-store-scraper

2027-01-01 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53094915332/job/164414789494) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/224662d4d5bfb4fe6a27912afb715b42982c3f73/app-store-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_app_scraping` | `PASS` |
| `test_reviews_scraping` | `PASS` |

## autoscout24-scraper

2027-01-01 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53094915332/job/164414789537) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/224662d4d5bfb4fe6a27912afb715b42982c3f73/autoscout24-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_listings_scraping` | `PASS` |
| `test_car_details_scraping` | `PASS` |

## bestbuy-scraper

2027-01-01 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53094915332/job/164414789447) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/224662d4d5bfb4fe6a27912afb715b42982c3f73/bestbuy-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | `PASS` |
| `test_sitemap_scraping` | `PASS` |
| `test_review_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |

## bing-scraper

2027-01-01 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53094915332/job/164414789504) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/224662d4d5bfb4fe6a27912afb715b42982c3f73/bing-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_serp_scraping` | [`BROWSER_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/bing-scraper/bing.py#L111) → [`BROWSER_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/bing-scraper/bing.py#L111) → [`BROWSER_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/bing-scraper/bing.py#L111) |
| `test_keyword_scraping` | [`BROWSER_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/bing-scraper/bing.py#L125) → `PASS` |

## bookingcom-scraper

2027-01-01 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53094915332/job/164414789454) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/224662d4d5bfb4fe6a27912afb715b42982c3f73/bookingcom-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/bookingcom-scraper/test.py#L27) → `PASS` |
| `test_hotel_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/bookingcom-scraper/bookingcom.py#L574) |
| `test_hotel_reviews_scraping` | `PASS` |

## capterra-scraper

2027-01-01 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53094915332/job/164414789664) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/224662d4d5bfb4fe6a27912afb715b42982c3f73/capterra-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_category_scraping` | `PASS` |
| `test_review_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/capterra-scraper/capterra.py#L295) |

## chatgpt-scraper

2027-01-01 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53094915332/job/164414789636) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/224662d4d5bfb4fe6a27912afb715b42982c3f73/chatgpt-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_conversation` | `PASS` |

## crunchbase-scraper

2027-01-01 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53094915332/job/164414789659) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/224662d4d5bfb4fe6a27912afb715b42982c3f73/crunchbase-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_company_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/crunchbase-scraper/crunchbase.py#L65) |
| `test_person_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/crunchbase-scraper/crunchbase.py#L72) |

## digikey-scraper

2027-01-01 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53094915332/job/164414789644) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/224662d4d5bfb4fe6a27912afb715b42982c3f73/digikey-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/digikey-scraper/digikey.py#L276) |
| `test_category_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/digikey-scraper/digikey.py#L292) |
| `test_search_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/digikey-scraper/digikey.py#L378) |

## domaincom-scraper

2027-01-01 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53094915332/job/164414789687) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/224662d4d5bfb4fe6a27912afb715b42982c3f73/domaincom-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_properties_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/domaincom-scraper/domaincom.py#L151) |
| `test_search_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/domaincom-scraper/domaincom.py#L163) |

## ebay-scraper

2027-01-01 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53094915332/job/164414789661) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/224662d4d5bfb4fe6a27912afb715b42982c3f73/ebay-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | `PASS` |
| `test_product_variants_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/ebay-scraper/ebay.py#L119) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/ebay-scraper/ebay.py#L119) |

## emirates-scraper

2027-01-01 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53094915332/job/164414789683) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/224662d4d5bfb4fe6a27912afb715b42982c3f73/emirates-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_flights` | [`VALUE_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/emirates-scraper/emirates.py#L409) → [`VALUE_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/emirates-scraper/emirates.py#L409) |

## etsy-scraper

2027-01-01 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53094915332/job/164414789710) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/224662d4d5bfb4fe6a27912afb715b42982c3f73/etsy-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/etsy-scraper/etsy.py#L88) |
| `test_shop_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/etsy-scraper/etsy.py#L88) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/etsy-scraper/etsy.py#L88) |

## expedia-scraper

2027-01-01 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53094915332/job/164414789632) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/224662d4d5bfb4fe6a27912afb715b42982c3f73/expedia-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_hotel_search` | [`TARGET_RATE_LIMIT` (HTTP_429)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/expedia-scraper/expedia.py#L257) |
| `test_scrape_flight_search` | [`API_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/expedia-scraper/expedia.py#L304) → [`TARGET_RATE_LIMIT` (HTTP_429)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/expedia-scraper/expedia.py#L304) |

## facebook-scraper

2027-01-01 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53094915332/job/164414789617) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/224662d4d5bfb4fe6a27912afb715b42982c3f73/facebook-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_page_scraping` | `PASS` |
| `test_marketplace_scraping` | `PASS` |
| `test_events_scraping` | `PASS` |
| `test_group_posts_scraping` | `PASS` |

## fashionphile-scraper

2027-01-01 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53094915332/job/164414789680) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/224662d4d5bfb4fe6a27912afb715b42982c3f73/fashionphile-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |

## g2-scraper

2027-01-01 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53094915332/job/164414789716) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/224662d4d5bfb4fe6a27912afb715b42982c3f73/g2-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_review_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/g2-scraper/g2.py#L223) |
| `test_search_scraping` | [`TARGET_NOT_FOUND`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/g2-scraper/g2.py#L124) |
| `test_alternative_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/g2-scraper/g2.py#L316) |

## glassdoor-scraper

2027-01-01 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53094915332/job/164414791011) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/224662d4d5bfb4fe6a27912afb715b42982c3f73/glassdoor-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_find_companies` | `PASS` |
| `test_job_scraping` | `PASS` |
| `test_salary_scraping` | `PASS` |
| `test_review_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/glassdoor-scraper/glassdoor.py#L146) |

## goat-scraper

2027-01-01 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53094915332/job/164414791106) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/224662d4d5bfb4fe6a27912afb715b42982c3f73/goat-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TYPE_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/goat-scraper/goat.py#L55) → [`TYPE_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/goat-scraper/goat.py#L55) |
| `test_search_scraping` | `PASS` |

## goibibo-scraper

2027-01-01 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53094915332/job/164414791198) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/224662d4d5bfb4fe6a27912afb715b42982c3f73/goibibo-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_hotel_search_scraping` | `PASS` |
| `test_flight_search_scraping` | [`EXCEPTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/goibibo-scraper/goibibo.py#L699) → `PASS` |

## goodreads-scraper

2027-01-01 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53094915332/job/164414791172) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/224662d4d5bfb4fe6a27912afb715b42982c3f73/goodreads-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_book_scraping` | `PASS` |
| `test_review_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |
| `test_list_scraping` | `PASS` |

## google-flights-scraper

2027-01-01 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53094915332/job/164414791162) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/224662d4d5bfb4fe6a27912afb715b42982c3f73/google-flights-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_flights` | [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/google-flights-scraper/test.py#L83) → `PASS` |
| `test_scrape_price_insights` | [`ACTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/google-flights-scraper/google_flights.py#L423) → `PASS` |

## google-jobs-scraper

2027-01-01 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53094915332/job/164414791196) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/224662d4d5bfb4fe6a27912afb715b42982c3f73/google-jobs-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/google-jobs-scraper/google_jobs.py#L176) |

## google-play-scraper

2027-01-01 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53094915332/job/164414791265) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/224662d4d5bfb4fe6a27912afb715b42982c3f73/google-play-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_app_scraping` | `PASS` |
| `test_reviews_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |

## google-scraper

2027-01-01 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53094915332/job/164414791204) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/224662d4d5bfb4fe6a27912afb715b42982c3f73/google-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_serp_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/google-scraper/google.py#L185) |
| `test_keyword_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/google-scraper/google.py#L185) |
| `test_place_url_scraping` | `PASS` |
| `test_place_scraping` | [`BROWSER_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/google-scraper/google.py#L121) → [`ACTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/google-scraper/google.py#L90) |
| `test_ai_mode_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/google-scraper/google.py#L185) |

## homegate-scraper

2027-01-01 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53094915332/job/164414791344) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/224662d4d5bfb4fe6a27912afb715b42982c3f73/homegate-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_properties_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/homegate-scraper/homegate.py#L81) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/homegate-scraper/homegate.py#L81) |

## idealista-scraper

2027-01-01 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53094915332/job/164414791354) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/224662d4d5bfb4fe6a27912afb715b42982c3f73/idealista-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_idealista_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/idealista-scraper/test.py#L95) |
| `test_provinces_scraping` | `PASS` |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/idealista-scraper/idealista.py#L188) |

## idealo-scraper

2027-01-01 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53094915332/job/164414792452) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/224662d4d5bfb4fe6a27912afb715b42982c3f73/idealo-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |
| `test_manufacturer_scraping` | `PASS` |
| `test_price_history_scraping` | [`API_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/idealo-scraper/idealo.py#L55) → [`API_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/idealo-scraper/idealo.py#L55) |

## imdb-scraper

2027-01-01 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53094915332/job/164414792578) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/224662d4d5bfb4fe6a27912afb715b42982c3f73/imdb-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_title_scraping` | `PASS` |
| `test_review_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |
| `test_chart_scraping` | `PASS` |
| `test_person_scraping` | `PASS` |

## immobilienscout24-scraper

2027-01-01 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53094915332/job/164414792549) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/224662d4d5bfb4fe6a27912afb715b42982c3f73/immobilienscout24-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_properties_scraping` | [`TARGET_BLOCKED` (HTTP_401)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/immobilienscout24-scraper/immobilienscout24.py#L161) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_401)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/immobilienscout24-scraper/immobilienscout24.py#L161) |

## immoscout24-scraper

2027-01-01 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53094915332/job/164414792525) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/224662d4d5bfb4fe6a27912afb715b42982c3f73/immoscout24-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_properties_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/immoscout24-scraper/immoscout24.py#L98) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/immoscout24-scraper/immoscout24.py#L98) |

## immowelt-scraper

2027-01-01 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53094915332/job/164414792550) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/224662d4d5bfb4fe6a27912afb715b42982c3f73/immowelt-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_properties_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/immowelt-scraper/immowelt.py#L91) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/immowelt-scraper/immowelt.py#L132) |

## imovelweb-scraper

2027-01-01 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53094915332/job/164414792765) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/224662d4d5bfb4fe6a27912afb715b42982c3f73/imovelweb-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | `PASS` |
| `test_property_scraping` | `PASS` |

## indeed-scraper

2027-01-01 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53094915332/job/164414792676) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/224662d4d5bfb4fe6a27912afb715b42982c3f73/indeed-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/indeed-scraper/indeed.py#L54) |
| `test_job_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/indeed-scraper/indeed.py#L114) |

## instagram-scraper

2027-01-01 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53094915332/job/164414792683) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/224662d4d5bfb4fe6a27912afb715b42982c3f73/instagram-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_user_scraping` | `PASS` |
| `test_post_scraping` | `PASS` |
| `test_user_post_scraping` | [`TARGET_BLOCKED` (HTTP_401)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/instagram-scraper/instagram.py#L276) |
| `test_post_comments_scraping` | `PASS` |

## kayak-scraper

2027-01-01 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53094915332/job/164414792675) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/224662d4d5bfb4fe6a27912afb715b42982c3f73/kayak-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_roundtrip` | `PASS` |

## leboncoin-scraper

2027-01-01 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53094915332/job/164414792839) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/224662d4d5bfb4fe6a27912afb715b42982c3f73/leboncoin-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | `PASS` |
| `test_ad_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/leboncoin-scraper/leboncoin.py#L61) |

## linkedin-scraper

2027-01-01 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53094915332/job/164414793738) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/224662d4d5bfb4fe6a27912afb715b42982c3f73/linkedin-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_profile_scraping` | `PASS` |
| `test_company_scraping` | [`TARGET_RATE_LIMIT` (HTTP_429)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/linkedin-scraper/linkedin.py#L61) |
| `test_job_search_scraping` | [`TARGET_RATE_LIMIT` (HTTP_429)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/linkedin-scraper/linkedin.py#L61) |
| `test_job_page_scraping` | [`TARGET_RATE_LIMIT` (HTTP_429)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/linkedin-scraper/linkedin.py#L61) |
| `test_article_scraping` | `PASS` |

## loopnet-scraper

2027-01-01 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53094915332/job/164414793957) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/224662d4d5bfb4fe6a27912afb715b42982c3f73/loopnet-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_listing_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/loopnet-scraper/loopnet.py#L141) |
| `test_search_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/loopnet-scraper/loopnet.py#L201) |

## lowes-scraper

2027-01-01 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53094915332/job/164414793908) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/224662d4d5bfb4fe6a27912afb715b42982c3f73/lowes-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/lowes-scraper/lowes.py#L133) |
| `test_search_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/lowes-scraper/lowes.py#L190) |
| `test_store_locations_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/lowes-scraper/lowes.py#L257) |

## maersk-scraper

2027-01-01 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53094915332/job/164414793920) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/224662d4d5bfb4fe6a27912afb715b42982c3f73/maersk-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_tracking` | `PASS` |
| `test_scrape_schedule_search` | `PASS` |

## marriott-scraper

2027-01-01 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53094915332/job/164414794096) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/224662d4d5bfb4fe6a27912afb715b42982c3f73/marriott-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/marriott-scraper/marriott.py#L274) |
| `test_hotel_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/marriott-scraper/marriott.py#L157) |

## mouser-scraper

2027-01-01 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53094915332/job/164414794137) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/224662d4d5bfb4fe6a27912afb715b42982c3f73/mouser-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/mouser-scraper/mouser.py#L241) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/mouser-scraper/mouser.py#L241) |

## naver-scraper

2027-01-01 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53094915332/job/164414794028) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/224662d4d5bfb4fe6a27912afb715b42982c3f73/naver-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_web_search_scraping` | `PASS` |
| `test_image_search_scraping` | `PASS` |
| `test_blog_post_scraping` | `PASS` |
| `test_news_article_scraping` | `PASS` |

## nordstorm-scraper

2027-01-01 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53094915332/job/164414794134) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/224662d4d5bfb4fe6a27912afb715b42982c3f73/nordstorm-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`DATA_MISSING`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/nordstorm-scraper/nordstorm.py#L104) → [`DATA_MISSING`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/nordstorm-scraper/nordstorm.py#L104) |
| `test_search_scraping` | [`DATA_MISSING`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/nordstorm-scraper/nordstorm.py#L104) → [`DATA_MISSING`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/nordstorm-scraper/nordstorm.py#L104) |

## perplexity-scraper

2027-01-01 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53094915332/job/164414794173) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/224662d4d5bfb4fe6a27912afb715b42982c3f73/perplexity-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_answer` | [`VALUE_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/perplexity-scraper/perplexity.py#L200) → [`VALUE_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/perplexity-scraper/perplexity.py#L200) |

## pinterest-scraper

2027-01-01 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53094915332/job/164414794163) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/224662d4d5bfb4fe6a27912afb715b42982c3f73/pinterest-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | [`VALUE_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/pinterest-scraper/pinterest.py#L330) → `PASS` |
| `test_board_scraping` | [`API_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/pinterest-scraper/pinterest.py#L402) → `PASS` |
| `test_profile_scraping` | `PASS` |
| `test_pin_scraping` | `PASS` |
| `test_download_images` | [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/pinterest-scraper/test.py#L125) → [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/pinterest-scraper/test.py#L125) |

## realestatecom-scraper

2027-01-01 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53094915332/job/164414795091) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/224662d4d5bfb4fe6a27912afb715b42982c3f73/realestatecom-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_properties_scraping` | [`TARGET_RATE_LIMIT` (HTTP_429)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/realestatecom-scraper/realestate.py#L108) |
| `test_search_scraping` | [`TARGET_RATE_LIMIT` (HTTP_429)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/realestatecom-scraper/realestate.py#L108) |

## realtorcom-scraper

2027-01-01 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53094915332/job/164414795398) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/224662d4d5bfb4fe6a27912afb715b42982c3f73/realtorcom-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_property_scraping` | [`TARGET_RATE_LIMIT` (HTTP_429)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/realtorcom-scraper/realtorcom.py#L93) |
| `test_search_scraping` | [`TARGET_RATE_LIMIT` (HTTP_429)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/realtorcom-scraper/realtorcom.py#L249) |
| `test_feed_scraping` | `PASS` |

## reddit-scraper

2027-01-01 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53094915332/job/164414795523) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/224662d4d5bfb4fe6a27912afb715b42982c3f73/reddit-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_subreddit_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/reddit-scraper/reddit.py#L182) |
| `test_post_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/reddit-scraper/reddit.py#L281) |
| `test_user_post_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/reddit-scraper/reddit.py#L94) |
| `test_user_comment_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/reddit-scraper/reddit.py#L94) |

## redfin-scraper

2027-01-01 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53094915332/job/164414795556) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/224662d4d5bfb4fe6a27912afb715b42982c3f73/redfin-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_properties_for_sale_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/redfin-scraper/redfin.py#L253) |
| `test_properties_for_rent_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |

## rightmove-scraper

2027-01-01 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53094915332/job/164414795491) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/224662d4d5bfb4fe6a27912afb715b42982c3f73/rightmove-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | [`API_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/rightmove-scraper/rightmove.py#L204) → `PASS` |
| `test_properties_scraping` | `PASS` |

## rs-online-scraper

2027-01-01 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53094915332/job/164414795758) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/224662d4d5bfb4fe6a27912afb715b42982c3f73/rs-online-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/rs-online-scraper/rs_online.py#L214) |
| `test_category_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/rs-online-scraper/rs_online.py#L229) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/rs-online-scraper/rs_online.py#L256) |

## seloger-scraper

2027-01-01 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53094915332/job/164414795720) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/224662d4d5bfb4fe6a27912afb715b42982c3f73/seloger-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/seloger-scraper/seloger.py#L151) |
| `test_property_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/seloger-scraper/seloger.py#L180) |

## shopify-scraper

2027-01-01 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53094915332/job/164414795728) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/224662d4d5bfb4fe6a27912afb715b42982c3f73/shopify-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_preflight_scraping` | `PASS` |
| `test_catalog_scraping` | `PASS` |
| `test_collection_scraping` | `PASS` |
| `test_product_page_scraping` | `PASS` |
| `test_product_urls_scraping` | `PASS` |

## similarweb-scraper

2027-01-01 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53094915332/job/164414795747) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/224662d4d5bfb4fe6a27912afb715b42982c3f73/similarweb-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_website_scraping` | `PASS` |
| `test_website_compare_scraping` | `PASS` |
| `test_trend_scraping` | `PASS` |
| `test_sitemap_scraping` | `PASS` |

## skyscanner-scraper

2027-01-01 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53094915332/job/164414795667) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/224662d4d5bfb4fe6a27912afb715b42982c3f73/skyscanner-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_flights_oneway` | [`TIMEOUT`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/skyscanner-scraper/skyscanner.py#L239) → [`API_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/skyscanner-scraper/skyscanner.py#L239) |

## stockx-scraper

2027-01-01 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53094915332/job/164414796787) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/224662d4d5bfb4fe6a27912afb715b42982c3f73/stockx-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/stockx-scraper/stockx.py#L71) |
| `test_search_scraping` | `PASS` |

## target-scraper

2027-01-01 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53094915332/job/164414796947) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/224662d4d5bfb4fe6a27912afb715b42982c3f73/target-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | `PASS` |
| `test_search_scraping` | [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/target-scraper/test.py#L73) → `PASS` |
| `test_availability_scraping` | [`TARGET_BLOCKED` (HTTP_435)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/target-scraper/target.py#L59) |
| `test_store_locations_sitemap` | `PASS` |
| `test_store_locations` | [`TARGET_BLOCKED` (HTTP_435)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/target-scraper/target.py#L59) |

## threads-scraper

2027-01-01 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53094915332/job/164414797013) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/224662d4d5bfb4fe6a27912afb715b42982c3f73/threads-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_thread_scraping` | `PASS` |
| `test_user_scraping` | `PASS` |

## ticketmaster-scraper

2027-01-01 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53094915332/job/164414797100) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/224662d4d5bfb4fe6a27912afb715b42982c3f73/ticketmaster-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_artist_scraping` | `PASS` |
| `test_discovery_scraping` | `PASS` |

## tiktok-scraper

2027-01-01 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53094915332/job/164414797112) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/224662d4d5bfb4fe6a27912afb715b42982c3f73/tiktok-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_comment_scraping` | `PASS` |
| `test_post_scraping` | `PASS` |
| `test_profile_scraping` | `PASS` |
| `test_search_scraping` | [`TIMEOUT`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/tiktok-scraper/tiktok.py#L205) → [`TIMEOUT`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/tiktok-scraper/tiktok.py#L205) → `PASS` |
| `test_channel_scraping` | [`ACTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/tiktok-scraper/tiktok.py#L260) → [`ACTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/tiktok-scraper/tiktok.py#L260) |

## tripadvisor-scraper

2027-01-01 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53094915332/job/164414797205) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/224662d4d5bfb4fe6a27912afb715b42982c3f73/tripadvisor-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_hotel_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/tripadvisor-scraper/tripadvisor.py#L282) |
| `test_location_data_scraping` | [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/tripadvisor-scraper/test.py#L82) → [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/tripadvisor-scraper/test.py#L82) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/tripadvisor-scraper/tripadvisor.py#L167) |

## trustpilot-scraper

2027-01-01 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53094915332/job/164414797386) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/224662d4d5bfb4fe6a27912afb715b42982c3f73/trustpilot-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_company_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/trustpilot-scraper/trustpilot.py#L50) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/trustpilot-scraper/trustpilot.py#L63) |
| `test_review_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/trustpilot-scraper/trustpilot.py#L89) |

## twitter-scraper

2027-01-01 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53094915332/job/164414797353) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/224662d4d5bfb4fe6a27912afb715b42982c3f73/twitter-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_tweet_scraping` | [`API_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/twitter-scraper/twitter.py#L255) → `PASS` |
| `test_user_scraping` | [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/twitter-scraper/test.py#L49) → `PASS` |

## vestiairecollective-scraper

2027-01-01 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53094915332/job/164414797452) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/224662d4d5bfb4fe6a27912afb715b42982c3f73/vestiairecollective-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |

## walmart-scraper

2027-01-01 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53094915332/job/164414797561) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/224662d4d5bfb4fe6a27912afb715b42982c3f73/walmart-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |

## wellfound-scraper

2027-01-01 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53094915332/job/164414798161) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/224662d4d5bfb4fe6a27912afb715b42982c3f73/wellfound-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_company_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |

## yellowpages-scraper

2027-01-01 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53094915332/job/164414798262) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/224662d4d5bfb4fe6a27912afb715b42982c3f73/yellowpages-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_page_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/yellowpages-scraper/yellowpages.py#L136) |
| `test_search_scraping` | `PASS` |

## yelp-scraper

2027-01-01 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53094915332/job/164414798362) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/224662d4d5bfb4fe6a27912afb715b42982c3f73/yelp-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_review_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/yelp-scraper/yelp.py#L84) |
| `test_page_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/yelp-scraper/yelp.py#L84) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/yelp-scraper/yelp.py#L84) |

## youtube-scraper

2027-01-01 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53094915332/job/164414798392) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/224662d4d5bfb4fe6a27912afb715b42982c3f73/youtube-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_video_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/youtube-scraper/youtube.py#L165) |
| `test_comment_scraping` | `PASS` |
| `test_channel_scraping` | [`ACTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/youtube-scraper/youtube.py#L381) → [`ACTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/youtube-scraper/youtube.py#L381) |
| `test_channel_videos_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |
| `test_shorts_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/youtube-scraper/youtube.py#L165) |
| `test_transcript_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/youtube-scraper/youtube.py#L165) |

## zillow-scraper

2027-01-01 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53094915332/job/164414798426) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/224662d4d5bfb4fe6a27912afb715b42982c3f73/zillow-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | `PASS` |
| `test_property_scraping` | `PASS` |

## zoominfo-scraper

2027-01-01 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53094915332/job/164414798514) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/224662d4d5bfb4fe6a27912afb715b42982c3f73/zoominfo-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_company_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/zoominfo-scraper/zoominfo.py#L73) |
| `test_directory_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/zoominfo-scraper/zoominfo.py#L109) |
| `test_faq_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/zoominfo-scraper/zoominfo.py#L137) |

## zoopla-scraper

2027-01-01 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53094915332/job/164414798623) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/224662d4d5bfb4fe6a27912afb715b42982c3f73/zoopla-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/zoopla-scraper/zoopla.py#L218) |
| `test_properties_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/zoopla-scraper/zoopla.py#L154) |

## zoro-scraper

2027-01-01 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53094915332/job/164414798600) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/224662d4d5bfb4fe6a27912afb715b42982c3f73/zoro-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/zoro-scraper/zoro.py#L439) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/224662d4d5bfb4fe6a27912afb715b42982c3f73/zoro-scraper/zoro.py#L439) |
