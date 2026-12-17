# App Store Scraper

Python examples powered by the [AdsCrawl Python SDK](https://github.com/AdsCrawl/adscrawl-python).
The parser is in [app_store.py](./app_store.py); [run.py](./run.py) demonstrates usage.

## Install and run

From the repository root, using Python 3.10 or newer:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
export ADSCRAWL_API_KEY="your_api_key"
cd app-store-scraper
python run.py
```

The iTunes lookup and review requests use a remote browser. If session creation
returns HTTP 404, metadata falls back to the Apps website via the AdsCrawl HTML
API. The page only supplies a subset of the lookup fields. Reviews still need CDP.

## Entry points

- `scrape_app_metadata`
- `scrape_reviews`

## Validation

Run the credential-free repository checks with `python -m pytest tests` from the root.
To run this site's **live** tests (uses AdsCrawl credits):

```bash
python -m pytest app-store-scraper/test.py -v
```

The [December 17 metadata check](../docs/live-verification/2026-12-17.md) returned
ChatGPT on the US route via the HTML API. It did not test reviews. The
[October 27 suite](../docs/live-verification/2026-10-27.md) covered both operations.
Files in `results/` are historical examples.

## Source and license

Adapted from [scrapfly/scrapfly-scrapers](https://github.com/scrapfly/scrapfly-scrapers/tree/f8db50104853ca8db0d1c4685c616e8107751fd4/app-store-scraper).
See [NOTICE](../NOTICE), [LICENSE](../LICENSE) and [migration notes](../docs/MIGRATION.md).
This derivative is distributed under OSL-3.0. Original contributor metadata is
preserved in [upstream-metadata.json](../docs/upstream-metadata.json).
