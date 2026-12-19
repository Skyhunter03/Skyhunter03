"""Flight log (jet climbing through milestones) and weapons loadout (stack on hardpoints)."""
import math
from hud_common import *

blink = '<style>.blink{animation:bl 1.1s steps(2,end) infinite}@keyframes bl{50%{opacity:0}}</style>'

# ================= FLIGHT LOG =================
H = 340
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">', defs(H), blink, frame_open(H)]
p, _ = P("FLIGHT LOG // ALTITUDE OVER TIME", 60, 52, "mono-bold", 14, AMBER, tracking=3); o.append(p)
p, _ = P("ROUTE: KNP → INDUSTRY", 1140, 52, "mono-med", 12, HUD_DIM, anchor="end", tracking=1.5); o.append(p)
o.append(f'<line x1="60" y1="66" x2="1140" y2="66" stroke="{HUD}" opacity=".2"/>')
base = 290
for k in range(5):
    y = base - k * 48
    o.append(f'<line x1="60" y1="{y}" x2="1140" y2="{y}" stroke="{HUD}" stroke-width=".6" opacity=".09"/>')
    p, _ = P(f"FL{k*100:03d}", 52, y + 4, "mono", 10, HUD_DIM, anchor="end"); o.append(p)

wps = [  # x, y, date, title, sub, up(label above?)
    (110, 278, "2023", "B.TECH CSE", "psit kanpur", True),
    (260, 250, "2024–25", "IGNITIA CO-HEAD", "college fest", True),
    (430, 210, "APR 2026", "GRC ANALYST", "iso 27001 · dpdp · rbi it", False),
    (600, 168, "OCT 2026", "FUNFIBE", "115+ users", True),
    (760, 140, "DEC 2026", "SENTRIX", "ai grc", False),
    (900, 118, "DEC 2026", "INVESTIN", "personal finance", True),
    (1060, 92, "NOW", "FLOWDESK", "private beta", False),
]
pts = [(x, y) for x, y, *_ in wps]
d = f"M{pts[0][0]},{pts[0][1]}"
for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
    mx = (x0 + x1) / 2
    d += f" C{mx},{y0} {mx},{y1} {x1},{y1}"
DUR = 9
o.append(f'<path d="{d}" fill="none" stroke="{HUD}" stroke-width="1" opacity=".18" stroke-dasharray="3 5"/>')
o.append(f'<path d="{d}" fill="none" stroke="{HUD}" stroke-width="2.4" filter="url(#glow)" pathLength="1" stroke-dasharray="1 1" stroke-dashoffset="1">'
         f'<animate attributeName="stroke-dashoffset" values="1;0;0" keyTimes="0;.8;1" dur="{DUR}s" fill="freeze"/></path>')
o.append(f'<path d="M1060,92 C1100,80 1130,72 1150,66" fill="none" stroke="{AMBER}" stroke-width="1.6" stroke-dasharray="4 5" opacity=".7"/>')
for i, (x, y, date, title, sub, up) in enumerate(wps):
    t = .8 * DUR * i / (len(wps) - 1)
    col = AMBER if date == "NOW" else HUD
    o.append(f'<g opacity="0"><animate attributeName="opacity" values="0;1" begin="{t:.2f}s" dur=".4s" fill="freeze"/>')
    o.append(f'<circle cx="{x}" cy="{y}" r="5" fill="{SKY0}" stroke="{col}" stroke-width="2" filter="url(#glow)"/>')
    o.append(f'<circle cx="{x}" cy="{y}" r="5" fill="none" stroke="{col}"><animate attributeName="r" values="5;18" begin="{t:.2f}s" dur="1s" fill="freeze"/><animate attributeName="opacity" values="1;0" begin="{t:.2f}s" dur="1s" fill="freeze"/></circle>')
    ly = y - 46 if up else y + 46
    o.append(f'<line x1="{x}" y1="{y + (-8 if up else 8)}" x2="{x}" y2="{ly + (14 if up else -14)}" stroke="{col}" opacity=".35"/>')
    p, _ = P(date, x, ly - 14, "mono-med", 10, HUD_DIM, anchor="middle", tracking=1.5); o.append(p)
    p, _ = P(title, x, ly + 2, "mono-bold", 13, TXT if date != "NOW" else AMBER, anchor="middle", tracking=1); o.append(p)
    p, _ = P(sub, x, ly + 17, "mono", 11, MUTED, anchor="middle"); o.append(p)
    o.append('</g>')
# jet flies along the path, then loiters at NOW
jet = f'<path d="M14,0 L-8,-8 L-4,0 L-8,8 Z" fill="{TXT}" filter="url(#bigglow)"/><path d="M-6,0 L-18,0" stroke="{AMBER}" stroke-width="2.5" opacity=".8"><animate attributeName="opacity" values=".8;.3;.8" dur=".18s" repeatCount="indefinite"/></path>'
o.append(f'<g><animateMotion path="{d}" dur="{.8*DUR}s" rotate="auto" fill="freeze" calcMode="spline" keyTimes="0;1" keySplines=".4 0 .6 1"/>{jet}</g>')
p, _ = P("climbing", 1140, H - 34, "mono-med", 12, HUD_DIM, anchor="end", tracking=1.5); o.append(p)
o.append(f'<circle cx="68" cy="{H-38}" r="3.5" fill="{AMBER}" class="blink" filter="url(#glow)"/>')
p, _ = P("NEXT WAYPOINT: SDE / SECURITY ENGINEERING ROLE", 82, H - 34, "mono-med", 12, AMBER, tracking=1.5); o.append(p)
o.append(frame_close(H)); o.append('</svg>')
open(OUT + '/hud-flightlog.svg', 'w').write("".join(o))

# ================= LOADOUT =================
H = 400
CX, CY = 600, 214
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">', defs(H), blink, frame_open(H)]
p, _ = P("STORES // LOADOUT", 60, 52, "mono-bold", 14, AMBER, tracking=3); o.append(p)
p, _ = P("6 STATIONS", 1140, 52, "mono-med", 12, HUD_DIM, anchor="end", tracking=1.5); o.append(p)
o.append(f'<line x1="60" y1="66" x2="1140" y2="66" stroke="{HUD}" opacity=".2"/>')
# top-down jet outline
jet = (f"M{CX},{CY-120} C{CX+10},{CY-100} {CX+14},{CY-70} {CX+16},{CY-40} L{CX+190},{CY+30} L{CX+190},{CY+48} L{CX+18},{CY+22} "
       f"L{CX+16},{CY+80} L{CX+62},{CY+110} L{CX+62},{CY+124} L{CX+10},{CY+112} L{CX},{CY+124} "
       f"L{CX-10},{CY+112} L{CX-62},{CY+124} L{CX-62},{CY+110} L{CX-16},{CY+80} L{CX-18},{CY+22} L{CX-190},{CY+48} L{CX-190},{CY+30} "
       f"L{CX-16},{CY-40} C{CX-14},{CY-70} {CX-10},{CY-100} {CX},{CY-120} Z")
o.append(f'<path d="{jet}" fill="{HUD}" fill-opacity=".05" stroke="{HUD}" stroke-width="1.6" filter="url(#glow)" pathLength="1" stroke-dasharray="1 1" stroke-dashoffset="1"><animate attributeName="stroke-dashoffset" values="1;0" dur="1.6s" fill="freeze"/></path>')
o.append(f'<path d="M{CX-6},{CY-84} Q{CX},{CY-100} {CX+6},{CY-84} L{CX+5},{CY-56} L{CX-5},{CY-56} Z" fill="{CYAN}" fill-opacity=".25" stroke="{CYAN}" stroke-width="1"/>')
stations = [  # wing x offset, label side, title, items
    (-150, -1, "LANG", "Java · TypeScript · JavaScript · Python"),
    (-100, -1, "FRONTEND", "React · Next.js · Flutter · Tailwind"),
    (-50, -1, "BACKEND", "Node.js · Express · NestJS · REST"),
    (50, 1, "DATA", "PostgreSQL · MongoDB · Redis · Prisma"),
    (100, 1, "SECURITY", "ISO 27001:2022 · DPDP Act · RBI IT"),
    (150, 1, "CERTS", "Harvard CS50 · AZ-900 · SC-900"),
]
rows = {-1: [118, 214, 310], 1: [118, 214, 310]}
idx = {-1: 0, 1: 0}
for k, (dx, side, title, items) in enumerate(stations):
    sx = CX + dx
    sy = CY + 30 + 18 * (abs(dx) / 190) + 6
    t = 1.6 + k * .45
    ry = rows[side][idx[side]]; idx[side] += 1
    bx = 70 if side < 0 else 790
    ex = bx + 340 if side < 0 else bx
    # pylon + store
    o.append(f'<rect x="{sx-4}" y="{sy}" width="8" height="26" rx="4" fill="{SKY0}" stroke="{HUD}" stroke-width="1.2"/>')
    o.append(f'<circle cx="{sx}" cy="{sy+30}" r="4" fill="{AMBER}"><animate attributeName="fill" values="{AMBER};{HUD}" begin="{t+.3:.2f}s" dur=".01s" fill="freeze"/></circle>')
    # leader line
    o.append(f'<path d="M{sx},{sy+34} L{sx},{ry if ry > sy+34 else sy+34} " fill="none"/>')
    lead = f'M{sx},{sy+30} L{sx + side*(40 if side>0 else 40)*-1 if False else sx},{sy+30}'
    o.append(f'<polyline points="{sx},{sy+30} {sx + side*30},{ry} {ex},{ry}" fill="none" stroke="{HUD}" stroke-width="1" opacity="0"><animate attributeName="opacity" values="0;.45" begin="{t:.2f}s" dur=".3s" fill="freeze"/></polyline>')
    g = [f'<g opacity="0"><animate attributeName="opacity" values="0;1" begin="{t+.15:.2f}s" dur=".35s" fill="freeze"/>']
    g.append(f'<rect x="{bx}" y="{ry-30}" width="340" height="60" rx="5" fill="{SKY0}" fill-opacity=".7" stroke="{HUD}" stroke-opacity=".35"/>')
    p, _ = P(f"STA {k+1}", bx + 16, ry - 8, "mono-med", 10, HUD_DIM, tracking=1.5); g.append(p)
    p, _ = P(title, bx + 70, ry - 8, "mono-bold", 13, AMBER, tracking=2); g.append(p)
    p, sw = P("ARMED", 0, 0, "mono-bold", 10, SKY0, tracking=1.5)
    g.append(f'<g opacity="0"><animate attributeName="opacity" values="0;1" begin="{t+.3:.2f}s" dur=".01s" fill="freeze"/><rect x="{bx+340-16-sw-12}" y="{ry-21}" width="{sw+12}" height="16" fill="{HUD}"/><g transform="translate({bx+340-16-sw-6},{ry-9})">{p}</g></g>')
    p, _ = P(items, bx + 16, ry + 16, "mono-med", 12.5, TXT); g.append(p)
    g.append('</g>')
    o.append("".join(g))
tA = 1.6 + 6 * .45 + .4
p, _ = P("ALL STATIONS ARMED  ·  READY", CX, H - 34, "mono-bold", 12, HUD, anchor="middle", tracking=2.5)
o.append(f'<g opacity="0"><animate attributeName="opacity" values="0;1" begin="{tA:.2f}s" dur=".3s" fill="freeze"/><g class="blink">{p}</g></g>')
o.append(frame_close(H)); o.append('</svg>')
open(OUT + '/hud-loadout.svg', 'w').write("".join(o))
print("ok")
