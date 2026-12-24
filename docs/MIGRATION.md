# Migration notes

Source revision: `f8db50104853ca8db0d1c4685c616e8107751fd4`.
All 81 directories and their parser/test/example files are retained.

## December 24, 2026 update

The [US probe](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51564514246)
created a temporary CDP session, opened a page and confirmed release. Each live
suite records its own probe result. A working session does not guarantee that a
target returns data.

`Request(documentOnConnectionError=True)` allows a public GET to use the
AdsCrawl HTML or SPA API after a browser transport error without an HTTP status.
It is opt-in. A target refusal, verification page, proxy authentication request
or HTTP 429 stops that path. Requests with custom headers, actions, a body,
browser state, network capture, scripts or binary data stay on their original
route. Target throttling is reported as `TARGET_RATE_LIMIT` and waits for the next
scheduled check. The live runner retries an API rate limit with backoff.

### Testing with a custom proxy

For a local run, set `ADSCRAWL_PROXY_SERVER` to a server such as
`socks5://proxy.example:1080`. For authenticated routes, supply both
`ADSCRAWL_PROXY_USERNAME` and `ADSCRAWL_PROXY_PASSWORD` in the process environment.
Keep credentials out of URLs, command history, repository files and test reports.
A per-request `proxy` takes precedence. The environment override replaces all
country settings, including site-specific ones. Unset the three variables when done.

This route requires temporary CDP. A failed session cannot silently fall back to
a managed country. The HTML and SPA endpoints returned `CUSTOM_PROXY_DISABLED`
during the December 24 test. With no custom route, `preferDocument=True` allows
a compatible public GET such as G2 product search to use an uncached document.

The live report retains only fixed evidence labels. `HUMAN_CHECK` indicates an
explicit prompt or CAPTCHA form. `VERIFICATION_PAGE` indicates a challenge page
that may complete automatically. `LOGIN_REQUIRED` indicates a sign-in request.
An HTTP code alone does not establish that a human check occurred.

## December 17, 2026 update

Compared the original snapshot against [65b97e6](https://github.com/scrapfly/scrapfly-scrapers/commit/65b97e6c54e716cd0120ff90144bc97a6870acb7).
The set of 81 site directories is unchanged. Selected pagination, markup and
deduplication fixes were adapted to the AdsCrawl client. The provider-specific
request options and scheduled live workflow remain separate.

The shared client uses AdsCrawl Python SDK 0.2.x. A 404 from session creation
is reported as `CDP_UNAVAILABLE`. Compatible public GET requests can use SDK HTML or SPA in this case.
These responses use status 0 when the original HTTP status is unknown. The App Store
page has fewer fields than the lookup API. Reviews and binary requests still
require their original endpoints. See the [targeted live checks](live-verification/2026-12-17.md).

## Request behavior

| Upstream behavior | AdsCrawl implementation |
| --- | --- |
| Request authentication | Official `adscrawl` SDK, `ADSCRAWL_API_KEY` |
| Country routing | `browserSettings.countryCode`, normalized to uppercase |
| Browser rendering | SDK-created CDP session and Playwright page |
| POST/body/headers | Remote navigation interception; no local HTTP transport |
| JSON, text, binary | Main response body; binary also available as `Response.raw` |
| Browser actions | Explicit `type` actions, executed by Playwright |
| JavaScript evaluation | Async page function; result exposed as `Response.javascript` |
| XHR/fetch collection | Listener installed before navigation; `Response.network` |
| Named sessions | Same remote browser and context during one managed operation |
| Batch requests | Bounded task window; errors fail the batch |
| Resource cleanup | SDK DELETE after completion, errors and cancellation |
| Provider cache/debug/proxy-pool/ASP/retry switches | Removed; not accepted as silent no-ops |
| ChatGPT Markdown | Convert rendered main content locally after browser actions |
| Google AI Mode LLM extraction prompt | Temporary CDP or compatible SPA document, with a required answer and optional sources |

The API's country routing is not a promise of a particular upstream proxy pool
or anti-bot product. No automatic billing retries are added. Existing site-level
retry loops may still issue extra requests; inspect the chosen site's code.
A timeout does not prove remote work stopped; cleanup errors are surfaced.

`render=False` requests preserve the main response body rather than the mutated
DOM. The remote browser still runs JavaScript while navigating. `contentMode`
accepts HTML or Markdown. Responses expose `url`, `request_url`, `content`, `raw`,
`headers`, `status_code`, `cookies`, `network`, `javascript`, `selector` and `json()`.

Download endpoints (including iTunes JSON attachments, compressed sitemaps and
images) use `binary=True`: browser-side fetch from a same-origin document returns
bytes through CDP. JSON/XML/text bodies are decoded as UTF-8. A gzip member
(magic bytes `1f 8b`) is decompressed before that decode when the response is
labeled as text/XML/JSON or the inflated body is XML or JSON. `raw` keeps the
original bytes. Other bodies remain available unchanged in `raw`. This mode
does not execute page actions or scripts.

## Sessions and embedding

Site-level async functions use `@managed`: nested helpers share an operation's
session scope, and named sessions close when the outer operation exits. Standalone
scripts use `run()` to close leftover clients even on failure. For custom code use
`async with ScraperClient()` or explicitly await `close()` in a finally block.
Call `close_session(name)` before creating more named sessions than your capacity.
Concurrent top-level operations have independent scopes. Account-wide capacity
can be shared with other processes, so set concurrency conservatively.

Air France's direct synchronous SDK integration closes sessions explicitly even
when CDP connection or form interaction fails.

## Verification boundaries

Offline tests cover transport lifecycle, POST payloads, actions, response parsing,
configuration compatibility and imports for all 81 modules. They do not establish
that third-party selectors, endpoints, access requirements or flight dates remain
valid. Historical `results/` files are attributed upstream samples.

[Live checks](../.github/workflows/live.yml) run daily at 00:00 UTC on main and consume credits.
Each site has a separate job. Only full site suites replace the dated results in both READMEs.
The job retries transient failures after 10 and 30 seconds and other retryable failures after 10 seconds.
Credentials are provided by the ADSCRAWL_API_KEY repository secret. The publisher receives only
validated case names, error codes and source locations. DHL and three offline helpers are excluded.

Google AI Mode now uses deterministic markup extraction instead of an LLM. Its
answer and source-card selectors are configurable through
`ADSCRAWL_GOOGLE_AI_ANSWER_SELECTOR` and `ADSCRAWL_GOOGLE_AI_SOURCES_SELECTOR`.
The default selectors require live verification for your locale. Missing answers
raise an error. Source snippets are null when absent; they are never fabricated.
