"""Refresh the live numbers strip (assets/stats-*.svg).

Runs daily from .github/workflows/stats.yml. Pulls public numbers only:
stars on my own repos (forks excluded), npm downloads for every package I
maintain, and the repo I pushed to most recently. If a source is down, the
last good value in assets/stats.json is kept, so the strip never breaks.
"""
import json
import os
import urllib.request
from datetime import datetime, timezone

from svgkit import ASSETS, THEMES, card, document, measure, save, text

USER = "fournarin"
NPM_USER = "fournarin"
CACHE = ASSETS / "stats.json"


def get(url, token=None):
    req = urllib.request.Request(url, headers={"User-Agent": "profile-stats", "Accept": "application/json"})
    if token and "api.github.com" in url:
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.load(r)


def collect(prev):
    data = dict(prev)
    token = os.environ.get("GITHUB_TOKEN")
    try:
        repos = get(f"https://api.github.com/users/{USER}/repos?per_page=100&type=owner", token)
        own = [r for r in repos if not r["fork"] and not r["private"] and r["name"] != USER]
        data["stars"] = sum(r["stargazers_count"] for r in own)
        last = max(own, key=lambda r: r["pushed_at"])
        data["last_repo"], data["last_push"] = last["name"], last["pushed_at"][:10]
    except Exception as e:  # keep the old value
        print("github:", e)
    try:
        found = get(f"https://registry.npmjs.org/-/v1/search?text=maintainer:{NPM_USER}&size=100")
        pkgs = sorted(o["package"]["name"] for o in found["objects"])
        total = 0
        for p in pkgs:  # one request per package: the bulk endpoint returns null for new ones
            try:
                total += get(f"https://api.npmjs.org/downloads/point/last-month/{p}").get("downloads", 0) or 0
            except Exception as e:
                print("npm", p, e)
        data["npm_packages"], data["npm_month"] = pkgs, total
    except Exception as e:
        print("npm:", e)
    data["updated"] = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    return data


def fmt_date(iso):
    return datetime.strptime(iso, "%Y-%m-%d").strftime("%-d %b %Y")


def strip(t, d):
    W, H = 840, 104
    body = [card(W, H, t)]
    blocks = [
        ("★ " + f"{d.get('stars', 0):,}", "STARS ON MY REPOS", t["text"]),
        (f"{d.get('npm_month', 0):,}", "NPM DOWNLOADS · LAST 30 DAYS", t["clay"]),
        (d.get("last_repo", "-"), "LAST PUSH · " + fmt_date(d.get("last_push", d["updated"])).upper(), t["text"]),
    ]
    x = 32
    for i, (big, lab, col) in enumerate(blocks):
        size = 26 if measure(big, "d", 26) < 230 else 20
        body.append(text(x, 52, big, "d", size, col))
        body.append(text(x, 76, lab, "m", 10, t["faint"], extra=' letter-spacing=".8"'))
        x += max(measure(big, "d", size), measure(lab, "m", 10) + len(lab) * .8) + 44
        if i < 2:
            body.append(f'<path d="M{x-20} 30V80" stroke="{t["line"]}" stroke-width="1.5"/>')
    body.append(text(W - 28, 52, "live", "mb", 10, t["teal"], anchor="end"))
    body.append(f'<circle cx="{W-62}" cy="48.5" r="3.5" fill="{t["teal"]}" class="p"/>')
    body.append(text(W - 28, 76, "updated " + fmt_date(d["updated"]), "m", 10, t["faint"], anchor="end"))
    style = "@keyframes p{0%,100%{opacity:1}50%{opacity:.25}}.p{animation:p 2s ease-in-out infinite}"
    title = f"{d.get('stars', 0)} stars, {d.get('npm_month', 0)} npm downloads in the last 30 days"
    return document(W, H, "".join(body), style, title)


def main():
    prev = json.loads(CACHE.read_text()) if CACHE.exists() else {}
    d = prev if os.environ.get("STATS_OFFLINE") else collect(prev)
    CACHE.write_text(json.dumps(d, indent=2) + "\n")
    for mode, t in THEMES.items():
        save(f"stats-{mode}.svg", strip(t, d))
    print(json.dumps(d))


if __name__ == "__main__":
    main()
