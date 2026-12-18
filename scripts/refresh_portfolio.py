#!/usr/bin/env python3
"""Refresh the curated project index from GitHub's public repository metadata.

Project descriptions and research claims remain curated in portfolio.json.
Only factual repository metadata (stars and last push) is fetched automatically.
"""
from __future__ import annotations
import json, os, urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
README = ROOT / "README.md"
MANIFEST = ROOT / "portfolio.json"
START = "<!-- PORTFOLIO:START -->"
END = "<!-- PORTFOLIO:END -->"
API = "https://api.github.com/repos/DT-09/"

def github_repo(name: str) -> dict:
    req = urllib.request.Request(API + name, headers={
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        **({"Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}"} if os.environ.get("GITHUB_TOKEN") else {})
    })
    with urllib.request.urlopen(req, timeout=20) as response:
        data = json.load(response)
    return {
        "url": data["html_url"],
        "stars": data["stargazers_count"],
        "pushed": data.get("pushed_at"),
        "default_branch": data.get("default_branch", "main")
    }

def date_label(value: str | None) -> str:
    if not value:
        return "No public push date"
    try:
        dt = datetime.fromisoformat(value.replace("Z", "+00:00"))
        return dt.astimezone(timezone.utc).strftime("%Y-%m-%d UTC")
    except ValueError:
        return "Date unavailable"

def card(item: dict, metadata: dict) -> str:
    return (
        f'<td width="50%" valign="top">\n'
        f'  <h3><a href="{metadata["url"]}">{item["title"]}</a></h3>\n'
        f'  <sub>{item["field"]} · {item["stage"]}</sub>\n'
        f'  <p><strong>Question</strong><br>{item["question"]}</p>\n'
        f'  <p><strong>Technical contribution</strong><br>{item["contribution"]}</p>\n'
        f'  <sub>{metadata["stars"]} stars · last push {date_label(metadata["pushed"])}</sub>\n'
        f'</td>'
    )

def main() -> None:
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    sections = []
    for heading, key in (("Selected systems", "featured"), ("Applied engineering", "applied")):
        items = manifest[key]
        sections.append(f"### {heading}\n")
        sections.append('<table>\n')
        for i in range(0, len(items), 2):
            pair = items[i:i+2]
            sections.append("<tr>" + "".join(card(item, github_repo(item["repo"])) for item in pair))
            if len(pair) == 1:
                sections.append('<td width="50%"></td>')
            sections.append("</tr>\n")
        sections.append("</table>\n")
    generated = "\n".join(sections).strip()
    text = README.read_text(encoding="utf-8")
    if START not in text or END not in text:
        raise SystemExit("README portfolio markers are missing; refusing to overwrite.")
    before, remainder = text.split(START, 1)
    _, after = remainder.split(END, 1)
    updated = before + START + "\n" + generated + "\n" + END + after
    if updated != text:
        README.write_text(updated, encoding="utf-8")
        print("Portfolio index refreshed.")
    else:
        print("Portfolio index is already current.")

if __name__ == "__main__":
    main()
