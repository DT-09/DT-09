#!/usr/bin/env python3
"""Render the public GitHub contribution calendar as a small isometric terrain map."""
import json
import os
import urllib.request
from datetime import date

USER = os.environ.get("GITHUB_USER", "DT-09")
TOKEN = os.environ["GITHUB_TOKEN"]
QUERY = """query($login:String!){user(login:$login){contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{date contributionCount}}}}}}"""
payload = json.dumps({"query": QUERY, "variables": {"login": USER}}).encode()
request = urllib.request.Request(
    "https://api.github.com/graphql", data=payload,
    headers={"Authorization": f"bearer {TOKEN}", "Content-Type": "application/json",
             "User-Agent": "DT-09-profile-topography"}
)
with urllib.request.urlopen(request, timeout=30) as response:
    data = json.load(response)
if data.get("errors") or not data.get("data", {}).get("user"):
    raise SystemExit(f"GitHub contribution query failed: {data.get('errors', 'user unavailable')}")
calendar = data["data"]["user"]["contributionsCollection"]["contributionCalendar"]
weeks = calendar["weeks"]
days = [day for week in weeks for day in week["contributionDays"]]
max_count = max((d["contributionCount"] for d in days), default=0)

# Isometric cell: two top faces and a front face. Height is deliberately capped.
colors = ["#202b37", "#405365", "#66829a", "#b18a5b", "#e5c58e"]
def level(n):
    if n <= 0: return 0
    if n == 1: return 1
    if n <= 3: return 2
    if n <= 6: return 3
    return 4

cell_w, cell_h, depth = 13, 7, 4
origin_x, origin_y = 78, 95
svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="250" viewBox="0 0 1120 250" role="img" aria-labelledby="title desc">',
       '<title id="title">GitHub contribution topography</title>',
       '<desc id="desc">An isometric terrain map generated from the public contribution calendar for DT-09.</desc>',
       '<rect width="1120" height="250" rx="16" fill="#101722" stroke="#303a47"/>',
       '<text x="40" y="40" fill="#e8edf2" font-family="Georgia,serif" font-size="23">A year, in small increments.</text>',
       f'<text x="40" y="65" fill="#91a0ae" font-family="ui-monospace,monospace" font-size="10" letter-spacing="1.5">{calendar["totalContributions"]} CONTRIBUTIONS · PUBLIC GITHUB ACTIVITY · {date.today().year}</text>']
# Calendar order is chronological; project each day into a 3D block.
for wi, week in enumerate(weeks):
    for di, day in enumerate(week["contributionDays"]):
        n = day["contributionCount"]
        x = origin_x + wi * (cell_w + 4)
        y = origin_y + di * 13
        h = 3 + level(n) * 3
        c = colors[level(n)]
        # Three faces, with no external image or generated filler.
        top = f"{x},{y-h} {x+cell_w/2},{y-h-depth} {x+cell_w},{y-h} {x+cell_w/2},{y-h+depth}"
        left = f"{x},{y-h} {x+cell_w/2},{y-h+depth} {x+cell_w/2},{y+depth} {x},{y}"
        right = f"{x+cell_w/2},{y-h+depth} {x+cell_w},{y-h} {x+cell_w},{y} {x+cell_w/2},{y+depth}"
        svg.append(f'<polygon points="{left}" fill="{c}" opacity=".68"/>')
        svg.append(f'<polygon points="{right}" fill="{c}" opacity=".9"/>')
        svg.append(f'<polygon points="{top}" fill="{c}" stroke="#101722" stroke-width=".6"/>')
svg += ['<text x="40" y="222" fill="#91a0ae" font-family="ui-monospace,monospace" font-size="10">QUIET DAYS ARE PART OF THE RECORD.</text>',
        '<g font-family="ui-monospace,monospace" font-size="9" fill="#91a0ae"><text x="910" y="220">LESS</text><text x="1060" y="220">MORE</text></g>']
for i, c in enumerate(colors):
    svg.append(f'<rect x="{955+i*20}" y="211" width="13" height="8" rx="1" fill="{c}"/>')
svg.append("</svg>")
os.makedirs("assets", exist_ok=True)
with open("assets/contribution-topography.svg", "w", encoding="utf-8") as out:
    out.write("\n".join(svg) + "\n")
