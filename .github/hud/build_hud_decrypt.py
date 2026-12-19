"""CLASSIFIED panels: each line scrambles, then decrypts into the real text. Loops so it plays whenever opened."""
import random
from hud_common import *

D = data()
split = D.get("leetcode_split") or []
GLYPHS = "ABCDEFGHJKLMNPQRSTUVWXYZ0123456789#$%&*+=<>/\\"
CYCLE = 12.0

panels = {
    "clearances": ("CLEARANCES", [
        "HARVARD CS50 ............. introduction to computer science",
        "MICROSOFT AZ-900 ......... azure fundamentals",
        "MICROSOFT SC-900 ......... security, compliance, identity",
        "ISO/IEC 27001:2022 ....... worked the standard hands-on in grc",
    ]),
    "grcops": ("GRC OPERATIONS  ·  APR–OCT 2026", [
        "ROLE ....... grc analyst intern",
        "SCOPE ...... iso 27001:2022 isms documentation",
        "REGULATION . dpdp act 2023  ·  rbi it framework",
        "HABIT ...... access control + audit trails designed in, not bolted on",
    ]),
    "dsalog": ("DSA LOG  ·  LEETCODE / SKY_HUNTER", [
        f"SOLVED ..... {D['leetcode_solved']} problems",
        (f"SPLIT ...... easy {split[0]}  ·  medium {split[1]}  ·  hard {split[2]}" if len(split) == 3 else "SPLIT ...... easy · medium · hard, live from leetcode"),
        "PROFILE .... leetcode.com/u/Sky_Hunter",
        "CADENCE .... refreshed every few hours by github actions",
    ]),
}

for key, (title, lines) in panels.items():
    H = 110 + len(lines) * 34
    rnd = random.Random(key)
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">', defs(H), frame_open(H)]
    p, _ = P(f"CLASSIFIED  //  {title}", 60, 52, "mono-bold", 14, RED, tracking=3); o.append(p)
    p, _ = P("DECRYPTING", 1140, 52, "mono-med", 12, HUD_DIM, anchor="end", tracking=2); o.append(f'<g><animate attributeName="opacity" values="1;0;1" dur=".8s" repeatCount="indefinite"/>{p}</g>')
    o.append(f'<line x1="60" y1="66" x2="1140" y2="66" stroke="{RED}" opacity=".3"/>')
    for i, ln in enumerate(lines):
        y = 104 + i * 34
        start = .3 + i * .35
        frames = 7
        dt = .09
        groups = []
        for k in range(frames + 1):
            if k < frames:
                # progressively more real characters, left to right
                keep = int(len(ln) * k / frames)
                s = ln[:keep] + "".join(c if c in " ." else rnd.choice(GLYPHS) for c in ln[keep:])
                fill = HUD_DIM if k < frames - 2 else HUD
            else:
                s, fill = ln, TXT
            p, _ = P(s, 60, y, "mono-med", 15, fill)
            a = start + k * dt
            b = a + dt if k < frames else CYCLE - .6
            kt = [0, a / CYCLE, b / CYCLE, 1]
            groups.append(f'<g opacity="0"><animate attributeName="opacity" values="0;1;0;0" keyTimes="{kt[0]};{kt[1]:.4f};{kt[2]:.4f};1" calcMode="discrete" dur="{CYCLE}s" repeatCount="indefinite"/>{p}</g>')
        o.extend(groups)
    o.append(frame_close(H)); o.append('</svg>')
    open(OUT + f'/cls-{key}.svg', 'w').write("".join(o))
print("ok")
