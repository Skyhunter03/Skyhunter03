"""Skyhunter HUD header: a fighter heads-up display that locks onto the name."""
from hud_common import *
from textpath import width

H = 400
D = data()
NOW = ist_now()
NIGHT = NOW.hour < 6 or NOW.hour >= 19
SOLVED = int(D["leetcode_solved"])
CX, CY = 600, 196
o = []
o.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">')
o.append(defs(H))
o.append(f'''<defs>
  <clipPath id="hdgclip"><rect x="330" y="34" width="540" height="46"/></clipPath>
  <clipPath id="tapeL"><rect x="70" y="96" width="120" height="210"/></clipPath>
  <clipPath id="tapeR"><rect x="1010" y="96" width="120" height="210"/></clipPath>
  <linearGradient id="ground" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{HUD}" stop-opacity=".10"/><stop offset="1" stop-color="{HUD}" stop-opacity="0"/></linearGradient>
  <linearGradient id="fadeH" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".18" stop-color="#fff"/><stop offset=".82" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
  <mask id="hfade"><rect x="330" y="34" width="540" height="46" fill="url(#fadeH)"/></mask>
  <linearGradient id="fadeV" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".2" stop-color="#fff"/><stop offset=".8" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
  <mask id="vfadeL"><rect x="70" y="96" width="120" height="210" fill="url(#fadeV)"/></mask>
  <mask id="vfadeR"><rect x="1010" y="96" width="120" height="210" fill="url(#fadeV)"/></mask>
  <linearGradient id="wipe" x1="0" x2="1"><stop offset="0" stop-color="#fff"/><stop offset=".5" stop-color="#fff"/><stop offset=".5" stop-color="#000"/><stop offset="1" stop-color="#000"/></linearGradient>
  <mask id="namemask"><rect x="150" y="140" width="1800" height="110" fill="url(#wipe)"><animate attributeName="x" values="-1650;-1650;150" keyTimes="0;.62;1" dur="4.4s" fill="freeze"/></rect></mask>
</defs>
<style>
  .blink{{animation:bl 1.1s steps(2,end) infinite}}
  @keyframes bl{{50%{{opacity:0}}}}
  .lockbox{{transform-origin:{CX}px {CY}px;animation:lk 4.4s cubic-bezier(.2,.8,.2,1) forwards}}
  @keyframes lk{{0%,45%{{transform:scale(2.3);opacity:0}}52%{{opacity:1}}72%{{transform:scale(1)}}74%{{transform:scale(1.04)}}78%,100%{{transform:scale(1);opacity:1}}}}
  .lockcol{{animation:lc 4.4s forwards}}
  @keyframes lc{{0%,76%{{stroke:{AMBER}}}80%,100%{{stroke:{HUD}}}}}
  .after{{opacity:0;animation:ap .5s 4.2s forwards}}
  .after2{{opacity:0;animation:ap .6s 4.7s forwards}}
  @keyframes ap{{to{{opacity:1}}}}
  .seeker{{animation:sk 4.4s forwards}}
  @keyframes sk{{0%{{opacity:0}}6%{{opacity:1}}60%{{opacity:1}}70%,100%{{opacity:0}}}}
  .boot{{opacity:0;animation:ap .35s forwards}}
  .ladder{{animation:dc 1s 2.6s forwards}}
  @keyframes dc{{to{{opacity:.1}}}}
</style>''')
o.append(frame_open(H))
if NIGHT:
    o.append(f'<g opacity=".55"><circle cx="560" cy="104" r="12" fill="{TXT}" opacity=".85"/><circle cx="566" cy="100" r="11" fill="{SKY1}"/></g>')
else:
    o.append('<rect width="1200" height="400" fill="#1a6b8a" opacity=".16"/>')
    o.append(f'<circle cx="560" cy="104" r="28" fill="{AMBER}" opacity=".10"/><circle cx="560" cy="104" r="10" fill="{AMBER}" opacity=".55" filter="url(#bigglow)"/>')

# star dust
import random
random.seed(7)
for _ in range(90):
    x, y = random.uniform(20, 1180), random.uniform(20, 380)
    r = random.choice([.6, .7, .9, 1.2])
    a = random.uniform(.15, .55)
    tw = f'<animate attributeName="opacity" values="{a};{a*.25:.2f};{a}" dur="{random.uniform(2.5,6):.1f}s" begin="{random.uniform(0,4):.1f}s" repeatCount="indefinite"/>' if random.random() < .35 else ""
    o.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="{TXT}" opacity="{a:.2f}">{tw}</circle>')

# ---- rolling horizon + pitch ladder ----
o.append(f'<g opacity=".9"><animateTransform attributeName="transform" type="rotate" values="-5 {CX} {CY};3 {CX} {CY};-1.5 {CX} {CY};4.5 {CX} {CY};-5 {CX} {CY}" keyTimes="0;.27;.5;.78;1" dur="16s" calcMode="spline" keySplines=".45 0 .55 1;.45 0 .55 1;.45 0 .55 1;.45 0 .55 1" repeatCount="indefinite"/>')
o.append(f'<g><animateTransform attributeName="transform" type="translate" values="0 6;0 -10;0 4;0 -6;0 6" dur="11s" calcMode="spline" keySplines=".45 0 .55 1;.45 0 .55 1;.45 0 .55 1;.45 0 .55 1" repeatCount="indefinite"/>')
o.append(f'<rect x="-400" y="{CY+40}" width="2000" height="500" fill="url(#ground)"/>')
o.append(f'<line x1="-400" y1="{CY+40}" x2="1600" y2="{CY+40}" stroke="{HUD}" stroke-width="1.4" opacity=".55"/>')
# perspective grid on the ground
for i in range(-14, 15):
    o.append(f'<line x1="{CX + i*28}" y1="{CY+40}" x2="{CX + i*170}" y2="{CY+460}" stroke="{HUD}" stroke-width=".7" opacity=".10"/>')
for k, dy in enumerate([8, 20, 38, 64, 100, 150]):
    o.append(f'<line x1="-400" y1="{CY+40+dy}" x2="1600" y2="{CY+40+dy}" stroke="{HUD}" stroke-width=".7" opacity="{.05+.02*k:.2f}"/>')
o.append('<g class="ladder">')
for p in (-20, -10, 10, 20):
    y = CY + 40 - p * 4.2
    dash = ' stroke-dasharray="6 5"' if p < 0 else ""
    for side in (-1, 1):
        x1, x2 = CX + side * 250, CX + side * 330
        o.append(f'<path d="M{x1},{y} L{x2},{y} L{x2},{y + (8 if p > 0 else -8)}" fill="none" stroke="{HUD}" stroke-width="1.3" opacity=".45"{dash}/>')
        lab, w = P(f"{abs(p)}", x2 + side * 10, y + 5, "mono", 12, HUD_DIM, anchor="start" if side > 0 else "end")
        o.append(lab)
o.append('</g>')
o.append('</g></g>')

# ---- heading tape (top) ----
o.append(f'<g mask="url(#hfade)" clip-path="url(#hdgclip)"><g><animateTransform attributeName="transform" type="translate" from="0 0" to="-1008 0" dur="48s" repeatCount="indefinite"/>')
names = {0: "N", 9: "E", 18: "S", 27: "W"}
for i in range(-12, 36 * 2 + 12):
    x = CX + i * 28 - 27 * 28
    deg = i % 36
    big = deg % 3 == 0
    o.append(f'<line x1="{x}" y1="40" x2="{x}" y2="{52 if big else 47}" stroke="{HUD}" stroke-width="1.2" opacity="{.8 if big else .45}"/>')
    if big:
        lab = names.get(deg, f"{deg:02d}")
        p, _ = P(lab, x, 70, "mono-med", 13, AMBER if lab in "NESW" else HUD, anchor="middle")
        o.append(p)
o.append('</g></g>')
o.append(f'<path d="M{CX-8},30 L{CX+8},30 L{CX},40 Z" fill="{HUD}" filter="url(#glow)"/>')

# ---- side tapes ----
def tape(x0, clip, mask, side, label, value, sub, unit_step, base):
    g = [f'<g mask="url({mask})" clip-path="url({clip})"><g><animateTransform attributeName="transform" type="translate" values="0 0;0 -46;0 18;0 -24;0 0" dur="{13 if side<0 else 17}s" calcMode="spline" keySplines=".45 0 .55 1;.45 0 .55 1;.45 0 .55 1;.45 0 .55 1" repeatCount="indefinite"/>']
    edge = x0 + (110 if side < 0 else 10)
    for k in range(-8, 18):
        y = CY - k * 18
        big = k % 2 == 0
        L = 14 if big else 7
        g.append(f'<line x1="{edge}" y1="{y}" x2="{edge - side*L*-1 if False else edge + (-L if side<0 else L)}" y2="{y}" stroke="{HUD}" stroke-width="1.2" opacity="{.75 if big else .4}"/>')
        if big:
            p, _ = P(f"{base + k*unit_step}", edge + (-22 if side < 0 else 22), y + 4.5, "mono", 12, HUD_DIM, anchor="end" if side < 0 else "start")
            g.append(p)
    g.append('</g></g>')
    g.append(f'<line x1="{edge}" y1="100" x2="{edge}" y2="302" stroke="{HUD}" stroke-width="1" opacity=".35"/>')
    # value box
    bx = x0 + (6 if side < 0 else 24)
    g.append(f'<path d="M{bx},{CY-16} h78 l{10 if side<0 else 0},{0} {"l10,16 l-10,16" if side<0 else ""} h-78 z" fill="{SKY0}" stroke="{HUD}" stroke-width="1.4" filter="url(#glow)"/>' if side < 0 else
             f'<path d="M{bx+10},{CY-16} h78 v32 h-78 l-10,-16 z" fill="{SKY0}" stroke="{HUD}" stroke-width="1.4" filter="url(#glow)"/>')
    p, _ = P(value, bx + (42 if side < 0 else 52), CY + 6.5, "mono-bold", 18, TXT, anchor="middle"); g.append(p)
    p, _ = P(label, x0 + 60, 92, "mono-med", 11, AMBER, anchor="middle", tracking=1.5); g.append(p)
    p, _ = P(sub, x0 + 60, 324, "mono", 11, HUD_DIM, anchor="middle"); g.append(p)
    return "".join(g)

o.append(tape(70, "#tapeL", "#vfadeL", -1, "SOLVED", f"{SOLVED}", "leetcode dsa", 50, round(SOLVED/50)*50))
o.append(tape(1010, "#tapeR", "#vfadeR", 1, "CLASS OF", "2027", "b.tech cse", 1, 2027))

# ---- seeker that wanders then snaps to centre ----
o.append(f'''<g class="seeker"><g><animateMotion dur="2.9s" fill="freeze" calcMode="spline" keyTimes="0;1" keySplines=".3 0 .2 1" path="M-260,-95 C-120,40 160,-120 240,30 C300,120 60,40 0,0"/>
  <g transform="translate({CX},{CY})"><path d="M0,-11 L11,0 L0,11 L-11,0 Z" fill="none" stroke="{AMBER}" stroke-width="1.6" filter="url(#glow)"/><circle r="1.8" fill="{AMBER}"/></g></g></g>''')

# ---- name ----
name = "UPMANYU TRIPATHI"
nsz = 60
nw = width(name, "sans-black", nsz, tracking=4)
d, _ = text_path(name, "sans-black", nsz, x=CX - nw / 2, y=CY + 21, tracking=4)
o.append(f'<g mask="url(#namemask)"><path d="{d}" fill="{TXT}" filter="url(#glow)"/></g>')
# scan bar across name during reveal
o.append(f'<rect x="0" y="{CY-38}" width="3" height="76" fill="{HUD}" filter="url(#bigglow)" opacity="0"><animate attributeName="x" values="{CX-nw/2-20};{CX-nw/2-20};{CX+nw/2+20}" keyTimes="0;.62;1" dur="4.4s" fill="freeze"/><animate attributeName="opacity" values="0;0;1;1;0" keyTimes="0;.6;.64;.96;1" dur="4.4s" fill="freeze"/></rect>')

# ---- lock brackets ----
bw, bh = nw / 2 + 30, 50
L = 22
br = []
for sx, sy in [(-1, -1), (1, -1), (-1, 1), (1, 1)]:
    x, y = CX + sx * bw, CY + sy * bh
    br.append(f'<path class="lockcol" d="M{x},{y - sy*L} L{x},{y} L{x - sx*L},{y}" fill="none" stroke="{AMBER}" stroke-width="2.4" stroke-linecap="square" filter="url(#glow)"/>')
o.append(f'<g class="lockbox">{"".join(br)}</g>')

# lock tag
tag, tw = P("TGT LOCKED", 0, 0, "mono-bold", 12, SKY0, tracking=2)
lx, ly = CX + bw - 128, CY - bh - 30
o.append(f'<g class="after"><rect x="{lx}" y="{ly}" width="128" height="20" fill="{HUD}"/>'
         f'<g transform="translate({lx + 64 - tw/2},{ly + 14.5})">{tag}</g></g>')
p, _ = P("CALLSIGN // SKYHUNTER", CX - bw, CY - bh - 15, "mono-med", 12, AMBER, tracking=2)
o.append(f'<g class="after">{p}</g>')

# ---- role line ----
role = "SOFTWARE ENGINEER  ·  FULL-STACK  ·  APPSEC & GRC"
p, _ = P(role, CX, CY + 92, "mono-med", 15, HUD, anchor="middle", tracking=2.5)
o.append(f'<g class="after2" filter="url(#glow)">{p}</g>')

# ---- bottom status strip ----
o.append(f'<line x1="70" y1="{H-52}" x2="1130" y2="{H-52}" stroke="{HUD}" stroke-width="1" opacity=".25"/>')
items = [("BASE", "KANPUR, IN"), ("STACK", "JAVA · TS · REACT · NODE"), ("STREAK", f"{D['streak']}D  ·  BEST {D['longest']}D"), ("STATUS", "OPEN TO SDE / SECURITY")]
xs = [70, 330, 640, 900]
for (k, v), x in zip(items, xs):
    a, aw = P(k, x, H - 26, "mono-med", 11, HUD_DIM, tracking=1.5)
    b, _ = P(v, x + aw + 10, H - 26, "mono-med", 12, AMBER if k == "STATUS" else TXT)
    o.append(a + b)
dot = f'<circle cx="{xs[3]-10}" cy="{H-30}" r="3.5" fill="{HUD}" class="blink" filter="url(#glow)"/>'
o.append(dot)

# top corners
p, _ = P(f"SKH-01  ·  {D['year_total']:,} CONTRIB/YR" if D["year_total"] else "SKH-01  MASTER ARM", 70, 62, "mono-med", 11, HUD_DIM, tracking=1.5); o.append(p)
p, _ = P(f"IST {NOW:%H:%M}  ·  {'NIGHT' if NIGHT else 'DAY'} OPS", 1130, 62, "mono-med", 11, HUD_DIM, anchor="end", tracking=1.5); o.append(p)

o.append(frame_close(H))
o.append('</svg>')
open(OUT + '/hud-header.svg', 'w').write("".join(o))
print("ok", round(nw))
