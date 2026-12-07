#!/usr/bin/env python3
"""Self-hosted GitHub stats cards in the profile theme (no third-party image services).

Run by .github/workflows/profile.yml:
    python3 tools/stats.py --user khairul1036 --out dist
Needs GITHUB_TOKEN (or a personal token) in the environment.
For a local preview with fake numbers:  python3 tools/stats.py --mock --out preview
"""
import argparse
import datetime as dt
import json
import os
import random
import sys
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import (ACC, ACC_D, ACC_L, BG, DIM, LINE, LINE2, MUTED, PANEL, TEXT, WHITE, doc, measure, panel, save,
                 smooth_path, text)

EASE = ".65 0 .35 1"
API = "https://api.github.com/graphql"


# ------------------------------------------------------------------ fetching
def gql(query, variables, token):
    req = urllib.request.Request(API, data=json.dumps({"query": query, "variables": variables}).encode(),
                                 headers={"Authorization": f"bearer {token}", "Content-Type": "application/json",
                                          "User-Agent": "khairul1036-profile-stats"})
    with urllib.request.urlopen(req, timeout=60) as r:
        data = json.load(r)
    if data.get("errors"):
        raise RuntimeError(json.dumps(data["errors"])[:600])
    return data["data"]


Q_USER = """
query($login: String!) {
  user(login: $login) {
    createdAt
    followers { totalCount }
    pullRequests { totalCount }
    issues { totalCount }
    repositories(ownerAffiliations: OWNER, isFork: false, privacy: PUBLIC, first: 100,
                 orderBy: {field: PUSHED_AT, direction: DESC}) {
      totalCount
      nodes {
        stargazerCount
        languages(first: 10, orderBy: {field: SIZE, direction: DESC}) { edges { size node { name } } }
      }
    }
    contributionsCollection { contributionYears }
  }
}"""


def fetch(user, token):
    u = gql(Q_USER, {"login": user}, token)["user"]
    years = sorted(u["contributionsCollection"]["contributionYears"])
    days = {}
    for i in range(0, len(years), 4):  # a few years per request
        chunk = years[i:i + 4]
        parts = []
        for y in chunk:
            parts.append(f'y{y}: contributionsCollection(from: "{y}-01-01T00:00:00Z", to: "{y}-12-31T23:59:59Z") '
                         '{ contributionCalendar { weeks { contributionDays { date contributionCount } } } }')
        q = "query($login: String!) { user(login: $login) { " + " ".join(parts) + " } }"
        d = gql(q, {"login": user}, token)["user"]
        for y in chunk:
            for w in d[f"y{y}"]["contributionCalendar"]["weeks"]:
                for day in w["contributionDays"]:
                    days[day["date"]] = day["contributionCount"]
    langs = {}
    stars = 0
    for r in u["repositories"]["nodes"]:
        stars += r["stargazerCount"]
        for e in r["languages"]["edges"]:
            langs[e["node"]["name"]] = langs.get(e["node"]["name"], 0) + e["size"]
    return {
        "days": days, "langs": langs, "stars": stars,
        "repos": u["repositories"]["totalCount"], "followers": u["followers"]["totalCount"],
        "prs": u["pullRequests"]["totalCount"], "issues": u["issues"]["totalCount"],
    }


def mock():
    random.seed(7)
    today = dt.date.today()
    start = dt.date(2021, 10, 17)
    days, d = {}, start
    while d <= today:
        p = 0.55 + 0.3 * ((d - start).days / (today - start).days)
        days[d.isoformat()] = random.choice([0, 1, 2, 3, 4, 6, 9]) if random.random() < p else 0
        d += dt.timedelta(days=1)
    for k in range(10):
        days[(today - dt.timedelta(days=k)).isoformat()] = random.randint(1, 8)
    return {"days": days, "langs": {"TypeScript": 5.1e6, "JavaScript": 3.4e6, "Python": 1.1e6, "CSS": 6e5,
                                    "PHP": 3e5, "HTML": 2.5e5, "Shell": 4e4},
            "stars": 48, "repos": 62, "followers": 75, "prs": 131, "issues": 22}


# ------------------------------------------------------------------ analysis
def fmt_day(d):
    return d.strftime("%b %-d")


def analyse(days):
    today = dt.datetime.now(dt.timezone.utc).date()
    seq = sorted((dt.date.fromisoformat(k), v) for k, v in days.items() if dt.date.fromisoformat(k) <= today)
    total = sum(v for _, v in seq)
    first = next((d for d, v in seq if v > 0), None)
    longest, lstart, lend = 0, None, None
    run, rstart = 0, None
    for d, v in seq:
        if v > 0:
            if run == 0:
                rstart = d
            run += 1
            if run > longest:
                longest, lstart, lend = run, rstart, d
        else:
            run = 0
    cmap = dict(seq)
    cur, d = 0, today
    if cmap.get(d, 0) == 0:
        d -= dt.timedelta(days=1)
    cend = d
    while cmap.get(d, 0) > 0:
        cur += 1
        d -= dt.timedelta(days=1)
    cstart = d + dt.timedelta(days=1)
    # last 52 weeks
    weeks = []
    end = today
    for i in range(52):
        we = end - dt.timedelta(days=7 * i)
        ws = we - dt.timedelta(days=6)
        weeks.append((ws, sum(cmap.get(ws + dt.timedelta(days=k), 0) for k in range(7))))
    weeks.reverse()
    year_total = sum(v for _, v in weeks)
    wd = [0] * 7
    for dd, v in seq:
        if (today - dd).days < 365:
            wd[dd.weekday()] += v
    return {
        "total": total, "first": first, "longest": longest, "lrange": (lstart, lend),
        "current": cur, "crange": (cstart, cend) if cur else None, "weeks": weeks, "year_total": year_total,
        "best_week": max(weeks, key=lambda w: w[1]), "busiest_day": ["Mondays", "Tuesdays", "Wednesdays", "Thursdays",
                                                                    "Fridays", "Saturdays", "Sundays"][wd.index(max(wd))],
        "today": today,
    }


# ------------------------------------------------------------------ cards
def stats_card(data, a, out):
    W, H, u = 1200, 330, "gs"
    defs, bg = panel(W, H, u, glow=(0.5, 0.45), glow_op=0.12, grid="dots")
    defs += f'<filter id="{u}-g" x="-200%" y="-200%" width="500%" height="500%"><feGaussianBlur stdDeviation="3"/><feMerge><feMergeNode/><feMergeNode in="SourceGraphic"/></feMerge></filter>'
    b = [bg]
    # A — total
    b.append(text(48, 62, "TOTAL CONTRIBUTIONS", "mono-600", 11, ACC, spacing=2.5))
    b.append(text(42, 170, f"{a['total']:,}", "disp-300", 96, WHITE, spacing=-4))
    since = a["first"].strftime("%b %-d, %Y") if a["first"] else "—"
    b.append(text(48, 206, f"since {since}", "serif-it", 26, ACC_L))
    b.append(text(48, 246, "PUBLIC CONTRIBUTIONS, ALL YEARS", "mono-400", 10, DIM, spacing=1.5))
    b.append(f'<path d="M420 48V282" stroke="{LINE}"/>')
    # B — current streak ring
    cx, cy, r = 600, 150, 78
    circ = 2 * 3.14159 * r
    ratio = min(1, a["current"] / max(1, a["longest"])) if a["longest"] else 0
    ratio = max(ratio, 0.04)
    b.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{LINE2}" stroke-width="5"/>')
    b.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{ACC}" stroke-width="5" stroke-linecap="round" '
             f'stroke-dasharray="{circ*ratio:.1f} {circ:.1f}" transform="rotate(-90 {cx} {cy})"/>')
    b.append(f'<g><animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="360 {cx} {cy}" dur="10s" repeatCount="indefinite"/>'
             f'<circle cx="{cx}" cy="{cy-r-14}" r="3" fill="{ACC_L}" filter="url(#{u}-g)"/></g>')
    b.append(text(cx, cy + 20, str(a["current"]), "disp-600", 58, WHITE, "middle", -2))
    b.append(text(cx, cy + 44, "DAYS", "mono-400", 10, DIM, "middle", 2))
    b.append(text(cx, 272, "CURRENT STREAK", "mono-600", 11, ACC, "middle", 2.5))
    cr = f"{fmt_day(a['crange'][0])} – {fmt_day(a['crange'][1])}" if a["crange"] else "start one today"
    b.append(text(cx, 294, cr, "mono-400", 11, MUTED, "middle"))
    b.append(f'<path d="M780 48V282" stroke="{LINE}"/>')
    # C — grid
    lr = a["lrange"]
    lsub = f"{fmt_day(lr[0])} – {fmt_day(lr[1])}" if lr[0] else ""
    cells = [("LONGEST STREAK", f"{a['longest']}", lsub), ("REPOSITORIES", f"{data['repos']}", "public, owned"),
             ("STARS EARNED", f"{data['stars']}", "across repos"), ("PULL REQUESTS", f"{data['prs']}", "opened")]
    for i, (k, v, s) in enumerate(cells):
        x = 820 + (i % 2) * 180
        y = 64 + (i // 2) * 116
        b.append(text(x, y, k, "mono-400", 10, DIM, spacing=1.8))
        b.append(text(x - 2, y + 50, v, "disp-600", 42, WHITE, spacing=-1.5))
        b.append(text(x, y + 74, s, "mono-400", 10.5, MUTED))
    b.append(f'<path d="M820 170H1152" stroke="{LINE}"/>')
    b.append(text(1152, 312, f"updated {a['today'].isoformat()} · self-hosted, refreshed by GitHub Actions", "mono-400", 10, DIM, "end"))
    save(out, "stats.svg", doc(W, H, f"GitHub stats: {a['total']} total contributions, current streak {a['current']} days, "
                                     f"longest streak {a['longest']} days, {data['repos']} repositories, {data['stars']} stars",
                               "\n".join(b), "", defs))


def activity_card(a, out):
    W, H, u = 1200, 380, "ga"
    defs, bg = panel(W, H, u, glow=(0.5, 1.0), glow_op=0.14)
    defs += f"""<linearGradient id="{u}-area" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{ACC}" stop-opacity=".38"/>
<stop offset="1" stop-color="{ACC}" stop-opacity="0"/></linearGradient>
<filter id="{u}-g" x="-200%" y="-200%" width="500%" height="500%"><feGaussianBlur stdDeviation="4"/><feMerge><feMergeNode/><feMergeNode in="SourceGraphic"/></feMerge></filter>"""
    b = [bg]
    b.append(text(48, 62, "ACTIVITY · LAST 52 WEEKS", "mono-600", 11, ACC, spacing=2.5))
    b.append(text(46, 108, f"{a['year_total']:,}", "disp-600", 44, WHITE, spacing=-1.5))
    b.append(text(52 + measure(f"{a['year_total']:,}", "disp-600", 44, -1.5), 108, "contributions this year", "serif-it", 28, ACC_L))
    bw = a["best_week"]
    minis = [("AVG / WEEK", f"{a['year_total']/52:.1f}"), ("BEST WEEK", f"{bw[1]}"), ("MOST ACTIVE", a["busiest_day"])]
    x = 1152
    for k, v in reversed(minis):
        w = max(measure(k, "mono-400", 10, 1.8), measure(v, "disp-600", 24, -0.5))
        x -= w
        b.append(text(x, 70, k, "mono-400", 10, DIM, spacing=1.8))
        b.append(text(x, 102, v, "disp-600", 24, WHITE, spacing=-0.5))
        x -= 40
    # chart
    x0, x1, y0, y1 = 60, 1140, 140, 312
    mx = max(1, max(v for _, v in a["weeks"]))
    top = mx * 1.15
    for g in range(4):
        gy = y1 - (y1 - y0) * g / 3
        b.append(f'<path d="M{x0} {gy:.1f}H{x1}" stroke="{LINE}" stroke-dasharray="{"" if g == 0 else "2 6"}"/>')
        b.append(text(x1 + 8, gy + 3.5, f"{round(top*g/3)}", "mono-400", 9.5, DIM))
    pts = []
    n = len(a["weeks"])
    for i, (ws, v) in enumerate(a["weeks"]):
        pts.append((x0 + (x1 - x0) * i / (n - 1), y1 - (y1 - y0) * v / top))
    line = smooth_path(pts)
    b.append(f'<path d="{line}L{x1} {y1}L{x0} {y1}Z" fill="url(#{u}-area)"/>')
    b.append(f'<path d="{line}" fill="none" stroke="{ACC}" stroke-width="2.2" stroke-linejoin="round"/>')
    b.append(f'<circle r="5" fill="{ACC_L}" filter="url(#{u}-g)"><animateMotion path="{line}" dur="9s" repeatCount="indefinite" '
             f'calcMode="spline" keyPoints="0;1" keyTimes="0;1" keySplines="{EASE}"/></circle>')
    bi = max(range(n), key=lambda i: a["weeks"][i][1])
    bx, by = pts[bi]
    b.append(f'<path d="M{bx:.1f} {by:.1f}V{y1}" stroke="{ACC}" stroke-opacity=".5" stroke-dasharray="2 4"/>')
    b.append(f'<circle cx="{bx:.1f}" cy="{by:.1f}" r="5" fill="{BG}" stroke="{ACC}" stroke-width="2"/>')
    lx, an = (bx + 10, "start") if bx < 1000 else (bx - 10, "end")
    b.append(text(lx, by - 10, f"best week · {a['weeks'][bi][1]}", "mono-400", 10.5, ACC_L, an))
    ex, ey = pts[-1]
    b.append(f'<circle cx="{ex:.1f}" cy="{ey:.1f}" r="4" fill="{ACC}"/>')
    b.append(f'<circle cx="{ex:.1f}" cy="{ey:.1f}" r="4" fill="none" stroke="{ACC}"><animate attributeName="r" values="4;16" dur="2.4s" repeatCount="indefinite" calcMode="spline" keyTimes="0;1" keySplines="0 0 .3 1"/>'
             f'<animate attributeName="opacity" values=".8;0" dur="2.4s" repeatCount="indefinite" calcMode="spline" keyTimes="0;1" keySplines="0 0 .3 1"/></circle>')
    last_m = None
    for i, (ws, _) in enumerate(a["weeks"]):
        if ws.month != last_m and ws.day <= 7:
            b.append(text(pts[i][0], y1 + 24, ws.strftime("%b").upper(), "mono-400", 9.5, DIM, "middle", 1))
            last_m = ws.month
    b.append(text(48, 362, "weekly totals · public contributions", "mono-400", 10, DIM))
    save(out, "activity.svg", doc(W, H, f"{a['year_total']} contributions in the last 52 weeks", "\n".join(b), "", defs))


def languages_card(data, out):
    W, H, u = 1200, 280, "gl"
    defs, bg = panel(W, H, u, glow=(0.0, 0.0), glow_op=0.12)
    tot = sum(data["langs"].values()) or 1
    items = sorted(data["langs"].items(), key=lambda kv: -kv[1])
    top = items[:6]
    other = sum(v for _, v in items[6:])
    if other:
        top.append(("Other", other))
    cols = [ACC, ACC_L, WHITE, "#B8B8B8", "#7A7A7A", "#4A4A4A", "#2C2C2C"]
    b = [bg]
    b.append(text(48, 62, "LANGUAGES · BY BYTES IN PUBLIC REPOS", "mono-600", 11, ACC, spacing=2.5))
    b.append(text(1152, 62, "describes code, not proficiency", "mono-400", 10.5, DIM, "end"))
    x, bx0, bw, by = 48, 48, 1104, 92
    defs += f'<clipPath id="{u}-bar"><rect x="{bx0}" y="{by}" width="{bw}" height="14" rx="7"/></clipPath>'
    segs = []
    for i, (name, v) in enumerate(top):
        w = bw * v / tot
        segs.append(f'<rect x="{x:.1f}" y="{by}" width="{max(0, w-3):.1f}" height="14" fill="{cols[i]}"/>')
        x += w
    b.append(f'<g clip-path="url(#{u}-bar)">{"".join(segs)}</g>')
    defs += f"""<linearGradient id="{u}-sh" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".45"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>"""
    b.append(f'<g clip-path="url(#{u}-bar)"><rect x="-200" y="{by}" width="160" height="14" fill="url(#{u}-sh)">'
             f'<animate attributeName="x" values="-200;-200;1300" keyTimes="0;.5;1" dur="6s" repeatCount="indefinite" calcMode="spline" keySplines="0 0 1 1;{EASE}"/></rect></g>')
    for i, (name, v) in enumerate(top):
        cx = 48 + (i % 4) * 280
        cy = 150 + (i // 4) * 62
        b.append(f'<rect x="{cx}" y="{cy}" width="10" height="10" rx="2.5" fill="{cols[i]}" stroke="{LINE2}"/>')
        b.append(text(cx + 22, cy + 10, name, "sans-500", 17, TEXT))
        b.append(text(cx + 22, cy + 34, f"{100*v/tot:.1f}%", "mono-400", 12, MUTED))
    save(out, "languages.svg", doc(W, H, "Languages: " + ", ".join(f"{n} {100*v/tot:.1f}%" for n, v in top), "\n".join(b), "", defs))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--user", default="khairul1036")
    ap.add_argument("--out", default="dist")
    ap.add_argument("--mock", action="store_true")
    args = ap.parse_args()
    if args.mock:
        data = mock()
    else:
        token = os.environ.get("GITHUB_TOKEN")
        if not token:
            sys.exit("GITHUB_TOKEN is not set")
        data = fetch(args.user, token)
    a = analyse(data["days"])
    stats_card(data, a, args.out)
    activity_card(a, args.out)
    languages_card(data, args.out)


if __name__ == "__main__":
    main()
