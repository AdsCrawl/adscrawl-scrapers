# AdsCrawl Scrapers

A collection of Python scraper examples maintained by AdsCrawl, covering
81 websites and powered by the
[AdsCrawl Python SDK](https://github.com/AdsCrawl/adscrawl-python).
Extract products, search results, reviews, real estate, flights and public web
content using remote browsers, HTML/JSON parsers and bounded concurrency.

[Get an API key](https://app.adscrawl.net/dashboard/keys/) ·
[API documentation](https://www.adscrawl.net/docs/) ·
[中文](README.zh-CN.md) · [Transport details](docs/MIGRATION.md)

## Pricing

Pricing updated on December 7, 2026. The scraper examples are free to download. Running them against live websites uses your AdsCrawl account. One run can open several browser sessions or fetch several pages.

| AdsCrawl plan | Price (USD) | Included credits |
| --- | ---: | ---: |
| Free | $0 | 500 once per account |
| Hobby | ~~$12/month~~ **$9/month** | 10,000 per month |
| Starter | ~~$69/month~~ **$49/month** | 100,000 per month |
| Pro | ~~$239/month~~ **$199/month** | 500,000 per month |

Struck-through prices are original monthly prices; bold prices are current discounts (Hobby 25%, Starter approximately 29%, Pro approximately 17%).

Basic web fetch costs 1 credit per page, rendered extraction 5, viewport screenshots 5 per image, full-page screenshots 10, and standard automation templates 10 per task. Complex templates are quoted separately. Managed tasks reserve credits before execution and settle against delivery; a platform failure with no agreed result releases the reservation. Included internal CDP and retries are not charged again. Remote CDP costs 2 credits per minute and Cloud Browser costs 20, rounded up per instance from readiness until stop and resource release. Standard rotating proxies are included without extra traffic credits. All API keys share account limits: API tasks and temporary Remote CDP use one execution pool, while Cloud Browser has a separate pool. Connecting to Cloud Browser over CDP is billed once at the Cloud rate. Check your account's Billing & Usage for actual usage. [Official prices](https://www.adscrawl.net/pricing/) · [Credit rules](https://docs.adscrawl.net/credits-and-limits)

## Limits

- The shared scraper client defaults to two concurrent browser sessions. Set `ADSCRAWL_CONCURRENCY=1` for a first run. Free includes one API key, two shared API / temporary CDP execution slots, and one separate Cloud Browser slot. All keys share account limits. HTTP 429 can indicate a rate or session limit.
- Requests default to the US route. A site's explicit `countryCode` takes precedence. If you supply a custom proxy, omit the country route.
- Site access depends on login requirements, verification pages, region and current page structure. The full October 27, 2026 audit recorded 15 complete passes, 11 partial passes and 55 failures across 81 sites. [Per-site results and evidence](docs/live-verification/2026-10-27.md)

## Quick start

Use Python 3.10+ and a macOS or Linux shell. AdsCrawl runs Chromium remotely. Install from the repository root.

```bash
git clone https://github.com/AdsCrawl/adscrawl-scrapers.git
cd adscrawl-scrapers
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
```

For an offline check, run `python scripts/check_catalog.py` from the root. For a live example, create a key in the [AdsCrawl dashboard](https://app.adscrawl.net/dashboard/keys/) and replace the placeholder below. This reads one US App Store listing and prints its ID and title.

```bash
export ADSCRAWL_API_KEY="YOUR_ADSCRAWL_API_KEY"
export ADSCRAWL_DEFAULT_COUNTRY=US
export ADSCRAWL_CONCURRENCY=1
(cd app-store-scraper && python - <<'PY'
from adscrawl_scrapers import run
from app_store import scrape_app_metadata

app = run(scrape_app_metadata("6448311069", country="us"))
print(app["appId"], app["title"])
PY
)
```

The US live run on November 6, 2026 printed `6448311069 ChatGPT`. The title comes from the live listing. [App Store scraper](app-store-scraper/)

## Live verification

**Latest failure retest: November 11, 2026.** See the [dated report](docs/live-verification/2026-11-11.md)
and [machine-readable results](docs/live-verification/2026-11-11.json) for the previously
failed or partially working sites, the fixes, completed checks and remaining access
failures. DHL was excluded from further testing at the user's request. A parser fix
or an offline CI pass does not establish that every live workflow works.
Of the 66 selected sites: **4 passed their full suite, 15 partially passed,
43 failed, 3 remained incomplete within the time limit, and DHL was skipped**.
The 15 sites that fully passed the earlier audit were not retested in this run.

Earlier checkpoint:

> Live re-verification on 2026-11-03 (Asia/Shanghai, PR #1 harness, US default
> routing, one attempt per run, no reruns): offline tests 47/47 and catalog
> checks 81/81 passed. The live smoke test (rendered HTML + JSON POST + session
> cleanup) passed. Live suites passed for **bing** (2/2, on its built-in GB
> route, second attempt), **shopify** (5/5), and **chatgpt** at commit `3f7a7b4`
> (1/1 in 70.17s on the US route, `ADSCRAWL_CHATGPT_COUNTRY` unset, exit 0).
> Earlier the same day ChatGPT failed: the first re-run was 0/1 (timeout / empty
> answer); `ddd17ac` hit `ERR_TUNNEL_CONNECTION_FAILED` then `ACTION_FAILED`;
> `ef4cc2b` returned nav and disclaimer chrome. Other sites were not re-tested
> this round; see [the 2026-10-27 audit](docs/live-verification/2026-10-27.md)
> for the last full 81-site audit (15 passed, 11 partial, 55 failed). Live
> results reflect target-site behaviour on that date only.

`scripts/live_test.py` sets `ADSCRAWL_DEFAULT_COUNTRY=US` when that variable is
unset or blank. A site's explicit `countryCode` overrides that default. Bing's
`BASE_CONFIG` hard-codes `countryCode` `GB`, so both Bing attempts used the GB
route even though the run default was US. The first Bing attempt was 1 pass and
1 fail (pagination navigation error); the second attempt was 2/2.

| This re-run (2026-11-03) | Result |
| --- | --- |
| `scripts/smoke.py` | Passed, exit 0: rendered HTML, JSON POST, session cleanup |
| [bing](bing-scraper/) | 2/2 on the second attempt, built-in GB route. First attempt 1/2, pagination navigation error |
| [shopify](shopify-scraper/) | 5/5 passed |
| [chatgpt](chatgpt-scraper/) | 0/1 on both runs: timeout / empty answer. Not passed |
| [chatgpt](chatgpt-scraper/) `ddd17ac` | Not passed on the US route. Run 1 `ERR_TUNNEL_CONNECTION_FAILED` (~15s). Run 2 `ACTION_FAILED` (~83s). Answer capture did not run |
| [chatgpt](chatgpt-scraper/) `2669477` | Not passed. The US guest page already showed "The capital of France is Paris." Then `ACTION_FAILED` after about 85s, before that reply was returned |
| [chatgpt](chatgpt-scraper/) `ef4cc2b` | Not passed. Exit 1 after about 35s. `scrape_conversation` logged success, then `assert "Paris" in result` failed. The returned string was nav and disclaimer chrome, not the assistant reply. No `ScrapeError` |
| [chatgpt](chatgpt-scraper/) `3f7a7b4` | Passed. US route, `ADSCRAWL_CHATGPT_COUNTRY` unset. `test_scrape_conversation` passed, 1 passed in 70.17s, exit 0. No `EMPTY_ANSWER`, `ACTION_FAILED`, `TIMEOUT`, or `ERR_*` |

Settings for that run: `ADSCRAWL_DEFAULT_COUNTRY=US`, `ADSCRAWL_CONCURRENCY=1`, `--reruns=0`.

A later check of commit `ddd17ac` on 2026-11-03, still on the US route, did not pass ChatGPT. `scripts/smoke.py` still passed, so ordinary sites loaded. `chatgpt-scraper` run 1 exited 1 in about 15s with `ScrapeError` `ERR_TUNNEL_CONNECTION_FAILED`. Run 2 exited 1 in about 83s with `ScrapeError` `ACTION_FAILED`. Direct checks of chatgpt.com hit that tunnel error or a blank page with no chat UI. `EMPTY_ANSWER` did not occur. The answer-capture change did not run, so it is not live-verified.

Commit `2669477` was retested on the same US route. chatgpt.com loaded, and the guest page `https://chatgpt.com/uc/...` already showed "The capital of France is Paris." `SELECTED_SCRAPER=chatgpt-scraper` still exited 1 after about 85s with `ACTION_FAILED` from `perform_actions`, before that reply was returned. Capture was changed after that to read a reply already on the page, including a guest `/uc/` layout with no assistant role attribute.

Commit `ef4cc2b` was retested on the US route with `ADSCRAWL_CHATGPT_COUNTRY` unset. It exited 1 after about 35s. There was no `ERR_*`, `TIMEOUT`, or `ACTION_FAILED`. `scrape_conversation` logged success, and the assertion `assert "Paris" in result` failed. The returned string was only UI chrome: `ChatGPT is AI and can make mistakes. ChatGPT New chat Images Plugins See plans and pricing Help Deep research Settings`. No new `artifacts/scrape-failures` file was written, because this was an assertion failure rather than a `ScrapeError`. Capture after that commit rejects that chrome and waits for a stable assistant reply that is not the nav, disclaimer, or composer.

Commit `3f7a7b4` passed on the US route. `ADSCRAWL_DEFAULT_COUNTRY=US`, `ADSCRAWL_CONCURRENCY=1`, and `ADSCRAWL_CHATGPT_COUNTRY` was unset. `SELECTED_SCRAPER=chatgpt-scraper python scripts/live_test.py` exited 0. `chatgpt-scraper/test.py::test_scrape_conversation` passed, 1 passed in 70.17s. No `EMPTY_ANSWER`, `ACTION_FAILED`, `TIMEOUT`, or `ERR_*`.

Files in `results/` are historical examples, not output from this re-run.
The screenshot below is from the 2026-10-27 audit. The 2026-11-03 ChatGPT pass is the `3f7a7b4` live test above, not this image.

![ChatGPT answer from the 2026-10-27 audit](docs/live-verification/evidence/chatgpt-answer.png)

<!-- LIVE_VERIFIED_START -->

Full passes recorded on 2026-10-27. Bing, Shopify, and ChatGPT were re-run on 2026-11-03; the other rows were not.

| Scraper | Passed live checks |
| --- | --- |
| [app-store](app-store-scraper/) | 2/2 |
| [bing](bing-scraper/) | 2/2 |
| [chatgpt](chatgpt-scraper/) | 1/1 |
| [fashionphile](fashionphile-scraper/) | 2/2 |
| [idealo](idealo-scraper/) | 4/4 |
| [imdb](imdb-scraper/) | 5/5 |
| [imovelweb](imovelweb-scraper/) | 2/2 |
| [reddit](reddit-scraper/) | 4/4 |
| [rightmove](rightmove-scraper/) | 2/2 |
| [shopify](shopify-scraper/) | 5/5 |
| [similarweb](similarweb-scraper/) | 4/4 |
| [ticketmaster](ticketmaster-scraper/) | 2/2 |
| [twitter](twitter-scraper/) | 2/2 |
| [vestiairecollective](vestiairecollective-scraper/) | 2/2 |
| [zillow](zillow-scraper/) | 2/2 |

[Scope, output counts and limitations](docs/live-verification/2026-10-27.md)

<!-- LIVE_VERIFIED_END -->

## How requests run

The shared [transport](src/adscrawl_scrapers/runtime.py) creates browsers using
`AsyncAdsCrawl.cdp.create`, connects Playwright over CDP, captures HTML and
XHR/fetch responses, and closes the remote session with `cdp.close`. POST requests
are issued from the remote browser using navigation interception. Named sessions
reuse cookies, browser storage and the browser connection within one operation.

Site modules keep their parsing and pagination logic, with explicit AdsCrawl
country routing and Playwright actions. Air France uses the synchronous SDK.
Google AI Mode uses `AsyncAdsCrawl.spa.extract` with configurable DOM selectors.
The transport does not accept obsolete provider switches or retry billable
requests automatically; individual example retry loops are documented in the code.

```python
from adscrawl_scrapers import Request, ScraperClient, run

async def main():
    async with ScraperClient() as client:
        page = await client.fetch(Request("https://example.com", countryCode="US"))
        print(page.selector.css("title::text").get())

run(main())
```

## Validation

The 2026-11-03 re-run used the PR harness with `ADSCRAWL_DEFAULT_COUNTRY=US`,
`ADSCRAWL_CONCURRENCY=1`, and `--reruns=0`. It is not a pass for every site.

Offline on that run: `python -m pytest tests -q` was 47/47, and
`python scripts/check_catalog.py` was 81/81. `python scripts/smoke.py` exited 0
(rendered HTML, JSON POST, session cleanup). Live suites: Bing 2/2 on the second
attempt (built-in GB route; first attempt 1/2), Shopify 5/5. ChatGPT's first
re-run was 0/1 on both attempts; commit `3f7a7b4` later passed 1/1 in 70.17s.
No other site suite was re-run. Commit `ddd17ac` was checked later the
same day on the US route: smoke still passed, and ChatGPT failed again
(`ERR_TUNNEL_CONNECTION_FAILED` in about 15s, then `ACTION_FAILED` in about
83s). The answer-capture change did not run. `EMPTY_ANSWER` did not occur.
Commit `2669477` later showed the Paris reply on the guest page and still
failed with `ACTION_FAILED` after about 85s. Commit `ef4cc2b` then returned
the nav and disclaimer chrome in about 35s (`scrape_conversation` logged
success; `assert "Paris" in result` failed; no `ScrapeError`). Commit `3f7a7b4`
then passed on the US route with `ADSCRAWL_CHATGPT_COUNTRY` unset:
`test_scrape_conversation` passed, 1 passed in 70.17s, exit 0. No
`EMPTY_ANSWER`, `ACTION_FAILED`, `TIMEOUT`, or `ERR_*`.

```bash
python -m pytest tests -q
python scripts/check_catalog.py
export ADSCRAWL_API_KEY="your_api_key"
export ADSCRAWL_DEFAULT_COUNTRY=US
export ADSCRAWL_CONCURRENCY=1
python scripts/smoke.py
SELECTED_SCRAPER=bing-scraper python scripts/live_test.py
SELECTED_SCRAPER=shopify-scraper python scripts/live_test.py
SELECTED_SCRAPER=chatgpt-scraper python scripts/live_test.py
```

ChatGPT keeps `countryCode` `US` when `ADSCRAWL_CHATGPT_COUNTRY` is unset. `ADSCRAWL_DEFAULT_COUNTRY` does not replace that explicit country. To try another route for ChatGPT only:

```bash
export ADSCRAWL_API_KEY="your_api_key"
export ADSCRAWL_DEFAULT_COUNTRY=US
export ADSCRAWL_CHATGPT_COUNTRY=GB
export ADSCRAWL_CONCURRENCY=1
SELECTED_SCRAPER=chatgpt-scraper python scripts/live_test.py
```

On `ERR_*`, `TIMEOUT`, and `ACTION_FAILED`, the run writes a redacted page URL, the page title, and a screenshot under `artifacts/scrape-failures/` (gitignored). Pytest failure text includes those three fields. Do not commit that directory.

`live_test.py` sets `ADSCRAWL_DEFAULT_COUNTRY=US` when that variable is unset or
blank. A site `countryCode` overrides it, which is why Bing still used GB.
The command exits 2 when `SELECTED_SCRAPER` is not a catalog directory or
`ADSCRAWL_API_KEY` is missing. A site suite that fails keeps pytest's exit code.
`scripts/smoke.py` exits 2 with `code` `MISSING_API_KEY` when the key is missing,
and does not open a browser. Pytest failure text includes a safe `ScrapeError`
code such as `ERR_*`, `TIMEOUT`, or `ACTION_FAILED`.

The [2026-10-27 verification note](docs/VERIFICATION.md) and the
[live audit](docs/live-verification/2026-10-27.md) are the earlier full audit.
They are not the 2026-11-03 re-run.

CI runs the offline tests on pushes and pull requests. Live tests are available
only through a manual workflow for one selected scraper. That workflow sets
`ADSCRAWL_DEFAULT_COUNTRY=US` and requires the `ADSCRAWL_API_KEY` repository
secret. There is no scheduled billable test suite.

## Scrapers

Each directory includes source, a runnable example, live schema tests and
historical sample data. See [catalog.json](docs/catalog.json) for the function list.

| Site | Module | Entry points |
| --- | --- | --- |
| [airbnb](airbnb-scraper/) | [airbnb.py](airbnb-scraper/airbnb.py) | `scrape_listings`, `scrape_properties` |
| [airfrance](airfrance-scraper/) | [airfrance.py](airfrance-scraper/airfrance.py) | `scrape_flights` |
| [aliexpress](aliexpress-scraper/) | [aliexpress.py](aliexpress-scraper/aliexpress.py) | `scrape_search`, `scrape_product`, `scrape_product_reviews`, `find_aliexpress_products` |
| [allegro](allegro-scraper/) | [allegro.py](allegro-scraper/allegro.py) | `scrape_search`, `scrape_product` |
| [amazon](amazon-scraper/) | [amazon.py](amazon-scraper/amazon.py) | `scrape_search`, `scrape_reviews`, `scrape_product` |
| [app-store](app-store-scraper/) | [app_store.py](app-store-scraper/app_store.py) | `scrape_app_metadata`, `scrape_reviews` |
| [autoscout24](autoscout24-scraper/) | [autoscout24.py](autoscout24-scraper/autoscout24.py) | `scrape_listings`, `scrape_car_details` |
| [bestbuy](bestbuy-scraper/) | [bestbuy.py](bestbuy-scraper/bestbuy.py) | `scrape_sitemaps`, `scrape_products`, `search_products_data`, `scrape_search`, `scrape_reviews` |
| [bing](bing-scraper/) | [bing.py](bing-scraper/bing.py) | `scrape_search`, `scrape_keywords` |
| [bookingcom](bookingcom-scraper/) | [bookingcom.py](bookingcom-scraper/bookingcom.py) | `search_location_suggestions`, `scrape_search`, `scrape_hotel`, `scrape_hotel_reviews` |
| [capterra](capterra-scraper/) | [capterra.py](capterra-scraper/capterra.py) | `scrape_category`, `scrape_reviews` |
| [chatgpt](chatgpt-scraper/) | [chatgpt.py](chatgpt-scraper/chatgpt.py) | `scrape_conversation` |
| [crunchbase](crunchbase-scraper/) | [crunchbase.py](crunchbase-scraper/crunchbase.py) | `scrape_company`, `scrape_person`, `discover_target` |
| [dhl](dhl-scraper/) | [dhl.py](dhl-scraper/dhl.py) | `scrape_tracking` |
| [digikey](digikey-scraper/) | [digikey.py](digikey-scraper/digikey.py) | `scrape_products`, `scrape_category`, `scrape_search` |
| [domaincom](domaincom-scraper/) | [domaincom.py](domaincom-scraper/domaincom.py) | `scrape_properties`, `scrape_search` |
| [ebay](ebay-scraper/) | [ebay.py](ebay-scraper/ebay.py) | `scrape_product`, `scrape_product_variants`, `scrape_search` |
| [emirates](emirates-scraper/) | [emirates.py](emirates-scraper/emirates.py) | `scrape_flights` |
| [etsy](etsy-scraper/) | [etsy.py](etsy-scraper/etsy.py) | `scrape_search`, `scrape_product`, `scrape_shop` |
| [expedia](expedia-scraper/) | [expedia.py](expedia-scraper/expedia.py) | `scrape_hotel_search`, `scrape_flight_search` |
| [facebook](facebook-scraper/) | [facebook.py](facebook-scraper/facebook.py) | `scrape_facebook_events`, `scrape_marketplace_listings`, `scrape_facebook_page`, `scrape_group_posts` |
| [fashionphile](fashionphile-scraper/) | [fashionphile.py](fashionphile-scraper/fashionphile.py) | `scrape_products`, `scrape_search` |
| [g2](g2-scraper/) | [g2.py](g2-scraper/g2.py) | `scrape_search`, `scrape_reviews`, `scrape_alternatives` |
| [glassdoor](glassdoor-scraper/) | [glassdoor.py](glassdoor-scraper/glassdoor.py) | `scrape_jobs`, `scrape_reviews`, `scrape_salaries`, `find_companies` |
| [goat](goat-scraper/) | [goat.py](goat-scraper/goat.py) | `find_hidden_data`, `scrape_products`, `scrape_search` |
| [goibibo](goibibo-scraper/) | [goibibo.py](goibibo-scraper/goibibo.py) | `scrape_hotel_search`, `scrape_flight_search` |
| [goodreads](goodreads-scraper/) | [goodreads.py](goodreads-scraper/goodreads.py) | `scrape_book`, `scrape_list`, `scrape_reviews`, `scrape_search` |
| [google-flights](google-flights-scraper/) | [google_flights.py](google-flights-scraper/google_flights.py) | `scrape_flights`, `scrape_price_insights` |
| [google-jobs](google-jobs-scraper/) | [google_jobs.py](google-jobs-scraper/google_jobs.py) | `scrape_jobs` |
| [google-play](google-play-scraper/) | [google_play.py](google-play-scraper/google_play.py) | `scrape_apps`, `scrape_reviews`, `scrape_search` |
| [google](google-scraper/) | [google.py](google-scraper/google.py) | `scrape_google_map_places`, `find_google_map_places`, `scrape_keywords`, `scrape_serp`, `scrape_ai_mode` |
| [homegate](homegate-scraper/) | [homegate.py](homegate-scraper/homegate.py) | `scrape_properties`, `scrape_search` |
| [idealista](idealista-scraper/) | [idealista.py](idealista-scraper/idealista.py) | `scrape_provinces`, `scrape_properties`, `crawl_search`, `scrape_search` |
| [idealo](idealo-scraper/) | [idealo.py](idealo-scraper/idealo.py) | `scrape_with_retry`, `scrape_products`, `scrape_search`, `scrape_manufacturer`, `scrape_price_history` |
| [imdb](imdb-scraper/) | [imdb.py](imdb-scraper/imdb.py) | `scrape_titles`, `scrape_reviews`, `scrape_search`, `scrape_chart`, `scrape_person` |
| [immobilienscout24](immobilienscout24-scraper/) | [immobilienscout24.py](immobilienscout24-scraper/immobilienscout24.py) | `find_json_objects`, `scrape_search`, `scrape_properties` |
| [immoscout24](immoscout24-scraper/) | [immoscout24.py](immoscout24-scraper/immoscout24.py) | `scrape_properties`, `scrape_search` |
| [immowelt](immowelt-scraper/) | [immowelt.py](immowelt-scraper/immowelt.py) | `scrape_properties`, `find_json_objects`, `scrape_search` |
| [imovelweb](imovelweb-scraper/) | [imovelweb.py](imovelweb-scraper/imovelweb.py) | `scrape_properties`, `scrape_search` |
| [indeed](indeed-scraper/) | [indeed.py](indeed-scraper/indeed.py) | `scrape_search`, `scrape_jobs` |
| [instagram](instagram-scraper/) | [instagram.py](instagram-scraper/instagram.py) | `scrape_user`, `scrape_post`, `scrape_user_posts`, `scrape_post_comments` |
| [kayak](kayak-scraper/) | [kayak.py](kayak-scraper/kayak.py) | `scrape_flights` |
| [leboncoin](leboncoin-scraper/) | [leboncoin.py](leboncoin-scraper/leboncoin.py) | `scrape_search`, `scrape_ad` |
| [linkedin](linkedin-scraper/) | [linkedin.py](linkedin-scraper/linkedin.py) | `scrape_profile`, `scrape_company`, `scrape_job_search`, `scrape_jobs`, `scrape_articles` |
| [loopnet](loopnet-scraper/) | [loopnet.py](loopnet-scraper/loopnet.py) | `scrape_listings`, `scrape_search` |
| [lowes](lowes-scraper/) | [lowes.py](lowes-scraper/lowes.py) | `scrape_products`, `scrape_search`, `scrape_store_locations` |
| [maersk](maersk-scraper/) | [maersk.py](maersk-scraper/maersk.py) | `scrape_schedule_search`, `scrape_tracking` |
| [marriott](marriott-scraper/) | [marriott.py](marriott-scraper/marriott.py) | `scrape_search`, `scrape_hotels` |
| [mouser](mouser-scraper/) | [mouser.py](mouser-scraper/mouser.py) | `scrape_product`, `scrape_search` |
| [naver](naver-scraper/) | [naver.py](naver-scraper/naver.py) | `scrape_web_search`, `scrape_image_search`, `scrape_blog_post`, `scrape_news_article` |
| [nordstorm](nordstorm-scraper/) | [nordstorm.py](nordstorm-scraper/nordstorm.py) | `find_hidden_data`, `scrape_products`, `scrape_search` |
| [perplexity](perplexity-scraper/) | [perplexity.py](perplexity-scraper/perplexity.py) | `scrape_answer` |
| [pinterest](pinterest-scraper/) | [pinterest.py](pinterest-scraper/pinterest.py) | `scrape_search`, `scrape_board`, `scrape_profile`, `scrape_pin` |
| [realestatecom](realestatecom-scraper/) | [realestate.py](realestatecom-scraper/realestate.py) | `scrape_properties`, `scrape_search` |
| [realtorcom](realtorcom-scraper/) | [realtorcom.py](realtorcom-scraper/realtorcom.py) | `scrape_property`, `scrape_search`, `scrape_feed` |
| [reddit](reddit-scraper/) | [reddit.py](reddit-scraper/reddit.py) | `scrape_paginated`, `scrape_subreddit`, `scrape_post_comments`, `scrape_post`, `scrape_user_posts`, `scrape_user_comments` |
| [redfin](redfin-scraper/) | [redfin.py](redfin-scraper/redfin.py) | `scrape_search`, `scrape_property_for_sale`, `scrape_property_for_rent` |
| [rightmove](rightmove-scraper/) | [rightmove.py](rightmove-scraper/rightmove.py) | `find_json_objects`, `scrape_properties`, `find_locations`, `scrape_search` |
| [rs-online](rs-online-scraper/) | [rs_online.py](rs-online-scraper/rs_online.py) | `scrape_products`, `scrape_category`, `scrape_search` |
| [seloger](seloger-scraper/) | [seloger.py](seloger-scraper/seloger.py) | `scrape_search`, `scrape_property` |
| [shopify](shopify-scraper/) | [shopify.py](shopify-scraper/shopify.py) | `classify_catalog_response`, `scrape_catalog`, `scrape_collection`, `scrape_product_pages`, `scrape_product_urls` |
| [similarweb](similarweb-scraper/) | [similarweb.py](similarweb-scraper/similarweb.py) | `scrape_website`, `scrape_website_compare`, `scrape_sitemaps`, `scrape_trendings` |
| [skyscanner](skyscanner-scraper/) | [skyscanner.py](skyscanner-scraper/skyscanner.py) | `scrape_flights` |
| [stockx](stockx-scraper/) | [stockx.py](stockx-scraper/stockx.py) | `scrape_product`, `scrape_search` |
| [target](target-scraper/) | [target.py](target-scraper/target.py) | `scrape_product`, `scrape_availability`, `scrape_store_locations_sitemap`, `scrape_store_locations`, `scrape_search` |
| [threads](threads-scraper/) | [threads.py](threads-scraper/threads.py) | `scrape_thread`, `scrape_profile` |
| [ticketmaster](ticketmaster-scraper/) | [ticketmaster.py](ticketmaster-scraper/ticketmaster.py) | `scrape_artist`, `scrape_discovery` |
| [tiktok](tiktok-scraper/) | [tiktok.py](tiktok-scraper/tiktok.py) | `scrape_posts`, `scrape_comments`, `scrape_profiles`, `scrape_search`, `scrape_channel` |
| [tripadvisor](tripadvisor-scraper/) | [tripadvisor.py](tripadvisor-scraper/tripadvisor.py) | `scrape_location_data`, `scrape_search`, `scrape_hotel` |
| [trustpilot](trustpilot-scraper/) | [trustpilot.py](trustpilot-scraper/trustpilot.py) | `scrape_company`, `scrape_search`, `scrape_reviews` |
| [twitter](twitter-scraper/) | [twitter.py](twitter-scraper/twitter.py) | `scrape_tweet`, `scrape_profile` |
| [vestiairecollective](vestiairecollective-scraper/) | [vestiairecollective.py](vestiairecollective-scraper/vestiairecollective.py) | `find_hidden_data`, `scrape_products`, `scrape_search` |
| [walmart](walmart-scraper/) | [walmart.py](walmart-scraper/walmart.py) | `scrape_products`, `scrape_search` |
| [wellfound](wellfound-scraper/) | [wellfound.py](wellfound-scraper/wellfound.py) | `scrape_search`, `scrape_companies` |
| [yellowpages](yellowpages-scraper/) | [yellowpages.py](yellowpages-scraper/yellowpages.py) | `scrape_search`, `scrape_pages` |
| [yelp](yelp-scraper/) | [yelp.py](yelp-scraper/yelp.py) | `scrape_pages`, `scrape_reviews`, `scrape_search` |
| [youtube](youtube-scraper/) | [youtube.py](youtube-scraper/youtube.py) | `scrape_video`, `scrape_comments`, `scrape_channel`, `scrape_channel_videos`, `scrape_search`, `scrape_shorts`, `find_value`, `find_transcript_items`, `scrape_transcript` |
| [zillow](zillow-scraper/) | [zillow.py](zillow-scraper/zillow.py) | `scrape_search`, `scrape_properties` |
| [zoominfo](zoominfo-scraper/) | [zoominfo.py](zoominfo-scraper/zoominfo.py) | `scrape_comapnies`, `scrape_directory`, `scrape_faqs` |
| [zoopla](zoopla-scraper/) | [zoopla.py](zoopla-scraper/zoopla.py) | `scrape_properties`, `scrape_search` |
| [zoro](zoro-scraper/) | [zoro.py](zoro-scraper/zoro.py) | `scrape_product`, `scrape_search_listing` |

---

Licensed under [OSL-3.0](LICENSE). See [notices](NOTICE).
