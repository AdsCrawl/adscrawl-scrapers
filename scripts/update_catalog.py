"""Publish the same site list and dated suite outcomes in both READMEs and llms.txt."""
from __future__ import annotations

import argparse
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "docs/catalog.json"
REPORTS = ROOT / "docs/live-verification"
START = "<!-- CATALOG:START -->"
END = "<!-- CATALOG:END -->"
# Display order, localized labels and badge colors on both GitHub themes.
STATES = {
    "passed": ("Passed", "通过", "#d6fae9", "#056044"),
    "partial": ("Partial", "部分通过", "#fff1c7", "#874700"),
    "blocked": ("CDP blocked", "CDP 受阻", "#ede9fe", "#5b21b6"),
    "incomplete": ("Incomplete", "未完成", "#e0ecff", "#254fa0"),
    "skipped_by_user": ("Skipped", "跳过", "#e9e7ff", "#544399"),
    "failed": ("Failed", "未通过", "#ffe4e6", "#a2203d"),
    "untested": ("Untested", "未测试", "#eceff5", "#47546a"),
}


def load_sites():
    sites = json.loads(CATALOG.read_text(encoding="utf-8"))
    names = {s["directory"] for s in sites}
    folders = {p.name for p in ROOT.glob("*-scraper") if p.is_dir()}
    if len(names) != len(sites) or names != folders:
        raise ValueError(f"Duplicate or missing catalog directories: {sorted(names ^ folders)}")
    latest = {}
    for path in sorted(REPORTS.glob("????-??-??.json")):
        report = json.loads(path.read_text(encoding="utf-8"))
        if report.get("kind") == "targeted":
            continue  # An individual test does not supersede a site suite.
        evidence = path.with_suffix(".md")
        if report["date"] != path.stem or not evidence.is_file():
            raise ValueError(f"Check report date and evidence for {path.name}")
        for row in report["sites"]:
            latest[row["site"]] = row["status"], evidence.relative_to(ROOT).as_posix()
    automated = REPORTS / "latest.json"
    daily = json.loads(automated.read_text(encoding="utf-8")) if automated.exists() else {}
    if daily and not automated.with_suffix(".md").is_file():
        raise ValueError("Missing Actions evidence")
    for site in sites:
        folder = site["directory"]
        site.pop("live_date", None)
        site.pop("live_passed", None)
        site.pop("live_total", None)
        if folder in daily:
            row = daily[folder]
            previous = Path(latest[folder][1]).stem if folder in latest else ""
            if row["date"] >= previous:
                latest[folder] = row["status"], f"docs/live-verification/latest.md#{folder}"
                site.update(live_date=row["date"], live_total=len(row["tests"]),
                            live_passed=sum(test[-1]["code"] == "PASS" for test in row["tests"].values()))
        for file in (site["module"], "run.py", "results"):
            if not (ROOT / folder / file).exists():
                raise FileNotFoundError(f"{folder}/{file}")
        status, link = latest.get(folder, ("untested", None))
        if status not in STATES:
            raise ValueError(f"Unknown status for {folder}: {status}")
        site.update(live_verification=status, live_verification_report=link)
    return sites


def badge(status, zh):
    en, cn, bg, fg = STATES[status]
    text = cn if zh else en
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="100" height="23" role="img" aria-label="{text}">
  <rect width="100" height="23" rx="6" fill="{bg}"/>
  <circle cx="12" cy="11.5" r="3.5" fill="{fg}"/>
  <text x="56" y="16" fill="{fg}" font-family="Arial, sans-serif" font-size="12" font-weight="bold" text-anchor="middle">{text}</text>
</svg>
'''


def table(sites, zh):
    counts = Counter(s["live_verification"] for s in sites)
    summary = " · ".join(
        f"{counts[k]} {v[zh]}" for k, v in STATES.items() if counts[k]
    )
    measured = [s for s in sites if "live_total" in s]
    rows = [f"**{summary}**", ""]
    if measured:
        passed = sum(s["live_passed"] for s in measured)
        total = sum(s["live_total"] for s in measured)
        label = f"最近整站实测共通过 {passed}/{total} 个用例" if zh else f"{passed}/{total} tests passed in the latest site suites"
        report = "逐项报告" if zh else "Test report"
        rows += [f"{label} · [{report}](docs/live-verification/latest.md) · [JSON](docs/live-verification/latest.json)", ""]
    rows += [
        "| 站点 | 采集内容 | 代码 | 整站结果 | 报告日期 |" if zh else
        "| Site | Data | Code | Site suite | Report date |",
        "| --- | --- | --- | --- | --- |",
    ]
    order = list(STATES)
    for site in sorted(sites, key=lambda s: (order.index(s["live_verification"]), s["name"].casefold())):
        folder, module = site["directory"], site["module"]
        data = site["data_zh" if zh else "data"]
        status, link = site["live_verification"], site["live_verification_report"]
        image = f"![{STATES[status][zh]}](docs/assets/{status}{'-zh' if zh else ''}.svg)"
        date = f"[{site.get('live_date', Path(link).stem)}]({link})" if link else "—"
        if "live_total" in site:
            image = f"[{image} {site['live_passed']}/{site['live_total']}]({link})"
        code, demo = ("源码", "示例") if zh else ("Source", "Run")
        rows.append(
            f"| [{site['name']}]({folder}/) | [{data}]({folder}/results/) | "
            f"[{code}]({folder}/{module}) · [{demo}]({folder}/run.py) | {image} | {date} |"
        )
    return "\n".join(rows)


def outputs():
    sites = load_sites()
    yield CATALOG, json.dumps(sites, ensure_ascii=False, indent=2) + "\n"
    for zh, filename in ((False, "README.md"), (True, "README.zh-CN.md")):
        for status in STATES:
            path = ROOT / "docs/assets" / f"{status}{'-zh' if zh else ''}.svg"
            yield path, badge(status, zh)
        path = ROOT / filename
        original = path.read_text(encoding="utf-8")
        if original.count(START) != 1 or original.count(END) != 1:
            raise ValueError(f"Expected one pair of catalog markers in {filename}")
        before, rest = original.split(START)
        _, after = rest.split(END)
        yield path, f"{before}{START}\n\n{table(sites, zh)}\n\n{END}{after}"
    path = ROOT / "llms.txt"
    prefix, marker, _ = path.read_text(encoding="utf-8").partition("## Site entry points\n")
    if not marker:
        raise ValueError("Missing llms.txt section heading")
    yield path, prefix + marker + "\n" + "".join(
        f"- {s['directory']}/{s['module']}: {', '.join(s['functions'])}\n" for s in sites
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Fail on stale files without writing them")
    args = parser.parse_args()
    stale = []
    for path, content in outputs():
        if path.is_file() and path.read_text(encoding="utf-8") == content:
            continue
        stale.append(str(path.relative_to(ROOT)))
        if not args.check:
            path.write_text(content, encoding="utf-8")
    if stale and args.check:
        raise SystemExit("Run python scripts/update_catalog.py to refresh " + ", ".join(stale))
    print(f"Catalog synchronized ({len(stale)} files updated)")


if __name__ == "__main__":
    main()
