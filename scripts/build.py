#!/usr/bin/env python3
"""Rebuild the profile stats cards and README from live GitHub data.

Runs in the "Refresh profile" GitHub Action. Reads README.template.md and
writes README.md.
"""
import datetime as dt
import json
import os
import sys
import time
import urllib.parse
import urllib.request
from collections import Counter
from pathlib import Path

USER = "Ayham970"
ROOT = Path(__file__).resolve().parent.parent
API = "https://api.github.com/search/issues"



def search(query, page=1, per_page=100):
    params = urllib.parse.urlencode(
        {"q": query, "per_page": per_page, "page": page, "sort": "created", "order": "desc"}
    )
    req = urllib.request.Request(f"{API}?{params}")
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("User-Agent", "profile-readme-builder")
    token = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    for attempt in range(4):
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.load(r)
        except Exception as e:  # rate limit or network hiccup
            if attempt == 3:
                raise
            print(f"retrying after error: {e}", file=sys.stderr)
            time.sleep(15 * (attempt + 1))


def all_items(query):
    first = search(query)
    items = list(first["items"])
    total = first["total_count"]
    page = 2
    while len(items) < min(total, 1000):
        time.sleep(2)
        batch = search(query, page)["items"]
        if not batch:
            break
        items += batch
        page += 1
    return total, items


def repo_of(item):
    return item["repository_url"].split("/repos/", 1)[1]



def project_table(counts, n=8):
    rows = []
    for repo, c in counts.most_common(n):
        q = urllib.parse.quote(f"author:{USER} type:pr is:merged repo:{repo}")
        rows.append(f"| [{repo}](https://github.com/{repo}) | [{c}](https://github.com/search?q={q}&type=pullrequests) |")
    rest = sum(counts.values()) - sum(c for _, c in counts.most_common(n))
    if rest:
        rows.append(f"| {len(counts) - n} other projects | {rest} |")
    return "| Project | Merged |\n| --- | ---: |\n" + "\n".join(rows)


def recent_md(items, n=6):
    merged = sorted(items, key=lambda i: i.get("closed_at") or "", reverse=True)[:n]
    lines = []
    for it in merged:
        repo = repo_of(it)
        title = it["title"].replace("|", "\\|").replace("[", "\\[").replace("]", "\\]").replace("<", "&lt;").replace(">", "&gt;")
        if len(title) > 90:
            title = title[:87].rstrip() + "..."
        day = (it.get("closed_at") or "")[:10]
        lines.append(f"| {day} | {repo} | [{title}]({it['html_url']}) |")
    return "| Date | Project | Pull request |\n| --- | --- | --- |\n" + "\n".join(lines)


def main():
    merged_q = f"author:{USER} type:pr is:merged -user:{USER}"
    open_q = f"author:{USER} type:pr is:open -user:{USER}"
    merged_total, items = all_items(merged_q)
    time.sleep(2)
    open_total = search(open_q, per_page=1)["total_count"]
    counts = Counter(repo_of(i) for i in items)
    updated = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")


    tpl = (ROOT / "README.template.md").read_text(encoding="utf-8")
    readme = (
        tpl.replace("{{MERGED}}", str(merged_total))
        .replace("{{OPEN}}", str(open_total))
        .replace("{{PROJECTS}}", str(len(counts)))
        .replace("{{PROJECT_TABLE}}", project_table(counts))
        .replace("{{RECENT}}", recent_md(items))
        .replace("{{UPDATED}}", updated)
    )
    (ROOT / "README.md").write_text(readme, encoding="utf-8")
    print(f"merged={merged_total} open={open_total} projects={len(counts)}")


if __name__ == "__main__":
    main()
