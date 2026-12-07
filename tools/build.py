#!/usr/bin/env python3
"""Generates every SVG in ../assets for the khairul1036 profile README.

Edit the data below and run:  python3 tools/build.py
"""
import os
import re

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets")
os.makedirs(OUT, exist_ok=True)

# ---------------------------------------------------------------- palette
BG = "#0A0E1A"
BG2 = "#0F172A"
PANEL = "#111827"
LINE = "#1F2A44"
TEXT = "#E2E8F0"
MUTED = "#94A3B8"
DIM = "#64748B"
CYAN = "#22D3EE"
VIOLET = "#A78BFA"
PINK = "#F472B6"
MINT = "#34D399"
AMBER = "#FBBF24"

SANS = "'Segoe UI', Ubuntu, 'Helvetica Neue', Arial, sans-serif"
MONO = "'JetBrains Mono', 'Fira Code', Consolas, 'SFMono-Regular', Menlo, monospace"


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def tw(text, size, mono=False, bold=False):
    """Rough text width estimate in px."""
    if mono:
        return len(text) * size * 0.6
    return len(text) * size * (0.58 if bold else 0.53)


def svg(w, h, body, title):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
        f'role="img" aria-label="{esc(title)}">\n<title>{esc(title)}</title>\n{body}\n</svg>\n'
    )


def save(name, content):
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(content)
    print("wrote", name)


def common_defs(w, h, uid="c"):
    return f"""
  <linearGradient id="{uid}-bg" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="{BG}"/><stop offset="1" stop-color="{BG2}"/>
  </linearGradient>
  <linearGradient id="{uid}-border" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="{CYAN}" stop-opacity=".55"/>
    <stop offset=".5" stop-color="{VIOLET}" stop-opacity=".35"/>
    <stop offset="1" stop-color="{PINK}" stop-opacity=".55"/>
  </linearGradient>
  <linearGradient id="{uid}-text" x1="0" y1="0" x2="1" y2="0" spreadMethod="reflect">
    <stop offset="0" stop-color="{CYAN}"/><stop offset=".5" stop-color="{VIOLET}"/><stop offset="1" stop-color="{PINK}"/>
    <animateTransform attributeName="gradientTransform" type="translate" values="0 0;1 0;0 0" dur="8s" repeatCount="indefinite"/>
  </linearGradient>
  <pattern id="{uid}-grid" width="40" height="40" patternUnits="userSpaceOnUse">
    <path d="M40 0H0V40" fill="none" stroke="#ffffff" stroke-opacity=".045"/>
  </pattern>
  <clipPath id="{uid}-clip"><rect width="{w}" height="{h}" rx="20"/></clipPath>
"""


def frame(w, h, uid="c", grid=True):
    g = f'<rect width="{w}" height="{h}" fill="url(#{uid}-grid)"/>' if grid else ""
    return f'<rect width="{w}" height="{h}" fill="url(#{uid}-bg)"/>{g}'


def border(w, h, uid="c"):
    return f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="20" fill="none" stroke="url(#{uid}-border)"/>'


def chip(x, y, text, color=CYAN, size=13, mono=True, h=28, strong=False):
    width = tw(text, size, mono) + 26
    fill_op = ".16" if strong else ".07"
    s = (
        f'<g><rect x="{x}" y="{y}" width="{width:.0f}" height="{h}" rx="{h/2}" fill="{color}" fill-opacity="{fill_op}" '
        f'stroke="{color}" stroke-opacity="{".7" if strong else ".3"}"/>'
        f'<text x="{x + width/2:.1f}" y="{y + h/2 + size*0.36:.1f}" text-anchor="middle" font-family="{MONO if mono else SANS}" '
        f'font-size="{size}" fill="{TEXT if strong else MUTED}">{esc(text)}</text></g>'
    )
    return s, width


def chips_row(x, y, items, color=CYAN, gap=10, size=13, strong=False):
    out = []
    for it in items:
        s, wd = chip(x, y, it, color, size, strong=strong)
        out.append(s)
        x += wd + gap
    return "".join(out), x


# ====================================================================== HERO
def hero():
    W, H = 1200, 440
    u = "h"
    chips = ["Next.js", "TypeScript", "Node.js", "MongoDB", "Wix Velo", "AWS"]
    colors = [CYAN, VIOLET, MINT, MINT, PINK, AMBER]
    cx = 64
    chip_svg = []
    for t, c in zip(chips, colors):
        s, wd = chip(cx, 352, t, c, 14, h=32, strong=True)
        chip_svg.append(s)
        cx += wd + 10

    # orbit graphic
    ox, oy = 985, 215
    orbit = f"""
  <g transform="translate({ox} {oy})">
    <circle r="170" fill="none" stroke="{VIOLET}" stroke-opacity=".18" stroke-dasharray="2 8"/>
    <circle r="122" fill="none" stroke="{CYAN}" stroke-opacity=".22"/>
    <circle r="74" fill="none" stroke="{PINK}" stroke-opacity=".25" stroke-dasharray="6 6"/>
    <g>
      <animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="22s" repeatCount="indefinite"/>
      <circle cx="170" cy="0" r="7" fill="{VIOLET}"/><circle cx="-170" cy="0" r="4" fill="{VIOLET}" opacity=".6"/>
      <circle cx="0" cy="170" r="5" fill="{AMBER}"/>
    </g>
    <g>
      <animateTransform attributeName="transform" type="rotate" from="360" to="0" dur="14s" repeatCount="indefinite"/>
      <circle cx="122" cy="0" r="6" fill="{CYAN}"/><circle cx="-86" cy="86" r="4" fill="{MINT}"/>
    </g>
    <g>
      <animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="9s" repeatCount="indefinite"/>
      <circle cx="74" cy="0" r="5" fill="{PINK}"/>
    </g>
    <polygon points="0,-46 40,-23 40,23 0,46 -40,23 -40,-23" fill="{BG}" stroke="url(#{u}-text)" stroke-width="2.5"/>
    <text y="13" text-anchor="middle" font-family="{SANS}" font-weight="800" font-size="36" fill="url(#{u}-text)">KI</text>
  </g>
  <g font-family="{MONO}" font-size="14">
    <g><animateTransform attributeName="transform" type="translate" values="0 0;0 -8;0 0" dur="5s" repeatCount="indefinite"/>
      <rect x="800" y="58" width="98" height="30" rx="8" fill="{PANEL}" stroke="{CYAN}" stroke-opacity=".4"/>
      <text x="849" y="78" text-anchor="middle" fill="{CYAN}">&lt;ui /&gt;</text></g>
    <g><animateTransform attributeName="transform" type="translate" values="0 0;0 8;0 0" dur="6s" repeatCount="indefinite"/>
      <rect x="1060" y="60" width="106" height="30" rx="8" fill="{PANEL}" stroke="{MINT}" stroke-opacity=".4"/>
      <text x="1113" y="80" text-anchor="middle" fill="{MINT}">api.get()</text></g>
    <g><animateTransform attributeName="transform" type="translate" values="0 0;0 -7;0 0" dur="7s" repeatCount="indefinite"/>
      <rect x="790" y="340" width="110" height="30" rx="8" fill="{PANEL}" stroke="{PINK}" stroke-opacity=".4"/>
      <text x="845" y="360" text-anchor="middle" fill="{PINK}">$w.onReady</text></g>
    <g><animateTransform attributeName="transform" type="translate" values="0 0;0 7;0 0" dur="5.5s" repeatCount="indefinite"/>
      <rect x="1050" y="350" width="116" height="30" rx="8" fill="{PANEL}" stroke="{AMBER}" stroke-opacity=".4"/>
      <text x="1108" y="370" text-anchor="middle" fill="{AMBER}">model.fit()</text></g>
  </g>"""

    body = f"""<defs>{common_defs(W, H, u)}
  <filter id="{u}-blur" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="60"/></filter>
</defs>
<g clip-path="url(#{u}-clip)">
  {frame(W, H, u)}
  <g filter="url(#{u}-blur)" opacity=".55">
    <circle cx="180" cy="80" r="170" fill="{CYAN}" opacity=".35"><animate attributeName="cx" values="180;360;180" dur="16s" repeatCount="indefinite"/></circle>
    <circle cx="640" cy="420" r="190" fill="{VIOLET}" opacity=".35"><animate attributeName="cx" values="640;460;640" dur="18s" repeatCount="indefinite"/></circle>
    <circle cx="1050" cy="60" r="160" fill="{PINK}" opacity=".25"><animate attributeName="cy" values="60;160;60" dur="14s" repeatCount="indefinite"/></circle>
  </g>
  <rect y="0" width="{W}" height="2" fill="{CYAN}" opacity=".5">
    <animate attributeName="y" values="0;{H};0" dur="9s" repeatCount="indefinite"/>
    <animate attributeName="opacity" values=".0;.35;.0" dur="9s" repeatCount="indefinite"/>
  </rect>
</g>
{border(W, H, u)}
<g>
  <rect x="64" y="56" width="300" height="32" rx="16" fill="{MINT}" fill-opacity=".08" stroke="{MINT}" stroke-opacity=".35"/>
  <circle cx="84" cy="72" r="5" fill="{MINT}"><animate attributeName="opacity" values="1;.25;1" dur="1.6s" repeatCount="indefinite"/></circle>
  <text x="98" y="77" font-family="{MONO}" font-size="13" fill="{MINT}" letter-spacing="1">DHAKA, BANGLADESH · GMT+6</text>
</g>
<text x="64" y="142" font-family="{MONO}" font-size="18" fill="{MUTED}">&gt; hello, world. I'm<tspan fill="{CYAN}"><animate attributeName="opacity" values="1;0;1" dur="1s" repeatCount="indefinite"/> _</tspan></text>
<text x="60" y="220" font-family="{SANS}" font-weight="800" font-size="78" fill="url(#{u}-text)" letter-spacing="-1">Khairul Islam</text>
<text x="64" y="268" font-family="{SANS}" font-weight="600" font-size="27" fill="{TEXT}">Software Engineer <tspan fill="{DIM}">·</tspan> Full-Stack Developer</text>
<text x="64" y="308" font-family="{SANS}" font-size="18" fill="{MUTED}"><tspan fill="{VIOLET}" font-weight="600">AI &amp; ML R&amp;D</tspan>   ·   SaaS   ·   E-commerce   ·   Wix Apps &amp; Plugins</text>
{''.join(chip_svg)}
{orbit}
"""
    save("hero.svg", svg(W, H, body, "Khairul Islam - Software Engineer and Full-Stack Developer, AI and ML R&D, Dhaka, Bangladesh"))


# ==================================================================== TICKER
def ticker():
    W, H = 1200, 60
    u = "t"
    items = ["Next.js", "React.js", "TypeScript", "Node.js", "Express.js", "MongoDB", "Tailwind CSS",
             "Redux Toolkit", "Socket.IO", "Wix Velo", "Wix Studio", "AWS EC2", "Nginx", "PM2",
             "Stripe", "SSLCommerz", "GSAP", "Three.js", "Framer Motion", "Git"]
    colors = [CYAN, VIOLET, PINK, MINT, AMBER]
    size = 16
    x = 0
    parts = []
    for i, it in enumerate(items):
        c = colors[i % len(colors)]
        parts.append(f'<text x="{x}" y="36" font-family="{MONO}" font-size="{size}" fill="{TEXT}">{esc(it)}</text>')
        x += tw(it, size, True) + 22
        parts.append(f'<rect x="{x}" y="25" width="8" height="8" transform="rotate(45 {x+4} 29)" fill="{c}"/>')
        x += 30
    setw = round(x)
    group = "".join(parts)
    body = f"""<defs>{common_defs(W, H, u)}
  <linearGradient id="{u}-fade" x1="0" x2="1">
    <stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".08" stop-color="#fff"/>
    <stop offset=".92" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/>
  </linearGradient>
  <mask id="{u}-mask"><rect width="{W}" height="{H}" fill="url(#{u}-fade)"/></mask>
</defs>
<g clip-path="url(#{u}-clip)">
  {frame(W, H, u, grid=False)}
  <g mask="url(#{u}-mask)">
    <g>
      <animateTransform attributeName="transform" type="translate" from="0 0" to="-{setw} 0" dur="40s" repeatCount="indefinite"/>
      <g transform="translate(24 0)">{group}</g>
      <g transform="translate({24 + setw} 0)">{group}</g>
    </g>
  </g>
</g>
{border(W, H, u)}"""
    save("ticker.svg", svg(W, H, body, "Scrolling tech stack: " + ", ".join(items)))


# =================================================================== BUTTONS
ICONS = {
    "globe": f'<circle r="11" fill="none" stroke="currentColor" stroke-width="2"/><ellipse rx="5" ry="11" fill="none" stroke="currentColor" stroke-width="2"/><path d="M-11 0H11" stroke="currentColor" stroke-width="2"/>',
    "mail": f'<rect x="-12" y="-8" width="24" height="16" rx="3" fill="none" stroke="currentColor" stroke-width="2"/><path d="M-11 -6 0 2 11 -6" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/>',
    "brief": f'<rect x="-12" y="-6" width="24" height="16" rx="3" fill="none" stroke="currentColor" stroke-width="2"/><path d="M-5 -6V-10H5V-6M-12 1H12" fill="none" stroke="currentColor" stroke-width="2"/>',
    "play": f'<rect x="-13" y="-9" width="26" height="18" rx="5" fill="none" stroke="currentColor" stroke-width="2"/><path d="M-3 -4.5 5 0 -3 4.5Z" fill="currentColor"/>',
    "code": f'<path d="M-5 -8 -12 0 -5 8M5 -8 12 0 5 8" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>',
}


def button(name, label, sub, icon, color):
    W, H = 300, 72
    u = "b" + name
    body = f"""<defs>{common_defs(W, H, u)}
  <linearGradient id="{u}-shine" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".10"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
</defs>
<g clip-path="url(#{u}-clip)">
  {frame(W, H, u, grid=False)}
  <rect width="{W}" height="{H}" fill="{color}" fill-opacity=".05"/>
  <rect x="-120" y="0" width="90" height="{H}" fill="url(#{u}-shine)" transform="skewX(-20)">
    <animate attributeName="x" values="-120;-120;420" keyTimes="0;.6;1" dur="4s" repeatCount="indefinite"/>
  </rect>
</g>
<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="20" fill="none" stroke="{color}" stroke-opacity=".55"/>
<circle cx="40" cy="36" r="22" fill="{color}" fill-opacity=".12" stroke="{color}" stroke-opacity=".4"/>
<g transform="translate(40 36)" color="{color}" style="color:{color}">{ICONS[icon]}</g>
<text x="76" y="33" font-family="{SANS}" font-weight="700" font-size="18" fill="{TEXT}">{esc(label)}</text>
<text x="76" y="53" font-family="{MONO}" font-size="12" fill="{MUTED}">{esc(sub)}</text>
<g transform="translate(268 36)"><path d="M-6 -6 0 0 -6 6M-12 0H0" fill="none" stroke="{color}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
  <animateTransform attributeName="transform" type="translate" values="0 0;4 0;0 0" dur="1.8s" repeatCount="indefinite"/></path></g>"""
    save(f"btn-{name}.svg", svg(W, H, body, label))


# ==================================================================== PLAYER
def player():
    W, H = 1200, 560
    u = "p"
    loadout = [
        ("FRONTEND", "React · Next.js · TypeScript · Tailwind", CYAN),
        ("UI KIT", "shadcn/ui · Bootstrap · HTML5 · CSS3", CYAN),
        ("STATE", "Redux Toolkit · RTK Query", VIOLET),
        ("BACKEND", "Node.js · Express.js · REST APIs", MINT),
        ("DATA", "MongoDB · Mongoose · MySQL", MINT),
        ("REALTIME", "Socket.IO · WebSocket", AMBER),
        ("AUTH", "JWT · OAuth · bcrypt", AMBER),
        ("PLATFORM", "Wix Studio · Velo · WordPress · Webflow", PINK),
        ("DEVOPS", "AWS EC2 · VPS · Nginx · PM2 · Vercel", PINK),
        ("MOTION", "Framer Motion · GSAP · Three.js", VIOLET),
    ]
    quests = ["Full-Stack Web Development", "SaaS Application Development", "E-commerce Development",
              "Wix App & Plugin Development", "Custom Dashboard Development", "API Development & Integration",
              "Database Design & Management", "Website Performance Optimization", "Responsive Web Design",
              "Server Management & Deployment"]

    rows = []
    y0 = 142
    for i, (lab, items, c) in enumerate(loadout):
        y = y0 + i * 38
        rows.append(
            f'<g><rect x="384" y="{y-20}" width="400" height="30" rx="8" fill="#ffffff" fill-opacity="{".025" if i % 2 == 0 else "0"}"/>'
            f'<rect x="384" y="{y-20}" width="3" height="30" rx="1.5" fill="{c}"/>'
            f'<text x="400" y="{y}" font-family="{MONO}" font-size="12" fill="{c}" letter-spacing="1">{lab}</text>'
            f'<text x="494" y="{y}" font-family="{SANS}" font-size="14" fill="{TEXT}">{esc(items)}</text></g>'
        )
    qrows = []
    for i, q in enumerate(quests):
        y = y0 + i * 38
        d = 0.25 * i
        qrows.append(
            f'<g><animate attributeName="opacity" values="0;0;1" keyTimes="0;{d/(d+.4):.3f};1" dur="{d+.4:.2f}s" fill="freeze"/>'
            f'<rect x="828" y="{y-14}" width="14" height="14" rx="3" fill="{MINT}" fill-opacity=".12" stroke="{MINT}" stroke-opacity=".6"/>'
            f'<path d="M831 {y-7} l3.5 3.5 6 -7" fill="none" stroke="{MINT}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<text x="852" y="{y-2}" font-family="{SANS}" font-size="14.5" fill="{TEXT}">{esc(q)}</text></g>'
        )

    stat = lambda y, k, v, c: (f'<text x="48" y="{y}" font-family="{MONO}" font-size="12" fill="{DIM}" letter-spacing="1">{k}</text>'
                              f'<text x="150" y="{y}" font-family="{SANS}" font-size="15" fill="{c}" font-weight="600">{esc(v)}</text>')

    body = f"""<defs>{common_defs(W, H, u)}
  <linearGradient id="{u}-xp" x1="0" x2="1"><stop offset="0" stop-color="{CYAN}"/><stop offset="1" stop-color="{VIOLET}"/></linearGradient>
</defs>
<g clip-path="url(#{u}-clip)">{frame(W, H, u)}</g>
{border(W, H, u)}
<!-- header -->
<text x="40" y="52" font-family="{MONO}" font-size="14" fill="{CYAN}" letter-spacing="3">PLAYER 1</text>
<text x="140" y="52" font-family="{MONO}" font-size="14" fill="{DIM}">// github.com/khairul1036</text>
<circle cx="1084" cy="47" r="5" fill="{MINT}"><animate attributeName="opacity" values="1;.2;1" dur="1.4s" repeatCount="indefinite"/></circle>
<text x="1096" y="52" font-family="{MONO}" font-size="13" fill="{MINT}" letter-spacing="2">ONLINE</text>
<path d="M40 76H1160" stroke="{LINE}"/>

<!-- character -->
<rect x="32" y="96" width="320" height="432" rx="16" fill="{PANEL}" fill-opacity=".7" stroke="{LINE}"/>
<g transform="translate(192 182)">
  <polygon points="0,-62 54,-31 54,31 0,62 -54,31 -54,-31" fill="{BG}" stroke="url(#{u}-text)" stroke-width="3"/>
  <polygon points="0,-74 64,-37 64,37 0,74 -64,37 -64,-37" fill="none" stroke="{VIOLET}" stroke-opacity=".35" stroke-dasharray="4 6">
    <animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="30s" repeatCount="indefinite"/></polygon>
  <text y="17" text-anchor="middle" font-family="{SANS}" font-size="48" font-weight="800" fill="url(#{u}-text)">KI</text>
</g>
<text x="192" y="290" text-anchor="middle" font-family="{SANS}" font-size="24" font-weight="700" fill="{TEXT}">Khairul Islam</text>
<text x="192" y="316" text-anchor="middle" font-family="{MONO}" font-size="13" fill="{MUTED}">@khairul1036</text>
<path d="M56 340H328" stroke="{LINE}"/>
{stat(372, "CLASS", "Full-Stack Engineer", CYAN)}
{stat(404, "SUBCLASS", "AI & ML R&D", VIOLET)}
{stat(436, "BASE", "Dhaka, Bangladesh", TEXT)}
{stat(468, "CHANNEL", "YouTube · SciKodeX", PINK)}
<text x="48" y="500" font-family="{MONO}" font-size="12" fill="{DIM}" letter-spacing="1">XP</text>
<rect x="150" y="490" width="178" height="10" rx="5" fill="{LINE}"/>
<rect x="150" y="490" width="178" height="10" rx="5" fill="url(#{u}-xp)">
  <animate attributeName="width" values="0;178;178;0" keyTimes="0;.5;.9;1" dur="6s" repeatCount="indefinite"/></rect>
<text x="328" y="518" text-anchor="end" font-family="{MONO}" font-size="11" fill="{DIM}">always leveling up</text>

<!-- loadout -->
<text x="384" y="108" font-family="{MONO}" font-size="13" fill="{MUTED}" letter-spacing="3">LOADOUT</text>
{''.join(rows)}

<!-- quests -->
<path d="M804 96V528" stroke="{LINE}"/>
<text x="828" y="108" font-family="{MONO}" font-size="13" fill="{MUTED}" letter-spacing="3">MAIN QUESTS</text>
{''.join(qrows)}
"""
    save("player.svg", svg(W, H, body, "Player card: Khairul Islam, Full-Stack Engineer with AI and ML R&D, Dhaka. Loadout and core expertise."))


# ==================================================================== WHOAMI
def highlight(line):
    toks = []
    pat = re.compile(r'(//.*$)|("(?:[^"\\]|\\.)*")|\b(const|export|default|as)\b|([A-Za-z_]\w*)(?=\s*:)|([A-Za-z_]\w*)|(\s+)|(.)')
    for m in pat.finditer(line):
        com, st, kw, key, ident, ws, other = m.groups()
        if com:
            toks.append((com, DIM))
        elif st:
            toks.append((st, MINT))
        elif kw:
            toks.append((kw, VIOLET))
        elif key:
            toks.append((key, CYAN))
        elif ident:
            toks.append((ident, PINK if ident in ("khairul",) else AMBER if ident == "const" else TEXT))
        elif ws:
            toks.append((ws, TEXT))
        else:
            toks.append((other, MUTED))
    return "".join(f'<tspan fill="{c}">{esc(t)}</tspan>' for t, c in toks)


def whoami():
    code = '''// khairul.ts
const khairul = {
  name: "Khairul Islam",
  role: ["Software Engineer", "Full-Stack Developer"],
  based: "Dhaka, Bangladesh",
  research: "AI & ML R&D",
  stack: {
    languages: ["JavaScript", "TypeScript", "PHP"],
    frontend:  ["Next.js", "React", "Tailwind CSS", "shadcn/ui"],
    backend:   ["Node.js", "Express.js", "REST", "Socket.IO"],
    database:  ["MongoDB", "Mongoose", "MySQL"],
    platforms: ["Wix Studio", "Velo", "WordPress", "Webflow"],
    devops:    ["AWS EC2", "VPS", "Nginx", "PM2", "Vercel"],
  },
  builds: ["SaaS", "E-commerce", "Dashboards", "Wix Apps"],
  contact: "khairul4102.bd@gmail.com",
} as const;

export default khairul;'''.split("\n")
    W = 1200
    lh = 25
    top = 92
    H = top + len(code) * lh + 40
    u = "w"
    lines = []
    for i, ln in enumerate(code):
        y = top + i * lh
        lines.append(f'<text x="64" y="{y}" font-family="{MONO}" font-size="13" fill="{DIM}" text-anchor="end">{i+1}</text>')
        lines.append(f'<text x="88" y="{y}" font-family="{MONO}" font-size="16" xml:space="preserve">{highlight(ln)}</text>')
    last_y = top + (len(code) - 1) * lh
    cur_x = 88 + tw(code[-1], 16, True) + 4
    body = f"""<defs>{common_defs(W, H, u)}</defs>
<g clip-path="url(#{u}-clip)">{frame(W, H, u, grid=False)}
  <rect width="{W}" height="48" fill="{PANEL}"/>
  <rect x="0" y="{top - lh*0 - 18 + lh*1}" width="{W}" height="{lh}" fill="{CYAN}" fill-opacity=".05"/>
</g>
{border(W, H, u)}
<circle cx="30" cy="24" r="6" fill="#FF5F57"/><circle cx="50" cy="24" r="6" fill="#FEBC2E"/><circle cx="70" cy="24" r="6" fill="#28C840"/>
<rect x="100" y="10" width="130" height="38" rx="8" fill="{BG}"/>
<text x="118" y="34" font-family="{MONO}" font-size="13" fill="{TEXT}">khairul.ts</text>
<circle cx="214" cy="29" r="3.5" fill="{CYAN}"/>
<text x="1170" y="31" text-anchor="end" font-family="{MONO}" font-size="12" fill="{DIM}">TypeScript · UTF-8</text>
<path d="M76 56V{H-16}" stroke="{LINE}"/>
{''.join(lines)}
<rect x="{cur_x:.0f}" y="{last_y-15}" width="9" height="19" fill="{CYAN}"><animate attributeName="opacity" values="1;0;1" dur="1s" repeatCount="indefinite"/></rect>
"""
    save("whoami.svg", svg(W, H, body, "Profile as a TypeScript object"))


# ==================================================================== STACK
def stack():
    cats = [
        ("Languages", ["JavaScript", "TypeScript", "PHP"], CYAN),
        ("Frontend", ["React.js", "Next.js", "HTML5", "CSS3"], CYAN),
        ("UI Frameworks", ["Tailwind CSS", "shadcn/ui", "Bootstrap"], CYAN),
        ("Backend", ["Node.js", "Express.js"], MINT),
        ("Database", ["MongoDB", "MySQL", "Mongoose"], MINT),
        ("State Management", ["Redux Toolkit", "RTK Query"], VIOLET),
        ("Real-time", ["Socket.IO", "WebSocket"], AMBER),
        ("Animation & 3D", ["Framer Motion", "GSAP", "Three.js"], VIOLET),
        ("Authentication", ["JWT", "OAuth", "bcrypt"], AMBER),
        ("API Development", ["REST API", "3rd-party APIs"], MINT),
        ("CMS & Platforms", ["Wix", "Wix Studio", "Velo", "WordPress", "Webflow"], PINK),
        ("DevOps & Deploy", ["AWS EC2", "VPS", "Nginx", "PM2", "Vercel"], PINK),
        ("Payments", ["Stripe", "Wix Payments", "SSLCommerz"], AMBER),
        ("Version Control", ["Git", "GitHub"], CYAN),
        ("Design Tools", ["Figma", "Adobe XD"], PINK),
        ("Dev Tools", ["VS Code", "Postman", "npm"], CYAN),
        ("AI Dev Tools", ["ChatGPT", "Claude", "Codex"], VIOLET),
        ("Primary Stack", ["Next.js", "TypeScript", "Node.js", "MongoDB", "Wix Velo", "AWS"], CYAN),
    ]
    primary = {"Next.js", "React.js", "TypeScript", "Node.js", "Express.js", "MongoDB", "Tailwind CSS",
               "Redux Toolkit", "Velo", "AWS EC2", "Git", "Wix Velo", "AWS"}
    W = 1200
    cols = 3
    pad = 32
    gap = 16
    cw = (W - pad * 2 - gap * (cols - 1)) / cols
    u = "s"
    # layout each card -> chip rows
    cards = []
    for name, items, c in cats:
        x, rowsn = 0, 1
        inner = cw - 40
        placed = []
        for it in items:
            wd = tw(it, 12.5, True) + 26
            if x + wd > inner and x > 0:
                rowsn += 1
                x = 0
            placed.append((it, x, rowsn - 1))
            x += wd + 8
        cards.append((name, c, placed, rowsn))
    rows_h = []
    for r in range(0, len(cards), cols):
        rows_h.append(max(56 + cd[3] * 36 for cd in cards[r:r + cols]))
    top = 96
    H = top + sum(rows_h) + gap * (len(rows_h) - 1) + pad
    out = []
    y = top
    for ri, rh in enumerate(rows_h):
        for ci in range(cols):
            idx = ri * cols + ci
            if idx >= len(cards):
                break
            name, c, placed, _ = cards[idx]
            x = pad + ci * (cw + gap)
            is_primary = name == "Primary Stack"
            out.append(f'<rect x="{x:.1f}" y="{y}" width="{cw:.1f}" height="{rh}" rx="14" fill="{PANEL}" fill-opacity=".75" '
                       f'stroke="{c if is_primary else LINE}" stroke-opacity="{".6" if is_primary else "1"}"/>')
            out.append(f'<circle cx="{x+24:.1f}" cy="{y+27}" r="4" fill="{c}"/>')
            out.append(f'<text x="{x+36:.1f}" y="{y+32}" font-family="{MONO}" font-size="12.5" fill="{c}" letter-spacing="1.5">{esc(name.upper())}</text>')
            for it, cx_, rr in placed:
                s, _ = chip(x + 20 + cx_, y + 46 + rr * 36, it, c, 12.5, strong=(it in primary or is_primary))
                out.append(s)
        y += rh + gap
    body = f"""<defs>{common_defs(W, H, u)}</defs>
<g clip-path="url(#{u}-clip)">{frame(W, H, u)}</g>
{border(W, H, u)}
<text x="{pad}" y="56" font-family="{SANS}" font-size="26" font-weight="800" fill="url(#{u}-text)">Full toolkit</text>
<text x="{W-pad}" y="56" text-anchor="end" font-family="{MONO}" font-size="13" fill="{DIM}">highlighted = daily drivers</text>
{''.join(out)}"""
    save("stack.svg", svg(W, H, body, "Technologies by category: " + "; ".join(f"{n}: {', '.join(i)}" for n, i, _ in cats)))


# ===================================================================== FLOW
def flow():
    W, H = 1200, 470
    u = "f"
    nodes = [
        ("CLIENT", "Next.js · React", ["Redux Toolkit · RTK Query", "Tailwind · shadcn/ui"], CYAN),
        ("EDGE", "Nginx · Vercel", ["Reverse proxy · SSL", "Static + SSR delivery"], VIOLET),
        ("API", "Node.js · Express", ["REST · 3rd-party APIs", "JWT · OAuth · bcrypt"], MINT),
        ("DATA", "MongoDB · MySQL", ["Mongoose models", "Schema & index design"], AMBER),
    ]
    bw, bh, by = 240, 132, 96
    xs = [40, 340, 640, 940]
    parts = []
    for (lab, title, sub, c), x in zip(nodes, xs):
        parts.append(f'<rect x="{x}" y="{by}" width="{bw}" height="{bh}" rx="16" fill="{PANEL}" stroke="{c}" stroke-opacity=".55"/>')
        parts.append(f'<rect x="{x}" y="{by}" width="{bw}" height="4" rx="2" fill="{c}" opacity=".8"/>')
        parts.append(f'<text x="{x+20}" y="{by+34}" font-family="{MONO}" font-size="12" fill="{c}" letter-spacing="2">{lab}</text>')
        parts.append(f'<text x="{x+20}" y="{by+64}" font-family="{SANS}" font-size="19" font-weight="700" fill="{TEXT}">{esc(title)}</text>')
        for j, s in enumerate(sub):
            parts.append(f'<text x="{x+20}" y="{by+92+j*22}" font-family="{SANS}" font-size="14" fill="{MUTED}">{esc(s)}</text>')
    # connectors
    cy = by + bh / 2
    for i in range(3):
        x1, x2 = xs[i] + bw, xs[i + 1]
        parts.append(f'<path d="M{x1} {cy}H{x2}" stroke="{LINE}" stroke-width="2"/>')
        parts.append(f'<path d="M{x1} {cy}H{x2}" stroke="{nodes[i+1][3]}" stroke-width="2" stroke-dasharray="6 8">'
                     f'<animate attributeName="stroke-dashoffset" from="28" to="0" dur="1s" repeatCount="indefinite"/></path>')
        parts.append(f'<path d="M{x2-8} {cy-6} {x2} {cy} {x2-8} {cy+6}" fill="none" stroke="{nodes[i+1][3]}" stroke-width="2"/>')
    # packet
    parts.append(f'<circle r="6" fill="{CYAN}"><animateMotion path="M{xs[0]+bw} {cy}H{xs[3]}" dur="3s" repeatCount="indefinite"/>'
                 f'<animate attributeName="fill" values="{CYAN};{VIOLET};{MINT};{AMBER}" dur="3s" repeatCount="indefinite"/></circle>')
    # modules
    mods = [
        ("REALTIME", "Socket.IO · WebSocket", AMBER),
        ("PAYMENTS", "Stripe · SSLCommerz · Wix Pay", PINK),
        ("WIX PLATFORM", "Studio · Velo · Apps & Plugins", PINK),
        ("DEPLOY", "AWS EC2 · VPS · PM2", VIOLET),
    ]
    my = 318
    mw = 260
    mxs = [40 + i * (mw + 20) for i in range(4)]
    api_cx = xs[2] + bw / 2
    bus_y = 280
    parts.append(f'<path d="M{api_cx} {by+bh}V{bus_y}" stroke="{MINT}" stroke-opacity=".5" stroke-width="2" stroke-dasharray="4 6">'
                 f'<animate attributeName="stroke-dashoffset" from="20" to="0" dur="1s" repeatCount="indefinite"/></path>')
    parts.append(f'<path d="M{mxs[0]+mw/2} {bus_y}H{mxs[3]+mw/2}" stroke="{LINE}" stroke-width="2"/>')
    parts.append(f'<circle cx="{api_cx}" cy="{bus_y}" r="5" fill="{MINT}"/>')
    for (lab, sub, c), x in zip(mods, mxs):
        parts.append(f'<path d="M{x+mw/2} {bus_y}V{my}" stroke="{LINE}" stroke-width="2"/>')
        parts.append(f'<rect x="{x}" y="{my}" width="{mw}" height="74" rx="14" fill="{c}" fill-opacity=".06" stroke="{c}" stroke-opacity=".4"/>')
        parts.append(f'<text x="{x+18}" y="{my+30}" font-family="{MONO}" font-size="12" fill="{c}" letter-spacing="2">{lab}</text>')
        parts.append(f'<text x="{x+18}" y="{my+54}" font-family="{SANS}" font-size="14.5" fill="{TEXT}">{esc(sub)}</text>')
    body = f"""<defs>{common_defs(W, H, u)}</defs>
<g clip-path="url(#{u}-clip)">{frame(W, H, u)}</g>
{border(W, H, u)}
<text x="40" y="58" font-family="{SANS}" font-size="24" font-weight="800" fill="url(#{u}-text)">End-to-end architecture</text>
<text x="1160" y="58" text-anchor="end" font-family="{MONO}" font-size="13" fill="{DIM}">client → edge → api → data</text>
{''.join(parts)}
<text x="40" y="440" font-family="{MONO}" font-size="12.5" fill="{DIM}">// one engineer, every layer: UI, API, data, integrations, servers</text>
"""
    save("flow.svg", svg(W, H, body, "Architecture: Client (Next.js, React, Redux) to Edge (Nginx, Vercel) to API (Node.js, Express) to Data (MongoDB, MySQL), with real-time, payments, Wix platform and deployment modules"))


# ================================================================== TERMINAL
def terminal():
    W = 1200
    u = "r"
    lines = [
        ("cmd", "git push origin main"),
        ("ok", "✓ pushed  main → origin   (khairul1036/medisoft)"),
        ("cmd", "npm run build"),
        ("ok", "✓ Next.js compiled successfully · type-check passed"),
        ("cmd", "ssh deploy@ec2 \"cd app && git pull && npm ci\""),
        ("info", "→ dependencies installed"),
        ("cmd", "pm2 reload medisoft --update-env"),
        ("ok", "✓ [PM2] process reloaded · status online"),
        ("cmd", "sudo nginx -t && sudo systemctl reload nginx"),
        ("ok", "✓ nginx: configuration ok · reloaded"),
        ("done", "🚀 deployed → https://medisoft.site"),
    ]
    lh = 28
    top = 96
    H = top + len(lines) * lh + 30
    D = 16.0
    out, clips = [], []
    t = 0.4
    for i, (kind, txt) in enumerate(lines):
        y = top + i * lh
        if kind == "cmd":
            dur = max(0.5, len(txt) * 0.03)
            start, end = t, t + dur
            t = end + 0.35
        else:
            start = t
            end = t + 0.05
            t = end + 0.45
        # t=0 shows the finished log (nice static preview), then it clears and re-types
        a, b = 0.15 + (start / D) * 0.83, 0.15 + (end / D) * 0.83
        if kind == "done":
            txt = txt.replace("🚀 ", "▲ ")
        cid = f"{u}c{i}"
        if kind == "cmd":
            content = (f'<tspan fill="{MINT}">khairul</tspan><tspan fill="{DIM}">@</tspan><tspan fill="{CYAN}">dev</tspan>'
                       f'<tspan fill="{DIM}"> ~ </tspan><tspan fill="{VIOLET}">$ </tspan><tspan fill="{TEXT}">{esc(txt)}</tspan>')
            full = tw("khairul@dev ~ $ " + txt, 15, True) + 20
        else:
            col = {"ok": MINT, "info": MUTED, "done": AMBER}[kind]
            content = f'<tspan fill="{col}">  {esc(txt)}</tspan>'
            full = tw("  " + txt, 15, True) + 20
        clips.append(
            f'<clipPath id="{cid}"><rect x="40" y="{y-20}" height="{lh}" width="{full:.0f}">'
            f'<animate attributeName="width" values="{full:.0f};{full:.0f};0;0;{full:.0f};{full:.0f}" keyTimes="0;.11;.12;{a:.4f};{b:.4f};1" dur="{D}s" repeatCount="indefinite"/></rect></clipPath>')
        out.append(f'<text x="40" y="{y}" font-family="{MONO}" font-size="15" xml:space="preserve" clip-path="url(#{cid})">{content}</text>')
    body = f"""<defs>{common_defs(W, H, u)}{''.join(clips)}</defs>
<g clip-path="url(#{u}-clip)">{frame(W, H, u, grid=False)}
  <rect width="{W}" height="52" fill="{PANEL}"/>
</g>
{border(W, H, u)}
<circle cx="30" cy="26" r="6" fill="#FF5F57"/><circle cx="50" cy="26" r="6" fill="#FEBC2E"/><circle cx="70" cy="26" r="6" fill="#28C840"/>
<text x="600" y="31" text-anchor="middle" font-family="{MONO}" font-size="13" fill="{MUTED}">khairul@dev: ~/medisoft — zsh</text>
<text x="1170" y="31" text-anchor="end" font-family="{MONO}" font-size="12" fill="{DIM}">ship log</text>
{''.join(out)}"""
    save("terminal.svg", svg(W, H, body, "Illustrative animated terminal: git push, build, deploy to AWS EC2 with PM2 and Nginx"))


# ================================================================== PROJECTS
def project(name, file, badge, badge_c, accent, l1, l2, tags, scene):
    W, H = 600, 400
    u = "j" + file[:3]
    tag_svg, _ = chips_row(28, 344, tags, accent, 8, 12)
    body = f"""<defs>{common_defs(W, H, u)}</defs>
<g clip-path="url(#{u}-clip)">{frame(W, H, u)}
  <rect width="{W}" height="214" fill="{accent}" fill-opacity=".05"/>
  <circle cx="520" cy="20" r="140" fill="{accent}" opacity=".10"/>
</g>
{border(W, H, u)}
<!-- window -->
<rect x="28" y="24" width="544" height="176" rx="12" fill="{BG}" stroke="{LINE}"/>
<rect x="28" y="24" width="544" height="26" rx="12" fill="{PANEL}"/>
<rect x="28" y="40" width="544" height="10" fill="{PANEL}"/>
<circle cx="44" cy="37" r="4" fill="#FF5F57"/><circle cx="58" cy="37" r="4" fill="#FEBC2E"/><circle cx="72" cy="37" r="4" fill="#28C840"/>
<g>{scene}</g>
<rect x="28" y="222" width="{tw(badge, 11, True)+len(badge)+22:.0f}" height="22" rx="11" fill="{badge_c}" fill-opacity=".12" stroke="{badge_c}" stroke-opacity=".5"/>
<text x="39" y="237" font-family="{MONO}" font-size="11" fill="{badge_c}" letter-spacing="1">{esc(badge)}</text>
<text x="28" y="278" font-family="{SANS}" font-size="25" font-weight="800" fill="{TEXT}">{esc(name)}</text>
<text x="28" y="306" font-family="{SANS}" font-size="14.5" fill="{MUTED}">{esc(l1)}</text>
<text x="28" y="326" font-family="{SANS}" font-size="14.5" fill="{MUTED}">{esc(l2)}</text>
{tag_svg}"""
    save(file, svg(W, H, body, f"{name}: {l1} {l2}"))


def bar(x, y, w, c, op=".25"):
    return f'<rect x="{x}" y="{y}" width="{w}" height="6" rx="3" fill="{c}" fill-opacity="{op}"/>'


def scene_medisoft():
    c = MINT
    s = [f'<rect x="40" y="60" width="92" height="130" rx="8" fill="{PANEL}"/>']
    for i in range(5):
        s.append(bar(52, 74 + i * 22, 64 if i else 52, c if i == 0 else MUTED, ".6" if i == 0 else ".2"))
    kp = [("SALES", c), ("STOCK", CYAN), ("EXPIRY", AMBER)]
    for i, (k, kc) in enumerate(kp):
        x = 144 + i * 112
        s.append(f'<rect x="{x}" y="60" width="102" height="46" rx="8" fill="{PANEL}"/>')
        s.append(f'<text x="{x+10}" y="77" font-family="{MONO}" font-size="9" fill="{kc}" letter-spacing="1">{k}</text>')
        s.append(bar(x + 10, 88, 54, kc, ".5"))
    s.append(f'<rect x="144" y="114" width="326" height="76" rx="8" fill="{PANEL}"/>')
    hs = [30, 44, 26, 52, 40, 58, 36, 50, 62, 46]
    for i, hh in enumerate(hs):
        x = 156 + i * 30
        s.append(f'<rect x="{x}" y="{182-hh}" width="16" height="{hh}" rx="3" fill="{c}" fill-opacity="{.35 + i*0.05:.2f}">'
                 f'<animate attributeName="height" values="4;{hh};{hh}" keyTimes="0;.3;1" dur="4s" begin="{i*0.08:.2f}s" repeatCount="indefinite"/>'
                 f'<animate attributeName="y" values="178;{182-hh};{182-hh}" keyTimes="0;.3;1" dur="4s" begin="{i*0.08:.2f}s" repeatCount="indefinite"/></rect>')
    # POS receipt
    s.append(f'<rect x="480" y="60" width="80" height="130" rx="8" fill="{PANEL}"/>')
    s.append(f'<text x="490" y="77" font-family="{MONO}" font-size="9" fill="{c}" letter-spacing="1">POS</text>')
    for i in range(5):
        s.append(bar(490, 88 + i * 14, 40 + (i % 3) * 8, MUTED, ".25"))
    s.append(f'<rect x="490" y="164" width="60" height="18" rx="5" fill="{c}" fill-opacity=".8"/>')
    s.append(f'<circle cx="456" cy="73" r="5" fill="{AMBER}"><animate attributeName="r" values="4;7;4" dur="1.6s" repeatCount="indefinite"/>'
             f'<animate attributeName="opacity" values="1;.35;1" dur="1.6s" repeatCount="indefinite"/></circle>')
    return "".join(s)


def scene_exdex():
    c = VIOLET
    s = []
    cols = [("TO DO", MUTED), ("IN PROGRESS", c), ("DONE", MINT)]
    for i, (n, cc) in enumerate(cols):
        x = 44 + i * 176
        s.append(f'<rect x="{x}" y="60" width="164" height="130" rx="8" fill="{PANEL}"/>')
        s.append(f'<text x="{x+10}" y="77" font-family="{MONO}" font-size="9" fill="{cc}" letter-spacing="1">{n}</text>')
        for j in range(2 if i != 1 else 1):
            y = 86 + j * 48
            s.append(f'<rect x="{x+8}" y="{y}" width="148" height="40" rx="6" fill="{BG}" stroke="{LINE}"/>')
            s.append(bar(x + 18, y + 12, 90 - j * 20, TEXT, ".35"))
            s.append(bar(x + 18, y + 24, 50, cc, ".5"))
            s.append(f'<circle cx="{x+140}" cy="{y+20}" r="7" fill="{[CYAN, PINK, AMBER][(i+j)%3]}" fill-opacity=".7"/>')
    # moving card
    s.append(f'<g><animateTransform attributeName="transform" type="translate" values="0 0;0 0;176 0;176 0;0 0" keyTimes="0;.2;.45;.9;1" dur="5s" repeatCount="indefinite"/>'
             f'<rect x="228" y="134" width="148" height="40" rx="6" fill="{c}" fill-opacity=".15" stroke="{c}" stroke-opacity=".7"/>'
             f'{bar(238, 146, 80, TEXT, ".5")}{bar(238, 158, 50, c, ".7")}<circle cx="360" cy="154" r="7" fill="{MINT}" fill-opacity=".8"/></g>')
    return "".join(s)


def scene_cloudvault():
    c = CYAN
    s = [f'<rect x="40" y="60" width="104" height="130" rx="8" fill="{PANEL}"/>']
    for i, n in enumerate(["Files", "Shared", "API"]):
        s.append(f'<text x="54" y="{82 + i*22}" font-family="{MONO}" font-size="10" fill="{c if i==0 else MUTED}">{n}</text>')
    s.append(f'<rect x="52" y="152" width="80" height="26" rx="6" fill="{c}" fill-opacity=".85"/>'
             f'<text x="92" y="169" text-anchor="middle" font-family="{MONO}" font-size="10" fill="{BG}" font-weight="700">UPLOAD</text>')
    for i in range(8):
        x = 158 + (i % 4) * 100
        y = 64 + (i // 4) * 62
        folder = i < 3
        col = [c, VIOLET, AMBER, PINK, MINT, c, VIOLET, MUTED][i]
        if folder:
            s.append(f'<path d="M{x} {y+8}h22l6 6h50v30h-78z" fill="{col}" fill-opacity=".25" stroke="{col}" stroke-opacity=".6"/>')
        else:
            s.append(f'<path d="M{x+18} {y}h30l12 12v38h-42z" fill="{col}" fill-opacity=".18" stroke="{col}" stroke-opacity=".6"/>')
    s.append(f'<rect x="158" y="176" width="360" height="6" rx="3" fill="{LINE}"/>')
    s.append(f'<rect x="158" y="176" width="0" height="6" rx="3" fill="{c}"><animate attributeName="width" values="0;360;360" keyTimes="0;.7;1" dur="3.5s" repeatCount="indefinite"/></rect>')
    s.append(f'<g><rect x="452" y="96" width="104" height="22" rx="11" fill="{MINT}" fill-opacity=".15" stroke="{MINT}" stroke-opacity=".6"/>'
             f'<text x="504" y="111" text-anchor="middle" font-family="{MONO}" font-size="10" fill="{MINT}">public link ✓</text></g>')
    return "".join(s)


def scene_syncer():
    c = PINK
    s = [f'<rect x="40" y="60" width="150" height="130" rx="8" fill="{PANEL}"/>',
         f'<text x="52" y="78" font-family="{MONO}" font-size="9" fill="{AMBER}" letter-spacing="1">REST API · JSON</text>']
    js = ['{', '  "id": 101,', '  "title": "…",', '  "price": 24,', '  "sku": "A-7"', '}']
    for i, l in enumerate(js):
        s.append(f'<text x="52" y="{96 + i*15}" font-family="{MONO}" font-size="10" fill="{MUTED}" xml:space="preserve">{esc(l)}</text>')
    s.append(f'<rect x="410" y="60" width="150" height="130" rx="8" fill="{PANEL}"/>'
             f'<text x="422" y="78" font-family="{MONO}" font-size="9" fill="{c}" letter-spacing="1">WIX COLLECTION</text>')
    for i in range(4):
        y = 90 + i * 22
        s.append(f'<rect x="420" y="{y}" width="130" height="16" rx="4" fill="{BG}" stroke="{LINE}"/>{bar(428, y+5, 50, TEXT, ".3")}{bar(500, y+5, 36, c, ".4")}')
    maps = [("id", "_id"), ("title", "name"), ("price", "price"), ("sku", "sku")]
    for i, (a, b) in enumerate(maps):
        y = 86 + i * 26
        s.append(f'<rect x="216" y="{y}" width="168" height="20" rx="10" fill="{c}" fill-opacity=".07" stroke="{c}" stroke-opacity=".35"/>')
        s.append(f'<text x="300" y="{y+14}" text-anchor="middle" font-family="{MONO}" font-size="10" fill="{TEXT}">{a} → {b}</text>')
    s.append(f'<path d="M190 125H216M384 125H410" stroke="{c}" stroke-width="2" stroke-dasharray="4 4"/>')
    s.append(f'<circle r="4" fill="{AMBER}"><animateMotion path="M190 125H410" dur="2.2s" repeatCount="indefinite"/></circle>')
    s.append(f'<g><rect x="250" y="62" width="100" height="18" rx="9" fill="{MINT}" fill-opacity=".15" stroke="{MINT}" stroke-opacity=".6"/>'
             f'<text x="300" y="75" text-anchor="middle" font-family="{MONO}" font-size="9" fill="{MINT}">no duplicates ✓</text></g>')
    return "".join(s)


# ==================================================================== FOOTER
def footer():
    W, H = 1200, 280
    u = "o"
    waves = []
    for i, (c, op, dur, amp, base) in enumerate([(CYAN, .18, 9, 14, 210), (VIOLET, .16, 12, 18, 228), (PINK, .14, 15, 12, 246)]):
        d1 = f"M0 {base} Q150 {base-amp} 300 {base} T600 {base} T900 {base} T1200 {base} T1500 {base} T1800 {base} T2100 {base} T2400 {base} V{H} H0Z"
        waves.append(f'<path d="{d1}" fill="{c}" fill-opacity="{op}"><animateTransform attributeName="transform" type="translate" values="0 0;-600 0" dur="{dur}s" repeatCount="indefinite"/></path>')
    body = f"""<defs>{common_defs(W, H, u)}</defs>
<g clip-path="url(#{u}-clip)">{frame(W, H, u)}{''.join(waves)}</g>
{border(W, H, u)}
<text x="600" y="96" text-anchor="middle" font-family="{SANS}" font-size="46" font-weight="800" fill="url(#{u}-text)">Let's build something real.</text>
<text x="600" y="136" text-anchor="middle" font-family="{SANS}" font-size="18" fill="{MUTED}">SaaS · E-commerce · Dashboards · Wix Apps &amp; Plugins · APIs — from idea to production</text>
<text x="600" y="176" text-anchor="middle" font-family="{MONO}" font-size="16" fill="{CYAN}">khairul4102.bd@gmail.com</text>"""
    save("footer.svg", svg(W, H, body, "Let's build something real. Contact: khairul4102.bd@gmail.com"))


if __name__ == "__main__":
    hero()
    ticker()
    button("portfolio", "Portfolio", "khairulislam.vercel.app", "globe", CYAN)
    button("email", "Email me", "khairul4102.bd@gmail.com", "mail", MINT)
    button("linkedin", "LinkedIn", "in/khairul-islam1", "brief", VIOLET)
    button("youtube", "YouTube", "@SciKodeX", "play", PINK)
    player()
    whoami()
    stack()
    flow()
    terminal()
    project("MediSoft", "proj-medisoft.svg", "LIVE · PHARMACY SAAS", MINT, MINT,
            "Pharmacy management SaaS with POS billing, inventory,",
            "expiry alerts, sales analytics and subscription access.",
            ["Next.js", "TypeScript", "Node.js", "Express", "MongoDB"], scene_medisoft())
    project("ExDeX", "proj-exdex.svg", "TEAM & PROJECT MANAGEMENT", VIOLET, VIOLET,
            "Projects, tasks, role-based access, attendance, payroll",
            "and employee KPI analytics in one central platform.",
            ["Next.js", "TypeScript", "Node.js", "MongoDB", "Redux Toolkit"], scene_exdex())
    project("CloudVault", "proj-cloudvault.svg", "LIVE · CLOUD STORAGE", CYAN, CYAN,
            "Developer-friendly cloud storage: instant uploads,",
            "public file sharing, folder management and API access.",
            ["File uploads", "Public sharing", "Folders", "API integration"], scene_cloudvault())
    project("Any API Syncer", "proj-api-syncer.svg", "WIX APPLICATION", PINK, PINK,
            "Connects external REST APIs to Wix and automates sync",
            "with dynamic field mapping and duplicate prevention.",
            ["Wix", "Velo", "JavaScript", "REST API"], scene_syncer())
    footer()
