"""3D terrain of the last year's contributions, with a recon jet flying low over it."""
import datetime
import math
from hud_common import *

D = data()
weeks = D["weeks"] or [[0] * 7 for _ in range(53)]
H = 470
OX, OY = 110, 178
SX, CW = 19, 14           # week spacing, prism width
VX, VY = 6, -9
DX, DY = -8, 12
HMAX = 66

mx = max([c for w in weeks for c in w] + [1])


def lvl(c):
    return 0 if c <= 0 else math.log1p(c) / math.log1p(mx)


def mix(a, b, t):
    a = [int(a[i:i + 2], 16) for i in (1, 3, 5)]
    b = [int(b[i:i + 2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{round(x + (y - x) * t):02x}" for x, y in zip(a, b))


o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">', defs(H),
     '<style>.blink{animation:bl 1.1s steps(2,end) infinite}@keyframes bl{50%{opacity:0}}</style>', frame_open(H)]
p, _ = P("TERRAIN // CONTRIBUTIONS, LAST 12 MONTHS", 60, 52, "mono-bold", 14, AMBER, tracking=3); o.append(p)
p, _ = P("1 COLUMN = 1 DAY  ·  HEIGHT = COMMITS, PRS, REVIEWS", 1140, 52, "mono-med", 12, HUD_DIM, anchor="end", tracking=1.5); o.append(p)
o.append(f'<line x1="60" y1="66" x2="1140" y2="66" stroke="{HUD}" opacity=".2"/>')

# ground grid (the plane the columns stand on)
nW = len(weeks)
corner = lambda w, d: (OX + w * SX + d * DX, OY + d * DY)
for d in range(8):
    x0, y0 = corner(0, d); x1, y1 = corner(nW, d)
    o.append(f'<line x1="{x0}" y1="{y0}" x2="{x1}" y2="{y1}" stroke="{HUD}" stroke-width=".6" opacity=".12"/>')
for w in range(0, nW + 1, 4):
    x0, y0 = corner(w, 0); x1, y1 = corner(w, 7)
    o.append(f'<line x1="{x0}" y1="{y0}" x2="{x1}" y2="{y1}" stroke="{HUD}" stroke-width=".6" opacity=".12"/>')

# columns: back row first so the front ones overlap correctly
RISE = 2.6
for d in range(7):
    for w in range(nW):
        if d >= len(weeks[w]):
            continue
        c = weeks[w][d]
        t = lvl(c)
        x, y = corner(w, d)
        y += DY - 1          # base sits on the front edge of its cell
        h = 2 if c == 0 else 6 + t * HMAX
        top = mix("#0d3a24", "#9dffc8", t) if c else "#0b1f16"
        front = mix("#082418", "#2fd47a", t) if c else "#08160f"
        side = mix("#061a11", "#1f9a58", t) if c else "#06110c"
        faces = (f'<path d="M0,0 h{CW} v{-h:.1f} h{-CW} Z" fill="{front}"/>'
                 f'<path d="M{CW},0 l{VX},{VY} v{-h:.1f} l{-VX},{-VY} Z" fill="{side}"/>'
                 f'<path d="M0,{-h:.1f} h{CW} l{VX},{VY} h{-CW} Z" fill="{top}"/>')
        if c == 0:
            o.append(f'<g transform="translate({x},{y})" opacity=".8">{faces}</g>')
            continue
        begin = .3 + w / nW * RISE + d * .03
        o.append(f'<g transform="translate({x},{y})"><g transform="scale(1,0)">'
                 f'<animateTransform attributeName="transform" type="scale" from="1 0" to="1 1" begin="{begin:.2f}s" dur=".6s" fill="freeze" calcMode="spline" keyTimes="0;1" keySplines=".2 .9 .3 1"/>{faces}</g></g>')

# scan beam sweeping along the weeks, after the rise
bx0, _ = corner(0, 0); bx1, _ = corner(nW, 0)
o.append(f'<g opacity="0"><animate attributeName="opacity" values="0;.9" begin="{RISE+.8:.1f}s" dur=".3s" fill="freeze"/>'
         f'<polygon points="0,{OY-110} 3,{OY-110} {3+DX*7},{OY+DY*7+8} {DX*7},{OY+DY*7+8}" fill="{CYAN}" opacity=".55" filter="url(#glow)">'
         f'<animateTransform attributeName="transform" type="translate" values="{bx0-10} 0;{bx1+10} 0" dur="7s" begin="{RISE+.8:.1f}s" repeatCount="indefinite"/></polygon></g>')

# month labels along the front edge
try:
    start = datetime.date.fromisoformat(D.get("first_date", ""))
except ValueError:
    start = None
if start:
    last = None
    for w in range(nW):
        dt = start + datetime.timedelta(days=7 * w)
        if dt.month != last and w < nW - 1:
            last = dt.month
            x, y = corner(w, 7)
            p, _ = P(dt.strftime("%b").upper(), x, y + 22, "mono-med", 10, HUD_DIM, tracking=1); o.append(p)

# recon jet: low pass across the terrain with a ground shadow
path = f"M{OX-120},{OY-40} C{OX+300},{OY-70} {OX+700},{OY-20} {OX+1180},{OY-60}"
o.append(f'<g opacity=".35"><animateMotion path="M{OX-120},{OY+70} L{OX+1180},{OY+60}" dur="9s" begin="{RISE:.1f}s" repeatCount="indefinite"/><ellipse rx="16" ry="4" fill="#000"/></g>')
jet = (f'<path d="M16,0 L-8,-9 L-4,0 L-8,9 Z" fill="{TXT}" filter="url(#bigglow)"/>'
       f'<path d="M-6,0 L-26,0" stroke="{AMBER}" stroke-width="3" opacity=".8"><animate attributeName="opacity" values=".9;.3;.9" dur=".16s" repeatCount="indefinite"/></path>')
o.append(f'<g><animateMotion path="{path}" dur="9s" begin="{RISE:.1f}s" repeatCount="indefinite" rotate="auto"/>{jet}</g>')

# readouts
stats = [
    ("TOTAL / 12 MO", f'{D["year_total"]:,}'),
    ("CURRENT STREAK", f'{D["streak"]} days'),
    ("LONGEST STREAK", f'{D["longest"]} days'),
    ("ACTIVE DAYS", f'{D["active_days"]}'),
    ("BEST DAY", f'{D.get("best_day", 0)}'),
]
y0 = H - 112
o.append(f'<line x1="60" y1="{y0-16}" x2="1140" y2="{y0-16}" stroke="{HUD}" opacity=".2"/>')
cw = 1080 / len(stats)
for i, (k, v) in enumerate(stats):
    x = 60 + i * cw
    g = [f'<g opacity="0"><animate attributeName="opacity" values="0;1" begin="{RISE + .4 + i*.15:.2f}s" dur=".4s" fill="freeze"/>']
    p, _ = P(k, x + 8, y0 + 12, "mono-med", 10.5, HUD_DIM, tracking=1.5); g.append(p)
    p, _ = P(v, x + 8, y0 + 50, "sans-black", 32, TXT if i else HUD); g.append(f'<g filter="url(#glow)">{p}</g>')
    if i:
        g.append(f'<line x1="{x-6}" y1="{y0-2}" x2="{x-6}" y2="{y0+56}" stroke="{HUD}" opacity=".15"/>')
    g.append('</g>')
    o.append("".join(g))
upd = D.get("generated_at", "")[:16].replace("T", " ")
p, _ = P(f"LIVE FEED  ·  refreshed by GitHub Actions{'  ·  ' + upd + ' UTC' if upd else ''}", 82, H - 30, "mono-med", 11, HUD_DIM, tracking=1.5)
o.append(f'<circle cx="68" cy="{H-34}" r="3.5" fill="{HUD}" class="blink" filter="url(#glow)"/>' + p)
o.append(frame_close(H)); o.append('</svg>')
open(OUT + '/hud-terrain.svg', 'w').write("".join(o))
print("ok")
