# Adapted by AdsCrawl from scrapfly/scrapfly-scrapers. See NOTICE.
import json
import os
from pathlib import Path
from cerberus import Validator
import immowelt
import pytest
import pprint

pp = pprint.PrettyPrinter(indent=4)
SEARCH_URL = "https://www.immowelt.de/classified-search?distributionTypes=Buy&estateTypes=Apartment&locations=AD08DE6345"


def validate_or_fail(item, validator):
    if not validator.validate(item):
        pp.pformat(item)
        pytest.fail(f"Validation failed for item: {pp.pformat(item)}\nErrors: {validator.errors}")


property_schema = {
    "brand": {"type": "string", "nullable": True},
    "id": {"type": "string", "minlength": 1},
    "title": {"type": "string", "minlength": 1},
    "sections": {
        "type": "dict",
        "schema": {
            "location": {
                "type": "dict",
                "schema": {
                    "address": {
                        "type": "dict",
                        "schema": {
                            "country": {"type": "string", "nullable": True},
                            "city": {"type": "string", "nullable": True},
                            "zipCode": {"type": "string", "nullable": True},
                            "street": {"type": "string", "nullable": True},
                            "district": {"type": "string", "nullable": True},
                        },
                        "nullable": True,
                    },
                },
                "nullable": True,
            },
            "features": {
                "type": "dict",
                "schema": {
                    "preview": {
                        "type": "list",
                        "schema": {
                            "type": "dict",
                            "schema": {
                                "icon": {"type": "string", "nullable": True},
                                "value": {"type": "string", "nullable": True},
                            },
                            "nullable": True,
                        },
                        "nullable": True,
                    },
                },
                "nullable": True,
            },
        },
        "nullable": True,
    },
}

search_schema = {
    "brand": {"type": "string", "nullable": True},
    "id": {"type": "string", "minlength": 1},
    "status": {"type": "string", "nullable": True},
    "location": {
        "type": "dict",
        "schema": {
            "address": {
                "type": "dict",
                "schema": {
                    "country": {"type": "string", "nullable": True},
                    "city": {"type": "string", "nullable": True},
                    "zipCode": {"type": "string", "nullable": True},
                },
                "nullable": True,
            },
        },
        "nullable": True,
    },
    "hardFacts": {
        "type": "dict",
        "schema": {
            "title": {"type": "string", "nullable": True},
        },
        "allow_unknown": True,
        "nullable": True,
    },
    "mainDescription": {
        "type": "dict",
        "schema": {
            "headline": {"type": "string", "nullable": True},
        },
        "allow_unknown": True,
        "nullable": True,
    },
    "url": {"type": "string", "minlength": 1},
}


@pytest.mark.asyncio
async def test_properties_scraping():
    # The former hard-coded samples now both return HTTP 410.
    listings = await immowelt.scrape_search(SEARCH_URL, max_scrape_pages=1)
    urls = immowelt.listing_urls(listings)[:2]
    assert urls, "Expected at least one current Immowelt listing"
    result = await immowelt.scrape_properties(urls)
    validator = Validator(property_schema, allow_unknown=True)
    for item in result:
        assert item.get("id") and item.get("sections")
        validate_or_fail(item, validator)
    assert len(result) >= 1
    if os.getenv("SAVE_TEST_RESULTS") == "true":
        result.sort(key=lambda x: x["id"])
        (Path(__file__).parent / "results/properties.json").write_text(
            json.dumps(result, indent=2, ensure_ascii=False, default=str)
        )


@pytest.mark.asyncio
async def test_search_scraping():
    result = await immowelt.scrape_search(
        url=SEARCH_URL,
        max_scrape_pages=3,
    )
    validator = Validator(search_schema, allow_unknown=True)
    for item in result:
        validate_or_fail(item, validator)
    assert len(result) >= 2
    if os.getenv("SAVE_TEST_RESULTS") == "true":
        result.sort(key=lambda x: x["id"])
        (Path(__file__).parent / "results/search.json").write_text(
            json.dumps(result, indent=2, ensure_ascii=False, default=str)
        )
