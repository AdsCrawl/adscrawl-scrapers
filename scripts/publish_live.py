"""Build a public report from narrowly validated live artifacts, without scraping credentials."""
from collections import Counter
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import re

from live_ci import ACCESS_REASONS, CODES, ROOT, discover, selection

REPORTS = ROOT / "docs/live-verification"
REPO = "https://github.com/AdsCrawl/adscrawl-scrapers"


def validate(attempts):
    if not isinstance(attempts, list) or not 1 <= len(attempts) <= 3:
        raise ValueError("Invalid attempt count")
    rows = []
    for item in attempts:
        code = item["code"]
        location = item["location"]
        if code not in CODES or (location is not None and not re.fullmatch(r"[\w-]+\.py:\d{1,6}", location)):
            raise ValueError("Invalid test result")
        row = {"code": code, "location": location}
        if item.get("reason") in ACCESS_REASONS and code in {"TARGET_BLOCKED", "TARGET_RATE_LIMIT"}:
            row["reason"] = item["reason"]
        rows.append(row)
    return rows


def outcome(cases):
    totals = Counter(row[-1]["code"] for row in cases.values())
    if totals["NO_RESULT"] or totals["COLLECTION"] or totals["SKIP"]:
        return "incomplete"
    if totals["PASS"] == len(cases):
        return "passed"
    if totals["PASS"]:
        return "partial"
    if totals["CDP_UNAVAILABLE"] == len(cases):
        return "blocked"
    return "failed"


def render(rows):
    counts = Counter(row["status"] for row in rows.values())
    checks = Counter(attempts[-1]["code"] for row in rows.values() for attempts in row["tests"].values())
    lines = ["# Live scraper checks", "",
             f"**{checks['PASS']}/{sum(checks.values())} tests passed** across {len(rows)} site suites.", "",
             "Each site shows its most recent full suite. Dates are UTC. DHL is excluded. "
             "The last attempt determines each test result. CDP_UNAVAILABLE means a required "
             "temporary browser session could not be created. NO_RESULT means no result was recorded.", "",
             " · ".join(f"{v} {k}" for k, v in sorted(counts.items())), "",
             "## Results by final attempt", "",
             "| Result | Tests |", "| --- | ---: |",
             *[f"| `{code}` | {total} |" for code, total in checks.most_common()], "",
             "`TARGET_BLOCKED` indicates a site refusal or verification page. "
             "`TARGET_RATE_LIMIT` records a target HTTP 429. Older reports use `RATE_LIMIT` "
             "for both API and target throttling. A successful CDP probe only confirms browser availability.", ""]
    for site, row in sorted(rows.items()):
        link = f"{REPO}/actions/runs/{row['run_id']}"
        if row.get("job_id"):
            link += f"/job/{row['job_id']}"
        lines += [f"## {site}", "",
                  f"{row['date']} · **{row['status']}** · CDP {row['cdp']} · "
                  f"[Actions log]({link}) · [Source]({REPO}/tree/{row['sha']}/{site})",
                  "", "| Test | Attempts in order |", "| --- | --- |"]
        for name, attempts in row["tests"].items():
            parts = []
            for item in attempts:
                value = f"`{item['code']}`"
                if item.get("reason"):
                    value += f" ({item['reason']})"
                if item["location"]:
                    filename, line = item["location"].split(":")
                    value = f"[{value}]({REPO}/blob/{row['sha']}/{site}/{filename}#L{line})"
                parts.append(value)
            lines.append(f"| `{name}` | {' → '.join(parts)} |")
        lines.append("")
    return "\n".join(lines)


def main():
    now = datetime.now(timezone.utc).date().isoformat()
    latest = REPORTS / "latest.json"
    rows = json.loads(latest.read_text()) if latest.exists() else {}
    suites = discover()
    folder = Path(os.environ["RESULTS"])
    jobs = {}
    for line in (folder / "jobs.tsv").read_text().splitlines():
        name, job = line.split("\t")
        jobs[name] = int(job)
    totals = Counter()
    reruns = 0
    details = []
    changed = False
    for site, suite in selection().items():
        path = folder / f"{site}.json"
        raw = json.loads(path.read_text()) if path.is_file() else {}
        cases = {test: validate(raw[test]) if test in raw else [{"code": "NO_RESULT", "location": None}]
                 for test in suite}
        counts = Counter(values[-1]["code"] for values in cases.values())
        totals.update(counts)
        reruns += sum(len(values) - 1 for values in cases.values())
        status = outcome(cases)
        details.append(f"| {site} | {status} | {counts['PASS']}/{len(cases)} | {counts['CDP_UNAVAILABLE']} |")
        if suite == suites[site] and not os.getenv("TESTS", "").strip():
            rows[site] = dict(date=now, run_id=int(os.environ["GITHUB_RUN_ID"]), job_id=jobs.get(site),
                              sha=os.environ["GITHUB_SHA"], cdp=os.environ["ADSCRAWL_CDP_STATUS"],
                              status=status, tests=cases)
            changed = True
    with open(os.environ["GITHUB_STEP_SUMMARY"], "a") as output:
        print(f"## {totals['PASS']}/{sum(totals.values())} live checks passed · {reruns} retries\n", file=output)
        print(" · ".join(f"{v} {k}" for k, v in sorted(totals.items())), file=output)
        print("\n| Site | Outcome | Passed | CDP blocked |\n| --- | --- | --- | --- |", *details,
              sep="\n", file=output)
    if changed:
        if totals["NO_RESULT"] == sum(totals.values()):
            raise SystemExit("No results available. Keeping previous report.")
        rows = {site: row for site, row in sorted(rows.items()) if site in suites}
        latest.write_text(json.dumps(rows, indent=2) + "\n")
        (REPORTS / "latest.md").write_text(render(rows))
    else:
        print("Targeted tests leave full-suite results unchanged.")


if __name__ == "__main__":
    main()
