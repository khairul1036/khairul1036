"""Shared design kit: palette, embedded fonts, text metrics and SVG helpers.

Used by build.py (static assets) and stats.py (GitHub stats, run by the workflow).
Standard library only, so it runs on a bare GitHub Actions runner.
"""
import base64
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
FONT_DIR = os.path.join(HERE, "fonts")

# ------------------------------------------------------------------ palette
ACC = "#FF8159"      # signature coral
ACC_L = "#FFB49C"    # light coral
ACC_D = "#C9573A"    # deep coral
BG = "#050505"
PANEL = "#0D0D0D"
PANEL2 = "#141414"
LINE = "#222222"
LINE2 = "#2E2E2E"
WHITE = "#FFFFFF"
TEXT = "#EDEDED"
MUTED = "#9A9A9A"
DIM = "#5C5C5C"

# ------------------------------------------------------------------ fonts
FONTS = {
    # key: (css family, weight, style, fallback stack)
    "disp-300": ("KDisplay", 300, "normal", "'Inter Display', Inter, 'Segoe UI', Arial, sans-serif"),
    "disp-600": ("KDisplay", 600, "normal", "'Inter Display', Inter, 'Segoe UI', Arial, sans-serif"),
    "sans-400": ("KSans", 400, "normal", "Inter, 'Segoe UI', Arial, sans-serif"),
    "sans-500": ("KSans", 500, "normal", "Inter, 'Segoe UI', Arial, sans-serif"),
    "mono-400": ("KMono", 400, "normal", "'JetBrains Mono', Consolas, Menlo, monospace"),
    "mono-600": ("KMono", 600, "normal", "'JetBrains Mono', Consolas, Menlo, monospace"),
    "serif-it": ("KSerif", 400, "italic", "'Instrument Serif', Georgia, 'Times New Roman', serif"),
}
with open(os.path.join(FONT_DIR, "metrics.json"), encoding="utf-8") as _f:
    METRICS = json.load(_f)
_B64 = {}


def _b64(key):
    if key not in _B64:
        with open(os.path.join(FONT_DIR, key + ".woff2"), "rb") as f:
            _B64[key] = base64.b64encode(f.read()).decode()
    return _B64[key]


def font_attrs(key):
    fam, wt, style, fb = FONTS[key]
    s = f'font-family="{fam}, {fb.replace(chr(34), "")}" font-weight="{wt}"'
    if style != "normal":
        s += f' font-style="{style}"'
    return s


def font_css(body):
    found = set(re.findall(r'font-family="(K\w+),[^"]*" font-weight="(\d+)"', body))
    used = [k for k, (fam, wt, _, _) in FONTS.items() if (fam, str(wt)) in found]
    css = []
    for key in used:
        fam, wt, style, _ = FONTS[key]
        css.append(f"@font-face{{font-family:{fam};font-weight:{wt};font-style:{style};font-display:swap;"
                   f"src:url(data:font/woff2;base64,{_b64(key)}) format('woff2');}}")
    return "".join(css)


def measure(text, key, size, spacing=0):
    m = METRICS[key]
    w = sum(m["w"].get(ch, m["default"]) for ch in text)
    return w * size + spacing * max(0, len(text) - 1)


# ------------------------------------------------------------------ text
MONO_SAFE = set(METRICS["mono-400"]["w"].keys())


def esc(s):
    return (s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;"))


def text(x, y, s, key="sans-400", size=16, fill=TEXT, anchor="start", spacing=0, extra="", raw=False):
    """<text> with embedded font. Glyphs the mono font lacks fall back to KSans."""
    content = s if raw else esc(s)
    if key.startswith("mono") and not raw:
        content = "".join(
            esc(ch) if ch in MONO_SAFE else f'<tspan {font_attrs("sans-500")}>{esc(ch)}</tspan>' for ch in s)
    ls = f' letter-spacing="{spacing}"' if spacing else ""
    an = f' text-anchor="{anchor}"' if anchor != "start" else ""
    return f'<text x="{x:.1f}" y="{y:.1f}" {font_attrs(key)} font-size="{size}" fill="{fill}"{an}{ls} {extra}>{content}</text>'


def wrap(s, key, size, width):
    words, lines, cur = s.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if measure(t, key, size) <= width or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


# ------------------------------------------------------------------ document
BASE_STYLE = """
.ease{animation-timing-function:cubic-bezier(.65,0,.35,1)}
"""


def doc(w, h, title, body, style="", defs=""):
    css = font_css(body) + BASE_STYLE + style
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-label="{esc(title)}">\n<title>{esc(title)}</title>\n'
            f'<defs><style>{css}</style>{defs}</defs>\n{body}\n</svg>\n')


def panel(w, h, uid, glow=(0.85, 0.0), glow_op=0.10, r=24, grid=None):
    """Black rounded panel with a soft coral glow, hairline border and a lit top edge."""
    gx, gy = glow
    g = ""
    if grid == "dots":
        g = f'<rect width="{w}" height="{h}" fill="url(#{uid}-dots)" mask="url(#{uid}-fade)"/>'
    elif grid == "lines":
        g = f'<rect width="{w}" height="{h}" fill="url(#{uid}-lines)" mask="url(#{uid}-fade)"/>'
    defs = f"""
<clipPath id="{uid}-clip"><rect width="{w}" height="{h}" rx="{r}"/></clipPath>
<radialGradient id="{uid}-glow" cx="{gx}" cy="{gy}" r="0.75">
  <stop offset="0" stop-color="{ACC}" stop-opacity="{glow_op}"/><stop offset="1" stop-color="{ACC}" stop-opacity="0"/>
</radialGradient>
<linearGradient id="{uid}-edge" x1="0" x2="1">
  <stop offset="0" stop-color="{ACC}" stop-opacity="0"/><stop offset=".5" stop-color="{ACC}" stop-opacity=".55"/>
  <stop offset="1" stop-color="{ACC}" stop-opacity="0"/>
</linearGradient>
<pattern id="{uid}-dots" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="1" cy="1" r="1" fill="#fff" fill-opacity=".07"/></pattern>
<pattern id="{uid}-lines" width="48" height="48" patternUnits="userSpaceOnUse"><path d="M48 0H0V48" fill="none" stroke="#fff" stroke-opacity=".035"/></pattern>
<radialGradient id="{uid}-fadeg" cx=".5" cy=".4" r=".8"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>
<mask id="{uid}-fade"><rect width="{w}" height="{h}" fill="url(#{uid}-fadeg)"/></mask>
"""
    bg = (f'<g clip-path="url(#{uid}-clip)"><rect width="{w}" height="{h}" fill="{BG}"/>'
          f'<rect width="{w}" height="{h}" fill="url(#{uid}-glow)"/>{g}</g>'
          f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="{r}" fill="none" stroke="{LINE}"/>'
          f'<path d="M{r} .5H{w-r}" stroke="url(#{uid}-edge)"/>')
    return defs, bg


def crosshairs(w, h, inset=18, c=DIM):
    out = []
    for x, y in ((inset, inset), (w - inset, inset), (inset, h - inset), (w - inset, h - inset)):
        out.append(f'<path d="M{x-5} {y}H{x+5}M{x} {y-5}V{y+5}" stroke="{c}" stroke-width="1"/>')
    return "".join(out)


def pill(x, y, label, key="mono-400", size=12, color=MUTED, border=LINE2, fill="none", h=28, padx=13, spacing=0):
    w = measure(label, key, size, spacing) + padx * 2
    s = (f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h}" rx="{h/2}" fill="{fill}" stroke="{border}"/>'
         + text(x + padx, y + h / 2 + size * 0.36, label, key, size, color, spacing=spacing))
    return s, w


def pills(x, y, labels, gap=8, **kw):
    out = []
    for lab in labels:
        s, w = pill(x, y, lab, **kw)
        out.append(s)
        x += w + gap
    return "".join(out), x


def spark(cx, cy, r, fill=ACC):
    """Four-point star used as a separator (fonts lack a nice one)."""
    k = r * 0.28
    return (f'<path d="M{cx} {cy-r}Q{cx+k} {cy-k} {cx+r} {cy}Q{cx+k} {cy+k} {cx} {cy+r}'
            f'Q{cx-k} {cy+k} {cx-r} {cy}Q{cx-k} {cy-k} {cx} {cy-r}Z" fill="{fill}"/>')


def smooth_path(pts):
    """Catmull-Rom spline through points -> cubic bezier path."""
    if len(pts) < 2:
        return ""
    d = f"M{pts[0][0]:.1f} {pts[0][1]:.1f}"
    for i in range(len(pts) - 1):
        p0 = pts[i - 1] if i else pts[i]
        p1, p2 = pts[i], pts[i + 1]
        p3 = pts[i + 2] if i + 2 < len(pts) else p2
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += f"C{c1[0]:.1f} {c1[1]:.1f} {c2[0]:.1f} {c2[1]:.1f} {p2[0]:.1f} {p2[1]:.1f}"
    return d


def save(out_dir, name, content):
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name), "w", encoding="utf-8") as f:
        f.write(content)
    print(f"wrote {name} ({len(content)//1024} KB)")
