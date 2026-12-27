![AdsCrawl web scrapers for 81 sites in Python](docs/assets/scrapers.png)

# AdsCrawl Scrapers

[![Daily live checks](https://github.com/AdsCrawl/adscrawl-scrapers/actions/workflows/live.yml/badge.svg?branch=main)](https://github.com/AdsCrawl/adscrawl-scrapers/actions/workflows/live.yml) [![Offline checks](https://github.com/AdsCrawl/adscrawl-scrapers/actions/workflows/offline.yml/badge.svg?branch=main)](https://github.com/AdsCrawl/adscrawl-scrapers/actions/workflows/offline.yml) &nbsp; **English** · [简体中文](README.zh-CN.md)

Extract product prices, reviews, search results, job listings, flights and more with the [AdsCrawl Python SDK](https://github.com/AdsCrawl/adscrawl-python). Each site includes a parser, a runnable example, sample data and live tests. Use the [site directory](#scrapers) to check the last reported outcome before running a scraper.

[Quick start](#quick-start) · [Live verification](#live-verification) · [Pricing](#pricing) · [Limits](#limits) · [API docs](https://docs.adscrawl.net/) · [Get an API key](https://app.adscrawl.net/dashboard/keys/)

## Quick start

Use Python 3.10 or newer. The commands below use Bash and install the shared package, AdsCrawl SDK 0.2.x and test dependencies. Remote browsers run on AdsCrawl, so you can skip local Chromium installation.

```bash
git clone https://github.com/AdsCrawl/adscrawl-scrapers.git
cd adscrawl-scrapers
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
```

### Parse a sample offline

Run this from the repository root. It prints `123 Example App` without an API key or credits.

```bash
(cd app-store-scraper && python - <<'PY'
from app_store import parse_app_metadata
from adscrawl_scrapers import Response

sample = '{"resultCount":1,"results":[{"trackId":123,"trackName":"Example App","price":0}]}'
app = parse_app_metadata(Response("https://itunes.apple.com/lookup", sample), "123", "us")
print(app["appId"], app["title"])
PY
)
```

### Read a live US App Store listing

Create a key in the [dashboard](https://app.adscrawl.net/dashboard/keys/) and replace the placeholder in your shell. Keep your key out of source control. This request uses credits.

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

The [December 17 check](docs/live-verification/2026-12-17.md) returned `6448311069 ChatGPT`. If CDP session creation returns HTTP 404, this operation reads the public listing through the AdsCrawl HTML API. The listing offers fewer fields than the iTunes lookup endpoint.

## Live verification

[Latest results by test](docs/live-verification/latest.md) · [JSON](docs/live-verification/latest.json) · [GitHub Actions](https://github.com/AdsCrawl/adscrawl-scrapers/actions/workflows/live.yml)

| Date | Scope | Outcome |
| --- | --- | --- |
| [2026-12-24 · Follow-up](docs/live-verification/upstream-2026-12-24.md) | 48 open checks at 25 sites | All 48 matched passing reference jobs. AdsCrawl passed **3/48** on the default workflow and **2/48** on custom SOCKS5 via temporary CDP. [Case data](docs/live-verification/upstream-2026-12-24.json) |
| [2026-12-24](docs/live-verification/2026-12-24.md) | 71 previously failed checks across 37 sites | **23/71 passed**, 43 were denied access, 4 were rate-limited by the target and G2 search returned no data. [Attempts and logs](docs/live-verification/2026-12-24.md#individual-checks) · [JSON](docs/live-verification/2026-12-24.json) |
| [2026-12-17](docs/live-verification/2026-12-17.md) | 3 selected US checks | App Store metadata, Google Play search and Google Play metadata passed via HTML. Search returned 19 unique apps for `spotify`. [JSON](docs/live-verification/2026-12-17.json) |
| [2026-11-11](docs/live-verification/2026-11-11.md) | 66 sites with earlier failures or partial results | 4 passed, 15 partial, 43 failed, 3 incomplete, DHL skipped. [JSON](docs/live-verification/2026-11-11.json) |
| [2026-11-03](docs/live-verification/2026-11-03.md) | 3 site suites | Bing 2/2, Shopify 5/5 and ChatGPT 1/1 on their final attempts. |
| [2026-10-27](docs/live-verification/2026-10-27.md) | All 81 sites | 15 passed, 11 partial and 55 failed. [JSON](docs/live-verification/2026-10-27.json) |

**G2 search and Leboncoin ad details passed on both routes.** Immowelt property details also passed in Actions. Among the 45 remaining cases, 7 showed explicit human checks, 4 showed verification pages, 30 returned only 401 or 403 and 4 returned 429. The [case table](docs/live-verification/upstream-2026-12-24.md#individual-checks) separates explicit human checks, challenge pages, HTTP denials and rate limits. An HTTP 403 alone does not establish a CAPTCHA.

The [December 24 US probe](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51564514246) confirmed temporary CDP creation, navigation and release. Of the 71 cases, 19 already passed before the edits. The [comparison](docs/live-verification/2026-12-24.md#changes-since-the-morning-run) shows which outcomes changed. The site directory below tracks the latest complete suite for each site.

## Pricing

The examples are free to download. Live runs use account credits and can request multiple pages or browser sessions. The following USD prices and account limits were checked on December 17, 2026. Monthly discounts appear in bold.

| Plan | Monthly price | Credits | API / CDP slots | Cloud browsers | API keys |
| --- | ---: | ---: | ---: | ---: | ---: |
| Free | $0 | 500 once | 2 | 1 | 1 |
| Hobby | ~~$12~~ **$9** | 10,000/month | 10 | 3 | 3 |
| Starter | ~~$69~~ **$49** | 100,000/month | 30 | 8 | 10 |
| Pro | ~~$239~~ **$199** | 500,000/month | 80 | 20 | 30 |

- **Pages and screenshots.** Basic fetch costs 1 credit per page. Rendered extraction costs 5. Viewport screenshots cost 5 each and full-page screenshots cost 10.
- **Browser time.** Headless Browser (remote CDP) costs 2 credits per minute and Cloud Browser costs 20. Each instance rounds up separately from readiness to release, including idle time. A CDP connection to Cloud Browser incurs only the Cloud rate.
- **Managed jobs.** Standard templates cost 10 credits per task. Complex templates are quoted separately. Managed jobs reserve credits and settle on delivery. A platform failure with no agreed output releases the reservation. Included retries, internal CDP and standard rotating proxies have no additional charge.

Monthly credits expire at the end of the billing period. See [current prices](https://www.adscrawl.net/pricing/) and [credit rules](https://docs.adscrawl.net/credits-and-limits) for details.

## Limits

- API jobs and temporary CDP sessions share one account pool across all keys. Cloud Browser has a separate pool. The client defaults to two concurrent sessions. Start with `ADSCRAWL_CONCURRENCY=1` and check active sessions and rate limits on HTTP 429.
- The default route is US. Explicit site settings take precedence, including Bing’s GB route. [Custom proxy settings](docs/MIGRATION.md#testing-with-a-custom-proxy) replace country routing and require temporary CDP. Keep credentials in separate environment variables.
- Login requirements, regional availability, verification pages and layout changes can affect results. Check the example inputs and use only data you have permission to access.

## Validation

[Offline CI](.github/workflows/offline.yml) runs on pushes and pull requests. Reproduce the tests, module audit and directory check locally without a key.

```bash
python -m pytest tests -q
python scripts/check_catalog.py
python scripts/update_catalog.py --check
```

[Daily live checks](https://github.com/AdsCrawl/adscrawl-scrapers/actions/workflows/live.yml) are scheduled for 00:00 UTC with the US as the default country. DHL is paused. Timeouts and connection errors get up to two retries. Failed data assertions get one. A target refusal or target HTTP 429 stops retries for that test until the next run. If temporary CDP creation returns 404, compatible pages use AdsCrawl HTML or SPA. Tests that need a session are marked blocked. Some public GETs also support a [document fallback after a connection error](docs/MIGRATION.md#december-24-2026-update). Cloud Browser is never started.

Choose **Run workflow** with `all`, `google-play,amazon` or `cdp`. Full site suites update the pass counts and report links below. Setting `tests` generates a run summary only. Live tests and retries consume credits. To run locally, set your key and run `SELECTED_SCRAPER=google-play-scraper python scripts/live_test.py`. Keep page content from `artifacts/scrape-failures/` private.

[Request lifecycle](docs/MIGRATION.md) · [Shared client](src/adscrawl_scrapers/runtime.py) · [Function catalog](docs/catalog.json) · [AI reference](llms.txt)

## Scrapers

Each row shows the **latest published site suite** and links to its dated report. Individual checks above do not change a suite result. Partial means some tests passed. Incomplete means the run stopped before a conclusion. Data links open historical samples in `results/`. Use the report to assess live behavior.

<!-- CATALOG:START -->

**21 Passed · 29 Partial · 1 Skipped · 30 Failed**

103/215 tests passed in the latest site suites · [Test report](docs/live-verification/latest.md) · [JSON](docs/live-verification/latest.json)

| Site | Data | Code | Site suite | Report date |
| --- | --- | --- | --- | --- |
| [App Store](app-store-scraper/) | [Apps and reviews](app-store-scraper/results/) | [Source](app-store-scraper/app_store.py) · [Run](app-store-scraper/run.py) | [![Passed](docs/assets/passed.svg) 2/2](docs/live-verification/latest.md#app-store-scraper) | [2026-12-27](docs/live-verification/latest.md#app-store-scraper) |
| [AutoScout24](autoscout24-scraper/) | [Vehicle listings](autoscout24-scraper/results/) | [Source](autoscout24-scraper/autoscout24.py) · [Run](autoscout24-scraper/run.py) | [![Passed](docs/assets/passed.svg) 2/2](docs/live-verification/latest.md#autoscout24-scraper) | [2026-12-27](docs/live-verification/latest.md#autoscout24-scraper) |
| [Best Buy](bestbuy-scraper/) | [Products and reviews](bestbuy-scraper/results/) | [Source](bestbuy-scraper/bestbuy.py) · [Run](bestbuy-scraper/run.py) | [![Passed](docs/assets/passed.svg) 4/4](docs/live-verification/latest.md#bestbuy-scraper) | [2026-12-27](docs/live-verification/latest.md#bestbuy-scraper) |
| [ChatGPT](chatgpt-scraper/) | [Conversations](chatgpt-scraper/results/) | [Source](chatgpt-scraper/chatgpt.py) · [Run](chatgpt-scraper/run.py) | [![Passed](docs/assets/passed.svg) 1/1](docs/live-verification/latest.md#chatgpt-scraper) | [2026-12-27](docs/live-verification/latest.md#chatgpt-scraper) |
| [Emirates](emirates-scraper/) | [Flights](emirates-scraper/results/) | [Source](emirates-scraper/emirates.py) · [Run](emirates-scraper/run.py) | [![Passed](docs/assets/passed.svg) 1/1](docs/live-verification/latest.md#emirates-scraper) | [2026-12-27](docs/live-verification/latest.md#emirates-scraper) |
| [Facebook](facebook-scraper/) | [Events and public posts](facebook-scraper/results/) | [Source](facebook-scraper/facebook.py) · [Run](facebook-scraper/run.py) | [![Passed](docs/assets/passed.svg) 4/4](docs/live-verification/latest.md#facebook-scraper) | [2026-12-27](docs/live-verification/latest.md#facebook-scraper) |
| [FASHIONPHILE](fashionphile-scraper/) | [Products](fashionphile-scraper/results/) | [Source](fashionphile-scraper/fashionphile.py) · [Run](fashionphile-scraper/run.py) | [![Passed](docs/assets/passed.svg) 2/2](docs/live-verification/latest.md#fashionphile-scraper) | [2026-12-27](docs/live-verification/latest.md#fashionphile-scraper) |
| [GOAT](goat-scraper/) | [Products](goat-scraper/results/) | [Source](goat-scraper/goat.py) · [Run](goat-scraper/run.py) | [![Passed](docs/assets/passed.svg) 2/2](docs/live-verification/latest.md#goat-scraper) | [2026-12-27](docs/live-verification/latest.md#goat-scraper) |
| [Goibibo](goibibo-scraper/) | [Hotels and flights](goibibo-scraper/results/) | [Source](goibibo-scraper/goibibo.py) · [Run](goibibo-scraper/run.py) | [![Passed](docs/assets/passed.svg) 2/2](docs/live-verification/latest.md#goibibo-scraper) | [2026-12-27](docs/live-verification/latest.md#goibibo-scraper) |
| [Goodreads](goodreads-scraper/) | [Books and reviews](goodreads-scraper/results/) | [Source](goodreads-scraper/goodreads.py) · [Run](goodreads-scraper/run.py) | [![Passed](docs/assets/passed.svg) 4/4](docs/live-verification/latest.md#goodreads-scraper) | [2026-12-27](docs/live-verification/latest.md#goodreads-scraper) |
| [Google Play](google-play-scraper/) | [Apps and reviews](google-play-scraper/results/) | [Source](google-play-scraper/google_play.py) · [Run](google-play-scraper/run.py) | [![Passed](docs/assets/passed.svg) 3/3](docs/live-verification/latest.md#google-play-scraper) | [2026-12-27](docs/live-verification/latest.md#google-play-scraper) |
| [IMDb](imdb-scraper/) | [Titles, people and reviews](imdb-scraper/results/) | [Source](imdb-scraper/imdb.py) · [Run](imdb-scraper/run.py) | [![Passed](docs/assets/passed.svg) 5/5](docs/live-verification/latest.md#imdb-scraper) | [2026-12-27](docs/live-verification/latest.md#imdb-scraper) |
| [Imovelweb](imovelweb-scraper/) | [Property listings](imovelweb-scraper/results/) | [Source](imovelweb-scraper/imovelweb.py) · [Run](imovelweb-scraper/run.py) | [![Passed](docs/assets/passed.svg) 2/2](docs/live-verification/latest.md#imovelweb-scraper) | [2026-12-27](docs/live-verification/latest.md#imovelweb-scraper) |
| [KAYAK](kayak-scraper/) | [Flights](kayak-scraper/results/) | [Source](kayak-scraper/kayak.py) · [Run](kayak-scraper/run.py) | [![Passed](docs/assets/passed.svg) 1/1](docs/live-verification/latest.md#kayak-scraper) | [2026-12-27](docs/live-verification/latest.md#kayak-scraper) |
| [NAVER](naver-scraper/) | [Search, blogs and news](naver-scraper/results/) | [Source](naver-scraper/naver.py) · [Run](naver-scraper/run.py) | [![Passed](docs/assets/passed.svg) 4/4](docs/live-verification/latest.md#naver-scraper) | [2026-12-27](docs/live-verification/latest.md#naver-scraper) |
| [Rightmove](rightmove-scraper/) | [Properties and locations](rightmove-scraper/results/) | [Source](rightmove-scraper/rightmove.py) · [Run](rightmove-scraper/run.py) | [![Passed](docs/assets/passed.svg) 2/2](docs/live-verification/latest.md#rightmove-scraper) | [2026-12-27](docs/live-verification/latest.md#rightmove-scraper) |
| [Similarweb](similarweb-scraper/) | [Website metrics and trends](similarweb-scraper/results/) | [Source](similarweb-scraper/similarweb.py) · [Run](similarweb-scraper/run.py) | [![Passed](docs/assets/passed.svg) 4/4](docs/live-verification/latest.md#similarweb-scraper) | [2026-12-27](docs/live-verification/latest.md#similarweb-scraper) |
| [Threads](threads-scraper/) | [Threads and profiles](threads-scraper/results/) | [Source](threads-scraper/threads.py) · [Run](threads-scraper/run.py) | [![Passed](docs/assets/passed.svg) 2/2](docs/live-verification/latest.md#threads-scraper) | [2026-12-27](docs/live-verification/latest.md#threads-scraper) |
| [Ticketmaster](ticketmaster-scraper/) | [Artists and events](ticketmaster-scraper/results/) | [Source](ticketmaster-scraper/ticketmaster.py) · [Run](ticketmaster-scraper/run.py) | [![Passed](docs/assets/passed.svg) 2/2](docs/live-verification/latest.md#ticketmaster-scraper) | [2026-12-27](docs/live-verification/latest.md#ticketmaster-scraper) |
| [Wellfound](wellfound-scraper/) | [Companies](wellfound-scraper/results/) | [Source](wellfound-scraper/wellfound.py) · [Run](wellfound-scraper/run.py) | [![Passed](docs/assets/passed.svg) 2/2](docs/live-verification/latest.md#wellfound-scraper) | [2026-12-27](docs/live-verification/latest.md#wellfound-scraper) |
| [Zillow](zillow-scraper/) | [Property listings](zillow-scraper/results/) | [Source](zillow-scraper/zillow.py) · [Run](zillow-scraper/run.py) | [![Passed](docs/assets/passed.svg) 2/2](docs/live-verification/latest.md#zillow-scraper) | [2026-12-27](docs/live-verification/latest.md#zillow-scraper) |
| [Airbnb](airbnb-scraper/) | [Rental listings](airbnb-scraper/results/) | [Source](airbnb-scraper/airbnb.py) · [Run](airbnb-scraper/run.py) | [![Partial](docs/assets/partial.svg) 1/2](docs/live-verification/latest.md#airbnb-scraper) | [2026-12-27](docs/live-verification/latest.md#airbnb-scraper) |
| [AliExpress](aliexpress-scraper/) | [Products and reviews](aliexpress-scraper/results/) | [Source](aliexpress-scraper/aliexpress.py) · [Run](aliexpress-scraper/run.py) | [![Partial](docs/assets/partial.svg) 2/4](docs/live-verification/latest.md#aliexpress-scraper) | [2026-12-27](docs/live-verification/latest.md#aliexpress-scraper) |
| [Amazon](amazon-scraper/) | [Products and reviews](amazon-scraper/results/) | [Source](amazon-scraper/amazon.py) · [Run](amazon-scraper/run.py) | [![Partial](docs/assets/partial.svg) 1/3](docs/live-verification/latest.md#amazon-scraper) | [2026-12-27](docs/live-verification/latest.md#amazon-scraper) |
| [Bing](bing-scraper/) | [Web search and keywords](bing-scraper/results/) | [Source](bing-scraper/bing.py) · [Run](bing-scraper/run.py) | [![Partial](docs/assets/partial.svg) 1/2](docs/live-verification/latest.md#bing-scraper) | [2026-12-27](docs/live-verification/latest.md#bing-scraper) |
| [Capterra](capterra-scraper/) | [Software and reviews](capterra-scraper/results/) | [Source](capterra-scraper/capterra.py) · [Run](capterra-scraper/run.py) | [![Partial](docs/assets/partial.svg) 1/2](docs/live-verification/latest.md#capterra-scraper) | [2026-12-27](docs/live-verification/latest.md#capterra-scraper) |
| [eBay](ebay-scraper/) | [Products and variants](ebay-scraper/results/) | [Source](ebay-scraper/ebay.py) · [Run](ebay-scraper/run.py) | [![Partial](docs/assets/partial.svg) 2/3](docs/live-verification/latest.md#ebay-scraper) | [2026-12-27](docs/live-verification/latest.md#ebay-scraper) |
| [Expedia](expedia-scraper/) | [Hotels and flights](expedia-scraper/results/) | [Source](expedia-scraper/expedia.py) · [Run](expedia-scraper/run.py) | [![Partial](docs/assets/partial.svg) 1/2](docs/live-verification/latest.md#expedia-scraper) | [2026-12-27](docs/live-verification/latest.md#expedia-scraper) |
| [G2](g2-scraper/) | [Software and reviews](g2-scraper/results/) | [Source](g2-scraper/g2.py) · [Run](g2-scraper/run.py) | [![Partial](docs/assets/partial.svg) 1/3](docs/live-verification/latest.md#g2-scraper) | [2026-12-27](docs/live-verification/latest.md#g2-scraper) |
| [Glassdoor](glassdoor-scraper/) | [Jobs, salaries and reviews](glassdoor-scraper/results/) | [Source](glassdoor-scraper/glassdoor.py) · [Run](glassdoor-scraper/run.py) | [![Partial](docs/assets/partial.svg) 2/4](docs/live-verification/latest.md#glassdoor-scraper) | [2026-12-27](docs/live-verification/latest.md#glassdoor-scraper) |
| [Google](google-scraper/) | [Search, Maps and AI Mode](google-scraper/results/) | [Source](google-scraper/google.py) · [Run](google-scraper/run.py) | [![Partial](docs/assets/partial.svg) 1/5](docs/live-verification/latest.md#google-scraper) | [2026-12-27](docs/live-verification/latest.md#google-scraper) |
| [Google Flights](google-flights-scraper/) | [Flights and price trends](google-flights-scraper/results/) | [Source](google-flights-scraper/google_flights.py) · [Run](google-flights-scraper/run.py) | [![Partial](docs/assets/partial.svg) 1/2](docs/live-verification/latest.md#google-flights-scraper) | [2026-12-27](docs/live-verification/latest.md#google-flights-scraper) |
| [idealista](idealista-scraper/) | [Property listings](idealista-scraper/results/) | [Source](idealista-scraper/idealista.py) · [Run](idealista-scraper/run.py) | [![Partial](docs/assets/partial.svg) 2/3](docs/live-verification/latest.md#idealista-scraper) | [2026-12-27](docs/live-verification/latest.md#idealista-scraper) |
| [idealo](idealo-scraper/) | [Products and price history](idealo-scraper/results/) | [Source](idealo-scraper/idealo.py) · [Run](idealo-scraper/run.py) | [![Partial](docs/assets/partial.svg) 2/4](docs/live-verification/latest.md#idealo-scraper) | [2026-12-27](docs/live-verification/latest.md#idealo-scraper) |
| [Immowelt](immowelt-scraper/) | [Property listings](immowelt-scraper/results/) | [Source](immowelt-scraper/immowelt.py) · [Run](immowelt-scraper/run.py) | [![Partial](docs/assets/partial.svg) 1/2](docs/live-verification/latest.md#immowelt-scraper) | [2026-12-27](docs/live-verification/latest.md#immowelt-scraper) |
| [Instagram](instagram-scraper/) | [Profiles, posts and comments](instagram-scraper/results/) | [Source](instagram-scraper/instagram.py) · [Run](instagram-scraper/run.py) | [![Partial](docs/assets/partial.svg) 3/4](docs/live-verification/latest.md#instagram-scraper) | [2026-12-27](docs/live-verification/latest.md#instagram-scraper) |
| [leboncoin](leboncoin-scraper/) | [Classified ads](leboncoin-scraper/results/) | [Source](leboncoin-scraper/leboncoin.py) · [Run](leboncoin-scraper/run.py) | [![Partial](docs/assets/partial.svg) 1/2](docs/live-verification/latest.md#leboncoin-scraper) | [2026-12-27](docs/live-verification/latest.md#leboncoin-scraper) |
| [LinkedIn](linkedin-scraper/) | [Companies, jobs and articles](linkedin-scraper/results/) | [Source](linkedin-scraper/linkedin.py) · [Run](linkedin-scraper/run.py) | [![Partial](docs/assets/partial.svg) 3/5](docs/live-verification/latest.md#linkedin-scraper) | [2026-12-27](docs/live-verification/latest.md#linkedin-scraper) |
| [Maersk](maersk-scraper/) | [Schedules and tracking](maersk-scraper/results/) | [Source](maersk-scraper/maersk.py) · [Run](maersk-scraper/run.py) | [![Partial](docs/assets/partial.svg) 1/2](docs/live-verification/latest.md#maersk-scraper) | [2026-12-27](docs/live-verification/latest.md#maersk-scraper) |
| [Pinterest](pinterest-scraper/) | [Pins, boards and profiles](pinterest-scraper/results/) | [Source](pinterest-scraper/pinterest.py) · [Run](pinterest-scraper/run.py) | [![Partial](docs/assets/partial.svg) 4/5](docs/live-verification/latest.md#pinterest-scraper) | [2026-12-27](docs/live-verification/latest.md#pinterest-scraper) |
| [Realtor.com](realtorcom-scraper/) | [Property listings](realtorcom-scraper/results/) | [Source](realtorcom-scraper/realtorcom.py) · [Run](realtorcom-scraper/run.py) | [![Partial](docs/assets/partial.svg) 1/3](docs/live-verification/latest.md#realtorcom-scraper) | [2026-12-27](docs/live-verification/latest.md#realtorcom-scraper) |
| [Redfin](redfin-scraper/) | [Sale and rental listings](redfin-scraper/results/) | [Source](redfin-scraper/redfin.py) · [Run](redfin-scraper/run.py) | [![Partial](docs/assets/partial.svg) 2/3](docs/live-verification/latest.md#redfin-scraper) | [2026-12-27](docs/live-verification/latest.md#redfin-scraper) |
| [Shopify](shopify-scraper/) | [Products and collections](shopify-scraper/results/) | [Source](shopify-scraper/shopify.py) · [Run](shopify-scraper/run.py) | [![Partial](docs/assets/partial.svg) 4/5](docs/live-verification/latest.md#shopify-scraper) | [2026-12-27](docs/live-verification/latest.md#shopify-scraper) |
| [StockX](stockx-scraper/) | [Products](stockx-scraper/results/) | [Source](stockx-scraper/stockx.py) · [Run](stockx-scraper/run.py) | [![Partial](docs/assets/partial.svg) 1/2](docs/live-verification/latest.md#stockx-scraper) | [2026-12-27](docs/live-verification/latest.md#stockx-scraper) |
| [Target](target-scraper/) | [Products, stock and stores](target-scraper/results/) | [Source](target-scraper/target.py) · [Run](target-scraper/run.py) | [![Partial](docs/assets/partial.svg) 2/5](docs/live-verification/latest.md#target-scraper) | [2026-12-27](docs/live-verification/latest.md#target-scraper) |
| [TikTok](tiktok-scraper/) | [Videos, profiles and comments](tiktok-scraper/results/) | [Source](tiktok-scraper/tiktok.py) · [Run](tiktok-scraper/run.py) | [![Partial](docs/assets/partial.svg) 4/5](docs/live-verification/latest.md#tiktok-scraper) | [2026-12-27](docs/live-verification/latest.md#tiktok-scraper) |
| [Vestiaire Collective](vestiairecollective-scraper/) | [Products](vestiairecollective-scraper/results/) | [Source](vestiairecollective-scraper/vestiairecollective.py) · [Run](vestiairecollective-scraper/run.py) | [![Partial](docs/assets/partial.svg) 1/2](docs/live-verification/latest.md#vestiairecollective-scraper) | [2026-12-27](docs/live-verification/latest.md#vestiairecollective-scraper) |
| [Walmart](walmart-scraper/) | [Products](walmart-scraper/results/) | [Source](walmart-scraper/walmart.py) · [Run](walmart-scraper/run.py) | [![Partial](docs/assets/partial.svg) 1/2](docs/live-verification/latest.md#walmart-scraper) | [2026-12-27](docs/live-verification/latest.md#walmart-scraper) |
| [Yellow Pages](yellowpages-scraper/) | [Business listings](yellowpages-scraper/results/) | [Source](yellowpages-scraper/yellowpages.py) · [Run](yellowpages-scraper/run.py) | [![Partial](docs/assets/partial.svg) 1/2](docs/live-verification/latest.md#yellowpages-scraper) | [2026-12-27](docs/live-verification/latest.md#yellowpages-scraper) |
| [YouTube](youtube-scraper/) | [Videos, channels and transcripts](youtube-scraper/results/) | [Source](youtube-scraper/youtube.py) · [Run](youtube-scraper/run.py) | [![Partial](docs/assets/partial.svg) 2/7](docs/live-verification/latest.md#youtube-scraper) | [2026-12-27](docs/live-verification/latest.md#youtube-scraper) |
| [DHL](dhl-scraper/) | [Shipment tracking](dhl-scraper/results/) | [Source](dhl-scraper/dhl.py) · [Run](dhl-scraper/run.py) | ![Skipped](docs/assets/skipped_by_user.svg) | [2026-11-11](docs/live-verification/2026-11-11.md) |
| [Air France](airfrance-scraper/) | [Flights](airfrance-scraper/results/) | [Source](airfrance-scraper/airfrance.py) · [Run](airfrance-scraper/run.py) | [![Failed](docs/assets/failed.svg) 0/1](docs/live-verification/latest.md#airfrance-scraper) | [2026-12-27](docs/live-verification/latest.md#airfrance-scraper) |
| [Allegro](allegro-scraper/) | [Products](allegro-scraper/results/) | [Source](allegro-scraper/allegro.py) · [Run](allegro-scraper/run.py) | [![Failed](docs/assets/failed.svg) 0/2](docs/live-verification/latest.md#allegro-scraper) | [2026-12-27](docs/live-verification/latest.md#allegro-scraper) |
| [Booking.com](bookingcom-scraper/) | [Hotels and reviews](bookingcom-scraper/results/) | [Source](bookingcom-scraper/bookingcom.py) · [Run](bookingcom-scraper/run.py) | [![Failed](docs/assets/failed.svg) 0/3](docs/live-verification/latest.md#bookingcom-scraper) | [2026-12-27](docs/live-verification/latest.md#bookingcom-scraper) |
| [Crunchbase](crunchbase-scraper/) | [Companies and people](crunchbase-scraper/results/) | [Source](crunchbase-scraper/crunchbase.py) · [Run](crunchbase-scraper/run.py) | [![Failed](docs/assets/failed.svg) 0/2](docs/live-verification/latest.md#crunchbase-scraper) | [2026-12-27](docs/live-verification/latest.md#crunchbase-scraper) |
| [DigiKey](digikey-scraper/) | [Parts and categories](digikey-scraper/results/) | [Source](digikey-scraper/digikey.py) · [Run](digikey-scraper/run.py) | [![Failed](docs/assets/failed.svg) 0/3](docs/live-verification/latest.md#digikey-scraper) | [2026-12-27](docs/live-verification/latest.md#digikey-scraper) |
| [Domain.com.au](domaincom-scraper/) | [Property listings](domaincom-scraper/results/) | [Source](domaincom-scraper/domaincom.py) · [Run](domaincom-scraper/run.py) | [![Failed](docs/assets/failed.svg) 0/2](docs/live-verification/latest.md#domaincom-scraper) | [2026-12-27](docs/live-verification/latest.md#domaincom-scraper) |
| [Etsy](etsy-scraper/) | [Products and shops](etsy-scraper/results/) | [Source](etsy-scraper/etsy.py) · [Run](etsy-scraper/run.py) | [![Failed](docs/assets/failed.svg) 0/3](docs/live-verification/latest.md#etsy-scraper) | [2026-12-27](docs/live-verification/latest.md#etsy-scraper) |
| [Google Jobs](google-jobs-scraper/) | [Job listings](google-jobs-scraper/results/) | [Source](google-jobs-scraper/google_jobs.py) · [Run](google-jobs-scraper/run.py) | [![Failed](docs/assets/failed.svg) 0/1](docs/live-verification/latest.md#google-jobs-scraper) | [2026-12-27](docs/live-verification/latest.md#google-jobs-scraper) |
| [Homegate](homegate-scraper/) | [Property listings](homegate-scraper/results/) | [Source](homegate-scraper/homegate.py) · [Run](homegate-scraper/run.py) | [![Failed](docs/assets/failed.svg) 0/2](docs/live-verification/latest.md#homegate-scraper) | [2026-12-27](docs/live-verification/latest.md#homegate-scraper) |
| [ImmobilienScout24](immobilienscout24-scraper/) | [Property listings](immobilienscout24-scraper/results/) | [Source](immobilienscout24-scraper/immobilienscout24.py) · [Run](immobilienscout24-scraper/run.py) | [![Failed](docs/assets/failed.svg) 0/2](docs/live-verification/latest.md#immobilienscout24-scraper) | [2026-12-27](docs/live-verification/latest.md#immobilienscout24-scraper) |
| [ImmoScout24](immoscout24-scraper/) | [Property listings](immoscout24-scraper/results/) | [Source](immoscout24-scraper/immoscout24.py) · [Run](immoscout24-scraper/run.py) | [![Failed](docs/assets/failed.svg) 0/2](docs/live-verification/latest.md#immoscout24-scraper) | [2026-12-27](docs/live-verification/latest.md#immoscout24-scraper) |
| [Indeed](indeed-scraper/) | [Job listings](indeed-scraper/results/) | [Source](indeed-scraper/indeed.py) · [Run](indeed-scraper/run.py) | [![Failed](docs/assets/failed.svg) 0/2](docs/live-verification/latest.md#indeed-scraper) | [2026-12-27](docs/live-verification/latest.md#indeed-scraper) |
| [LoopNet](loopnet-scraper/) | [Commercial real estate](loopnet-scraper/results/) | [Source](loopnet-scraper/loopnet.py) · [Run](loopnet-scraper/run.py) | [![Failed](docs/assets/failed.svg) 0/2](docs/live-verification/latest.md#loopnet-scraper) | [2026-12-27](docs/live-verification/latest.md#loopnet-scraper) |
| [Lowe’s](lowes-scraper/) | [Products and stores](lowes-scraper/results/) | [Source](lowes-scraper/lowes.py) · [Run](lowes-scraper/run.py) | [![Failed](docs/assets/failed.svg) 0/3](docs/live-verification/latest.md#lowes-scraper) | [2026-12-27](docs/live-verification/latest.md#lowes-scraper) |
| [Marriott](marriott-scraper/) | [Hotels](marriott-scraper/results/) | [Source](marriott-scraper/marriott.py) · [Run](marriott-scraper/run.py) | [![Failed](docs/assets/failed.svg) 0/2](docs/live-verification/latest.md#marriott-scraper) | [2026-12-27](docs/live-verification/latest.md#marriott-scraper) |
| [Mouser](mouser-scraper/) | [Electronic components](mouser-scraper/results/) | [Source](mouser-scraper/mouser.py) · [Run](mouser-scraper/run.py) | [![Failed](docs/assets/failed.svg) 0/2](docs/live-verification/latest.md#mouser-scraper) | [2026-12-27](docs/live-verification/latest.md#mouser-scraper) |
| [Nordstrom](nordstorm-scraper/) | [Products](nordstorm-scraper/results/) | [Source](nordstorm-scraper/nordstorm.py) · [Run](nordstorm-scraper/run.py) | [![Failed](docs/assets/failed.svg) 0/2](docs/live-verification/latest.md#nordstorm-scraper) | [2026-12-27](docs/live-verification/latest.md#nordstorm-scraper) |
| [Perplexity](perplexity-scraper/) | [Answers](perplexity-scraper/results/) | [Source](perplexity-scraper/perplexity.py) · [Run](perplexity-scraper/run.py) | [![Failed](docs/assets/failed.svg) 0/1](docs/live-verification/latest.md#perplexity-scraper) | [2026-12-27](docs/live-verification/latest.md#perplexity-scraper) |
| [realestate.com.au](realestatecom-scraper/) | [Property listings](realestatecom-scraper/results/) | [Source](realestatecom-scraper/realestate.py) · [Run](realestatecom-scraper/run.py) | [![Failed](docs/assets/failed.svg) 0/2](docs/live-verification/latest.md#realestatecom-scraper) | [2026-12-27](docs/live-verification/latest.md#realestatecom-scraper) |
| [Reddit](reddit-scraper/) | [Posts and comments](reddit-scraper/results/) | [Source](reddit-scraper/reddit.py) · [Run](reddit-scraper/run.py) | [![Failed](docs/assets/failed.svg) 0/4](docs/live-verification/latest.md#reddit-scraper) | [2026-12-27](docs/live-verification/latest.md#reddit-scraper) |
| [RS Online](rs-online-scraper/) | [Parts and categories](rs-online-scraper/results/) | [Source](rs-online-scraper/rs_online.py) · [Run](rs-online-scraper/run.py) | [![Failed](docs/assets/failed.svg) 0/3](docs/live-verification/latest.md#rs-online-scraper) | [2026-12-27](docs/live-verification/latest.md#rs-online-scraper) |
| [SeLoger](seloger-scraper/) | [Property listings](seloger-scraper/results/) | [Source](seloger-scraper/seloger.py) · [Run](seloger-scraper/run.py) | [![Failed](docs/assets/failed.svg) 0/2](docs/live-verification/latest.md#seloger-scraper) | [2026-12-27](docs/live-verification/latest.md#seloger-scraper) |
| [Skyscanner](skyscanner-scraper/) | [Flights](skyscanner-scraper/results/) | [Source](skyscanner-scraper/skyscanner.py) · [Run](skyscanner-scraper/run.py) | [![Failed](docs/assets/failed.svg) 0/1](docs/live-verification/latest.md#skyscanner-scraper) | [2026-12-27](docs/live-verification/latest.md#skyscanner-scraper) |
| [Tripadvisor](tripadvisor-scraper/) | [Hotels and destinations](tripadvisor-scraper/results/) | [Source](tripadvisor-scraper/tripadvisor.py) · [Run](tripadvisor-scraper/run.py) | [![Failed](docs/assets/failed.svg) 0/3](docs/live-verification/latest.md#tripadvisor-scraper) | [2026-12-27](docs/live-verification/latest.md#tripadvisor-scraper) |
| [Trustpilot](trustpilot-scraper/) | [Companies and reviews](trustpilot-scraper/results/) | [Source](trustpilot-scraper/trustpilot.py) · [Run](trustpilot-scraper/run.py) | [![Failed](docs/assets/failed.svg) 0/3](docs/live-verification/latest.md#trustpilot-scraper) | [2026-12-27](docs/live-verification/latest.md#trustpilot-scraper) |
| [X (Twitter)](twitter-scraper/) | [Posts and profiles](twitter-scraper/results/) | [Source](twitter-scraper/twitter.py) · [Run](twitter-scraper/run.py) | [![Failed](docs/assets/failed.svg) 0/2](docs/live-verification/latest.md#twitter-scraper) | [2026-12-27](docs/live-verification/latest.md#twitter-scraper) |
| [Yelp](yelp-scraper/) | [Businesses and reviews](yelp-scraper/results/) | [Source](yelp-scraper/yelp.py) · [Run](yelp-scraper/run.py) | [![Failed](docs/assets/failed.svg) 0/3](docs/live-verification/latest.md#yelp-scraper) | [2026-12-27](docs/live-verification/latest.md#yelp-scraper) |
| [ZoomInfo](zoominfo-scraper/) | [Companies and FAQs](zoominfo-scraper/results/) | [Source](zoominfo-scraper/zoominfo.py) · [Run](zoominfo-scraper/run.py) | [![Failed](docs/assets/failed.svg) 0/3](docs/live-verification/latest.md#zoominfo-scraper) | [2026-12-27](docs/live-verification/latest.md#zoominfo-scraper) |
| [Zoopla](zoopla-scraper/) | [Property listings](zoopla-scraper/results/) | [Source](zoopla-scraper/zoopla.py) · [Run](zoopla-scraper/run.py) | [![Failed](docs/assets/failed.svg) 0/2](docs/live-verification/latest.md#zoopla-scraper) | [2026-12-27](docs/live-verification/latest.md#zoopla-scraper) |
| [Zoro](zoro-scraper/) | [Products](zoro-scraper/results/) | [Source](zoro-scraper/zoro.py) · [Run](zoro-scraper/run.py) | [![Failed](docs/assets/failed.svg) 0/2](docs/live-verification/latest.md#zoro-scraper) | [2026-12-27](docs/live-verification/latest.md#zoro-scraper) |

<!-- CATALOG:END -->

To add a site, include its module, `run.py`, tests and `results/`, register its functions and labels in [catalog.json](docs/catalog.json), then run `python scripts/update_catalog.py`. This refreshes both language editions and `llms.txt`.
