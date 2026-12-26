# Live scraper checks

**107/215 tests passed** across 80 site suites.

Each site shows its most recent full suite. Dates are UTC. DHL is excluded. The last attempt determines each test result. CDP_UNAVAILABLE means a required temporary browser session could not be created. NO_RESULT means no result was recorded.

31 failed · 22 partial · 27 passed

## Results by final attempt

| Result | Tests |
| --- | ---: |
| `PASS` | 107 |
| `TARGET_BLOCKED` | 79 |
| `ERR_PROXY_AUTH_REQUESTED` | 7 |
| `TARGET_RATE_LIMIT` | 6 |
| `ASSERTION` | 5 |
| `VALUE_ERROR` | 4 |
| `ACTION_FAILED` | 3 |
| `DATA_MISSING` | 2 |
| `BROWSER_ERROR` | 1 |
| `API_ERROR` | 1 |

`TARGET_BLOCKED` indicates a site refusal or verification page. `TARGET_RATE_LIMIT` records a target HTTP 429. Older reports use `RATE_LIMIT` for both API and target throttling. A successful CDP probe only confirms browser availability.

## airbnb-scraper

2026-12-26 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51898312860/job/160455784482) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/233e4b7d0b86db8f34066da43e78d6dac43f9cee/airbnb-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | `PASS` |
| `test_property_scraping` | [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/airbnb-scraper/test.py#L29) → [`ERR_PROXY_AUTH_REQUESTED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/airbnb-scraper/airbnb.py#L38) |

## airfrance-scraper

2026-12-26 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51898312860/job/160455784473) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/233e4b7d0b86db8f34066da43e78d6dac43f9cee/airfrance-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_flights` | [`EXCEPTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/airfrance-scraper/airfrance.py#L297) → `PASS` |

## aliexpress-scraper

2026-12-26 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51898312860/job/160455784495) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/233e4b7d0b86db8f34066da43e78d6dac43f9cee/aliexpress-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`DATA_MISSING`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/aliexpress-scraper/aliexpress.py#L145) → [`ERR_TUNNEL_CONNECTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/aliexpress-scraper/aliexpress.py#L198) → `PASS` |
| `test_search_scraping` | `PASS` |
| `test_review_scraping` | [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/aliexpress-scraper/test.py#L136) → [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/aliexpress-scraper/test.py#L136) |
| `test_category_scraping` | `PASS` |

## allegro-scraper

2026-12-26 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51898312860/job/160455784449) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/233e4b7d0b86db8f34066da43e78d6dac43f9cee/allegro-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/allegro-scraper/allegro.py#L196) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/allegro-scraper/allegro.py#L196) |

## amazon-scraper

2026-12-26 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51898312860/job/160455784501) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/233e4b7d0b86db8f34066da43e78d6dac43f9cee/amazon-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/amazon-scraper/test.py#L34) → [`VALUE_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/amazon-scraper/amazon.py#L1075) |
| `test_search_scraping` | `PASS` |
| `test_review_scraping` | [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/amazon-scraper/test.py#L112) → [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/amazon-scraper/test.py#L112) |

## app-store-scraper

2026-12-26 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51898312860/job/160455784476) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/233e4b7d0b86db8f34066da43e78d6dac43f9cee/app-store-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_app_scraping` | `PASS` |
| `test_reviews_scraping` | `PASS` |

## autoscout24-scraper

2026-12-26 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51898312860/job/160455784524) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/233e4b7d0b86db8f34066da43e78d6dac43f9cee/autoscout24-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_listings_scraping` | `PASS` |
| `test_car_details_scraping` | `PASS` |

## bestbuy-scraper

2026-12-26 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51898312860/job/160455784661) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/233e4b7d0b86db8f34066da43e78d6dac43f9cee/bestbuy-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | `PASS` |
| `test_sitemap_scraping` | `PASS` |
| `test_review_scraping` | `PASS` |
| `test_search_scraping` | [`TIMEOUT`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/bestbuy-scraper/bestbuy.py#L328) → [`TIMEOUT`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/bestbuy-scraper/bestbuy.py#L370) → `PASS` |

## bing-scraper

2026-12-26 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51898312860/job/160455784494) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/233e4b7d0b86db8f34066da43e78d6dac43f9cee/bing-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_serp_scraping` | [`BROWSER_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/bing-scraper/bing.py#L111) → [`BROWSER_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/bing-scraper/bing.py#L100) → [`BROWSER_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/bing-scraper/bing.py#L111) |
| `test_keyword_scraping` | [`BROWSER_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/bing-scraper/bing.py#L125) → [`BROWSER_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/bing-scraper/bing.py#L125) → `PASS` |

## bookingcom-scraper

2026-12-26 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51898312860/job/160455784548) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/233e4b7d0b86db8f34066da43e78d6dac43f9cee/bookingcom-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | [`ACTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/bookingcom-scraper/bookingcom.py#L81) → `PASS` |
| `test_hotel_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/bookingcom-scraper/bookingcom.py#L574) |
| `test_hotel_reviews_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/bookingcom-scraper/bookingcom.py#L713) |

## capterra-scraper

2026-12-26 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51898312860/job/160455784584) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/233e4b7d0b86db8f34066da43e78d6dac43f9cee/capterra-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_category_scraping` | `PASS` |
| `test_review_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/capterra-scraper/capterra.py#L295) |

## chatgpt-scraper

2026-12-26 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51898312860/job/160455784529) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/233e4b7d0b86db8f34066da43e78d6dac43f9cee/chatgpt-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_conversation` | `PASS` |

## crunchbase-scraper

2026-12-26 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51898312860/job/160455784537) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/233e4b7d0b86db8f34066da43e78d6dac43f9cee/crunchbase-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_company_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/crunchbase-scraper/crunchbase.py#L65) |
| `test_person_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/crunchbase-scraper/crunchbase.py#L72) |

## digikey-scraper

2026-12-26 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51898312860/job/160455784558) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/233e4b7d0b86db8f34066da43e78d6dac43f9cee/digikey-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/digikey-scraper/digikey.py#L276) |
| `test_category_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/digikey-scraper/digikey.py#L292) |
| `test_search_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/digikey-scraper/digikey.py#L378) |

## domaincom-scraper

2026-12-26 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51898312860/job/160455784492) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/233e4b7d0b86db8f34066da43e78d6dac43f9cee/domaincom-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_properties_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/domaincom-scraper/domaincom.py#L151) |
| `test_search_scraping` | [`DATA_MISSING`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/domaincom-scraper/domaincom.py#L38) → [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/domaincom-scraper/domaincom.py#L163) |

## ebay-scraper

2026-12-26 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51898312860/job/160455784502) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/233e4b7d0b86db8f34066da43e78d6dac43f9cee/ebay-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/ebay-scraper/ebay.py#L119) |
| `test_product_variants_scraping` | `PASS` |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/ebay-scraper/ebay.py#L119) |

## emirates-scraper

2026-12-26 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51898312860/job/160455784541) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/233e4b7d0b86db8f34066da43e78d6dac43f9cee/emirates-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_flights` | `PASS` |

## etsy-scraper

2026-12-26 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51898312860/job/160455784518) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/233e4b7d0b86db8f34066da43e78d6dac43f9cee/etsy-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/etsy-scraper/etsy.py#L88) |
| `test_shop_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/etsy-scraper/etsy.py#L88) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/etsy-scraper/etsy.py#L88) |

## expedia-scraper

2026-12-26 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51898312860/job/160455784530) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/233e4b7d0b86db8f34066da43e78d6dac43f9cee/expedia-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_hotel_search` | [`TARGET_RATE_LIMIT` (HTTP_429)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/expedia-scraper/expedia.py#L257) |
| `test_scrape_flight_search` | [`TARGET_RATE_LIMIT` (HTTP_429)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/expedia-scraper/expedia.py#L304) |

## facebook-scraper

2026-12-26 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51898312860/job/160455784543) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/233e4b7d0b86db8f34066da43e78d6dac43f9cee/facebook-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_page_scraping` | `PASS` |
| `test_marketplace_scraping` | `PASS` |
| `test_events_scraping` | `PASS` |
| `test_group_posts_scraping` | `PASS` |

## fashionphile-scraper

2026-12-26 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51898312860/job/160455784564) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/233e4b7d0b86db8f34066da43e78d6dac43f9cee/fashionphile-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |

## g2-scraper

2026-12-26 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51898312860/job/160455784485) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/233e4b7d0b86db8f34066da43e78d6dac43f9cee/g2-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_review_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/g2-scraper/g2.py#L223) |
| `test_search_scraping` | `PASS` |
| `test_alternative_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/g2-scraper/g2.py#L316) |

## glassdoor-scraper

2026-12-26 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51898312860/job/160455786284) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/233e4b7d0b86db8f34066da43e78d6dac43f9cee/glassdoor-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_find_companies` | `PASS` |
| `test_job_scraping` | `PASS` |
| `test_salary_scraping` | `PASS` |
| `test_review_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/glassdoor-scraper/glassdoor.py#L146) |

## goat-scraper

2026-12-26 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51898312860/job/160455786339) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/233e4b7d0b86db8f34066da43e78d6dac43f9cee/goat-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TYPE_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/goat-scraper/goat.py#L55) → `PASS` |
| `test_search_scraping` | `PASS` |

## goibibo-scraper

2026-12-26 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51898312860/job/160455786306) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/233e4b7d0b86db8f34066da43e78d6dac43f9cee/goibibo-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_hotel_search_scraping` | `PASS` |
| `test_flight_search_scraping` | `PASS` |

## goodreads-scraper

2026-12-26 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51898312860/job/160455786296) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/233e4b7d0b86db8f34066da43e78d6dac43f9cee/goodreads-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_book_scraping` | `PASS` |
| `test_review_scraping` | `PASS` |
| `test_search_scraping` | [`ERR_PROXY_AUTH_REQUESTED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/goodreads-scraper/goodreads.py#L37) |
| `test_list_scraping` | `PASS` |

## google-flights-scraper

2026-12-26 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51898312860/job/160455786331) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/233e4b7d0b86db8f34066da43e78d6dac43f9cee/google-flights-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_flights` | [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/google-flights-scraper/test.py#L83) → `PASS` |
| `test_scrape_price_insights` | [`ACTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/google-flights-scraper/google_flights.py#L423) → `PASS` |

## google-jobs-scraper

2026-12-26 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51898312860/job/160455786359) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/233e4b7d0b86db8f34066da43e78d6dac43f9cee/google-jobs-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/google-jobs-scraper/google_jobs.py#L176) |

## google-play-scraper

2026-12-26 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51898312860/job/160455786347) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/233e4b7d0b86db8f34066da43e78d6dac43f9cee/google-play-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_app_scraping` | `PASS` |
| `test_reviews_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |

## google-scraper

2026-12-26 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51898312860/job/160455786349) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/233e4b7d0b86db8f34066da43e78d6dac43f9cee/google-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_serp_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/google-scraper/google.py#L185) |
| `test_keyword_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/google-scraper/google.py#L185) |
| `test_place_url_scraping` | `PASS` |
| `test_place_scraping` | [`ACTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/google-scraper/google.py#L90) → [`ACTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/google-scraper/google.py#L90) |
| `test_ai_mode_scraping` | [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/google-scraper/test.py#L175) → [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/google-scraper/test.py#L175) |

## homegate-scraper

2026-12-26 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51898312860/job/160455786458) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/233e4b7d0b86db8f34066da43e78d6dac43f9cee/homegate-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_properties_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/homegate-scraper/homegate.py#L81) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/homegate-scraper/homegate.py#L81) |

## idealista-scraper

2026-12-26 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51898312860/job/160455786473) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/233e4b7d0b86db8f34066da43e78d6dac43f9cee/idealista-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_idealista_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/idealista-scraper/idealista.py#L172) |
| `test_provinces_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/idealista-scraper/idealista.py#L114) |
| `test_search_scraping` | `PASS` |

## idealo-scraper

2026-12-26 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51898312860/job/160455787394) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/233e4b7d0b86db8f34066da43e78d6dac43f9cee/idealo-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |
| `test_manufacturer_scraping` | `PASS` |
| `test_price_history_scraping` | [`API_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/idealo-scraper/idealo.py#L55) → [`API_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/idealo-scraper/idealo.py#L55) |

## imdb-scraper

2026-12-26 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51898312860/job/160455787559) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/233e4b7d0b86db8f34066da43e78d6dac43f9cee/imdb-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_title_scraping` | `PASS` |
| `test_review_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |
| `test_chart_scraping` | `PASS` |
| `test_person_scraping` | `PASS` |

## immobilienscout24-scraper

2026-12-26 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51898312860/job/160455787715) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/233e4b7d0b86db8f34066da43e78d6dac43f9cee/immobilienscout24-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_properties_scraping` | [`TARGET_BLOCKED` (HTTP_401)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/immobilienscout24-scraper/immobilienscout24.py#L161) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_401)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/immobilienscout24-scraper/immobilienscout24.py#L161) |

## immoscout24-scraper

2026-12-26 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51898312860/job/160455787740) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/233e4b7d0b86db8f34066da43e78d6dac43f9cee/immoscout24-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_properties_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/immoscout24-scraper/immoscout24.py#L98) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/immoscout24-scraper/immoscout24.py#L98) |

## immowelt-scraper

2026-12-26 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51898312860/job/160455787749) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/233e4b7d0b86db8f34066da43e78d6dac43f9cee/immowelt-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_properties_scraping` | `PASS` |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/immowelt-scraper/immowelt.py#L132) |

## imovelweb-scraper

2026-12-26 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51898312860/job/160455787753) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/233e4b7d0b86db8f34066da43e78d6dac43f9cee/imovelweb-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | `PASS` |
| `test_property_scraping` | `PASS` |

## indeed-scraper

2026-12-26 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51898312860/job/160455787693) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/233e4b7d0b86db8f34066da43e78d6dac43f9cee/indeed-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_401)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/indeed-scraper/indeed.py#L54) |
| `test_job_scraping` | [`TARGET_BLOCKED` (HTTP_401)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/indeed-scraper/indeed.py#L114) |

## instagram-scraper

2026-12-26 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51898312860/job/160455787858) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/233e4b7d0b86db8f34066da43e78d6dac43f9cee/instagram-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_user_scraping` | `PASS` |
| `test_post_scraping` | `PASS` |
| `test_user_post_scraping` | [`TARGET_BLOCKED` (HTTP_401)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/instagram-scraper/instagram.py#L276) |
| `test_post_comments_scraping` | `PASS` |

## kayak-scraper

2026-12-26 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51898312860/job/160455788035) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/233e4b7d0b86db8f34066da43e78d6dac43f9cee/kayak-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_roundtrip` | `PASS` |

## leboncoin-scraper

2026-12-26 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51898312860/job/160455787975) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/233e4b7d0b86db8f34066da43e78d6dac43f9cee/leboncoin-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | `PASS` |
| `test_ad_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/leboncoin-scraper/leboncoin.py#L61) |

## linkedin-scraper

2026-12-26 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51898312860/job/160455789024) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/233e4b7d0b86db8f34066da43e78d6dac43f9cee/linkedin-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_profile_scraping` | `PASS` |
| `test_company_scraping` | `PASS` |
| `test_job_search_scraping` | `PASS` |
| `test_job_page_scraping` | `PASS` |
| `test_article_scraping` | `PASS` |

## loopnet-scraper

2026-12-26 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51898312860/job/160455789097) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/233e4b7d0b86db8f34066da43e78d6dac43f9cee/loopnet-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_listing_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/loopnet-scraper/loopnet.py#L141) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/loopnet-scraper/loopnet.py#L201) |

## lowes-scraper

2026-12-26 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51898312860/job/160455789266) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/233e4b7d0b86db8f34066da43e78d6dac43f9cee/lowes-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/lowes-scraper/lowes.py#L133) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/lowes-scraper/lowes.py#L190) |
| `test_store_locations_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/lowes-scraper/lowes.py#L257) |

## maersk-scraper

2026-12-26 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51898312860/job/160455789258) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/233e4b7d0b86db8f34066da43e78d6dac43f9cee/maersk-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_tracking` | `PASS` |
| `test_scrape_schedule_search` | `PASS` |

## marriott-scraper

2026-12-26 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51898312860/job/160455789315) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/233e4b7d0b86db8f34066da43e78d6dac43f9cee/marriott-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/marriott-scraper/marriott.py#L274) |
| `test_hotel_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/marriott-scraper/marriott.py#L157) |

## mouser-scraper

2026-12-26 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51898312860/job/160455789499) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/233e4b7d0b86db8f34066da43e78d6dac43f9cee/mouser-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/mouser-scraper/mouser.py#L241) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/mouser-scraper/mouser.py#L241) |

## naver-scraper

2026-12-26 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51898312860/job/160455789516) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/233e4b7d0b86db8f34066da43e78d6dac43f9cee/naver-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_web_search_scraping` | `PASS` |
| `test_image_search_scraping` | `PASS` |
| `test_blog_post_scraping` | `PASS` |
| `test_news_article_scraping` | `PASS` |

## nordstorm-scraper

2026-12-26 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51898312860/job/160455789731) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/233e4b7d0b86db8f34066da43e78d6dac43f9cee/nordstorm-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`DATA_MISSING`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/nordstorm-scraper/nordstorm.py#L104) → [`DATA_MISSING`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/nordstorm-scraper/nordstorm.py#L104) |
| `test_search_scraping` | [`DATA_MISSING`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/nordstorm-scraper/nordstorm.py#L104) → [`DATA_MISSING`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/nordstorm-scraper/nordstorm.py#L104) |

## perplexity-scraper

2026-12-26 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51898312860/job/160455789687) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/233e4b7d0b86db8f34066da43e78d6dac43f9cee/perplexity-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_answer` | [`VALUE_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/perplexity-scraper/perplexity.py#L200) → [`VALUE_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/perplexity-scraper/perplexity.py#L200) |

## pinterest-scraper

2026-12-26 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51898312860/job/160455789824) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/233e4b7d0b86db8f34066da43e78d6dac43f9cee/pinterest-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | [`VALUE_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/pinterest-scraper/pinterest.py#L330) → `PASS` |
| `test_board_scraping` | `PASS` |
| `test_profile_scraping` | `PASS` |
| `test_pin_scraping` | `PASS` |
| `test_download_images` | [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/pinterest-scraper/test.py#L125) → [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/pinterest-scraper/test.py#L125) |

## realestatecom-scraper

2026-12-26 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51898312860/job/160455790546) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/233e4b7d0b86db8f34066da43e78d6dac43f9cee/realestatecom-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_properties_scraping` | [`TARGET_RATE_LIMIT` (HTTP_429)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/realestatecom-scraper/realestate.py#L108) |
| `test_search_scraping` | [`TARGET_RATE_LIMIT` (HTTP_429)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/realestatecom-scraper/realestate.py#L108) |

## realtorcom-scraper

2026-12-26 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51898312860/job/160455790659) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/233e4b7d0b86db8f34066da43e78d6dac43f9cee/realtorcom-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_property_scraping` | [`TARGET_RATE_LIMIT` (HTTP_429)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/realtorcom-scraper/realtorcom.py#L93) |
| `test_search_scraping` | [`TARGET_RATE_LIMIT` (HTTP_429)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/realtorcom-scraper/realtorcom.py#L249) |
| `test_feed_scraping` | `PASS` |

## reddit-scraper

2026-12-26 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51898312860/job/160455790680) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/233e4b7d0b86db8f34066da43e78d6dac43f9cee/reddit-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_subreddit_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/reddit-scraper/reddit.py#L182) |
| `test_post_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/reddit-scraper/reddit.py#L281) |
| `test_user_post_scraping` | [`ERR_PROXY_AUTH_REQUESTED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/reddit-scraper/reddit.py#L94) |
| `test_user_comment_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/reddit-scraper/reddit.py#L94) |

## redfin-scraper

2026-12-26 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51898312860/job/160455790731) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/233e4b7d0b86db8f34066da43e78d6dac43f9cee/redfin-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_properties_for_sale_scraping` | `PASS` |
| `test_properties_for_rent_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |

## rightmove-scraper

2026-12-26 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51898312860/job/160455790695) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/233e4b7d0b86db8f34066da43e78d6dac43f9cee/rightmove-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | `PASS` |
| `test_properties_scraping` | `PASS` |

## rs-online-scraper

2026-12-26 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51898312860/job/160455790809) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/233e4b7d0b86db8f34066da43e78d6dac43f9cee/rs-online-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/rs-online-scraper/rs_online.py#L214) |
| `test_category_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/rs-online-scraper/rs_online.py#L229) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/rs-online-scraper/rs_online.py#L256) |

## seloger-scraper

2026-12-26 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51898312860/job/160455791003) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/233e4b7d0b86db8f34066da43e78d6dac43f9cee/seloger-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/seloger-scraper/seloger.py#L151) |
| `test_property_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/seloger-scraper/seloger.py#L180) |

## shopify-scraper

2026-12-26 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51898312860/job/160455791060) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/233e4b7d0b86db8f34066da43e78d6dac43f9cee/shopify-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_preflight_scraping` | `PASS` |
| `test_catalog_scraping` | `PASS` |
| `test_collection_scraping` | `PASS` |
| `test_product_page_scraping` | [`ERR_TUNNEL_CONNECTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/shopify-scraper/shopify.py#L366) → `PASS` |
| `test_product_urls_scraping` | `PASS` |

## similarweb-scraper

2026-12-26 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51898312860/job/160455791072) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/233e4b7d0b86db8f34066da43e78d6dac43f9cee/similarweb-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_website_scraping` | [`ERR_PROXY_AUTH_REQUESTED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/similarweb-scraper/similarweb.py#L55) |
| `test_website_compare_scraping` | `PASS` |
| `test_trend_scraping` | `PASS` |
| `test_sitemap_scraping` | `PASS` |

## skyscanner-scraper

2026-12-26 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51898312860/job/160455791243) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/233e4b7d0b86db8f34066da43e78d6dac43f9cee/skyscanner-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_flights_oneway` | [`ERR_PROXY_AUTH_REQUESTED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/skyscanner-scraper/skyscanner.py#L239) |

## stockx-scraper

2026-12-26 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51898312860/job/160455791872) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/233e4b7d0b86db8f34066da43e78d6dac43f9cee/stockx-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/stockx-scraper/stockx.py#L71) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/stockx-scraper/stockx.py#L91) |

## target-scraper

2026-12-26 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51898312860/job/160455792043) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/233e4b7d0b86db8f34066da43e78d6dac43f9cee/target-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | `PASS` |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_435)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/target-scraper/target.py#L59) |
| `test_availability_scraping` | [`TARGET_BLOCKED` (HTTP_435)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/target-scraper/target.py#L59) |
| `test_store_locations_sitemap` | `PASS` |
| `test_store_locations` | [`TARGET_BLOCKED` (HTTP_435)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/target-scraper/target.py#L59) |

## threads-scraper

2026-12-26 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51898312860/job/160455792031) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/233e4b7d0b86db8f34066da43e78d6dac43f9cee/threads-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_thread_scraping` | `PASS` |
| `test_user_scraping` | `PASS` |

## ticketmaster-scraper

2026-12-26 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51898312860/job/160455792199) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/233e4b7d0b86db8f34066da43e78d6dac43f9cee/ticketmaster-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_artist_scraping` | `PASS` |
| `test_discovery_scraping` | `PASS` |

## tiktok-scraper

2026-12-26 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51898312860/job/160455792227) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/233e4b7d0b86db8f34066da43e78d6dac43f9cee/tiktok-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_comment_scraping` | `PASS` |
| `test_post_scraping` | [`ERR_PROXY_AUTH_REQUESTED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/tiktok-scraper/tiktok.py#L63) |
| `test_profile_scraping` | `PASS` |
| `test_search_scraping` | [`TIMEOUT`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/tiktok-scraper/tiktok.py#L205) → `PASS` |
| `test_channel_scraping` | [`ACTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/tiktok-scraper/tiktok.py#L260) → [`ACTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/tiktok-scraper/tiktok.py#L260) |

## tripadvisor-scraper

2026-12-26 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51898312860/job/160455792171) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/233e4b7d0b86db8f34066da43e78d6dac43f9cee/tripadvisor-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_hotel_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/tripadvisor-scraper/tripadvisor.py#L282) |
| `test_location_data_scraping` | [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/tripadvisor-scraper/test.py#L82) → [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/tripadvisor-scraper/test.py#L82) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/tripadvisor-scraper/tripadvisor.py#L167) |

## trustpilot-scraper

2026-12-26 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51898312860/job/160455792423) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/233e4b7d0b86db8f34066da43e78d6dac43f9cee/trustpilot-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_company_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/trustpilot-scraper/trustpilot.py#L50) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/trustpilot-scraper/trustpilot.py#L63) |
| `test_review_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/trustpilot-scraper/trustpilot.py#L89) |

## twitter-scraper

2026-12-26 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51898312860/job/160455792515) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/233e4b7d0b86db8f34066da43e78d6dac43f9cee/twitter-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_tweet_scraping` | `PASS` |
| `test_user_scraping` | `PASS` |

## vestiairecollective-scraper

2026-12-26 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51898312860/job/160455792529) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/233e4b7d0b86db8f34066da43e78d6dac43f9cee/vestiairecollective-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`VALUE_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/vestiairecollective-scraper/vestiairecollective.py#L44) → [`VALUE_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/vestiairecollective-scraper/vestiairecollective.py#L44) |
| `test_search_scraping` | [`VALUE_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/vestiairecollective-scraper/vestiairecollective.py#L44) → [`VALUE_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/vestiairecollective-scraper/vestiairecollective.py#L44) |

## walmart-scraper

2026-12-26 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51898312860/job/160455792768) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/233e4b7d0b86db8f34066da43e78d6dac43f9cee/walmart-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |

## wellfound-scraper

2026-12-26 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51898312860/job/160455793369) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/233e4b7d0b86db8f34066da43e78d6dac43f9cee/wellfound-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_company_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |

## yellowpages-scraper

2026-12-26 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51898312860/job/160455793568) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/233e4b7d0b86db8f34066da43e78d6dac43f9cee/yellowpages-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_page_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/yellowpages-scraper/yellowpages.py#L136) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/yellowpages-scraper/yellowpages.py#L123) |

## yelp-scraper

2026-12-26 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51898312860/job/160455793731) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/233e4b7d0b86db8f34066da43e78d6dac43f9cee/yelp-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_review_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/yelp-scraper/yelp.py#L84) |
| `test_page_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/yelp-scraper/yelp.py#L84) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/yelp-scraper/yelp.py#L84) |

## youtube-scraper

2026-12-26 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51898312860/job/160455793711) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/233e4b7d0b86db8f34066da43e78d6dac43f9cee/youtube-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_video_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/youtube-scraper/youtube.py#L165) |
| `test_comment_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/youtube-scraper/youtube.py#L165) |
| `test_channel_scraping` | [`ACTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/youtube-scraper/youtube.py#L381) → [`TIMEOUT`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/youtube-scraper/youtube.py#L381) → [`ACTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/youtube-scraper/youtube.py#L381) |
| `test_channel_videos_scraping` | [`ERR_PROXY_AUTH_REQUESTED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/youtube-scraper/youtube.py#L445) |
| `test_search_scraping` | `PASS` |
| `test_shorts_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/youtube-scraper/youtube.py#L165) |
| `test_transcript_scraping` | [`TARGET_BLOCKED` (HUMAN_CHECK)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/youtube-scraper/youtube.py#L165) |

## zillow-scraper

2026-12-26 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51898312860/job/160455793721) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/233e4b7d0b86db8f34066da43e78d6dac43f9cee/zillow-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | `PASS` |
| `test_property_scraping` | `PASS` |

## zoominfo-scraper

2026-12-26 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51898312860/job/160455793855) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/233e4b7d0b86db8f34066da43e78d6dac43f9cee/zoominfo-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_company_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/zoominfo-scraper/zoominfo.py#L73) |
| `test_directory_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/zoominfo-scraper/zoominfo.py#L109) |
| `test_faq_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/zoominfo-scraper/zoominfo.py#L137) |

## zoopla-scraper

2026-12-26 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51898312860/job/160455793997) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/233e4b7d0b86db8f34066da43e78d6dac43f9cee/zoopla-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/zoopla-scraper/zoopla.py#L218) |
| `test_properties_scraping` | [`TARGET_BLOCKED` (VERIFICATION_PAGE)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/zoopla-scraper/zoopla.py#L154) |

## zoro-scraper

2026-12-26 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51898312860/job/160455794155) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/233e4b7d0b86db8f34066da43e78d6dac43f9cee/zoro-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/zoro-scraper/zoro.py#L439) |
| `test_search_scraping` | [`TARGET_BLOCKED` (HTTP_403)](https://github.com/AdsCrawl/adscrawl-scrapers/blob/233e4b7d0b86db8f34066da43e78d6dac43f9cee/zoro-scraper/zoro.py#L439) |
