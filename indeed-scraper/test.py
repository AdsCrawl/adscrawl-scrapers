# Adapted by AdsCrawl from scrapfly/scrapfly-scrapers. See NOTICE.
import json
import os
from pathlib import Path
from cerberus import Validator
import pytest

import indeed

# enable cache?


@pytest.mark.asyncio
async def test_search_scraping():
    url = "https://www.indeed.com/jobs?q=python&l=Texas"
    result = await indeed.scrape_search(url, max_results=10)
    assert result and all(row.get('jobkey') and row.get('displayTitle') for row in result)

    schema = {
        "jobkey": {"type": "string"},
        "jobLocationCity": {"type": "string"},
        "jobLocationState": {"type": "string"},
        "company": {"type": "string"},
        "companyRating": {"type": "float"},
        "companyReviewCount": {"type": "integer"},
        "displayTitle": {"type": "string"},
    }
    validator = Validator(schema, allow_unknown=True)
    for item in result:
        if not validator.validate(item):
            raise Exception({"item": item, "errors": validator.errors})
    if os.getenv("SAVE_TEST_RESULTS") == "true":
        result.sort(key=lambda x: x["jobkey"])
        (Path(__file__).parent / "results/search.json").write_text(
            json.dumps(result, indent=2, ensure_ascii=False, default=str)
        )


@pytest.mark.asyncio
async def test_job_scraping():
    # A job key can expire. Select two current vacancies and validate both.
    listings = await indeed.scrape_search("https://www.indeed.com/jobs?q=python&l=Texas", max_results=10)
    jobs = list(dict.fromkeys(item["jobkey"] for item in listings if item.get("jobkey")))[:2]
    assert len(jobs) == 2, "Need two current jobs to verify job details"
    result = await indeed.scrape_jobs(jobs)
    assert len(result) == 2
    for r in result:
        assert r.get("jobTitle") and r.get("description")
        schema = {
            "jobTitle": {"type": "string"},
            "subtitle": {"type": "string"},
            "jobType": {"type": "string"},
            "companyName": {"type": "string"},
            "description": {"type": "string", "minlength": 100},
            "companyImagesModel": {
                "type": "dict",
                "schema": {
                    "logoUrl": {"type": "string", "nullable": True},
                },
            },
            "companyReviewModel": {
                "type": "dict",
                "nullable": True,
                "schema": {
                    "desktopCompanyLink": {"type": "string"},
                    "companyName": {"type": "string"},
                    "ratingsModel": {
                        "type": "dict",
                        "schema": {
                            "count": {"type": "integer"},
                            "rating": {"type": "float"},
                        },
                    },
                },
            },
        }
        validator = Validator(schema, allow_unknown=True)
        if not validator.validate(r):
            raise Exception({"item": r, "errors": validator.errors})
    if os.getenv("SAVE_TEST_RESULTS") == "true":
        result.sort(key=lambda x: x["jobTitle"])
        (Path(__file__).parent / "results/jobs.json").write_text(
            json.dumps(result, indent=2, ensure_ascii=False, default=str)
        )
