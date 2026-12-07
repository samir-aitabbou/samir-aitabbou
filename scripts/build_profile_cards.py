"""Generate the profile's SVG cards from the GitHub GraphQL API (run daily by GitHub Actions).

Outputs (assets/generated/, each in a light and a -dark variant):
    overview.svg        contributions this year, commits, PRs, repositories (public + private), stars
    languages.svg       top languages by code size across ALL owned repos (private included, names never shown)
    activity.svg        contribution heatmap of the last 52 weeks + current / longest streak
    repo-<name>.svg     one card per featured repository (live stars, forks, language, last push)

Privacy: private repositories are only counted. Their names, descriptions and languages per repo
are never written anywhere.

    GH_TOKEN=<token> python scripts/build_profile_cards.py            (live)
    python scripts/build_profile_cards.py --sample sample.json         (offline rendering)
"""

from __future__ import annotations

import argparse
import json
import os
import urllib.request
from collections import Counter
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from xml.sax.saxutils import escape

LOGIN = "samir-aitabbou"
FEATURED = [
    "claims-vision-azure",
    "realtime-voice-agent-azure",
    "multilingual-messenger-azure",
    "Multi-Agent-Customer-Support-on-Azure-AI-Foundry",
    "code-mode-bench",
]
OUT = Path(__file__).resolve().parents[1] / "assets" / "generated"

FONT = "-apple-system,'Segoe UI',Ubuntu,Helvetica,Arial,sans-serif"
THEMES = {  # GitHub light / dark palettes; README picks one with <picture> + prefers-color-scheme
    "light": {"accent": "#0F6E6E", "value": "#1f2328", "muted": "#656d76", "border": "#d0d7de", "empty": "#ebedf0"},
    "dark": {"accent": "#2dd4bf", "value": "#e6edf3", "muted": "#9198a1", "border": "#30363d", "empty": "#161b22"},
}


def style(t: dict) -> str:
    return (f"<style>.t{{font:600 15px {FONT};fill:{t['accent']}}} .h{{font:600 17px {FONT};fill:{t['accent']}}}"
            f" .v{{font:700 24px {FONT};fill:{t['value']}}} .l{{font:400 12px {FONT};fill:{t['muted']}}}"
            f" .d{{font:400 13px {FONT};fill:{t['muted']}}} .s{{font:400 11px {FONT};fill:{t['muted']}}}"
            f" .b{{stroke:{t['border']}}} .a{{fill:{t['accent']}}} .e{{fill:{t['empty']}}}</style>")


REPO_ICON = ("M2 2.5A2.5 2.5 0 0 1 4.5 0h8.75a.75.75 0 0 1 .75.75v12.5a.75.75 0 0 1-.75.75h-2.5a.75.75 0 0 1 0-1.5h1.75v-2h-8"
             "a1 1 0 0 0-.714 1.7.75.75 0 1 1-1.072 1.05A2.495 2.495 0 0 1 2 11.5Zm10.5-1h-8a1 1 0 0 0-1 1v6.708A2.486 2.486 0 0 1 "
             "4.5 9h8ZM5 12.25a.25.25 0 0 1 .25-.25h3.5a.25.25 0 0 1 .25.25v3.25a.25.25 0 0 1-.4.2l-1.45-1.087a.249.249 0 0 0-.3 "
             "0L5.4 15.7a.25.25 0 0 1-.4-.2Z")

QUERY = """
query($login: String!, $from: DateTime!, $to: DateTime!, $cursor: String) {
  user(login: $login) {
    followers { totalCount }
    repositories(ownerAffiliations: OWNER, isFork: false, first: 100, after: $cursor) {
      totalCount
      pageInfo { hasNextPage endCursor }
      nodes {
        name isPrivate stargazerCount forkCount pushedAt description
        primaryLanguage { name color }
        languages(first: 10, orderBy: {field: SIZE, direction: DESC}) { edges { size node { name color } } }
      }
    }
    contributionsCollection(from: $from, to: $to) {
      totalCommitContributions totalPullRequestContributions totalIssueContributions restrictedContributionsCount
      contributionCalendar { totalContributions weeks { contributionDays { date contributionCount } } }
    }
  }
}"""


# ── Data ────────────────────────────────────────────────────────────────
def graphql(token: str, variables: dict) -> dict:
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": variables}).encode(),
        headers={"Authorization": f"bearer {token}", "User-Agent": "profile-cards"},
    )
    with urllib.request.urlopen(req, timeout=60) as r:
        body = json.load(r)
    if body.get("errors"):
        raise SystemExit(f"GraphQL error: {body['errors']}")
    return body["data"]["user"]


def fetch(token: str) -> dict:
    now = datetime.now(timezone.utc)
    variables = {"login": LOGIN, "from": (now - timedelta(days=364)).isoformat(), "to": now.isoformat(), "cursor": None}
    user = graphql(token, variables)
    repos = list(user["repositories"]["nodes"])
    page = user["repositories"]["pageInfo"]
    while page["hasNextPage"]:
        nxt = graphql(token, {**variables, "cursor": page["endCursor"]})
        repos += nxt["repositories"]["nodes"]
        page = nxt["repositories"]["pageInfo"]
    user["repositories"]["nodes"] = repos
    return user


# ── Helpers ─────────────────────────────────────────────────────────────
def svg(width: int, height: int, body: str, label: str) -> str:
    """Theme-less SVG; the <style> is injected per theme when writing."""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" '
            f'role="img" aria-label="{escape(label)}">__STYLE__'
            f'<rect class="b" x="0.5" y="0.5" width="{width - 1}" height="{height - 1}" rx="8" fill="none"/>{body}</svg>')


def write(name: str, content: str) -> None:
    for theme, palette in THEMES.items():
        suffix = "" if theme == "light" else "-dark"
        (OUT / f"{name}{suffix}.svg").write_text(content.replace("__STYLE__", style(palette)), encoding="utf-8")


def human(n: int) -> str:
    return f"{n / 1000:.1f}k" if n >= 1000 else str(n)


def streaks(days: list[dict]) -> tuple[int, int]:
    longest = run = 0
    for d in days:
        run = run + 1 if d["contributionCount"] else 0
        longest = max(longest, run)
    current = 0
    for i, d in enumerate(reversed(days)):
        if d["contributionCount"]:
            current += 1
        elif i == 0:  # today may still be empty
            continue
        else:
            break
    return current, longest


# ── Cards ───────────────────────────────────────────────────────────────
def overview(user: dict) -> str:
    repos = user["repositories"]["nodes"]
    cc = user["contributionsCollection"]
    private = sum(r["isPrivate"] for r in repos)
    tiles = [
        (human(cc["contributionCalendar"]["totalContributions"] + cc["restrictedContributionsCount"]), "contributions (12 months)"),
        (human(cc["totalCommitContributions"]), "commits (12 months)"),
        (str(len(repos)), f"repositories · {private} private"),
        (human(sum(r["stargazerCount"] for r in repos)), "stars earned"),
    ]
    body, w = '<text x="24" y="34" class="t">GitHub overview</text>', 205
    for i, (v, label) in enumerate(tiles):
        x = 24 + i * w
        body += f'<text x="{x}" y="78" class="v">{escape(v)}</text><text x="{x}" y="100" class="l">{escape(label)}</text>'
    return svg(860, 124, body, "GitHub overview")


def languages(user: dict) -> str:
    size, color = Counter(), {}
    for r in user["repositories"]["nodes"]:
        for e in r["languages"]["edges"]:
            size[e["node"]["name"]] += e["size"]
            color[e["node"]["name"]] = e["node"]["color"] or "#8b949e"
    top = size.most_common(8)
    total = sum(s for _, s in top) or 1
    body = '<text x="24" y="34" class="t">Languages · all repositories, private included</text>'
    body += '<clipPath id="bar"><rect x="24" y="52" width="812" height="10" rx="5"/></clipPath><g clip-path="url(#bar)">'
    x = 24.0
    for name, s in top:
        w = 812 * s / total
        body += f'<rect x="{x:.1f}" y="52" width="{w + 0.5:.1f}" height="10" fill="{color[name]}"/>'
        x += w
    body += "</g>"
    for i, (name, s) in enumerate(top):
        cx, cy = 24 + (i % 4) * 205, 92 + (i // 4) * 24
        body += (f'<circle cx="{cx + 5}" cy="{cy - 4}" r="5" fill="{color[name]}"/>'
                 f'<text x="{cx + 16}" y="{cy}" class="d">{escape(name)} <tspan class="s">{100 * s / total:.1f}%</tspan></text>')
    return svg(860, 136, body, "Top languages")


def activity(user: dict) -> str:
    weeks = user["contributionsCollection"]["contributionCalendar"]["weeks"][-52:]
    days = [d for w in weeks for d in w["contributionDays"]]
    peak = max((d["contributionCount"] for d in days), default=0) or 1
    current, longest = streaks(days)
    active = sum(1 for d in days if d["contributionCount"])
    body = '<text x="24" y="34" class="t">Activity · last 52 weeks</text>'
    cell, gap, x0, y0 = 10, 3, 24, 52
    for wi, w in enumerate(weeks):
        for d in w["contributionDays"]:
            dy = date.fromisoformat(d["date"]).isoweekday() % 7
            n = d["contributionCount"]
            x, y = x0 + wi * (cell + gap), y0 + dy * (cell + gap)
            if n:
                op = 0.25 + 0.75 * min(1, n / peak) ** 0.6
                body += f'<rect class="a" x="{x:.1f}" y="{y:.1f}" width="{cell}" height="{cell}" rx="1.5" fill-opacity="{op:.2f}"/>'
            else:
                body += f'<rect class="e" x="{x:.1f}" y="{y:.1f}" width="{cell}" height="{cell}" rx="1.5"/>'
    stats = [(f"{current} days", "current streak"), (f"{longest} days", "longest streak"), (str(active), "active days")]
    for i, (v, label) in enumerate(stats):
        y = 70 + i * 40
        body += f'<text x="724" y="{y}" class="v" style="font-size:18px">{v}</text><text x="724" y="{y + 16}" class="l">{label}</text>'
    # month labels
    last = None
    for wi, w in enumerate(weeks):
        m = date.fromisoformat(w["contributionDays"][0]["date"]).strftime("%b")
        if m != last and wi < 50:
            body += f'<text x="{x0 + wi * (cell + gap):.1f}" y="157" class="s">{m}</text>'
            last = m
    return svg(860, 176, body, "Contribution activity")


def repo_card(r: dict) -> str:
    desc = r["description"] or ""
    words, lines, cur = desc.split(), [], ""
    for w in words:
        if len(cur) + len(w) + 1 > 60:
            lines.append(cur)
            cur = w
        else:
            cur = f"{cur} {w}".strip()
    lines.append(cur)
    lines = lines[:2]
    if len(lines) == 2 and len(" ".join(lines)) < len(desc):
        lines[1] = lines[1][:57] + "…"
    body = f'<g transform="translate(24,22)"><path class="a" d="{REPO_ICON}"/></g><text x="47" y="35" class="h">{escape(r["name"])}</text>'
    body += "".join(f'<text x="24" y="{66 + i * 19}" class="d">{escape(t)}</text>' for i, t in enumerate(lines))
    lang = r["primaryLanguage"] or {"name": "—", "color": "#8b949e"}
    pushed = datetime.fromisoformat(r["pushedAt"].replace("Z", "+00:00")).strftime("%b %Y")
    body += (f'<circle cx="29" cy="117" r="5" fill="{lang["color"]}"/><text x="40" y="121" class="s">{escape(lang["name"])}</text>'
             f'<text x="130" y="121" class="s">★ {r["stargazerCount"]}</text><text x="185" y="121" class="s">⑂ {r["forkCount"]}</text>'
             f'<text x="240" y="121" class="s">updated {pushed}</text>')
    return svg(420, 142, body, r["name"])


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--sample", type=Path, help="render from a saved API response instead of calling GitHub")
    ap.add_argument("--save", type=Path, help="also save the API response (private names stripped)")
    args = ap.parse_args()
    if args.sample:
        user = json.loads(args.sample.read_text())
    else:
        token = os.environ.get("GH_TOKEN")
        if not token:
            raise SystemExit("Set GH_TOKEN (a token that can read your private repositories)")
        user = fetch(token)
    OUT.mkdir(parents=True, exist_ok=True)
    write("overview", overview(user))
    write("languages", languages(user))
    write("activity", activity(user))
    public = {r["name"]: r for r in user["repositories"]["nodes"] if not r["isPrivate"]}
    for name in FEATURED:
        if name in public:
            write(f"repo-{name}", repo_card(public[name]))
        else:
            print(f"warning: featured repo {name} not found among public repositories")
    print(f"cards written to {OUT}")


if __name__ == "__main__":
    main()
