"""Radar scope: sweep finds the five projects, readout panel cycles through them."""
import math
from hud_common import *

H = 440
D = data()
FFV = D.get("funfibe_version") or ""
RX, RY, R = 280, 232, 136
SWEEP = 8.0          # seconds per revolution
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">', defs(H)]
o.append(f'''<defs>
 <linearGradient id="beam" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{HUD}" stop-opacity="0"/><stop offset="1" stop-color="{HUD}" stop-opacity=".55"/></linearGradient>
 <radialGradient id="scope" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{HUD}" stop-opacity=".07"/><stop offset="1" stop-color="{HUD}" stop-opacity=".015"/></radialGradient>
 <clipPath id="disc"><circle cx="{RX}" cy="{RY}" r="{R}"/></clipPath>
</defs>
<style>
 .blink{{animation:bl 1.1s steps(2,end) infinite}} @keyframes bl{{50%{{opacity:0}}}}
</style>''')
o.append(frame_open(H))

# title strip
p, _ = P("TACTICAL // SHIPPED SYSTEMS", 60, 52, "mono-bold", 14, AMBER, tracking=3); o.append(p)
p, _ = P("5 CONTACTS  ·  4 LIVE  ·  1 BETA", 1140, 52, "mono-med", 12, HUD_DIM, anchor="end", tracking=1.5); o.append(p)
o.append(f'<line x1="60" y1="66" x2="1140" y2="66" stroke="{HUD}" opacity=".2"/>')

# scope
o.append(f'<circle cx="{RX}" cy="{RY}" r="{R}" fill="url(#scope)" stroke="{HUD}" stroke-width="1.5" opacity=".9"/>')
for rr in (R*.25, R*.5, R*.75):
    o.append(f'<circle cx="{RX}" cy="{RY}" r="{rr:.0f}" fill="none" stroke="{HUD}" stroke-width=".8" opacity=".22"/>')
for a in range(0, 360, 30):
    t = math.radians(a)
    o.append(f'<line x1="{RX}" y1="{RY}" x2="{RX+R*math.sin(t):.1f}" y2="{RY-R*math.cos(t):.1f}" stroke="{HUD}" stroke-width=".6" opacity=".14"/>')
for a in range(0, 360, 5):
    t = math.radians(a); L = 9 if a % 30 == 0 else 4
    o.append(f'<line x1="{RX+R*math.sin(t):.1f}" y1="{RY-R*math.cos(t):.1f}" x2="{RX+(R+L)*math.sin(t):.1f}" y2="{RY-(R+L)*math.cos(t):.1f}" stroke="{HUD}" stroke-width="1" opacity=".55"/>')
for a, lab in ((0, "000"), (90, "090"), (180, "180"), (270, "270")):
    t = math.radians(a)
    p, _ = P(lab, RX + (R+24)*math.sin(t), RY - (R+24)*math.cos(t) + 4, "mono", 11, HUD_DIM, anchor="middle"); o.append(p)

# sweep wedge (trailing fade), rotating clockwise
wedge = []
N = 24
for i in range(N):
    a0, a1 = -60 + i*60/N, -60 + (i+1)*60/N
    t0, t1 = math.radians(a0), math.radians(a1)
    op = (i+1)/N * .32
    wedge.append(f'<path d="M{RX},{RY} L{RX+R*math.sin(t0):.1f},{RY-R*math.cos(t0):.1f} A{R},{R} 0 0 1 {RX+R*math.sin(t1):.1f},{RY-R*math.cos(t1):.1f} Z" fill="{HUD}" opacity="{op:.3f}"/>')
o.append(f'<g clip-path="url(#disc)"><g>{"".join(wedge)}<line x1="{RX}" y1="{RY}" x2="{RX}" y2="{RY-R}" stroke="{HUD}" stroke-width="2" filter="url(#glow)"/>'
         f'<animateTransform attributeName="transform" type="rotate" from="0 {RX} {RY}" to="360 {RX} {RY}" dur="{SWEEP}s" repeatCount="indefinite"/></g></g>')

targets = [
    ("FUNFIBE", 52, .70, "LISTEN + WATCH TOGETHER", "music app · rooms · voice · mood autoplay", "LIVE", f"115+ users · {FFV} shipped" if FFV else "115+ users, zero paid promo", "Flutter · Node.js · WebRTC · Rust"),
    ("SENTRIX", 138, .52, "AI GRC + AUDIT AUTOMATION", "iso 27001 · dpdp · policy review in seconds", "LIVE", "policy reviews: hours → seconds", "Next.js · NestJS · Gemini · BullMQ"),
    ("INVESTIN", 226, .80, "PERSONAL FINANCE, INDIA", "cas import · real xirr · goal sips · tax harvest", "LIVE", "argon2id + 2fa, dpdp-aligned", "Next.js · PostgreSQL"),
    ("FLOWDESK", 312, .42, "REAL-TIME MARKET TERMINAL", "stocks · fii/dii · scanners · order flow", "BETA", "private beta", "Next.js · NATS · WebSockets"),
    ("TERMVIEWER", 14, .36, "AI CONTRACT + POLICY ANALYZER", "terms · privacy policies · contracts · risk score", "LIVE", "aadhaar + pan masked before any ai", "React · Express · Groq · Three.js"),
]
# blips flash when the beam passes
for i, (nm, ang, rad, *_ ) in enumerate(targets):
    t = math.radians(ang)
    bx, by = RX + R*rad*math.sin(t), RY - R*rad*math.cos(t)
    begin = ang/360*SWEEP
    col = AMBER if nm == "FLOWDESK" else HUD
    o.append(f'<g opacity=".15"><animate attributeName="opacity" values="1;.15" dur="{SWEEP}s" begin="{begin:.2f}s" repeatCount="indefinite" calcMode="spline" keyTimes="0;1" keySplines=".1 .6 .3 1"/>'
             f'<circle cx="{bx:.1f}" cy="{by:.1f}" r="5" fill="{col}" filter="url(#glow)"/>'
             f'<circle cx="{bx:.1f}" cy="{by:.1f}" r="5" fill="none" stroke="{col}"><animate attributeName="r" values="5;22" dur="{SWEEP}s" begin="{begin:.2f}s" repeatCount="indefinite" keyTimes="0;.25" calcMode="spline" keySplines=".2 .8 .3 1"/><animate attributeName="opacity" values="1;0;0" keyTimes="0;.25;1" dur="{SWEEP}s" begin="{begin:.2f}s" repeatCount="indefinite"/></circle></g>')
    p, _ = P(f"T{i+1:02d}", bx + 10, by - 8, "mono-med", 10, col); o.append(f'<g opacity=".8">{p}</g>')

# lock bracket that hops between targets, synced with the panel
CYC = 17.5
n = len(targets)
seg = 1/n
vals, keys = [], []
for i, (nm, ang, rad, *_ ) in enumerate(targets):
    t = math.radians(ang)
    x, y = RX + R*rad*math.sin(t), RY - R*rad*math.cos(t)
    vals += [f"{x:.1f},{y:.1f}", f"{x:.1f},{y:.1f}"]
    keys += [i*seg + .02*(i > 0), (i+1)*seg - .02]
keys[0] = 0
vals.append(vals[0]); keys.append(1)
br = "".join(f'<path d="M{sx*14},{sy*6} L{sx*14},{sy*14} L{sx*6},{sy*14}" fill="none" stroke="{TXT}" stroke-width="1.8"/>' for sx in (-1, 1) for sy in (-1, 1))
o.append(f'<g filter="url(#glow)"><animateTransform attributeName="transform" type="translate" values="{";".join(vals)}" keyTimes="{";".join(f"{k:.3f}" for k in keys)}" dur="{CYC}s" repeatCount="indefinite" calcMode="spline" keySplines="{";".join([".6 0 .2 1"]*(len(vals)-1))}"/>{br}</g>')

# readout panel — one page per target, cross-fading
PX, PY = 520, 96
o.append(f'<rect x="{PX}" y="{PY}" width="620" height="270" rx="6" fill="{SKY0}" fill-opacity=".55" stroke="{HUD}" stroke-opacity=".35"/>')
for i, (nm, ang, rad, kind, feats, status, proof, stack) in enumerate(targets):
    a0, a1 = i*seg, (i+1)*seg
    kt = [0, max(a0-.001, 0), a0+.015, a1-.02, min(a1+.001, 1), 1]
    vv = ["0", "0", "1", "1", "0", "0"] if i else ["1", "1", "1", "1", "0", "0"]
    if i == 0:
        kt = [0, .001, .01, a1-.02, a1+.001, 1]
    g = [f'<g opacity="0"><animate attributeName="opacity" values="{";".join(vv)}" keyTimes="{";".join(f"{k:.3f}" for k in kt)}" dur="{CYC}s" repeatCount="indefinite"/>']
    col = AMBER if status == "BETA" else HUD
    p, _ = P(f"CONTACT T{i+1:02d}  ·  BRG {ang:03d}", PX+28, PY+38, "mono-med", 12, HUD_DIM, tracking=1.5); g.append(p)
    p, sw = P(status, 0, 0, "mono-bold", 12, SKY0, tracking=2)
    g.append(f'<rect x="{PX+620-28-sw-20}" y="{PY+24}" width="{sw+20}" height="20" fill="{col}"/><g transform="translate({PX+620-28-sw-10},{PY+38.5})">{p}</g>')
    p, _ = P(nm, PX+28, PY+98, "sans-black", 46, TXT, tracking=3); g.append(f'<g filter="url(#glow)">{p}</g>')
    p, _ = P(kind, PX+28, PY+132, "mono-bold", 15, col, tracking=2); g.append(p)
    p, _ = P(feats, PX+28, PY+164, "mono", 14, TXT); g.append(f'<g opacity=".85">{p}</g>')
    g.append(f'<line x1="{PX+28}" y1="{PY+190}" x2="{PX+592}" y2="{PY+190}" stroke="{HUD}" opacity=".2"/>')
    p, kw = P("INTEL", PX+28, PY+218, "mono-med", 11, HUD_DIM, tracking=1.5); g.append(p)
    p, _ = P(proof, PX+28+kw+14, PY+218, "mono-med", 13, TXT); g.append(p)
    p, kw = P("BUILD", PX+28, PY+246, "mono-med", 11, HUD_DIM, tracking=1.5); g.append(p)
    p, _ = P(stack, PX+28+kw+14, PY+246, "mono-med", 13, TXT); g.append(p)
    # progress bar for this page
    g.append(f'<rect x="{PX}" y="{PY+268}" width="0" height="2" fill="{col}"><animate attributeName="width" values="0;0;620;620" keyTimes="0;{a0:.3f};{a1:.3f};1" dur="{CYC}s" repeatCount="indefinite"/></rect>')
    g.append('</g>')
    o.append("".join(g))

# footer
dot = f'<circle cx="68" cy="{H-38}" r="3.5" fill="{HUD}" class="blink" filter="url(#glow)"/>'
p, _ = P("SCANNING  ·  links to each system below", 82, H-34, "mono-med", 12, HUD_DIM, tracking=1.5)
o.append(dot + p)
p, _ = P("solo-built, end to end", 1140, H-34, "mono-med", 12, HUD_DIM, anchor="end", tracking=1.5); o.append(p)
o.append(frame_close(H)); o.append('</svg>')
open(OUT + '/hud-radar.svg', 'w').write("".join(o))
print("ok")
