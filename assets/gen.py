"""Generates the SVG art for the profile README. Run: python3 assets/gen.py"""
import math, random, os

OUT = os.path.dirname(os.path.abspath(__file__))
BG, INK, DIM, BODY, COBALT, ICE, OK = "#060709", "#e7eaf0", "#949cad", "#c3c8d3", "#3355ff", "#a9bbff", "#7cf0b8"
MONO = "ui-monospace,SFMono-Regular,'JetBrains Mono',Menlo,Consolas,monospace"
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',Inter,Helvetica,Arial,sans-serif"


def frame(w, h, inset=14, c=COBALT, arm=18):
    p = []
    for x, y, dx, dy in [(inset, inset, 1, 1), (w - inset, inset, -1, 1), (inset, h - inset, 1, -1), (w - inset, h - inset, -1, -1)]:
        p.append(f'<path d="M{x} {y + dy * arm}V{y}H{x + dx * arm}" fill="none" stroke="{c}" stroke-width="1.5"/>')
    return "".join(p)


def grid(w, h, step=24):
    return (f'<defs><pattern id="g" width="{step}" height="{step}" patternUnits="userSpaceOnUse">'
            f'<path d="M{step} 0H0V{step}" fill="none" stroke="rgba(190,205,255,0.06)" stroke-width="1"/></pattern></defs>'
            f'<rect width="{w}" height="{h}" fill="url(#g)"/>')


def header():
    W, H = 1200, 380
    random.seed(7)
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Aryaman, AI / ML Engineer">',
         f'<style>text{{font-family:{MONO}}}.s{{font-family:{SANS}}}'
         '@keyframes blink{50%{opacity:0}}.cur{animation:blink 1s steps(1) infinite}'
         '@keyframes sweep{from{transform:translateX(-80px)}to{transform:translateX(1280px)}}.sw{animation:sweep 6s linear infinite}'
         '</style>',
         f'<rect width="{W}" height="{H}" rx="10" fill="{BG}"/>', grid(W, H),
         '<defs><radialGradient id="glow" cx="72%" cy="45%" r="45%"><stop offset="0" stop-color="#3355ff" stop-opacity=".28"/>'
         '<stop offset="1" stop-color="#3355ff" stop-opacity="0"/></radialGradient>'
         '<linearGradient id="sw" x1="0" x2="1"><stop offset="0" stop-color="#a9bbff" stop-opacity="0"/><stop offset=".5" stop-color="#a9bbff" stop-opacity=".07"/>'
         '<stop offset="1" stop-color="#a9bbff" stop-opacity="0"/></linearGradient></defs>',
         f'<rect width="{W}" height="{H}" fill="url(#glow)"/>']

    # Waveform of particles that lights up left to right, echoing the site's boot intro.
    x0, x1, cy = 600, 1150, 190
    n = 90
    for i in range(n):
        t = i / (n - 1)
        x = x0 + (x1 - x0) * t
        env = math.sin(math.pi * t)
        y = cy + env * (46 * math.sin(t * 18) + 18 * math.sin(t * 41)) + random.uniform(-4, 4)
        r = random.choice([1.2, 1.6, 2.0, 2.6]) if random.random() > .1 else 3.6
        col = random.choice([ICE, ICE, INK, COBALT])
        d = t * 2.4
        s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{col}" opacity=".15">'
                 f'<animate attributeName="opacity" values=".12;1;.45;.12" keyTimes="0;.15;.6;1" dur="4s" begin="{d:.2f}s" repeatCount="indefinite"/>'
                 f'<animate attributeName="cy" values="{y:.1f};{y - 6 * env:.1f};{y:.1f}" dur="4s" begin="{d:.2f}s" repeatCount="indefinite"/></circle>')
    # loose dust
    for _ in range(70):
        x, y = random.uniform(560, 1180), random.uniform(30, 350)
        s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{random.choice([.7, 1, 1.3])}" fill="{ICE}" opacity="{random.uniform(.08, .35):.2f}">'
                 f'<animate attributeName="opacity" values=".05;.45;.05" dur="{random.uniform(3, 7):.1f}s" begin="{random.uniform(0, 5):.1f}s" repeatCount="indefinite"/></circle>')

    s.append(f'<rect class="sw" x="0" y="0" width="80" height="{H}" fill="url(#sw)"/>')
    s.append(frame(W, H))

    # Copy
    s.append(f'<text x="56" y="70" font-size="13" fill="{ICE}" letter-spacing="2">ARYAMAN.MODEL <tspan fill="{DIM}">·</tspan> <tspan fill="{OK}">● ONLINE</tspan></text>')
    s.append(f'<text x="50" y="172" font-size="96" font-weight="700" fill="{INK}" letter-spacing="-3">Aryaman<tspan fill="{COBALT}">.</tspan></text>')
    s.append(f'<text x="56" y="214" font-size="20" fill="{BODY}" letter-spacing="6">AI / ML ENGINEER</text>')

    lines = [("computer vision", "DeepScan · deepfake detection"),
             ("retrieval-augmented generation", "Northstar · grounded answers"),
             ("local AI agents", "Luna · runs on your machine"),
             ("real-time vision", "sign-learn · ASL from a webcam")]
    k = len(lines)
    for i, (a, b) in enumerate(lines):
        vals = ";".join("1" if j == i else "0" for j in range(k)) + (";1" if i == 0 else ";0")
        kt = ";".join(f"{j / k:.3f}" for j in range(k)) + ";1"
        s.append(f'<g opacity="{1 if i == 0 else 0}"><animate attributeName="opacity" values="{vals}" keyTimes="{kt}" calcMode="discrete" dur="12s" repeatCount="indefinite"/>'
                 f'<text x="56" y="268" font-size="15" fill="{DIM}">&gt; building <tspan fill="{INK}">{a}</tspan></text>'
                 f'<text x="56" y="292" font-size="15" fill="{DIM}">  shipped  <tspan fill="{ICE}">{b}</tspan></text></g>')
    s.append(f'<rect class="cur" x="56" y="302" width="9" height="16" fill="{COBALT}"/>')

    s.append(f'<text x="56" y="350" font-size="12" fill="{DIM}" letter-spacing="1.5">INDIA · IST (UTC+5:30)   ·   VISION · LLMs · AGENTS   ·   ARYAMAN-DOBHAL.VERCEL.APP</text>')
    s.append(f'<text x="1144" y="350" font-size="12" fill="{DIM}" text-anchor="end" letter-spacing="1.5">FIG. 01 · LATENT</text>')
    s.append("</svg>")
    open(os.path.join(OUT, "header.svg"), "w").write("".join(s))


def card(key, name, kind, line1, line2, accent, motif):
    W, H = 600, 210
    random.seed(hash(key) % 1000)
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{name}: {kind}">',
         f'<style>text{{font-family:{MONO}}}.s{{font-family:{SANS}}}</style>',
         f'<rect width="{W}" height="{H}" rx="10" fill="{BG}"/>', grid(W, H, 20),
         f'<defs><radialGradient id="a" cx="82%" cy="50%" r="50%"><stop offset="0" stop-color="{accent}" stop-opacity=".22"/>'
         f'<stop offset="1" stop-color="{accent}" stop-opacity="0"/></radialGradient></defs>',
         f'<rect width="{W}" height="{H}" fill="url(#a)"/>', motif(accent), frame(W, H, 10, accent, 14),
         f'<text x="32" y="44" font-size="11" fill="{accent}" letter-spacing="2">{kind.upper()}</text>',
         f'<text x="30" y="96" font-size="40" font-weight="700" fill="{INK}" letter-spacing="-1">{name}</text>',
         f'<text class="s" x="32" y="140" font-size="14.5" fill="{BODY}">{line1}</text>',
         f'<text class="s" x="32" y="162" font-size="14.5" fill="{BODY}">{line2}</text>',
         f'<text x="32" y="190" font-size="11" fill="{DIM}" letter-spacing="1.5">VIEW REPO →</text>', "</svg>"]
    open(os.path.join(OUT, f"{key}.svg"), "w").write("".join(s))


def m_scan(c):  # face-ish target with a scanning bar and heat blobs
    cx, cy = 490, 105
    return (f'<g opacity=".9"><circle cx="{cx}" cy="{cy}" r="62" fill="none" stroke="{c}" stroke-opacity=".35" stroke-dasharray="3 5">'
            f'<animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="360 {cx} {cy}" dur="20s" repeatCount="indefinite"/></circle>'
            f'<circle cx="{cx}" cy="{cy}" r="44" fill="none" stroke="{c}" stroke-opacity=".6" stroke-width="5" stroke-dasharray="190 300" transform="rotate(-90 {cx} {cy})"/>'
            f'<circle cx="{cx - 12}" cy="{cy - 8}" r="16" fill="{c}" opacity=".35"><animate attributeName="opacity" values=".15;.5;.15" dur="2.4s" repeatCount="indefinite"/></circle>'
            f'<circle cx="{cx + 14}" cy="{cy + 12}" r="10" fill="{c}" opacity=".25"><animate attributeName="opacity" values=".4;.1;.4" dur="2.4s" repeatCount="indefinite"/></circle>'
            f'<rect x="{cx - 70}" y="{cy - 70}" width="140" height="2" fill="{c}" opacity=".8"><animate attributeName="y" values="{cy - 70};{cy + 68};{cy - 70}" dur="3s" repeatCount="indefinite"/></rect>'
            f'<text x="{cx}" y="{cy + 5}" font-size="13" fill="{INK}" text-anchor="middle">FAKE</text></g>')


def m_north(c):  # query point linked to nearest document chunks
    random.seed(3)
    qx, qy = 480, 105
    pts = [(qx + random.uniform(-95, 95), qy + random.uniform(-80, 80)) for _ in range(26)]
    pts.sort(key=lambda p: (p[0] - qx) ** 2 + (p[1] - qy) ** 2)
    out = []
    for i, (x, y) in enumerate(pts[:5]):
        out.append(f'<line x1="{qx}" y1="{qy}" x2="{x:.0f}" y2="{y:.0f}" stroke="{c}" stroke-width="1.2" stroke-dasharray="4 4" opacity=".8">'
                   f'<animate attributeName="stroke-dashoffset" from="16" to="0" dur="1s" repeatCount="indefinite"/></line>')
    for i, (x, y) in enumerate(pts):
        near = i < 5
        out.append(f'<rect x="{x - 3:.0f}" y="{y - 4:.0f}" width="6" height="8" fill="{c if near else ICE}" opacity="{.95 if near else .25}"/>')
    out.append(f'<circle cx="{qx}" cy="{qy}" r="6" fill="{INK}"><animate attributeName="r" values="5;8;5" dur="2s" repeatCount="indefinite"/></circle>')
    return "".join(out)


def m_luna(c):  # crescent + orbiting skills
    cx, cy = 490, 105
    out = [f'<circle cx="{cx}" cy="{cy}" r="38" fill="{c}" opacity=".85"/><circle cx="{cx + 16}" cy="{cy - 10}" r="34" fill="{BG}"/>',
           f'<ellipse cx="{cx}" cy="{cy}" rx="78" ry="26" fill="none" stroke="{c}" stroke-opacity=".35" transform="rotate(-18 {cx} {cy})"/>']
    for i, d in enumerate([0, -2, -4]):
        out.append(f'<circle r="4" fill="{INK}"><animateMotion dur="6s" begin="{d}s" repeatCount="indefinite" '
                   f'path="M{cx - 78} {cy} a78 26 0 1 0 156 0 a78 26 0 1 0 -156 0" rotate="0"/></circle>')
    return f'<g transform="rotate(-18 {cx} {cy}) rotate(18 {cx} {cy})">{"".join(out)}</g>'


def m_hand(c):  # 21 hand landmarks wired up
    base = [(0, 70), (-22, 52), (-36, 30), (-44, 10), (-50, -8), (-14, 10), (-16, -18), (-17, -38), (-18, -56),
            (2, 6), (3, -26), (4, -48), (5, -68), (17, 10), (20, -18), (22, -38), (24, -55), (30, 20), (38, 0), (42, -14), (46, -28)]
    bones = [(0, 1), (1, 2), (2, 3), (3, 4), (0, 5), (5, 6), (6, 7), (7, 8), (5, 9), (9, 10), (10, 11), (11, 12), (9, 13), (13, 14), (14, 15), (15, 16), (13, 17), (0, 17), (17, 18), (18, 19), (19, 20)]
    ox, oy = 460, 104
    P = [(ox + x * 1.15, oy + y * 1.15) for x, y in base]
    out = [f'<line x1="{P[a][0]:.0f}" y1="{P[a][1]:.0f}" x2="{P[b][0]:.0f}" y2="{P[b][1]:.0f}" stroke="{c}" stroke-opacity=".55" stroke-width="1.5"/>' for a, b in bones]
    for i, (x, y) in enumerate(P):
        out.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="3.2" fill="{INK}"><animate attributeName="fill" values="{INK};{c};{INK}" dur="2.1s" begin="{i * .1:.1f}s" repeatCount="indefinite"/></circle>')
    out.append(f'<text x="{ox + 70}" y="{oy - 44}" font-size="34" font-weight="700" fill="{c}">A</text>'
               f'<text x="{ox + 70}" y="{oy - 26}" font-size="11" fill="{DIM}">0.97</text>')
    return "".join(out)


def m_vault(c):  # face frame being verified, then a ballot tick
    cx, cy = 490, 100
    return (f'<rect x="{cx - 46}" y="{cy - 56}" width="92" height="112" rx="46" fill="none" stroke="{c}" stroke-opacity=".7" stroke-width="1.5"/>'
            f'<circle cx="{cx}" cy="{cy - 14}" r="18" fill="none" stroke="{INK}" stroke-opacity=".7"/>'
            f'<path d="M{cx - 28} {cy + 40}q28 -36 56 0" fill="none" stroke="{INK}" stroke-opacity=".7"/>'
            f'<rect x="{cx - 60}" y="{cy - 60}" width="120" height="2" fill="{c}"><animate attributeName="y" values="{cy - 60};{cy + 58};{cy - 60}" dur="2.6s" repeatCount="indefinite"/></rect>'
            f'<circle cx="{cx + 56}" cy="{cy + 44}" r="15" fill="{c}"/><path d="M{cx + 49} {cy + 44}l5 5 9 -10" fill="none" stroke="{BG}" stroke-width="2.6"/>'
            f'<text x="{cx}" y="{cy + 82}" font-size="11" fill="{DIM}" text-anchor="middle" letter-spacing="1.5">MATCH · 1 VOTE</text>')


header()
card("votevault", "Vote-Vault", "Computer vision · identity",
     "Online voting where each voter signs in with", "their face, so every person votes once.", "#7aa2ff", m_vault)
card("deepscan", "DeepScan", "Computer vision · deepfake detection",
     "Checks photos, video and live webcam for AI-made faces,", "then shows which parts of the picture decided it.", "#ff4d6d", m_scan)
card("northstar", "Northstar", "LLM · retrieval-augmented generation",
     "Answers only from your documents, with the page", "each answer came from. Refuses when it can't.", "#ffb547", m_north)
card("luna", "Luna", "AI agent · local LLM",
     "A desktop assistant that runs your system from", "plain English. Fully local, with memory.", "#ff4fd8", m_luna)
card("signlearn", "sign-learn", "Computer vision · real time",
     "Reads ASL letters from a live webcam using 21", "hand landmarks and a random forest.", "#2ee6b0", m_hand)
print("ok")
