#!/usr/bin/env python3
"""Builds every static SVG in ../assets.  Run:  python3 tools/build.py"""
import os

from kit import (ACC, ACC_D, ACC_L, BG, DIM, LINE, LINE2, MUTED, PANEL, PANEL2, TEXT, WHITE, crosshairs, doc,
                 esc, font_attrs, measure, panel, pill, pills, save, spark, text, wrap, MONO_SAFE)

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets")
EASE = ".65 0 .35 1"


def mono_spans(s, fill):
    """tspans for mono text; glyphs missing from the mono font fall back to the sans font."""
    out = []
    for ch in s:
        if ch in MONO_SAFE:
            out.append(f'<tspan fill="{fill}">{esc(ch)}</tspan>')
        else:
            out.append(f'<tspan fill="{fill}" {font_attrs("sans-500")}>{esc(ch)}</tspan>')
    return "".join(out)


# ======================================================================= HERO
def hero():
    W, H, u = 1200, 620, "hero"
    defs, bg = panel(W, H, u, glow=(0.8, 0.45), glow_op=0.09, grid="dots")
    defs += f"""
<filter id="{u}-soft" x="-100%" y="-100%" width="300%" height="300%"><feGaussianBlur stdDeviation="70"/></filter>
<filter id="{u}-glow" x="-200%" y="-200%" width="500%" height="500%"><feGaussianBlur stdDeviation="3"/><feMerge><feMergeNode/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<linearGradient id="{u}-sweep" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="260" y2="0">
  <stop offset="0" stop-color="{ACC_L}" stop-opacity="0"/><stop offset=".5" stop-color="{ACC_L}" stop-opacity=".95"/>
  <stop offset="1" stop-color="{ACC_L}" stop-opacity="0"/>
  <animateTransform attributeName="gradientTransform" type="translate" values="-400 0;-400 0;1000 0" keyTimes="0;.55;1"
    dur="7s" repeatCount="indefinite" calcMode="spline" keySplines="0 0 1 1;{EASE}"/>
</linearGradient>"""
    style = f"""
.breathe{{transform-box:fill-box;transform-origin:center;animation:br 7s cubic-bezier(.45,0,.55,1) infinite alternate}}
@keyframes br{{from{{opacity:.55;transform:scale(.92)}}to{{opacity:1;transform:scale(1.06)}}}}
"""
    b = [bg, crosshairs(W, H)]
    b.append(f'<circle class="breathe" cx="960" cy="290" r="170" fill="{ACC}" opacity=".045" filter="url(#{u}-soft)"/>')
    # top bar
    b.append(text(48, 58, "[ KI ]", "mono-600", 12, ACC, spacing=1))
    b.append(text(600, 58, "SOFTWARE ENGINEER — FULL-STACK — AI / ML R&D", "mono-400", 11.5, MUTED, "middle", 2.2))
    b.append(text(1152, 58, "23.81°N  90.41°E", "mono-400", 11.5, DIM, "end", 1))
    b.append(f'<path d="M48 80H1152" stroke="{LINE}"/>')
    # name
    b.append(text(40, 232, "Khairul", "disp-600", 136, WHITE, spacing=-5))
    b.append(text(40, 232, "Khairul", "disp-600", 136, f"url(#{u}-sweep)", spacing=-5))
    b.append(text(48, 372, "Islam.", "serif-it", 158, ACC))
    # descriptor
    desc = ("I design, build and ship full-stack products — SaaS platforms, e-commerce, dashboards "
            "and Wix apps — and research how AI & ML can make them smarter.")
    for i, ln in enumerate(wrap(desc, "sans-400", 19, 600)):
        b.append(text(50, 432 + i * 30, ln, "sans-400", 19, MUTED))
    # meta row
    b.append(f'<path d="M48 520H1152" stroke="{LINE}"/>')
    meta = [("ROLE", "Software Engineer"), ("STACK", "Next.js · Node.js · MongoDB"),
            ("RESEARCH", "AI & Machine Learning"), ("BASED", "Dhaka, Bangladesh")]
    for i, (k, v) in enumerate(meta):
        x = 48 + i * 280
        if i:
            b.append(f'<path d="M{x-16} 536V590" stroke="{LINE}"/>')
        b.append(text(x, 554, k, "mono-400", 10.5, DIM, spacing=2))
        b.append(text(x, 582, v, "sans-500", 16.5, TEXT))
    # neural net
    layers = [800, 892, 984, 1076]
    counts = [3, 4, 4, 2]
    ys = []
    for c in counts:
        sp = 72
        start = 290 - sp * (c - 1) / 2
        ys.append([start + j * sp for j in range(c)])
    edges = []
    for li in range(3):
        for y1 in ys[li]:
            for y2 in ys[li + 1]:
                edges.append(f'M{layers[li]} {y1:.0f}L{layers[li+1]} {y2:.0f}')
    b.append(f'<path d="{" ".join(edges)}" stroke="#ffffff" stroke-opacity=".08" fill="none"/>')
    chains = [(0, 1, 2, 0), (1, 0, 1, 1), (2, 3, 3, 1), (1, 2, 0, 0), (0, 3, 2, 1), (2, 1, 1, 0), (1, 2, 3, 1), (0, 0, 2, 0)]
    for k, ch in enumerate(chains):
        pts = [(layers[i], ys[i][ch[i]]) for i in range(4)]
        d = "M" + " L".join(f"{x} {y:.0f}" for x, y in pts)
        beg = f"{k*0.55:.2f}s"
        b.append(f'<path d="{d}" fill="none" stroke="{ACC}" stroke-width="1.4" opacity="0">'
                 f'<animate attributeName="opacity" values="0;.55;.55;0" keyTimes="0;.15;.7;1" dur="4.4s" begin="{beg}" repeatCount="indefinite"/></path>')
        b.append(f'<circle r="3.6" fill="{ACC_L}" filter="url(#{u}-glow)" opacity="0">'
                 f'<animateMotion path="{d}" dur="4.4s" begin="{beg}" repeatCount="indefinite" calcMode="spline" keyPoints="0;1" keyTimes="0;1" keySplines="{EASE}"/>'
                 f'<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;.1;.85;1" dur="4.4s" begin="{beg}" repeatCount="indefinite"/></circle>')
    for li, x in enumerate(layers):
        for j, y in enumerate(ys[li]):
            out = li == 3
            b.append(f'<circle cx="{x}" cy="{y:.0f}" r="8" fill="{ACC if out else BG}" stroke="{ACC if out else "#3A3A3A"}" stroke-width="1.2"/>')
            if not out:
                b.append(f'<circle cx="{x}" cy="{y:.0f}" r="2.4" fill="#fff" fill-opacity=".55"/>')
            if (li + j) % 2 == 0 or out:
                beg = f"{(li*0.7 + j*0.45):.2f}s"
                b.append(f'<circle cx="{x}" cy="{y:.0f}" r="8" fill="none" stroke="{ACC}" stroke-width="1" opacity="0">'
                         f'<animate attributeName="r" values="8;20" dur="2.8s" begin="{beg}" repeatCount="indefinite" calcMode="spline" keyTimes="0;1" keySplines="0 0 .3 1"/>'
                         f'<animate attributeName="opacity" values=".7;0" dur="2.8s" begin="{beg}" repeatCount="indefinite" calcMode="spline" keyTimes="0;1" keySplines="0 0 .3 1"/></circle>')
    for lab, y in zip(["idea", "data", "code"], ys[0]):
        b.append(text(782, y + 4, lab, "mono-400", 11.5, DIM, "end"))
    for lab, y in zip(["product", "insight"], ys[3]):
        b.append(text(1094, y + 4, lab, "mono-400", 11.5, ACC_L))
    b.append(text(940, 478, "fig. 01 — ideas → models → products", "mono-400", 11, DIM, "middle", 0.5))
    save(OUT, "hero.svg", doc(W, H, "Khairul Islam — Software Engineer, Full-Stack Developer, AI and ML R&D. Dhaka, Bangladesh.",
                              "\n".join(b), style, defs))


# ==================================================================== MARQUEE
def marquee():
    W, H, u = 1200, 132, "mq"
    defs, bg = panel(W, H, u, glow=(0.5, 1.2), glow_op=0.10, r=20)
    defs += f"""<linearGradient id="{u}-f" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/>
<stop offset=".1" stop-color="#fff"/><stop offset=".9" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<mask id="{u}-m"><rect width="{W}" height="{H}" fill="url(#{u}-f)"/></mask>"""
    big = ["Full-Stack Engineering", "SaaS Platforms", "AI & ML Research", "E-commerce", "Wix Apps & Plugins",
           "API Design", "Custom Dashboards", "Real-time Systems"]
    small = ["Next.js", "React", "TypeScript", "Node.js", "Express", "MongoDB", "PostgreSQL", "Python", "PyTorch",
             "TensorFlow", "scikit-learn", "Tailwind", "Redux Toolkit", "Socket.IO", "Wix Velo", "AWS", "Docker",
             "Nginx", "PM2", "GSAP", "Three.js", "Stripe"]
    x, row1 = 0, []
    for it in big:
        row1.append(text(x, 62, it, "disp-600", 30, WHITE, spacing=-0.5))
        x += measure(it, "disp-600", 30, -0.5) + 28
        row1.append(spark(x, 51, 8))
        x += 36
    w1 = round(x)
    x, row2 = 0, []
    for it in small:
        row2.append(text(x, 104, it, "mono-400", 14, MUTED))
        x += measure(it, "mono-400", 14) + 16
        row2.append(text(x, 104, "/", "mono-400", 14, ACC_D))
        x += 26
    w2 = round(x)
    r1, r2 = "".join(row1), "".join(row2)
    body = f"""{bg}
<g clip-path="url(#{u}-clip)" mask="url(#{u}-m)">
  <g><animateTransform attributeName="transform" type="translate" from="0 0" to="-{w1} 0" dur="42s" repeatCount="indefinite"/>
    <g transform="translate(30 0)">{r1}</g><g transform="translate({30+w1} 0)">{r1}</g></g>
  <g><animateTransform attributeName="transform" type="translate" from="-{w2} 0" to="0 0" dur="52s" repeatCount="indefinite"/>
    <g>{r2}</g><g transform="translate({w2} 0)">{r2}</g></g>
</g>
<path d="M30 80H1170" stroke="{LINE}" stroke-dasharray="2 6"/>"""
    save(OUT, "marquee.svg", doc(W, H, "Focus: " + ", ".join(big) + ". Tools: " + ", ".join(small), body, "", defs))


# ==================================================================== BUTTONS
ICON_ARROW = 'M-5 5L5 -5M-3 -5H5V3'


def button(name, idx, cat, label, sub):
    W, H, u = 300, 96, "b" + name
    defs, bg = panel(W, H, u, glow=(1, 0), glow_op=0.14, r=20)
    defs += f"""<linearGradient id="{u}-sh" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/>
<stop offset=".5" stop-color="#fff" stop-opacity=".07"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>"""
    body = f"""{bg}
<g clip-path="url(#{u}-clip)"><rect x="-140" y="0" width="110" height="{H}" fill="url(#{u}-sh)" transform="skewX(-18)">
  <animate attributeName="x" values="-140;-140;440" keyTimes="0;.62;1" dur="5.5s" repeatCount="indefinite" calcMode="spline" keySplines="0 0 1 1;{EASE}"/></rect></g>
{text(24, 32, f"{idx:02d}", "mono-600", 11, ACC, spacing=1)}{text(46, 32, "/ " + cat, "mono-400", 11, DIM, spacing=1.5)}
{text(23, 62, label, "disp-600", 23, WHITE, spacing=-0.3)}
{text(24, 80, sub, "mono-400", 11, MUTED)}
<circle cx="{W-44}" cy="{H/2}" r="22" fill="{BG}" stroke="{LINE2}"/>
<circle cx="{W-44}" cy="{H/2}" r="22" fill="none" stroke="{ACC}" stroke-dasharray="4 134" stroke-linecap="round">
  <animateTransform attributeName="transform" type="rotate" from="0 {W-44} {H/2}" to="360 {W-44} {H/2}" dur="6s" repeatCount="indefinite"/></circle>
<g transform="translate({W-44} {H/2})"><path d="{ICON_ARROW}" fill="none" stroke="{ACC}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
  <animateTransform attributeName="transform" type="translate" values="0 0;2.5 -2.5;0 0" keyTimes="0;.5;1" dur="2.4s" repeatCount="indefinite" calcMode="spline" keySplines="{EASE};{EASE}"/></path></g>"""
    save(OUT, f"btn-{name}.svg", doc(W, H, f"{label}: {sub}", body, "", defs))


# ============================================================ SECTION HEADERS
def section(slug, n, word, italic, caption):
    W, H, u = 1200, 118, "s" + slug
    defs, bg = panel(W, H, u, glow=(0.0, 0.5), glow_op=0.10, r=20)
    defs += f"""<linearGradient id="{u}-run" gradientUnits="userSpaceOnUse" x1="0" x2="220">
<stop offset="0" stop-color="{ACC}" stop-opacity="0"/><stop offset=".7" stop-color="{ACC}"/><stop offset="1" stop-color="{ACC_L}"/>
<animateTransform attributeName="gradientTransform" type="translate" values="-220 0;1200 0" dur="6s" repeatCount="indefinite" calcMode="spline" keyTimes="0;1" keySplines="{EASE}"/></linearGradient>"""
    wx = 120
    ww = measure(word, "disp-600", 46, -1)
    body = f"""{bg}
{text(44, 66, f"{n:02d}", "mono-600", 13, ACC, spacing=1)}
<path d="M72 61H{wx-18}" stroke="{LINE2}"/>
{text(wx, 74, word, "disp-600", 46, WHITE, spacing=-1)}
{text(wx + ww + 14, 74, italic, "serif-it", 50, ACC)}
{text(1156, 58, f"( {n:02d} / 06 )", "mono-400", 11.5, DIM, "end", 1.5)}
{text(1156, 78, caption, "mono-400", 11.5, MUTED, "end", 1)}
<path d="M44 98H1156" stroke="{LINE}"/>
<path d="M44 98H1156" stroke="url(#{u}-run)" stroke-width="1.5"/>"""
    save(OUT, f"sec-{slug}.svg", doc(W, H, f"{n:02d} {word} {italic}", body, "", defs))


# ===================================================================== ABOUT
def about():
    W, H, u = 1200, 570, "ab"
    defs, bg = panel(W, H, u, glow=(0.0, 0.0), glow_op=0.12, grid="lines")
    b = [bg, crosshairs(W, H)]
    b.append(text(48, 70, "PROFILE", "mono-600", 11, ACC, spacing=3))
    b.append(text(48, 134, "I turn ideas into", "disp-600", 38, WHITE, spacing=-0.8))
    b.append(text(48, 184, "production software", "serif-it", 46, ACC))
    b.append(text(48, 230, "and research how AI", "disp-600", 38, WHITE, spacing=-0.8))
    b.append(text(48, 276, "can make it smarter.", "disp-600", 38, WHITE, spacing=-0.8))
    rows = [("NAME", "Khairul Islam"), ("ROLE", "Software Engineer · Full-Stack"), ("RESEARCH", "AI & Machine Learning"),
            ("BASED", "Dhaka, Bangladesh"), ("CHANNEL", "YouTube — SciKodeX")]
    for i, (k, v) in enumerate(rows):
        y = 340 + i * 44
        b.append(f'<path d="M48 {y-26}H540" stroke="{LINE}"/>')
        b.append(text(48, y, k, "mono-400", 10.5, DIM, spacing=2))
        b.append(text(168, y, v, "sans-500", 16, TEXT))
    b.append(f'<path d="M48 {340+5*44-26}H540" stroke="{LINE}"/>')
    # expertise
    ex = ["Full-Stack Web Development", "SaaS Application Development", "E-commerce Development",
          "Wix App & Plugin Development", "Custom Dashboard Development", "API Development & Integration",
          "Database Design & Management", "Website Performance Optimization", "Responsive Web Design",
          "Server Management & Deployment"]
    x0, top, rh = 600, 92, 44
    b.append(text(x0, 70, "CORE EXPERTISE", "mono-600", 11, ACC, spacing=3))
    b.append(text(1152, 70, "10 disciplines", "mono-400", 11, DIM, "end", 1))
    # moving highlight
    n = len(ex)
    vals, kts = [], []
    for i in range(n):
        vals += [f"0 {i*rh}", f"0 {i*rh}"]
        kts += [i / n, (i + 0.8) / n]
    vals.append("0 0")
    kts.append(1)
    kts = [min(1, k) for k in kts]
    splines = ";".join(("0 0 1 1" if j % 2 == 0 else EASE) for j in range(len(vals) - 1))
    b.append(f'<g><animateTransform attributeName="transform" type="translate" values="{";".join(vals)}" '
             f'keyTimes="{";".join(f"{k:.4f}" for k in kts)}" calcMode="spline" keySplines="{splines}" dur="{n*1.6}s" repeatCount="indefinite"/>'
             f'<rect x="{x0}" y="{top}" width="552" height="{rh}" fill="{ACC}" fill-opacity=".07"/>'
             f'<rect x="{x0}" y="{top}" width="2" height="{rh}" fill="{ACC}"/></g>')
    for i, e in enumerate(ex):
        y = top + i * rh
        b.append(text(x0 + 18, y + 28, f"{i+1:02d}", "mono-400", 12, ACC))
        b.append(text(x0 + 62, y + 28.5, e, "sans-500", 16.5, TEXT))
        b.append(f'<g transform="translate({1134} {y+23})"><path d="{ICON_ARROW}" transform="scale(.8)" fill="none" stroke="{DIM}" stroke-width="1.6" stroke-linecap="round"/></g>')
        b.append(f'<path d="M{x0} {y+rh}H1152" stroke="{LINE}"/>')
    b.append(f'<path d="M{x0} {top}H1152" stroke="{LINE}"/>')
    save(OUT, "about.svg", doc(W, H, "About Khairul Islam: turns ideas into production software and researches AI. Core expertise: " + ", ".join(ex),
                               "\n".join(b), "", defs))


# ==================================================================== WHOAMI
import re


def highlight(line):
    toks = []
    pat = re.compile(r'(//.*$)|("(?:[^"\\]|\\.)*")|\b(const|export|default|as)\b|([A-Za-z_]\w*)(?=\s*:)|([A-Za-z_]\w*)|(\s+)|(.)')
    for m in pat.finditer(line):
        com, st, kw, key, ident, ws, other = m.groups()
        if com:
            toks.append((com, DIM))
        elif st:
            toks.append((st, ACC_L))
        elif kw:
            toks.append((kw, ACC))
        elif key:
            toks.append((key, WHITE))
        elif ident:
            toks.append((ident, ACC if ident == "khairul" else TEXT))
        elif ws:
            toks.append((ws, TEXT))
        else:
            toks.append((other, DIM))
    return "".join(mono_spans(t, c) for t, c in toks)


def whoami():
    code = '''// khairul.ts
const khairul = {
  name: "Khairul Islam",
  role: ["Software Engineer", "Full-Stack Developer"],
  research: ["AI", "Machine Learning"],
  based: "Dhaka, Bangladesh",
  stack: {
    languages: ["TypeScript", "JavaScript", "Python", "PHP"],
    frontend:  ["Next.js", "React", "Tailwind CSS", "shadcn/ui"],
    backend:   ["Node.js", "Express.js", "REST", "Socket.IO"],
    data:      ["MongoDB", "Mongoose", "MySQL", "PostgreSQL"],
    ml:        ["PyTorch", "TensorFlow", "scikit-learn", "Pandas"],
    platforms: ["Wix Studio", "Velo", "WordPress", "Webflow"],
    devops:    ["AWS EC2", "Nginx", "PM2", "Docker", "Vercel"],
  },
  builds: ["SaaS", "E-commerce", "Dashboards", "Wix Apps"],
  contact: "khairul4102.bd@gmail.com",
} as const;

export default khairul;'''.split("\n")
    W, lh, top = 1200, 25, 100
    H = top + len(code) * lh + 34
    u = "wh"
    defs, bg = panel(W, H, u, glow=(1, 0), glow_op=0.10)
    b = [bg, f'<g clip-path="url(#{u}-clip)"><rect width="{W}" height="54" fill="{PANEL}"/></g>',
         f'<path d="M0 54H{W}" stroke="{LINE}"/>']
    for i, c in enumerate(["#3A3A3A", "#3A3A3A", ACC]):
        b.append(f'<circle cx="{30+i*20}" cy="27" r="5.5" fill="{c}"/>')
    b.append(f'<rect x="102" y="12" width="140" height="42" rx="10" fill="{BG}" stroke="{LINE}"/><rect x="103" y="46" width="138" height="10" fill="{BG}"/>')
    b.append(text(122, 38, "khairul.ts", "mono-400", 12.5, TEXT))
    b.append(f'<circle cx="224" cy="33" r="3.5" fill="{ACC}"/>')
    b.append(text(1170, 36, "TypeScript  ·  UTF-8  ·  LF", "mono-400", 11, DIM, "end"))
    b.append(f'<path d="M78 64V{H-14}" stroke="{LINE}"/>')
    b.append(f'<rect x="1" y="{top+lh-18}" width="{W-2}" height="{lh}" fill="{ACC}" fill-opacity=".05"/>')
    for i, ln in enumerate(code):
        y = top + i * lh
        b.append(text(62, y, str(i + 1), "mono-400", 12, DIM, "end"))
        b.append(f'<text x="96" y="{y}" {font_attrs("mono-400")} font-size="15.5" xml:space="preserve">{highlight(ln)}</text>')
    ly = top + (len(code) - 1) * lh
    cx = 96 + measure(code[-1], "mono-400", 15.5) + 3
    b.append(f'<rect x="{cx:.0f}" y="{ly-15}" width="9" height="19" fill="{ACC}"><animate attributeName="opacity" values="1;1;0;0" keyTimes="0;.5;.5;1" dur="1.1s" repeatCount="indefinite"/></rect>')
    save(OUT, "whoami.svg", doc(W, H, "Profile written as a TypeScript object", "\n".join(b), "", defs))


# ===================================================================== STACK
STACK = [
    ("Languages", [("Js", "JavaScript", 1), ("Ts", "TypeScript", 1), ("Py", "Python", 1), ("Ph", "PHP", 0), ("Sq", "SQL", 0)]),
    ("Frontend", [("Re", "React", 1), ("Nx", "Next.js", 1), ("Ht", "HTML5", 0), ("Cs", "CSS3", 0)]),
    ("UI Kits", [("Tw", "Tailwind CSS", 1), ("Sh", "shadcn/ui", 0), ("Bs", "Bootstrap", 0)]),
    ("State", [("Rx", "Redux Toolkit", 1), ("Rq", "RTK Query", 0)]),
    ("Motion & 3D", [("Fm", "Framer Motion", 0), ("Gs", "GSAP", 0), ("Th", "Three.js", 0)]),
    ("Backend", [("No", "Node.js", 1), ("Ex", "Express.js", 1), ("Ra", "REST APIs", 0), ("Gq", "GraphQL", 0), ("Fa", "FastAPI", 0)]),
    ("Real-time", [("Io", "Socket.IO", 0), ("Ws", "WebSocket", 0)]),
    ("Auth", [("Jw", "JWT", 0), ("Oa", "OAuth", 0), ("Bc", "bcrypt", 0)]),
    ("Data", [("Mg", "MongoDB", 1), ("Mo", "Mongoose", 0), ("My", "MySQL", 0), ("Pg", "PostgreSQL", 0), ("Rd", "Redis", 0)]),
    ("AI·ML Research", [("Np", "NumPy", 0), ("Pd", "Pandas", 0), ("Sk", "scikit-learn", 0), ("Tf", "TensorFlow", 0),
                          ("Pt", "PyTorch", 0), ("Ke", "Keras", 0), ("Cv", "OpenCV", 0), ("Hf", "Hugging Face", 0),
                          ("Lc", "LangChain", 0), ("Ai", "OpenAI API", 0), ("Ju", "Jupyter", 0), ("Mp", "Matplotlib", 0)]),
    ("AI Dev Tools", [("Gp", "ChatGPT", 0), ("Cl", "Claude", 0), ("Cx", "Codex", 0)]),
    ("Platforms", [("Wx", "Wix", 1), ("St", "Wix Studio", 0), ("Ve", "Velo", 1), ("Wp", "WordPress", 0), ("Wf", "Webflow", 0)]),
    ("Payments", [("Sp", "Stripe", 0), ("Wy", "Wix Payments", 0), ("Sc", "SSLCommerz", 0)]),
    ("DevOps & Cloud", [("Aw", "AWS EC2", 1), ("Vp", "VPS", 0), ("Ng", "Nginx", 0), ("P2", "PM2", 0), ("Vc", "Vercel", 0),
                        ("Dk", "Docker", 0), ("Lx", "Linux", 0), ("Ga", "GitHub Actions", 0)]),
    ("Tools", [("Gt", "Git", 1), ("Gh", "GitHub", 0), ("Fg", "Figma", 0), ("Xd", "Adobe XD", 0), ("Vs", "VS Code", 0),
               ("Pm", "Postman", 0), ("Nm", "npm", 0)]),
]


def stack():
    W, u = 1200, "st"
    cols, pad, gap = 12, 40, 8
    tw_ = (W - pad * 2 - gap * (cols - 1)) / cols
    th = 98
    top = 104
    cells = []
    for cat, items in STACK:
        cells.append(("cat", cat, len(items)))
        for sym, name, core in items:
            cells.append(("el", sym, name, core))
    n_el = sum(len(i) for _, i in STACK)
    rows = (len(cells) + cols - 1) // cols
    H = top + rows * (th + gap) - gap + 44
    defs, bg = panel(W, H, u, glow=(0.5, 0.0), glow_op=0.10, grid="lines")
    style = """
.gl{opacity:0;animation:wv 9s cubic-bezier(.45,0,.55,1) infinite}
@keyframes wv{0%{opacity:0}5%{opacity:1}13%{opacity:0}100%{opacity:0}}
"""
    b = [bg]
    b.append(text(pad, 62, "PERIODIC TABLE OF THE STACK", "mono-600", 11.5, ACC, spacing=3))
    # legend
    lx = W - pad
    leg = [("Category", "cat"), ("Toolkit", "el"), ("Core · daily driver", "core")]
    for lab, kind in leg:
        wl = measure(lab, "mono-400", 11)
        lx -= wl
        b.append(text(lx, 62, lab, "mono-400", 11, MUTED))
        lx -= 22
        if kind == "cat":
            b.append(f'<rect x="{lx}" y="51" width="13" height="13" rx="3" fill="{ACC}"/>')
        elif kind == "el":
            b.append(f'<rect x="{lx}" y="51" width="13" height="13" rx="3" fill="{PANEL}" stroke="{LINE2}"/>')
        else:
            b.append(f'<rect x="{lx}" y="51" width="13" height="13" rx="3" fill="{ACC}" fill-opacity=".1" stroke="{ACC}"/>')
        lx -= 26
    num = 0
    for idx, c in enumerate(cells):
        r, k = divmod(idx, cols)
        x = pad + k * (tw_ + gap)
        y = top + r * (th + gap)
        delay = (r + k) * 0.11
        if c[0] == "cat":
            _, cat, cnt = c
            b.append(f'<rect x="{x:.1f}" y="{y}" width="{tw_:.1f}" height="{th}" rx="10" fill="{ACC}"/>')
            words = cat.upper().replace(" / ", "/ ").split(" ")
            lines, cur = [], ""
            for w in words:
                t = (cur + " " + w).strip()
                if measure(t, "mono-600", 9.5, 0.6) <= tw_ - 16 or not cur:
                    cur = t
                else:
                    lines.append(cur)
                    cur = w
            lines.append(cur)
            for j, ln in enumerate(lines[:3]):
                b.append(text(x + 9, y + 20 + j * 13, ln, "mono-600", 9.5, BG, spacing=0.6))
            b.append(text(x + 8, y + th - 12, f"{cnt:02d}", "disp-300", 34, BG, spacing=-1))
        else:
            _, sym, name, core = c
            num += 1
            stroke = ACC if core else LINE2
            fill = f'fill="{ACC}" fill-opacity=".07"' if core else f'fill="{PANEL}"'
            b.append(f'<rect x="{x:.1f}" y="{y}" width="{tw_:.1f}" height="{th}" rx="10" {fill} stroke="{stroke}" stroke-opacity="{".8" if core else "1"}"/>')
            b.append(text(x + 9, y + 18, f"{num:02d}", "mono-400", 9.5, DIM))
            if core:
                b.append(f'<circle cx="{x+tw_-12:.1f}" cy="{y+14}" r="3" fill="{ACC}"/>')
            b.append(text(x + 8, y + 59, sym, "disp-600", 32, ACC if core else WHITE, spacing=-0.5))
            fs = 10.5
            while measure(name, "sans-400", fs) > tw_ - 16 and fs > 8:
                fs -= 0.25
            b.append(text(x + 9, y + 82, name, "sans-400", fs, MUTED if not core else TEXT))
        b.append(f'<rect class="gl" style="animation-delay:{delay:.2f}s" x="{x:.1f}" y="{y}" width="{tw_:.1f}" height="{th}" rx="10" fill="none" stroke="{ACC_L}" stroke-width="1.4"/>')
    # summary in trailing empty cells
    used = len(cells)
    free = rows * cols - used
    if free >= 3:
        k0 = used % cols
        x = pad + k0 * (tw_ + gap)
        y = top + (rows - 1) * (th + gap)
        wbox = free * (tw_ + gap) - gap
        b.append(f'<rect x="{x:.1f}" y="{y}" width="{wbox:.1f}" height="{th}" rx="10" fill="none" stroke="{LINE2}" stroke-dasharray="3 5"/>')
        b.append(text(x + 22, y + 58, f"{n_el}", "disp-600", 40, WHITE, spacing=-1))
        nx = x + 22 + measure(str(n_el), "disp-600", 40, -1) + 10
        b.append(text(nx, y + 58, "technologies", "serif-it", 34, ACC))
        b.append(text(x + 22, y + 80, f"ACROSS {len(STACK)} DOMAINS — ENGINEERING TO RESEARCH", "mono-400", 10, DIM, spacing=1.5))
    title = "Tech stack: " + "; ".join(f"{c}: {', '.join(n for _, n, _ in it)}" for c, it in STACK)
    save(OUT, "stack.svg", doc(W, H, title, "\n".join(b), style, defs))


# =================================================================== PROCESS
def icon(kind, cx, cy):
    s = f'fill="none" stroke="{ACC}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"'
    if kind == "dream":
        p = (f'<path d="M-7 6C-12 2 -13 -10 -4 -14C4 -17 12 -11 11 -3C10 2 7 4 6 7V10H-6V7Z" {s}/>'
             f'<path d="M-5 14H5M-3 18H3" {s}/><path d="M-17 -16L-13 -13M17 -16L13 -13M0 -24V-20" {s}/>')
    elif kind == "research":
        p = (f'<circle cx="-3" cy="-3" r="12" {s}/><path d="M6 6L16 16" {s}/>'
             f'<path d="M-10 0L-6 -5L-2 -1L4 -8" {s}/>')
    elif kind == "build":
        p = f'<path d="M-8 -11L-18 0L-8 11M8 -11L18 0L8 11M3 -15L-3 15" {s}/>'
    else:
        p = (f'<path d="M0 -18C7 -12 9 -2 6 8H-6C-9 -2 -7 -12 0 -18Z" {s}/><circle cx="0" cy="-5" r="3" {s}/>'
             f'<path d="M-6 3L-12 10V14L-6 10M6 3L12 10V14L6 10M-2 12V17M2 12V17" {s}/>')
    return f'<g transform="translate({cx} {cy})">{p}</g>'


def process():
    W, H, u = 1200, 560, "pr"
    defs, bg = panel(W, H, u, glow=(0.5, 0.0), glow_op=0.12, grid="dots")
    defs += f'<filter id="{u}-g" x="-300%" y="-300%" width="700%" height="700%"><feGaussianBlur stdDeviation="4"/><feMerge><feMergeNode/><feMergeNode in="SourceGraphic"/></feMerge></filter>'
    stages = [
        ("Dream", "dream", "Start from the problem and the people. Sketch flows, wireframes and the shape of the product before any code.",
         ["Figma", "Adobe XD", "User flows"]),
        ("Research", "research", "Validate the idea with data. Explore models and feasibility in notebooks, measure what matters.",
         ["Python", "Jupyter", "PyTorch", "scikit-learn"]),
        ("Build", "build", "Type-safe, full-stack implementation: UI, APIs, data models, real-time and payments.",
         ["Next.js", "TypeScript", "Node.js", "MongoDB"]),
        ("Deploy", "deploy", "Ship to cloud servers, watch it in production, iterate and keep it fast.",
         ["AWS EC2", "Nginx", "PM2", "Vercel"]),
    ]
    colw = 282
    xs = [48 + i * colw for i in range(4)]
    ty = 196
    b = [bg, crosshairs(W, H)]
    # track
    b.append(f'<path d="M48 {ty}H1152" stroke="{LINE2}"/>')
    D = 9
    kt = [0, .10, .24, .34, .48, .58, .72, .88, 1]
    nodes_x = [x + 7 for x in xs]
    pos = [nodes_x[0], nodes_x[0], nodes_x[1], nodes_x[1], nodes_x[2], nodes_x[2], nodes_x[3], nodes_x[3], nodes_x[3]]
    spl = ";".join(["0 0 1 1", EASE, "0 0 1 1", EASE, "0 0 1 1", EASE, "0 0 1 1", "0 0 1 1"])
    ktxt = ";".join(f"{k:.2f}" for k in kt)
    widths = ";".join(f"{p - nodes_x[0]:.0f}" for p in pos[:-1]) + ";0"
    b.append(f'<rect x="{nodes_x[0]}" y="{ty-1}" width="{nodes_x[3]-nodes_x[0]}" height="2" fill="{ACC}">'
             f'<animate attributeName="width" values="{widths}" keyTimes="{ktxt}" calcMode="spline" keySplines="{spl}" dur="{D}s" repeatCount="indefinite"/></rect>')
    cxs = ";".join(f"{p:.0f}" for p in pos[:-1]) + f";{nodes_x[0]}"
    b.append(f'<circle cx="{nodes_x[3]}" cy="{ty}" r="5" fill="{ACC_L}" filter="url(#{u}-g)">'
             f'<animate attributeName="cx" values="{cxs}" keyTimes="{ktxt}" calcMode="spline" keySplines="{spl}" dur="{D}s" repeatCount="indefinite"/></circle>')
    arrive = [0, .24, .48, .72]
    for i, ((title, ic, desc, tools), x) in enumerate(zip(stages, xs)):
        nx = nodes_x[i]
        b.append(text(x, 74, f"PHASE {i+1:02d}", "mono-400", 11, DIM, spacing=2.5))
        b.append(icon(ic, x + 232, 64))
        b.append(text(x - 2, 146, title, "disp-600", 46, WHITE, spacing=-1.2))
        b.append(text(x + measure(title, "disp-600", 46, -1.2) + 1, 146, ".", "serif-it", 54, ACC))
        b.append(f'<circle cx="{nx}" cy="{ty}" r="7" fill="{BG}" stroke="{LINE2}" stroke-width="1.5"/>')
        a = arrive[i]
        if i == 0:
            vals, kts = "1;1;0;0", "0;.88;.92;1"
        else:
            vals, kts = f"0;0;1;1;0;0", f"0;{a:.2f};{a+.03:.2f};.88;.92;1"
        b.append(f'<circle cx="{nx}" cy="{ty}" r="7" fill="{ACC}" opacity="{1 if i == 0 else 0}">'
                 f'<animate attributeName="opacity" values="{vals}" keyTimes="{kts}" dur="{D}s" repeatCount="indefinite"/></circle>')
        b.append(f'<circle cx="{nx}" cy="{ty}" r="7" fill="none" stroke="{ACC}" opacity="0">'
                 f'<animate attributeName="r" values="7;7;22;22" keyTimes="0;{a:.2f};{min(a+.12,1):.2f};1" dur="{D}s" repeatCount="indefinite"/>'
                 f'<animate attributeName="opacity" values="0;0;.8;0;0" keyTimes="0;{a:.2f};{a+.01:.2f};{min(a+.12,1):.2f};1" dur="{D}s" repeatCount="indefinite"/></circle>')
        for j, ln in enumerate(wrap(desc, "sans-400", 15.5, 246)):
            b.append(text(x, 252 + j * 25, ln, "sans-400", 15.5, MUTED))
        b.append(text(x, 382, "TOOLS", "mono-400", 10, DIM, spacing=2.5))
        px, py = x, 396
        for t in tools:
            wpx = measure(t, "mono-400", 11.5) + 24
            if px + wpx > x + 250:
                px, py = x, py + 36
            s, wpx = pill(px, py, t, "mono-400", 11.5, TEXT if i == 2 else MUTED, LINE2, h=28, padx=12)
            b.append(s)
            px += wpx + 7
    b.append(f'<path d="M48 486H1152" stroke="{LINE}"/>')
    b.append(text(48, 518, "// loop: every release feeds the next dream", "mono-400", 11.5, DIM))
    b.append(text(1152, 518, "DREAM → RESEARCH → BUILD → DEPLOY", "mono-600", 11.5, ACC, "end", 2))
    save(OUT, "process.svg", doc(W, H, "Process: Dream, Research, Build, Deploy", "\n".join(b), "", defs))


# ================================================================== TERMINAL
def terminal():
    W, u = 1200, "tm"
    lines = [
        ("cmd", "git push origin main"),
        ("ok", "✓ pushed  main → origin   (khairul1036/medisoft)"),
        ("cmd", "npm run build"),
        ("ok", "✓ Next.js compiled successfully · type-check passed"),
        ("cmd", 'ssh deploy@ec2 "cd app && git pull && npm ci"'),
        ("info", "→ dependencies installed"),
        ("cmd", "pm2 reload medisoft --update-env"),
        ("ok", "✓ [PM2] process reloaded · status online"),
        ("cmd", "sudo nginx -t && sudo systemctl reload nginx"),
        ("ok", "✓ nginx: configuration ok · reloaded"),
        ("done", "▲ deployed → https://medisoft.site"),
    ]
    lh, top = 29, 104
    H = top + len(lines) * lh + 30
    defs, bg = panel(W, H, u, glow=(1, 1), glow_op=0.10)
    D = 16.0
    clips, out = [], []
    t = 0.4
    for i, (kind, txt) in enumerate(lines):
        y = top + i * lh
        if kind == "cmd":
            dur = max(0.5, len(txt) * 0.032)
            start, end = t, t + dur
            t = end + 0.35
            spans = (mono_spans("khairul", ACC) + mono_spans("@", DIM) + mono_spans("dev", TEXT) + mono_spans(" ~ ", DIM)
                     + mono_spans("$ ", ACC) + mono_spans(txt, WHITE))
            full = measure("khairul@dev ~ $ " + txt, "mono-400", 15) + 24
        else:
            start, end = t, t + 0.05
            t = end + 0.45
            col = {"ok": ACC_L, "info": MUTED, "done": WHITE}[kind]
            spans = mono_spans("  " + txt, col)
            full = measure("  " + txt, "mono-400", 15) + 24
        a, bb = 0.15 + start / D * 0.83, 0.15 + end / D * 0.83
        cid = f"{u}c{i}"
        clips.append(f'<clipPath id="{cid}"><rect x="44" y="{y-21}" height="{lh}" width="{full:.0f}">'
                     f'<animate attributeName="width" values="{full:.0f};{full:.0f};0;0;{full:.0f};{full:.0f}" keyTimes="0;.11;.12;{a:.4f};{bb:.4f};1" dur="{D}s" repeatCount="indefinite"/></rect></clipPath>')
        wt = "mono-600" if kind == "done" else "mono-400"
        out.append(f'<text x="44" y="{y}" {font_attrs(wt)} font-size="15" xml:space="preserve" clip-path="url(#{cid})">{spans}</text>')
    defs += "".join(clips)
    b = [bg, f'<g clip-path="url(#{u}-clip)"><rect width="{W}" height="56" fill="{PANEL}"/></g>', f'<path d="M0 56H{W}" stroke="{LINE}"/>']
    for i, c in enumerate(["#3A3A3A", "#3A3A3A", ACC]):
        b.append(f'<circle cx="{30+i*20}" cy="28" r="5.5" fill="{c}"/>')
    b.append(text(600, 33, "deploy.log — khairul@dev: ~/medisoft", "mono-400", 12, MUTED, "middle"))
    b.append(text(1170, 33, "zsh", "mono-400", 11, DIM, "end"))
    b += out
    save(OUT, "terminal.svg", doc(W, H, "Illustrative deploy log: git push, build, deploy to AWS EC2 with PM2 and Nginx", "\n".join(b), "", defs))


# ================================================================== PROJECTS
G1, G2, G3 = "#2A2A2A", "#3A3A3A", "#555555"


def bar(x, y, w, c=G2, op="1", h=6):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h/2}" fill="{c}" fill-opacity="{op}"/>'


def scene_medisoft():
    s = [f'<rect x="40" y="70" width="92" height="134" rx="8" fill="{PANEL2}"/>']
    for i in range(5):
        s.append(bar(52, 86 + i * 22, 64 if i else 52, ACC if i == 0 else G2))
    for i, k in enumerate(["SALES", "STOCK", "EXPIRY"]):
        x = 144 + i * 112
        s.append(f'<rect x="{x}" y="70" width="102" height="48" rx="8" fill="{PANEL2}"/>')
        s.append(text(x + 10, 88, k, "mono-400", 8.5, ACC if i == 2 else MUTED, spacing=1))
        s.append(bar(x + 10, 100, 54, ACC if i == 0 else G3))
    s.append(f'<circle cx="456" cy="84" r="4" fill="{ACC}"><animate attributeName="r" values="3;6;3" dur="1.8s" repeatCount="indefinite" calcMode="spline" keyTimes="0;.5;1" keySplines="{EASE};{EASE}"/></circle>')
    s.append(f'<rect x="144" y="126" width="326" height="78" rx="8" fill="{PANEL2}"/>')
    hs = [26, 40, 24, 48, 36, 54, 32, 46, 60, 44]
    for i, hh in enumerate(hs):
        x = 156 + i * 30
        top = 196 - hh
        c = ACC if i == 8 else G3
        s.append(f'<rect x="{x}" y="{top}" width="16" height="{hh}" rx="3" fill="{c}">'
                 f'<animate attributeName="height" values="{hh};{hh*0.55:.0f};{hh}" dur="5s" begin="{i*0.12:.2f}s" repeatCount="indefinite" calcMode="spline" keyTimes="0;.5;1" keySplines="{EASE};{EASE}"/>'
                 f'<animate attributeName="y" values="{top};{196-hh*0.55:.0f};{top}" dur="5s" begin="{i*0.12:.2f}s" repeatCount="indefinite" calcMode="spline" keyTimes="0;.5;1" keySplines="{EASE};{EASE}"/></rect>')
    s.append(f'<rect x="480" y="70" width="80" height="134" rx="8" fill="{PANEL2}"/>')
    s.append(text(490, 88, "POS", "mono-400", 8.5, MUTED, spacing=1))
    for i in range(5):
        s.append(bar(490, 100 + i * 14, 40 + (i % 3) * 8))
    s.append(f'<rect x="490" y="178" width="60" height="18" rx="5" fill="{ACC}"/>')
    return "".join(s)


def scene_exdex():
    s = []
    for i, n in enumerate(["TO DO", "IN PROGRESS", "DONE"]):
        x = 44 + i * 176
        s.append(f'<rect x="{x}" y="70" width="164" height="134" rx="8" fill="{PANEL2}"/>')
        s.append(text(x + 10, 88, n, "mono-400", 8.5, ACC if i == 1 else MUTED, spacing=1))
        for j in range(2 if i != 1 else 1):
            y = 98 + j * 50
            s.append(f'<rect x="{x+8}" y="{y}" width="148" height="42" rx="6" fill="{BG}" stroke="{LINE}"/>')
            s.append(bar(x + 18, y + 13, 90 - j * 20, G3))
            s.append(bar(x + 18, y + 26, 50, G2))
            s.append(f'<circle cx="{x+140}" cy="{y+21}" r="7" fill="{G2}"/>')
    s.append(f'<g><animateTransform attributeName="transform" type="translate" values="0 0;0 0;176 0;176 0;0 0" keyTimes="0;.25;.5;.9;1" '
             f'calcMode="spline" keySplines="0 0 1 1;{EASE};0 0 1 1;{EASE}" dur="6s" repeatCount="indefinite"/>'
             f'<rect x="228" y="148" width="148" height="42" rx="6" fill="{ACC}" fill-opacity=".12" stroke="{ACC}"/>'
             f'{bar(238, 161, 80, ACC_L)}{bar(238, 174, 50, ACC, ".6")}<circle cx="360" cy="169" r="7" fill="{ACC}"/></g>')
    return "".join(s)


def scene_cloudvault():
    s = [f'<rect x="40" y="70" width="104" height="134" rx="8" fill="{PANEL2}"/>']
    for i, n in enumerate(["Files", "Shared", "API"]):
        s.append(text(54, 92 + i * 22, n, "mono-400", 10, ACC if i == 0 else MUTED))
    s.append(f'<rect x="52" y="166" width="80" height="26" rx="6" fill="{ACC}"/>')
    s.append(text(92, 183, "UPLOAD", "mono-600", 9.5, BG, "middle", 1))
    for i in range(8):
        x = 158 + (i % 4) * 100
        y = 76 + (i // 4) * 60
        hi = i == 1
        if i < 3:
            s.append(f'<path d="M{x} {y+8}h22l6 6h50v30h-78z" fill="{ACC if hi else G1}" fill-opacity="{".25" if hi else "1"}" stroke="{ACC if hi else G2}"/>')
        else:
            s.append(f'<path d="M{x+18} {y}h30l12 12v38h-42z" fill="{G1}" stroke="{G2}"/>')
    s.append(f'<rect x="158" y="190" width="360" height="6" rx="3" fill="{G1}"/>')
    s.append(f'<rect x="158" y="190" width="360" height="6" rx="3" fill="{ACC}"><animate attributeName="width" values="360;0;360;360" keyTimes="0;.02;.7;1" dur="4s" repeatCount="indefinite" calcMode="spline" keySplines="0 0 1 1;{EASE};0 0 1 1"/></rect>')
    s.append(f'<rect x="450" y="108" width="106" height="22" rx="11" fill="{BG}" stroke="{ACC}"/>')
    s.append(text(503, 123, "public link ✓", "mono-400", 9.5, ACC_L, "middle"))
    return "".join(s)


def scene_syncer():
    s = [f'<rect x="40" y="70" width="150" height="134" rx="8" fill="{PANEL2}"/>',
         text(52, 88, "REST API · JSON", "mono-400", 8.5, MUTED, spacing=1)]
    for i, l in enumerate(['{', '  "id": 101,', '  "title": "…",', '  "price": 24,', '  "sku": "A-7"', '}']):
        s.append(f'<text x="52" y="{106 + i*15}" {font_attrs("mono-400")} font-size="10" xml:space="preserve">{mono_spans(l, ACC_L if ":" in l else MUTED)}</text>')
    s.append(f'<rect x="410" y="70" width="150" height="134" rx="8" fill="{PANEL2}"/>')
    s.append(text(422, 88, "WIX COLLECTION", "mono-400", 8.5, ACC, spacing=1))
    for i in range(4):
        y = 100 + i * 24
        s.append(f'<rect x="420" y="{y}" width="130" height="18" rx="4" fill="{BG}" stroke="{LINE}"/>{bar(428, y+6, 50, G3)}{bar(500, y+6, 36, ACC, ".6")}')
    for i, (a, bb) in enumerate([("id", "_id"), ("title", "name"), ("price", "price"), ("sku", "sku")]):
        y = 98 + i * 26
        s.append(f'<rect x="216" y="{y}" width="168" height="20" rx="10" fill="{BG}" stroke="{LINE2}"/>')
        s.append(text(300, y + 14, f"{a} → {bb}", "mono-400", 10, TEXT, "middle"))
    s.append(f'<path d="M190 137H216M384 137H410" stroke="{ACC}" stroke-dasharray="3 4"/>')
    s.append(f'<circle r="4" fill="{ACC}"><animateMotion path="M190 137H410" dur="2.6s" repeatCount="indefinite" calcMode="spline" keyPoints="0;1" keyTimes="0;1" keySplines="{EASE}"/></circle>')
    s.append(f'<rect x="250" y="72" width="100" height="18" rx="9" fill="{BG}" stroke="{ACC}"/>')
    s.append(text(300, 85, "no duplicates ✓", "mono-400", 9, ACC_L, "middle"))
    return "".join(s)


def project(idx, name, file, url_label, kind, live, desc, tags, scene):
    W, H, u = 600, 470, "pj" + str(idx)
    defs, bg = panel(W, H, u, glow=(0.9, 0.0), glow_op=0.13)
    b = [bg]
    b.append(f'<rect x="24" y="24" width="552" height="212" rx="14" fill="{BG}" stroke="{LINE}"/>')
    b.append(f'<path d="M24 58H576" stroke="{LINE}"/>')
    for i in range(3):
        b.append(f'<circle cx="{44+i*15}" cy="41" r="4" fill="#333"/>')
    b.append(f'<rect x="190" y="31" width="220" height="20" rx="10" fill="{PANEL2}"/>')
    b.append(text(300, 45, url_label, "mono-400", 10, MUTED, "middle"))
    b.append(f'<g transform="translate(0 -2)">{scene}</g>')
    b.append(text(28, 280, f"{idx:02d}", "mono-600", 11.5, ACC, spacing=1))
    b.append(text(54, 280, "/  " + kind, "mono-400", 11.5, DIM, spacing=2))
    if live:
        s, wl = pill(0, 0, "LIVE", "mono-600", 10, ACC, ACC, h=22, padx=22, spacing=1.5)
        b.append(f'<g transform="translate({W-28-wl} 264)">{s}<circle cx="12" cy="11" r="3.5" fill="{ACC}">'
                 f'<animate attributeName="opacity" values="1;.3;1" keyTimes="0;.5;1" dur="2s" repeatCount="indefinite" calcMode="spline" keySplines="{EASE};{EASE}"/></circle></g>')
    b.append(text(26, 328, name, "disp-600", 36, WHITE, spacing=-1))
    for i, ln in enumerate(wrap(desc, "sans-400", 15, 540)):
        b.append(text(28, 362 + i * 23, ln, "sans-400", 15, MUTED))
    tg, _ = pills(28, 414, tags, 7, key="mono-400", size=11, color=TEXT, border=LINE2, h=28, padx=12)
    b.append(tg)
    save(OUT, file, doc(W, H, f"{name}: {desc}", "\n".join(b), "", defs))


# ==================================================================== FOOTER
def footer():
    W, H, u = 1200, 440, "ft"
    defs, bg = panel(W, H, u, glow=(0.5, 1.1), glow_op=0.22, grid="dots")
    b = [bg, crosshairs(W, H)]
    b.append(f'<g clip-path="url(#{u}-clip)"><g>'
             f'<animateTransform attributeName="transform" type="translate" values="0 0;-60 0;0 0" keyTimes="0;.5;1" dur="18s" repeatCount="indefinite" calcMode="spline" keySplines="{EASE};{EASE}"/>'
             + text(-10, 470, "KHAIRUL", "disp-600", 290, "none", spacing=-12, extra=f'stroke="#1C1C1C" stroke-width="1.5"') + '</g></g>')
    b.append(text(600, 82, "OPEN FOR COLLABORATION", "mono-600", 11.5, ACC, "middle", 3))
    b.append(text(600, 168, "Let's build", "disp-600", 76, WHITE, "middle", -2.5))
    b.append(text(600, 246, "something real.", "serif-it", 86, ACC, "middle"))
    b.append(text(600, 294, "Have an idea? Let's take it from dream to deploy.", "sans-400", 18, MUTED, "middle"))
    em = "khairul4102.bd@gmail.com"
    ew = measure(em, "mono-400", 17)
    b.append(text(600, 344, em, "mono-400", 17, WHITE, "middle"))
    b.append(f'<rect x="{600-ew/2:.0f}" y="354" width="{ew:.0f}" height="1.5" fill="{ACC}">'
             f'<animate attributeName="width" values="{ew:.0f};{ew:.0f};0;{ew:.0f}" keyTimes="0;.6;.62;1" dur="6s" repeatCount="indefinite" calcMode="spline" keySplines="0 0 1 1;0 0 1 1;{EASE}"/></rect>')
    b.append(f'<path d="M48 386H1152" stroke="{LINE}"/>')
    b.append(text(48, 414, "© 2026 KHAIRUL ISLAM", "mono-400", 10.5, DIM, spacing=2))
    b.append(text(600, 414, "DHAKA, BANGLADESH", "mono-400", 10.5, DIM, "middle", 2))
    b.append(text(1152, 414, "GITHUB.COM/KHAIRUL1036", "mono-400", 10.5, DIM, "end", 2))
    save(OUT, "footer.svg", doc(W, H, "Let's build something real. Contact: khairul4102.bd@gmail.com", "\n".join(b), "", defs))


if __name__ == "__main__":
    hero()
    marquee()
    button("portfolio", 1, "WEB", "Portfolio", "khairulislam.vercel.app")
    button("email", 2, "MAIL", "Email", "khairul4102.bd@gmail.com")
    button("linkedin", 3, "NETWORK", "LinkedIn", "in/khairul-islam1")
    button("youtube", 4, "VIDEO", "YouTube", "@SciKodeX")
    section("about", 1, "About", "the engineer", "WHO I AM")
    section("stack", 2, "Stack", "& research tools", "WHAT I USE")
    section("process", 3, "Process", "dream to deploy", "HOW I BUILD")
    section("work", 4, "Selected", "work", "WHAT I'VE SHIPPED")
    section("activity", 5, "Activity", "on GitHub", "LIVE DATA")
    section("contact", 6, "Contact", "let's talk", "SAY HELLO")
    about()
    whoami()
    stack()
    process()
    terminal()
    project(1, "MediSoft", "proj-medisoft.svg", "medisoft.site", "PHARMACY SAAS", True,
            "Pharmacy management SaaS with POS billing, inventory, expiry alerts, sales analytics and subscription-based access.",
            ["Next.js", "TypeScript", "Node.js", "Express", "MongoDB"], scene_medisoft())
    project(2, "ExDeX", "proj-exdex.svg", "exdex — workspace", "TEAM & PROJECTS", False,
            "Centralised team management: project tracking, tasks, role-based access, attendance, payroll and employee KPI analytics.",
            ["Next.js", "TypeScript", "Node.js", "MongoDB", "Redux Toolkit"], scene_exdex())
    project(3, "CloudVault", "proj-cloudvault.svg", "media.cloudy.rest", "CLOUD STORAGE", True,
            "Developer-friendly cloud storage with instant uploads, public file sharing, folder management and API integration.",
            ["File uploads", "Public links", "Folders", "REST API"], scene_cloudvault())
    project(4, "Any API Syncer", "proj-api-syncer.svg", "wix app — api syncer", "WIX APPLICATION", False,
            "Connects external REST APIs to Wix, automates data sync with dynamic field mapping and prevents duplicate records.",
            ["Wix", "Velo", "JavaScript", "REST API"], scene_syncer())
    footer()
