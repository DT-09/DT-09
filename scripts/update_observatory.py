#!/usr/bin/env python3
"""Generate a small, source-backed SVG summary of public GitHub portfolio activity."""
from __future__ import annotations

import json
import os
import urllib.request
from datetime import datetime, timedelta, timezone
from html import escape
from pathlib import Path

OWNER = "DT-09"
PROFILE_REPO = "DT-09"
OUTPUT = Path("assets/portfolio-pulse.svg")


def fetch_repositories() -> list[dict]:
    url = f"https://api.github.com/users/{OWNER}/repos?type=owner&sort=updated&per_page=100"
    headers = {
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "dt-09-portfolio-observatory",
    }
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    request = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(request, timeout=20) as response:
        data = json.loads(response.read().decode("utf-8"))
    return [repo for repo in data if not repo.get("private") and not repo.get("fork")]


def render(repositories: list[dict], now: datetime) -> str:
    projects = [r for r in repositories if r.get("name") != PROFILE_REPO]
    cutoff = now - timedelta(days=30)
    recent = []
    for repo in projects:
        updated = datetime.fromisoformat(repo["updated_at"].replace("Z", "+00:00"))
        if updated >= cutoff:
            recent.append((updated, repo))
    recent.sort(reverse=True, key=lambda item: item[0])
    latest = projects[0]["updated_at"] if projects else now.isoformat()
    latest_dt = datetime.fromisoformat(latest.replace("Z", "+00:00"))
    latest_label = latest_dt.strftime("%d %b %Y").upper()
    recent_names = [escape(repo["name"]) for _, repo in recent[:4]]
    if not recent_names:
        recent_names = ["No updates in the last 30 days"]
    rows = "".join(
        f'<text x="44" y="{175 + i * 27}" class="project">{name}</text>'
        f'<text x="656" y="{175 + i * 27}" text-anchor="end" class="tag">RECENT</text>'
        for i, name in enumerate(recent_names)
    )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="900" height="300" viewBox="0 0 900 300" role="img" aria-labelledby="t d">
<title id="t">DT—09 portfolio pulse</title>
<desc id="d">Live public repository metadata. {len(projects)} public projects; {len(recent)} updated in the last 30 days. Last refresh {now.strftime('%Y-%m-%d %H:%M UTC')}.</desc>
<defs><linearGradient id="bg" x2="1" y2="1"><stop stop-color="#0B0E12"/><stop offset="1" stop-color="#171B20"/></linearGradient><linearGradient id="gold"><stop stop-color="#80633C"/><stop offset=".5" stop-color="#D9BC88"/><stop offset="1" stop-color="#80633C"/></linearGradient></defs>
<rect x="1" y="1" width="898" height="298" rx="18" fill="url(#bg)" stroke="#C6A36A" stroke-opacity=".4"/>
<rect x="1" y="1" width="898" height="3" rx="2" fill="url(#gold)"/>
<g font-family="Arial,sans-serif">
<text x="38" y="42" fill="#C6A36A" font-size="11" letter-spacing="3">DT—09 / PORTFOLIO OBSERVATORY</text>
<text x="860" y="42" text-anchor="end" fill="#89919B" font-family="monospace" font-size="10">REFRESHED {now.strftime('%Y-%m-%d %H:%M UTC')}</text>
<path d="M38 58H862" stroke="#E8E5DD" stroke-opacity=".15"/>
<text x="44" y="94" fill="#89919B" font-size="10" letter-spacing="2">PUBLIC PROJECTS</text>
<text x="44" y="143" fill="#E8E5DD" font-family="Georgia,serif" font-size="42">{len(projects):02d}</text>
<text x="280" y="94" fill="#89919B" font-size="10" letter-spacing="2">UPDATED · 30 DAYS</text>
<text x="280" y="143" fill="#E8E5DD" font-family="Georgia,serif" font-size="42">{len(recent):02d}</text>
<text x="570" y="94" fill="#89919B" font-size="10" letter-spacing="2">LATEST REPOSITORY UPDATE</text>
<text x="570" y="143" fill="#E8E5DD" font-family="Georgia,serif" font-size="25">{latest_label}</text>
<path d="M38 158H862" stroke="#E8E5DD" stroke-opacity=".15"/>
<text x="44" y="185" fill="#C6A36A" font-size="10" letter-spacing="2">RECENTLY TOUCHED REPOSITORIES</text>
{rows}
<path d="M38 270H862" stroke="#C6A36A" stroke-opacity=".28"/>
<text x="44" y="287" fill="#89919B" font-family="monospace" font-size="9">SOURCE: GITHUB PUBLIC REPOSITORY METADATA · ACTIVITY IS NOT QUALITY</text>
</g></svg>"""


def main() -> None:
    now = datetime.now(timezone.utc)
    repositories = fetch_repositories()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(render(repositories, now), encoding="utf-8")


if __name__ == "__main__":
    main()
