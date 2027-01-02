# Live scraper checks

**114/215 tests passed** across 80 site suites.

Each site shows its most recent full suite. Dates are UTC. DHL is excluded. The last attempt determines each test result. CDP_UNAVAILABLE means a required temporary browser session could not be created. NO_RESULT means no result was recorded.

28 failed · 24 partial · 28 passed

## Results by final attempt

| Result | Tests |
| --- | ---: |
| `PASS` | 114 |
| `TARGET_BLOCKED` | 74 |
| `TARGET_RATE_LIMIT` | 8 |
| `ASSERTION` | 6 |
| `VALUE_ERROR` | 3 |
| `ACTION_FAILED` | 3 |
| `DATA_MISSING` | 2 |
| `TIMEOUT` | 2 |
| `BROWSER_ERROR` | 1 |
| `TARGET_NOT_FOUND` | 1 |
| `TYPE_ERROR` | 1 |

`TARGET_BLOCKED` indicates a site refusal or verification page. `TARGET_RATE_LIMIT` records a target HTTP 429. Older reports use `RATE_LIMIT` for both API and target throttling. A successful CDP probe only confirms browser availability.

## airbnb-scraper

2027-01-02 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53251068961/job/164908432328) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/airbnb-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | `PASS` |
| `test_property_scraping` | [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/airbnb-scraper/test.py#L29) → [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/airbnb-scraper/test.py#L29) |

## airfrance-scraper

2027-01-02 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53251068961/job/164908432376) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/airfrance-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_flights` | `PASS` |

## aliexpress-scraper

2027-01-02 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53251068961/job/164908432317) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/aliexpress-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |
| `test_review_scraping` | [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/aliexpress-scraper/test.py#L136) → [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/aliexpress-scraper/test.py#L136) |
| `test_category_scraping` | `PASS` |

## allegro-scraper

2027-01-02 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53251068961/job/164908432315) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/allegro-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/allegro-scraper/allegro.py#L196) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/allegro-scraper/allegro.py#L196) |

## amazon-scraper

2027-01-02 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53251068961/job/164908432368) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/amazon-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/amazon-scraper/test.py#L34) → [`VALUE_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/amazon-scraper/amazon.py#L1075) |
| `test_search_scraping` | `PASS` |
| `test_review_scraping` | [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/amazon-scraper/test.py#L112) → [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/amazon-scraper/test.py#L112) |

## app-store-scraper

2027-01-02 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53251068961/job/164908432297) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/app-store-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_app_scraping` | `PASS` |
| `test_reviews_scraping` | [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/app-store-scraper/test.py#L56) → [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/app-store-scraper/test.py#L56) |

## autoscout24-scraper

2027-01-02 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53251068961/job/164908432372) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/autoscout24-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_listings_scraping` | `PASS` |
| `test_car_details_scraping` | `PASS` |

## bestbuy-scraper

2027-01-02 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53251068961/job/164908432397) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/bestbuy-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | `PASS` |
| `test_sitemap_scraping` | `PASS` |
| `test_review_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |

## bing-scraper

2027-01-02 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53251068961/job/164908432349) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/bing-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_serp_scraping` | [`BROWSER_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/bing-scraper/bing.py#L111) → [`BROWSER_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/bing-scraper/bing.py#L111) → [`BROWSER_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/bing-scraper/bing.py#L111) |
| `test_keyword_scraping` | `PASS` |

## bookingcom-scraper

2027-01-02 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53251068961/job/164908432360) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/bookingcom-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/bookingcom-scraper/test.py#L27) → `PASS` |
| `test_hotel_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/bookingcom-scraper/bookingcom.py#L574) |
| `test_hotel_reviews_scraping` | `PASS` |

## capterra-scraper

2027-01-02 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53251068961/job/164908432354) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/capterra-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_category_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/capterra-scraper/capterra.py#L173) |
| `test_review_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/capterra-scraper/capterra.py#L295) |

## chatgpt-scraper

2027-01-02 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53251068961/job/164908432385) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/chatgpt-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_conversation` | `PASS` |

## crunchbase-scraper

2027-01-02 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53251068961/job/164908432394) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/crunchbase-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_company_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/crunchbase-scraper/crunchbase.py#L65) |
| `test_person_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/crunchbase-scraper/crunchbase.py#L72) |

## digikey-scraper

2027-01-02 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53251068961/job/164908432333) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/digikey-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/digikey-scraper/digikey.py#L276) |
| `test_category_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/digikey-scraper/digikey.py#L292) |
| `test_search_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/digikey-scraper/digikey.py#L378) |

## domaincom-scraper

2027-01-02 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53251068961/job/164908432449) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/domaincom-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_properties_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/domaincom-scraper/domaincom.py#L151) |
| `test_search_scraping` | [`DATA_MISSING`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/domaincom-scraper/domaincom.py#L38) → [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/domaincom-scraper/domaincom.py#L163) |

## ebay-scraper

2027-01-02 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53251068961/job/164908432365) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/ebay-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | `PASS` |
| `test_product_variants_scraping` | `PASS` |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/ebay-scraper/ebay.py#L119) |

## emirates-scraper

2027-01-02 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53251068961/job/164908432362) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/emirates-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_flights` | [`VALUE_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/emirates-scraper/emirates.py#L409) → [`VALUE_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/emirates-scraper/emirates.py#L409) |

## etsy-scraper

2027-01-02 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53251068961/job/164908432384) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/etsy-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/etsy-scraper/etsy.py#L88) |
| `test_shop_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/etsy-scraper/etsy.py#L88) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/etsy-scraper/etsy.py#L88) |

## expedia-scraper

2027-01-02 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53251068961/job/164908432387) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/expedia-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_hotel_search` | [`TARGET_RATE_LIMIT` (HTTP_429)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/expedia-scraper/expedia.py#L257) |
| `test_scrape_flight_search` | `PASS` |

## facebook-scraper

2027-01-02 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53251068961/job/164908432389) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/facebook-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_page_scraping` | `PASS` |
| `test_marketplace_scraping` | `PASS` |
| `test_events_scraping` | `PASS` |
| `test_group_posts_scraping` | `PASS` |

## fashionphile-scraper

2027-01-02 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53251068961/job/164908432405) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/fashionphile-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |

## g2-scraper

2027-01-02 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53251068961/job/164908432408) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/g2-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_review_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/g2-scraper/g2.py#L223) |
| `test_search_scraping` | [`TARGET_NOT_FOUND`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/g2-scraper/g2.py#L124) |
| `test_alternative_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/g2-scraper/g2.py#L316) |

## glassdoor-scraper

2027-01-02 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53251068961/job/164908433636) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/glassdoor-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_find_companies` | `PASS` |
| `test_job_scraping` | `PASS` |
| `test_salary_scraping` | `PASS` |
| `test_review_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/glassdoor-scraper/glassdoor.py#L146) |

## goat-scraper

2027-01-02 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53251068961/job/164908433972) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/goat-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TYPE_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/goat-scraper/goat.py#L55) → [`TYPE_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/goat-scraper/goat.py#L55) |
| `test_search_scraping` | `PASS` |

## goibibo-scraper

2027-01-02 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53251068961/job/164908434000) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/goibibo-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_hotel_search_scraping` | `PASS` |
| `test_flight_search_scraping` | `PASS` |

## goodreads-scraper

2027-01-02 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53251068961/job/164908434012) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/goodreads-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_book_scraping` | `PASS` |
| `test_review_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |
| `test_list_scraping` | `PASS` |

## google-flights-scraper

2027-01-02 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53251068961/job/164908434006) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/google-flights-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_flights` | [`ACTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/google-flights-scraper/google_flights.py#L401) → `PASS` |
| `test_scrape_price_insights` | `PASS` |

## google-jobs-scraper

2027-01-02 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53251068961/job/164908433990) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/google-jobs-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/google-jobs-scraper/google_jobs.py#L176) |

## google-play-scraper

2027-01-02 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53251068961/job/164908434087) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/google-play-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_app_scraping` | `PASS` |
| `test_reviews_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |

## google-scraper

2027-01-02 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53251068961/job/164908434072) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/google-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_serp_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/google-scraper/google.py#L185) |
| `test_keyword_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/google-scraper/google.py#L185) |
| `test_place_url_scraping` | `PASS` |
| `test_place_scraping` | [`ACTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/google-scraper/google.py#L90) → [`ACTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/google-scraper/google.py#L90) |
| `test_ai_mode_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/google-scraper/google.py#L185) |

## homegate-scraper

2027-01-02 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53251068961/job/164908434406) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/homegate-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_properties_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/homegate-scraper/homegate.py#L81) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/homegate-scraper/homegate.py#L81) |

## idealista-scraper

2027-01-02 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53251068961/job/164908434402) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/idealista-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_idealista_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/idealista-scraper/test.py#L95) |
| `test_provinces_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |

## idealo-scraper

2027-01-02 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53251068961/job/164908435297) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/idealo-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |
| `test_manufacturer_scraping` | `PASS` |
| `test_price_history_scraping` | `PASS` |

## imdb-scraper

2027-01-02 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53251068961/job/164908435505) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/imdb-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_title_scraping` | [`API_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/imdb-scraper/imdb.py#L156) → `PASS` |
| `test_review_scraping` | [`API_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/imdb-scraper/imdb.py#L193) → `PASS` |
| `test_search_scraping` | `PASS` |
| `test_chart_scraping` | `PASS` |
| `test_person_scraping` | `PASS` |

## immobilienscout24-scraper

2027-01-02 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53251068961/job/164908435590) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/immobilienscout24-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_properties_scraping` | [`TARGET_BLOCKED` (HTTP_401)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/immobilienscout24-scraper/immobilienscout24.py#L161) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_401)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/immobilienscout24-scraper/immobilienscout24.py#L161) |

## immoscout24-scraper

2027-01-02 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53251068961/job/164908435732) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/immoscout24-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_properties_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/immoscout24-scraper/immoscout24.py#L98) |
| `test_search_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/immoscout24-scraper/immoscout24.py#L98) |

## immowelt-scraper

2027-01-02 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53251068961/job/164908435709) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/immowelt-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_properties_scraping` | `PASS` |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/immowelt-scraper/immowelt.py#L132) |

## imovelweb-scraper

2027-01-02 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53251068961/job/164908435737) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/imovelweb-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | `PASS` |
| `test_property_scraping` | `PASS` |

## indeed-scraper

2027-01-02 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53251068961/job/164908435731) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/indeed-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | `PASS` |
| `test_job_scraping` | [`TARGET_BLOCKED` (HTTP_401)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/indeed-scraper/indeed.py#L114) |

## instagram-scraper

2027-01-02 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53251068961/job/164908435695) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/instagram-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_user_scraping` | `PASS` |
| `test_post_scraping` | `PASS` |
| `test_user_post_scraping` | [`TARGET_BLOCKED` (HTTP_401)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/instagram-scraper/instagram.py#L276) |
| `test_post_comments_scraping` | `PASS` |

## kayak-scraper

2027-01-02 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53251068961/job/164908435856) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/kayak-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_roundtrip` | [`INDEX_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/kayak-scraper/kayak.py#L132) → `PASS` |

## leboncoin-scraper

2027-01-02 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53251068961/job/164908435785) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/leboncoin-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/leboncoin-scraper/leboncoin.py#L79) |
| `test_ad_scraping` | `PASS` |

## linkedin-scraper

2027-01-02 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53251068961/job/164908436602) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/linkedin-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_profile_scraping` | `PASS` |
| `test_company_scraping` | [`TARGET_RATE_LIMIT` (HTTP_429)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/linkedin-scraper/linkedin.py#L61) |
| `test_job_search_scraping` | `PASS` |
| `test_job_page_scraping` | [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/linkedin-scraper/test.py#L209) → [`TARGET_RATE_LIMIT` (HTTP_429)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/linkedin-scraper/linkedin.py#L61) |
| `test_article_scraping` | `PASS` |

## loopnet-scraper

2027-01-02 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53251068961/job/164908436789) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/loopnet-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_listing_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/loopnet-scraper/loopnet.py#L141) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/loopnet-scraper/loopnet.py#L201) |

## lowes-scraper

2027-01-02 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53251068961/job/164908437029) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/lowes-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/lowes-scraper/lowes.py#L133) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/lowes-scraper/lowes.py#L190) |
| `test_store_locations_scraping` | [`TARGET_RATE_LIMIT` (HTTP_429)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/lowes-scraper/lowes.py#L257) |

## maersk-scraper

2027-01-02 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53251068961/job/164908437162) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/maersk-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_tracking` | `PASS` |
| `test_scrape_schedule_search` | `PASS` |

## marriott-scraper

2027-01-02 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53251068961/job/164908437102) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/marriott-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/marriott-scraper/marriott.py#L274) |
| `test_hotel_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/marriott-scraper/marriott.py#L157) |

## mouser-scraper

2027-01-02 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53251068961/job/164908437078) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/mouser-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/mouser-scraper/mouser.py#L241) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/mouser-scraper/mouser.py#L241) |

## naver-scraper

2027-01-02 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53251068961/job/164908437149) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/naver-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_web_search_scraping` | `PASS` |
| `test_image_search_scraping` | `PASS` |
| `test_blog_post_scraping` | `PASS` |
| `test_news_article_scraping` | [`API_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/naver-scraper/naver.py#L653) → `PASS` |

## nordstorm-scraper

2027-01-02 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53251068961/job/164908437282) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/nordstorm-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`DATA_MISSING`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/nordstorm-scraper/nordstorm.py#L104) → [`DATA_MISSING`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/nordstorm-scraper/nordstorm.py#L104) |
| `test_search_scraping` | [`DATA_MISSING`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/nordstorm-scraper/nordstorm.py#L104) → [`DATA_MISSING`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/nordstorm-scraper/nordstorm.py#L104) |

## perplexity-scraper

2027-01-02 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53251068961/job/164908437230) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/perplexity-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_answer` | [`VALUE_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/perplexity-scraper/perplexity.py#L200) → [`VALUE_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/perplexity-scraper/perplexity.py#L200) |

## pinterest-scraper

2027-01-02 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53251068961/job/164908437338) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/pinterest-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | `PASS` |
| `test_board_scraping` | `PASS` |
| `test_profile_scraping` | `PASS` |
| `test_pin_scraping` | [`VALUE_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/pinterest-scraper/pinterest.py#L492) → `PASS` |
| `test_download_images` | [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/pinterest-scraper/test.py#L125) → [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/pinterest-scraper/test.py#L125) |

## realestatecom-scraper

2027-01-02 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53251068961/job/164908437975) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/realestatecom-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_properties_scraping` | [`TARGET_RATE_LIMIT` (HTTP_429)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/realestatecom-scraper/realestate.py#L108) |
| `test_search_scraping` | [`TARGET_RATE_LIMIT` (HTTP_429)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/realestatecom-scraper/realestate.py#L108) |

## realtorcom-scraper

2027-01-02 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53251068961/job/164908438083) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/realtorcom-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_property_scraping` | [`TARGET_RATE_LIMIT` (HTTP_429)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/realtorcom-scraper/realtorcom.py#L93) |
| `test_search_scraping` | [`TARGET_RATE_LIMIT` (HTTP_429)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/realtorcom-scraper/realtorcom.py#L249) |
| `test_feed_scraping` | `PASS` |

## reddit-scraper

2027-01-02 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53251068961/job/164908438321) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/reddit-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_subreddit_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/reddit-scraper/reddit.py#L182) |
| `test_post_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/reddit-scraper/reddit.py#L281) |
| `test_user_post_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/reddit-scraper/reddit.py#L94) |
| `test_user_comment_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/reddit-scraper/reddit.py#L94) |

## redfin-scraper

2027-01-02 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53251068961/job/164908438430) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/redfin-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_properties_for_sale_scraping` | `PASS` |
| `test_properties_for_rent_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |

## rightmove-scraper

2027-01-02 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53251068961/job/164908438417) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/rightmove-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | [`API_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/rightmove-scraper/rightmove.py#L204) → `PASS` |
| `test_properties_scraping` | `PASS` |

## rs-online-scraper

2027-01-02 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53251068961/job/164908438484) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/rs-online-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/rs-online-scraper/rs_online.py#L214) |
| `test_category_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/rs-online-scraper/rs_online.py#L229) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/rs-online-scraper/rs_online.py#L256) |

## seloger-scraper

2027-01-02 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53251068961/job/164908438581) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/seloger-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/seloger-scraper/seloger.py#L151) |
| `test_property_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/seloger-scraper/seloger.py#L180) |

## shopify-scraper

2027-01-02 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53251068961/job/164908438641) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/shopify-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_preflight_scraping` | `PASS` |
| `test_catalog_scraping` | `PASS` |
| `test_collection_scraping` | `PASS` |
| `test_product_page_scraping` | `PASS` |
| `test_product_urls_scraping` | `PASS` |

## similarweb-scraper

2027-01-02 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53251068961/job/164908438836) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/similarweb-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_website_scraping` | `PASS` |
| `test_website_compare_scraping` | `PASS` |
| `test_trend_scraping` | `PASS` |
| `test_sitemap_scraping` | `PASS` |

## skyscanner-scraper

2027-01-02 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53251068961/job/164908439014) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/skyscanner-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_flights_oneway` | [`TIMEOUT`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/skyscanner-scraper/skyscanner.py#L239) → [`TIMEOUT`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/skyscanner-scraper/skyscanner.py#L239) → [`TIMEOUT`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/skyscanner-scraper/skyscanner.py#L239) |

## stockx-scraper

2027-01-02 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53251068961/job/164908439369) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/stockx-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/stockx-scraper/stockx.py#L71) |
| `test_search_scraping` | `PASS` |

## target-scraper

2027-01-02 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53251068961/job/164908439494) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/target-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED` (HTTP_435)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/target-scraper/target.py#L59) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_435)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/target-scraper/target.py#L59) |
| `test_availability_scraping` | [`TARGET_BLOCKED` (HTTP_435)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/target-scraper/target.py#L59) |
| `test_store_locations_sitemap` | `PASS` |
| `test_store_locations` | [`TARGET_BLOCKED` (HTTP_435)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/target-scraper/target.py#L59) |

## threads-scraper

2027-01-02 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53251068961/job/164908439688) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/threads-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_thread_scraping` | `PASS` |
| `test_user_scraping` | `PASS` |

## ticketmaster-scraper

2027-01-02 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53251068961/job/164908439791) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/ticketmaster-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_artist_scraping` | [`API_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/ticketmaster-scraper/ticketmaster.py#L202) → `PASS` |
| `test_discovery_scraping` | `PASS` |

## tiktok-scraper

2027-01-02 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53251068961/job/164908439919) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/tiktok-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_comment_scraping` | `PASS` |
| `test_post_scraping` | `PASS` |
| `test_profile_scraping` | `PASS` |
| `test_search_scraping` | [`TIMEOUT`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/tiktok-scraper/tiktok.py#L205) → [`TIMEOUT`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/tiktok-scraper/tiktok.py#L205) → [`TIMEOUT`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/tiktok-scraper/tiktok.py#L205) |
| `test_channel_scraping` | [`ACTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/tiktok-scraper/tiktok.py#L260) → [`ACTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/tiktok-scraper/tiktok.py#L260) |

## tripadvisor-scraper

2027-01-02 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53251068961/job/164908440164) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/tripadvisor-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_hotel_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/tripadvisor-scraper/tripadvisor.py#L282) |
| `test_location_data_scraping` | [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/tripadvisor-scraper/test.py#L82) → [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/tripadvisor-scraper/test.py#L82) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/tripadvisor-scraper/tripadvisor.py#L167) |

## trustpilot-scraper

2027-01-02 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53251068961/job/164908440083) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/trustpilot-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_company_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/trustpilot-scraper/trustpilot.py#L50) |
| `test_search_scraping` | [`API_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/trustpilot-scraper/trustpilot.py#L63) → [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/trustpilot-scraper/trustpilot.py#L63) |
| `test_review_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/trustpilot-scraper/trustpilot.py#L89) |

## twitter-scraper

2027-01-02 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53251068961/job/164908440191) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/twitter-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_tweet_scraping` | `PASS` |
| `test_user_scraping` | [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/twitter-scraper/test.py#L49) → `PASS` |

## vestiairecollective-scraper

2027-01-02 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53251068961/job/164908440353) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/vestiairecollective-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |

## walmart-scraper

2027-01-02 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53251068961/job/164908440503) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/walmart-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | `PASS` |
| `test_search_scraping` | [`API_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/walmart-scraper/walmart.py#L154) → `PASS` |

## wellfound-scraper

2027-01-02 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53251068961/job/164908440612) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/wellfound-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_company_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |

## yellowpages-scraper

2027-01-02 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53251068961/job/164908440882) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/yellowpages-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_page_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |

## yelp-scraper

2027-01-02 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53251068961/job/164908441078) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/yelp-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_review_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/yelp-scraper/yelp.py#L84) |
| `test_page_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/yelp-scraper/yelp.py#L84) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/yelp-scraper/yelp.py#L84) |

## youtube-scraper

2027-01-02 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53251068961/job/164908441361) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/youtube-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_video_scraping` | [`BROWSER_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/youtube-scraper/youtube.py#L245) → [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/youtube-scraper/youtube.py#L165) |
| `test_comment_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/youtube-scraper/youtube.py#L165) |
| `test_channel_scraping` | [`ACTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/youtube-scraper/youtube.py#L381) → [`ACTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/youtube-scraper/youtube.py#L381) |
| `test_channel_videos_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |
| `test_shorts_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/youtube-scraper/youtube.py#L165) |
| `test_transcript_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/youtube-scraper/youtube.py#L165) |

## zillow-scraper

2027-01-02 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53251068961/job/164908441398) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/zillow-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | `PASS` |
| `test_property_scraping` | `PASS` |

## zoominfo-scraper

2027-01-02 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53251068961/job/164908441383) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/zoominfo-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_company_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/zoominfo-scraper/zoominfo.py#L73) |
| `test_directory_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/zoominfo-scraper/zoominfo.py#L109) |
| `test_faq_scraping` | [`API_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/zoominfo-scraper/zoominfo.py#L137) → [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/zoominfo-scraper/zoominfo.py#L137) |

## zoopla-scraper

2027-01-02 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53251068961/job/164908441357) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/zoopla-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/zoopla-scraper/zoopla.py#L218) |
| `test_properties_scraping` | `PASS` |

## zoro-scraper

2027-01-02 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/53251068961/job/164908441582) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/zoro-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/zoro-scraper/zoro.py#L439) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/8b6fbb7f95e680b91af2b3cc35204de429f5ca7e/zoro-scraper/zoro.py#L439) |
