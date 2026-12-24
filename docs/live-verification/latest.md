# Live scraper checks

Each site shows its most recent full suite. Dates are UTC. DHL is excluded. The last attempt determines each test result. CDP_UNAVAILABLE means a required temporary browser session could not be created. NO_RESULT means no result was recorded.

35 failed · 19 partial · 26 passed

## airbnb-scraper

2026-12-24 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51513558799/job/159200920489) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/airbnb-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | `PASS` |
| `test_property_scraping` | [`API_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/airbnb-scraper/airbnb.py#L406) → [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/airbnb-scraper/test.py#L29) |

## airfrance-scraper

2026-12-24 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51513558799/job/159200920529) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/airfrance-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_flights` | [`EXCEPTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/airfrance-scraper/airfrance.py#L297) → [`EXCEPTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/airfrance-scraper/airfrance.py#L297) |

## aliexpress-scraper

2026-12-24 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51513558799/job/159200920566) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/aliexpress-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`DATA_MISSING`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/aliexpress-scraper/aliexpress.py#L145) → `PASS` |
| `test_search_scraping` | [`INDEX_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/aliexpress-scraper/aliexpress.py#L49) → `PASS` |
| `test_review_scraping` | [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/aliexpress-scraper/test.py#L136) → [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/aliexpress-scraper/test.py#L136) |
| `test_category_scraping` | `PASS` |

## allegro-scraper

2026-12-24 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51513558799/job/159200920748) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/allegro-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/allegro-scraper/allegro.py#L196) |
| `test_search_scraping` | [`TARGET_BLOCKED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/allegro-scraper/allegro.py#L196) |

## amazon-scraper

2026-12-24 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51513558799/job/159200920630) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/amazon-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/amazon-scraper/test.py#L34) → [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/amazon-scraper/test.py#L34) |
| `test_search_scraping` | `PASS` |
| `test_review_scraping` | [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/amazon-scraper/test.py#L112) → [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/amazon-scraper/test.py#L112) |

## app-store-scraper

2026-12-24 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51513558799/job/159200920565) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/app-store-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_app_scraping` | `PASS` |
| `test_reviews_scraping` | `PASS` |

## autoscout24-scraper

2026-12-24 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51513558799/job/159200920605) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/autoscout24-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_listings_scraping` | `PASS` |
| `test_car_details_scraping` | `PASS` |

## bestbuy-scraper

2026-12-24 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51566337928/job/159374208512) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/bestbuy-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`ERR_HTTP2_PROTOCOL_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/bestbuy-scraper/bestbuy.py#L164) → [`ERR_HTTP2_PROTOCOL_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/bestbuy-scraper/bestbuy.py#L164) → [`ERR_HTTP2_PROTOCOL_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/bestbuy-scraper/bestbuy.py#L164) |
| `test_sitemap_scraping` | `PASS` |
| `test_review_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |

## bing-scraper

2026-12-24 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51566337928/job/159374208544) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/bing-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_serp_scraping` | [`BROWSER_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/bing-scraper/bing.py#L108) → [`BROWSER_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/bing-scraper/bing.py#L108) → [`BROWSER_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/bing-scraper/bing.py#L108) |
| `test_keyword_scraping` | `PASS` |

## bookingcom-scraper

2026-12-24 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51513558799/job/159200920543) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/bookingcom-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/bookingcom-scraper/test.py#L27) → [`VALUE_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/bookingcom-scraper/bookingcom.py#L112) |
| `test_hotel_scraping` | [`TARGET_BLOCKED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/bookingcom-scraper/bookingcom.py#L574) |
| `test_hotel_reviews_scraping` | [`TARGET_BLOCKED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/bookingcom-scraper/bookingcom.py#L713) |

## capterra-scraper

2026-12-24 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51513558799/job/159200920599) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/capterra-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_category_scraping` | `PASS` |
| `test_review_scraping` | [`TARGET_BLOCKED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/capterra-scraper/capterra.py#L295) |

## chatgpt-scraper

2026-12-24 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51513558799/job/159200920607) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/chatgpt-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_conversation` | `PASS` |

## crunchbase-scraper

2026-12-24 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51566337928/job/159374208447) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/crunchbase-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_company_scraping` | [`TARGET_BLOCKED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/crunchbase-scraper/crunchbase.py#L65) |
| `test_person_scraping` | [`TARGET_BLOCKED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/crunchbase-scraper/crunchbase.py#L72) |

## digikey-scraper

2026-12-24 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51513558799/job/159200920611) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/digikey-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/digikey-scraper/digikey.py#L276) |
| `test_category_scraping` | [`TARGET_BLOCKED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/digikey-scraper/digikey.py#L292) |
| `test_search_scraping` | [`TARGET_BLOCKED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/digikey-scraper/digikey.py#L378) |

## domaincom-scraper

2026-12-24 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51566337928/job/159374208445) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/domaincom-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_properties_scraping` | [`TARGET_BLOCKED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/domaincom-scraper/domaincom.py#L151) |
| `test_search_scraping` | [`BROWSER_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/domaincom-scraper/domaincom.py#L163) → [`TARGET_BLOCKED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/domaincom-scraper/domaincom.py#L163) |

## ebay-scraper

2026-12-24 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51513558799/job/159200920719) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/ebay-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | `PASS` |
| `test_product_variants_scraping` | `PASS` |
| `test_search_scraping` | [`TARGET_BLOCKED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/ebay-scraper/ebay.py#L119) |

## emirates-scraper

2026-12-24 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51513558799/job/159200920627) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/emirates-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_flights` | `PASS` |

## etsy-scraper

2026-12-24 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51513558799/job/159200920537) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/etsy-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/etsy-scraper/etsy.py#L88) |
| `test_shop_scraping` | [`TARGET_BLOCKED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/etsy-scraper/etsy.py#L88) |
| `test_search_scraping` | [`TARGET_BLOCKED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/etsy-scraper/etsy.py#L88) |

## expedia-scraper

2026-12-24 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51513558799/job/159200920659) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/expedia-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_hotel_search` | [`RATE_LIMIT`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/expedia-scraper/expedia.py#L257) → [`RATE_LIMIT`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/expedia-scraper/expedia.py#L257) → [`RATE_LIMIT`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/expedia-scraper/expedia.py#L257) |
| `test_scrape_flight_search` | [`RATE_LIMIT`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/expedia-scraper/expedia.py#L304) → [`RATE_LIMIT`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/expedia-scraper/expedia.py#L304) → [`RATE_LIMIT`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/expedia-scraper/expedia.py#L304) |

## facebook-scraper

2026-12-24 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51513558799/job/159200920597) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/facebook-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_page_scraping` | `PASS` |
| `test_marketplace_scraping` | `PASS` |
| `test_events_scraping` | `PASS` |
| `test_group_posts_scraping` | `PASS` |

## fashionphile-scraper

2026-12-24 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51566337928/job/159374208420) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/fashionphile-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |

## g2-scraper

2026-12-24 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51566337928/job/159374208427) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/g2-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_review_scraping` | [`TARGET_BLOCKED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/g2-scraper/g2.py#L191) |
| `test_search_scraping` | [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/g2-scraper/test.py#L108) → [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/g2-scraper/test.py#L108) |
| `test_alternative_scraping` | [`TARGET_BLOCKED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/g2-scraper/g2.py#L284) |

## glassdoor-scraper

2026-12-24 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51513558799/job/159200922430) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/glassdoor-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_find_companies` | [`TARGET_BLOCKED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/glassdoor-scraper/glassdoor.py#L311) |
| `test_job_scraping` | [`TARGET_BLOCKED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/glassdoor-scraper/glassdoor.py#L66) |
| `test_salary_scraping` | [`TARGET_BLOCKED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/glassdoor-scraper/glassdoor.py#L277) |
| `test_review_scraping` | [`TARGET_BLOCKED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/glassdoor-scraper/glassdoor.py#L146) |

## goat-scraper

2026-12-24 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51513558799/job/159200922810) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/goat-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`API_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/goat-scraper/goat.py#L41) → `PASS` |
| `test_search_scraping` | `PASS` |

## goibibo-scraper

2026-12-24 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51513558799/job/159200922853) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/goibibo-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_hotel_search_scraping` | `PASS` |
| `test_flight_search_scraping` | `PASS` |

## goodreads-scraper

2026-12-24 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51566337928/job/159374208490) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/goodreads-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_book_scraping` | `PASS` |
| `test_review_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |
| `test_list_scraping` | `PASS` |

## google-flights-scraper

2026-12-24 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51513558799/job/159200922927) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/google-flights-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_flights` | `PASS` |
| `test_scrape_price_insights` | `PASS` |

## google-jobs-scraper

2026-12-24 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51513558799/job/159200922777) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/google-jobs-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | [`TARGET_BLOCKED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/google-jobs-scraper/google_jobs.py#L176) |

## google-play-scraper

2026-12-24 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51513558799/job/159200923112) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/google-play-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_app_scraping` | `PASS` |
| `test_reviews_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |

## google-scraper

2026-12-24 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51566337928/job/159374208444) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/google-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_serp_scraping` | [`TARGET_BLOCKED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/google-scraper/google.py#L226) |
| `test_keyword_scraping` | `PASS` |
| `test_place_url_scraping` | `PASS` |
| `test_place_scraping` | [`ACTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/google-scraper/google.py#L90) → [`ACTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/google-scraper/google.py#L90) |
| `test_ai_mode_scraping` | [`TARGET_BLOCKED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/google-scraper/google.py#L363) |

## homegate-scraper

2026-12-24 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51566337928/job/159374208395) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/homegate-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_properties_scraping` | [`TARGET_BLOCKED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/homegate-scraper/homegate.py#L81) |
| `test_search_scraping` | [`TARGET_BLOCKED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/homegate-scraper/homegate.py#L81) |

## idealista-scraper

2026-12-24 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51513558799/job/159200923221) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/idealista-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_idealista_scraping` | [`TARGET_BLOCKED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/idealista-scraper/test.py#L95) |
| `test_provinces_scraping` | [`TARGET_BLOCKED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/idealista-scraper/idealista.py#L114) |
| `test_search_scraping` | [`TARGET_BLOCKED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/idealista-scraper/idealista.py#L188) |

## idealo-scraper

2026-12-24 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51566337928/job/159374208630) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/idealo-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/idealo-scraper/test.py#L101) → [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/idealo-scraper/test.py#L101) |
| `test_search_scraping` | `PASS` |
| `test_manufacturer_scraping` | `PASS` |
| `test_price_history_scraping` | `PASS` |

## imdb-scraper

2026-12-24 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51566337928/job/159374208599) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/imdb-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_title_scraping` | `PASS` |
| `test_review_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |
| `test_chart_scraping` | `PASS` |
| `test_person_scraping` | `PASS` |

## immobilienscout24-scraper

2026-12-24 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51566337928/job/159374208432) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/immobilienscout24-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_properties_scraping` | [`BROWSER_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/immobilienscout24-scraper/immobilienscout24.py#L161) → [`TARGET_BLOCKED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/immobilienscout24-scraper/immobilienscout24.py#L161) |
| `test_search_scraping` | [`TARGET_BLOCKED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/immobilienscout24-scraper/immobilienscout24.py#L161) |

## immoscout24-scraper

2026-12-24 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51566337928/job/159374208591) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/immoscout24-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_properties_scraping` | [`TARGET_BLOCKED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/immoscout24-scraper/immoscout24.py#L98) |
| `test_search_scraping` | [`TARGET_BLOCKED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/immoscout24-scraper/immoscout24.py#L98) |

## immowelt-scraper

2026-12-24 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51566337928/job/159374208488) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/immowelt-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_properties_scraping` | [`TARGET_BLOCKED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/immowelt-scraper/immowelt.py#L132) |
| `test_search_scraping` | [`TARGET_BLOCKED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/immowelt-scraper/immowelt.py#L132) |

## imovelweb-scraper

2026-12-24 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51566337928/job/159374208421) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/imovelweb-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | `PASS` |
| `test_property_scraping` | [`ERR_PROXY_AUTH_REQUESTED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/imovelweb-scraper/imovelweb.py#L113) |

## indeed-scraper

2026-12-24 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51566337928/job/159374208529) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/indeed-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | [`BROWSER_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/indeed-scraper/indeed.py#L53) → [`BROWSER_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/indeed-scraper/indeed.py#L53) → [`BROWSER_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/indeed-scraper/indeed.py#L53) |
| `test_job_scraping` | [`BROWSER_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/indeed-scraper/indeed.py#L53) → [`BROWSER_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/indeed-scraper/indeed.py#L53) → [`BROWSER_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/indeed-scraper/indeed.py#L53) |

## instagram-scraper

2026-12-24 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51513558799/job/159200924889) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/instagram-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_user_scraping` | `PASS` |
| `test_post_scraping` | `PASS` |
| `test_user_post_scraping` | [`TARGET_BLOCKED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/instagram-scraper/instagram.py#L276) |
| `test_post_comments_scraping` | `PASS` |

## kayak-scraper

2026-12-24 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51513558799/job/159200925068) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/kayak-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_roundtrip` | [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/kayak-scraper/test.py#L42) → `PASS` |

## leboncoin-scraper

2026-12-24 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51566337928/job/159374208495) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/leboncoin-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | [`TARGET_BLOCKED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/leboncoin-scraper/leboncoin.py#L57) |
| `test_ad_scraping` | [`EXCEPTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/leboncoin-scraper/test.py#L18) → `PASS` |

## linkedin-scraper

2026-12-24 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51513558799/job/159200926328) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/linkedin-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_profile_scraping` | [`BROWSER_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/linkedin-scraper/linkedin.py#L93) → `PASS` |
| `test_company_scraping` | `PASS` |
| `test_job_search_scraping` | `PASS` |
| `test_job_page_scraping` | `PASS` |
| `test_article_scraping` | `PASS` |

## loopnet-scraper

2026-12-24 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51566337928/job/159374208428) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/loopnet-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_listing_scraping` | [`TARGET_BLOCKED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/loopnet-scraper/loopnet.py#L141) |
| `test_search_scraping` | [`TARGET_BLOCKED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/loopnet-scraper/loopnet.py#L201) |

## lowes-scraper

2026-12-24 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51566337928/job/159374209021) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/lowes-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/lowes-scraper/lowes.py#L133) |
| `test_search_scraping` | [`TARGET_BLOCKED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/lowes-scraper/lowes.py#L190) |
| `test_store_locations_scraping` | [`TARGET_BLOCKED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/lowes-scraper/lowes.py#L257) |

## maersk-scraper

2026-12-24 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51513558799/job/159200926709) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/maersk-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_tracking` | `PASS` |
| `test_scrape_schedule_search` | `PASS` |

## marriott-scraper

2026-12-24 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51566337928/job/159374208401) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/marriott-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | [`TARGET_BLOCKED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/marriott-scraper/marriott.py#L274) |
| `test_hotel_scraping` | [`TARGET_BLOCKED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/marriott-scraper/marriott.py#L157) |

## mouser-scraper

2026-12-24 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51566337928/job/159374208568) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/mouser-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/mouser-scraper/mouser.py#L241) |
| `test_search_scraping` | [`TARGET_BLOCKED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/mouser-scraper/mouser.py#L241) |

## naver-scraper

2026-12-24 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51513558799/job/159200927015) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/naver-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_web_search_scraping` | `PASS` |
| `test_image_search_scraping` | `PASS` |
| `test_blog_post_scraping` | `PASS` |
| `test_news_article_scraping` | `PASS` |

## nordstorm-scraper

2026-12-24 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51513558799/job/159200927127) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/nordstorm-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`DATA_MISSING`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/nordstorm-scraper/nordstorm.py#L104) → [`DATA_MISSING`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/nordstorm-scraper/nordstorm.py#L104) |
| `test_search_scraping` | [`DATA_MISSING`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/nordstorm-scraper/nordstorm.py#L104) → [`DATA_MISSING`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/nordstorm-scraper/nordstorm.py#L104) |

## perplexity-scraper

2026-12-24 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51513558799/job/159200927174) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/perplexity-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_answer` | [`VALUE_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/perplexity-scraper/perplexity.py#L200) → [`VALUE_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/perplexity-scraper/perplexity.py#L200) |

## pinterest-scraper

2026-12-24 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51513558799/job/159200927318) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/pinterest-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | `PASS` |
| `test_board_scraping` | `PASS` |
| `test_profile_scraping` | `PASS` |
| `test_pin_scraping` | `PASS` |
| `test_download_images` | [`ERR_TUNNEL_CONNECTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/pinterest-scraper/pinterest.py#L402) → [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/pinterest-scraper/test.py#L125) |

## realestatecom-scraper

2026-12-24 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51566337928/job/159374208403) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/realestatecom-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_properties_scraping` | [`RATE_LIMIT`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/realestatecom-scraper/realestate.py#L108) → [`RATE_LIMIT`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/realestatecom-scraper/realestate.py#L108) → [`RATE_LIMIT`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/realestatecom-scraper/realestate.py#L108) |
| `test_search_scraping` | [`RATE_LIMIT`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/realestatecom-scraper/realestate.py#L108) → [`RATE_LIMIT`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/realestatecom-scraper/realestate.py#L108) → [`RATE_LIMIT`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/realestatecom-scraper/realestate.py#L108) |

## realtorcom-scraper

2026-12-24 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51566337928/job/159374211389) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/realtorcom-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_property_scraping` | [`RATE_LIMIT`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/realtorcom-scraper/realtorcom.py#L93) → [`RATE_LIMIT`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/realtorcom-scraper/realtorcom.py#L93) → [`RATE_LIMIT`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/realtorcom-scraper/realtorcom.py#L93) |
| `test_search_scraping` | [`RATE_LIMIT`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/realtorcom-scraper/realtorcom.py#L249) → [`RATE_LIMIT`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/realtorcom-scraper/realtorcom.py#L249) → [`RATE_LIMIT`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/realtorcom-scraper/realtorcom.py#L249) |
| `test_feed_scraping` | `PASS` |

## reddit-scraper

2026-12-24 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51566337928/job/159374212041) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/reddit-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_subreddit_scraping` | [`TARGET_BLOCKED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/reddit-scraper/reddit.py#L165) |
| `test_post_scraping` | [`TARGET_BLOCKED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/reddit-scraper/reddit.py#L259) |
| `test_user_post_scraping` | [`TARGET_BLOCKED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/reddit-scraper/reddit.py#L93) |
| `test_user_comment_scraping` | [`TARGET_BLOCKED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/reddit-scraper/reddit.py#L93) |

## redfin-scraper

2026-12-24 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51566337928/job/159374212147) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/redfin-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_properties_for_sale_scraping` | `PASS` |
| `test_properties_for_rent_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |

## rightmove-scraper

2026-12-24 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51513558799/job/159200928716) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/rightmove-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | `PASS` |
| `test_properties_scraping` | `PASS` |

## rs-online-scraper

2026-12-24 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51566337928/job/159374212127) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/rs-online-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/rs-online-scraper/rs_online.py#L214) |
| `test_category_scraping` | [`TARGET_BLOCKED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/rs-online-scraper/rs_online.py#L229) |
| `test_search_scraping` | [`TARGET_BLOCKED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/rs-online-scraper/rs_online.py#L256) |

## seloger-scraper

2026-12-24 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51566337928/job/159374212233) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/seloger-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | [`TARGET_BLOCKED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/seloger-scraper/seloger.py#L153) |
| `test_property_scraping` | [`TARGET_BLOCKED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/seloger-scraper/seloger.py#L182) |

## shopify-scraper

2026-12-24 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51513558799/job/159200929011) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/shopify-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_preflight_scraping` | `PASS` |
| `test_catalog_scraping` | `PASS` |
| `test_collection_scraping` | `PASS` |
| `test_product_page_scraping` | `PASS` |
| `test_product_urls_scraping` | `PASS` |

## similarweb-scraper

2026-12-24 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51566337928/job/159374212156) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/similarweb-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_website_scraping` | `PASS` |
| `test_website_compare_scraping` | `PASS` |
| `test_trend_scraping` | `PASS` |
| `test_sitemap_scraping` | `PASS` |

## skyscanner-scraper

2026-12-24 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51513558799/job/159200929041) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/skyscanner-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_scrape_flights_oneway` | [`TIMEOUT`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/skyscanner-scraper/skyscanner.py#L239) → [`TIMEOUT`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/skyscanner-scraper/skyscanner.py#L239) → [`TIMEOUT`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/skyscanner-scraper/skyscanner.py#L239) |

## stockx-scraper

2026-12-24 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51566337928/job/159374212036) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/stockx-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/stockx-scraper/stockx.py#L71) |
| `test_search_scraping` | `PASS` |

## target-scraper

2026-12-24 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51566337928/job/159374212562) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/target-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`HTTP_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/target-scraper/target.py#L78) → [`HTTP_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/target-scraper/target.py#L78) |
| `test_search_scraping` | [`TIMEOUT`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/target-scraper/target.py#L394) → [`TIMEOUT`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/target-scraper/target.py#L394) → [`TIMEOUT`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/target-scraper/target.py#L394) |
| `test_availability_scraping` | [`HTTP_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/target-scraper/target.py#L245) → [`HTTP_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/target-scraper/target.py#L245) |
| `test_store_locations_sitemap` | `PASS` |
| `test_store_locations` | [`TIMEOUT`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/target-scraper/target.py#L298) → [`HTTP_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/target-scraper/target.py#L324) |

## threads-scraper

2026-12-24 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51513558799/job/159200930622) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/threads-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_thread_scraping` | `PASS` |
| `test_user_scraping` | `PASS` |

## ticketmaster-scraper

2026-12-24 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51513558799/job/159200930773) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/ticketmaster-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_artist_scraping` | `PASS` |
| `test_discovery_scraping` | [`ERR_TUNNEL_CONNECTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/ticketmaster-scraper/ticketmaster.py#L286) → `PASS` |

## tiktok-scraper

2026-12-24 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51513558799/job/159200930942) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/tiktok-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_comment_scraping` | [`ACTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/tiktok-scraper/tiktok.py#L115) → `PASS` |
| `test_post_scraping` | [`BROWSER_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/tiktok-scraper/tiktok.py#L63) → [`BROWSER_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/tiktok-scraper/tiktok.py#L63) → [`BROWSER_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/tiktok-scraper/tiktok.py#L63) |
| `test_profile_scraping` | `PASS` |
| `test_search_scraping` | [`TIMEOUT`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/tiktok-scraper/tiktok.py#L205) → [`TIMEOUT`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/tiktok-scraper/tiktok.py#L205) → [`TIMEOUT`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/tiktok-scraper/tiktok.py#L205) |
| `test_channel_scraping` | [`ACTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/tiktok-scraper/tiktok.py#L260) → [`ACTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/tiktok-scraper/tiktok.py#L260) |

## tripadvisor-scraper

2026-12-24 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51566337928/job/159374212432) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/tripadvisor-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_hotel_scraping` | [`TARGET_BLOCKED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/tripadvisor-scraper/tripadvisor.py#L282) |
| `test_location_data_scraping` | [`ACTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/tripadvisor-scraper/tripadvisor.py#L72) → [`ASSERTION`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/tripadvisor-scraper/test.py#L82) |
| `test_search_scraping` | [`TARGET_BLOCKED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/tripadvisor-scraper/tripadvisor.py#L167) |

## trustpilot-scraper

2026-12-24 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51566337928/job/159374212634) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/trustpilot-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_company_scraping` | [`BROWSER_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/trustpilot-scraper/trustpilot.py#L50) → [`TARGET_BLOCKED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/trustpilot-scraper/trustpilot.py#L50) |
| `test_search_scraping` | [`BROWSER_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/trustpilot-scraper/trustpilot.py#L63) → [`TARGET_BLOCKED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/trustpilot-scraper/trustpilot.py#L63) |
| `test_review_scraping` | [`TARGET_BLOCKED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/trustpilot-scraper/trustpilot.py#L89) |

## twitter-scraper

2026-12-24 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51566337928/job/159374214150) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/twitter-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_tweet_scraping` | `PASS` |
| `test_user_scraping` | `PASS` |

## vestiairecollective-scraper

2026-12-24 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51513558799/job/159200931558) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/vestiairecollective-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`TARGET_BLOCKED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/vestiairecollective-scraper/vestiairecollective.py#L88) |
| `test_search_scraping` | [`VALUE_ERROR`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/vestiairecollective-scraper/vestiairecollective.py#L44) → `PASS` |

## walmart-scraper

2026-12-24 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51513558799/job/159200931511) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/walmart-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |

## wellfound-scraper

2026-12-24 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51513558799/job/159200931799) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/wellfound-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_company_scraping` | `PASS` |
| `test_search_scraping` | `PASS` |

## yellowpages-scraper

2026-12-24 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51513558799/job/159200932182) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/yellowpages-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_page_scraping` | [`TARGET_BLOCKED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/yellowpages-scraper/yellowpages.py#L136) |
| `test_search_scraping` | [`TARGET_BLOCKED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/yellowpages-scraper/yellowpages.py#L100) |

## yelp-scraper

2026-12-24 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51513558799/job/159200932587) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/yelp-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_review_scraping` | [`TARGET_BLOCKED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/yelp-scraper/yelp.py#L84) |
| `test_page_scraping` | [`TARGET_BLOCKED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/yelp-scraper/yelp.py#L84) |
| `test_search_scraping` | [`TARGET_BLOCKED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/yelp-scraper/yelp.py#L84) |

## youtube-scraper

2026-12-24 · **partial** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51566337928/job/159374214566) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/youtube-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_video_scraping` | [`TARGET_BLOCKED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/youtube-scraper/youtube.py#L164) |
| `test_comment_scraping` | [`TARGET_BLOCKED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/youtube-scraper/youtube.py#L164) |
| `test_channel_scraping` | [`ACTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/youtube-scraper/youtube.py#L380) → [`ACTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/youtube-scraper/youtube.py#L380) |
| `test_channel_videos_scraping` | `PASS` |
| `test_search_scraping` | [`ERR_TUNNEL_CONNECTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/youtube-scraper/youtube.py#L113) → `PASS` |
| `test_shorts_scraping` | [`RATE_LIMIT`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/youtube-scraper/youtube.py#L584) → [`TARGET_BLOCKED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/youtube-scraper/youtube.py#L164) |
| `test_transcript_scraping` | [`TARGET_BLOCKED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/youtube-scraper/youtube.py#L164) |

## zillow-scraper

2026-12-24 · **passed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51513558799/job/159200932806) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/2721a4fd0e8f0675375a36e3737fc3bdcc1ebaab/zillow-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | `PASS` |
| `test_property_scraping` | `PASS` |

## zoominfo-scraper

2026-12-24 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51566337928/job/159374215011) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/zoominfo-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_company_scraping` | [`TARGET_BLOCKED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/zoominfo-scraper/zoominfo.py#L73) |
| `test_directory_scraping` | [`TARGET_BLOCKED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/zoominfo-scraper/zoominfo.py#L109) |
| `test_faq_scraping` | [`TARGET_BLOCKED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/zoominfo-scraper/zoominfo.py#L137) |

## zoopla-scraper

2026-12-24 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51566337928/job/159374214961) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/zoopla-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_search_scraping` | [`TARGET_BLOCKED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/zoopla-scraper/zoopla.py#L218) |
| `test_properties_scraping` | [`TARGET_BLOCKED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/zoopla-scraper/zoopla.py#L154) |

## zoro-scraper

2026-12-24 · **failed** · CDP ready · [Actions log](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51566337928/job/159374215205) · [Source](https://github.com/AdsCrawl/adscrawl-scrapers/tree/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/zoro-scraper)

| Test | Attempts in order |
| --- | --- |
| `test_product_scraping` | [`ERR_TUNNEL_CONNECTION_FAILED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/zoro-scraper/zoro.py#L449) → [`ERR_PROXY_AUTH_REQUESTED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/zoro-scraper/zoro.py#L449) |
| `test_search_scraping` | [`TARGET_BLOCKED`](https://github.com/AdsCrawl/adscrawl-scrapers/blob/11c220f1540cbe1ee131aa22bd88bab79d0d7e44/zoro-scraper/zoro.py#L449) |
