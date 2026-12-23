#!/usr/bin/env python3
"""Rebuild the profile stats cards and README from live GitHub data.

Runs in the "Refresh profile" GitHub Action. Reads README.template.md and
writes README.md plus assets/stats.svg and assets/projects.svg.
"""
import datetime as dt
import html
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

# Short, friendly labels for the bar chart
LABELS = {
    "projectdiscovery/nuclei-templates": "nuclei-templates",
    "projectdiscovery/nuclei": "nuclei",
    "SchemaStore/schemastore": "SchemaStore",
    "enthec/webappanalyzer": "webappanalyzer",
    "devicons/devicon": "devicon",
    "microsoft/winget-pkgs": "winget-pkgs",
    "OWASP/wstg": "OWASP WSTG",
    "OWASP/CheatSheetSeries": "OWASP Cheat Sheets",
    "github/advisory-database": "GitHub Advisory DB",
    "endoflife-date/endoflife.date": "endoflife.date",
    "python/typeshed": "typeshed",
    "vscode-icons/vscode-icons": "vscode-icons",
    "ScoopInstaller/Extras": "Scoop Extras",
    "ScoopInstaller/Main": "Scoop Main",
    "rustsec/advisory-db": "RustSec",
}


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


def esc(s):
    return html.escape(s, quote=True)


FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,'SF Mono',Menlo,Consolas,monospace"


def stats_svg(merged, open_, projects, updated):
    tiles = [
        (str(merged), "MERGED UPSTREAM", "#39d353", "#0f5323"),
        (str(open_), "IN REVIEW", "#58a6ff", "#0b3a6e"),
        (str(projects), "PROJECTS", "#d2a8ff", "#4c2889"),
    ]
    w, h = 1000, 210
    tw, gap, x0 = 300, 25, 25
    parts = []
    for i, (num, label, color, dark) in enumerate(tiles):
        x = x0 + i * (tw + gap)
        d = 0.15 * i
        parts.append(f"""
  <g class="tile" style="animation-delay:{d:.2f}s">
    <rect x="{x}" y="22" width="{tw}" height="150" rx="16" fill="url(#tile)" stroke="{dark}" stroke-width="1.5"/>
    <rect x="{x}" y="22" width="{tw}" height="4" rx="2" fill="{color}"/>
    <circle cx="{x + tw - 34}" cy="58" r="9" fill="{color}" opacity=".9"><animate attributeName="opacity" values=".9;.25;.9" dur="2.4s" begin="{d:.2f}s" repeatCount="indefinite"/></circle>
    <text x="{x + 26}" y="118" font-family="{FONT}" font-size="64" font-weight="800" fill="{color}">{esc(num)}</text>
    <text x="{x + 28}" y="150" font-family="{MONO}" font-size="15" letter-spacing="2" fill="#8b949e">{esc(label)}</text>
  </g>""")
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{merged} pull requests merged upstream, {open_} in review, {projects} projects">
  <style>
    .tile {{ opacity:0; animation: rise .7s cubic-bezier(.2,.8,.2,1) forwards; }}
    @keyframes rise {{ from {{ opacity:0; transform: translateY(14px); }} to {{ opacity:1; transform: translateY(0); }} }}
  </style>
  <defs>
    <linearGradient id="tile" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#161b22"/><stop offset="1" stop-color="#0d1117"/>
    </linearGradient>
  </defs>
  {''.join(parts)}
  <text x="{w - 28}" y="198" text-anchor="end" font-family="{MONO}" font-size="12" fill="#6e7681">auto-updated {esc(updated)}</text>
</svg>
"""


def projects_svg(counts):
    top = counts.most_common(10)
    rows = len(top)
    w = 1000
    row_h = 38
    h = 70 + rows * row_h
    maxv = max(v for _, v in top) if top else 1
    label_w = 230
    bar_max = w - label_w - 110
    palette = ["#39d353", "#2ea8c9", "#58a6ff", "#7c8cff", "#a371f7",
               "#d2a8ff", "#f778ba", "#ff9f43", "#f2cc60", "#7ee787"]
    out = []
    for i, (repo, v) in enumerate(top):
        y = 56 + i * row_h
        bw = max(8, int(bar_max * v / maxv))
        c = palette[i % len(palette)]
        name = LABELS.get(repo, repo.split("/")[1])
        d = 0.08 * i
        out.append(f"""
  <text x="{label_w - 14}" y="{y + 19}" text-anchor="end" font-family="{FONT}" font-size="16" fill="#c9d1d9">{esc(name)}</text>
  <rect x="{label_w}" y="{y + 4}" width="{bar_max}" height="22" rx="11" fill="#161b22"/>
  <rect class="bar" style="animation-delay:{d:.2f}s" x="{label_w}" y="{y + 4}" width="{bw}" height="22" rx="11" fill="{c}"/>
  <text class="num" style="animation-delay:{d + .5:.2f}s" x="{label_w + bw + 12}" y="{y + 21}" font-family="{MONO}" font-size="16" font-weight="700" fill="{c}">{v}</text>""")
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Merged pull requests per project">
  <style>
    .bar {{ transform-box: fill-box; transform-origin: left center; transform: scaleX(0); animation: grow 1.1s cubic-bezier(.2,.8,.2,1) forwards; }}
    .num {{ opacity:0; animation: fade .5s ease forwards; }}
    @keyframes grow {{ to {{ transform: scaleX(1); }} }}
    @keyframes fade {{ to {{ opacity:1; }} }}
  </style>
  <rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="18" fill="#0d1117" stroke="#30363d"/>
  <text x="28" y="36" font-family="{MONO}" font-size="14" letter-spacing="2" fill="#8b949e">MERGED PULL REQUESTS BY PROJECT</text>
  {''.join(out)}
</svg>
"""


def recent_md(items, n=6):
    merged = sorted(items, key=lambda i: i.get("closed_at") or "", reverse=True)[:n]
    lines = []
    for it in merged:
        repo = repo_of(it)
        title = it["title"].replace("|", "\\|").replace("[", "\\[").replace("]", "\\]").replace("<", "&lt;").replace(">", "&gt;")
        if len(title) > 90:
            title = title[:87].rstrip() + "..."
        day = (it.get("closed_at") or "")[:10]
        lines.append(f"| `{day}` | **{LABELS.get(repo, repo)}** | [{title}]({it['html_url']}) |")
    return "| Merged | Project | Pull request |\n| --- | --- | --- |\n" + "\n".join(lines)


def main():
    merged_q = f"author:{USER} type:pr is:merged -user:{USER}"
    open_q = f"author:{USER} type:pr is:open -user:{USER}"
    merged_total, items = all_items(merged_q)
    time.sleep(2)
    open_total = search(open_q, per_page=1)["total_count"]
    counts = Counter(repo_of(i) for i in items)
    updated = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")

    assets = ROOT / "assets"
    assets.mkdir(exist_ok=True)
    (assets / "stats.svg").write_text(stats_svg(merged_total, open_total, len(counts), updated), encoding="utf-8")
    (assets / "projects.svg").write_text(projects_svg(counts), encoding="utf-8")

    tpl = (ROOT / "README.template.md").read_text(encoding="utf-8")
    readme = (
        tpl.replace("{{MERGED}}", str(merged_total))
        .replace("{{OPEN}}", str(open_total))
        .replace("{{PROJECTS}}", str(len(counts)))
        .replace("{{RECENT}}", recent_md(items))
        .replace("{{UPDATED}}", updated)
    )
    (ROOT / "README.md").write_text(readme, encoding="utf-8")
    print(f"merged={merged_total} open={open_total} projects={len(counts)}")


if __name__ == "__main__":
    main()
