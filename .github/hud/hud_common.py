"""Shared look for the Skyhunter HUD set."""
import os, json, datetime
from textpath import text_path, width

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
OUT = os.environ.get("HUD_OUT", os.path.join(ROOT, "assets"))
os.makedirs(OUT, exist_ok=True)


def data():
    p = os.environ.get("HUD_DATA", os.path.join(HERE, "data.json"))
    d = {}
    if os.path.exists(p):
        d = json.load(open(p))
    d.setdefault("leetcode_solved", 500)
    d.setdefault("year_total", 0)
    d.setdefault("streak", 0)
    d.setdefault("longest", 0)
    d.setdefault("active_days", 0)
    d.setdefault("last_active", "")
    d.setdefault("funfibe_version", "")
    d.setdefault("weeks", [])
    return d


def ist_now():
    return datetime.datetime.utcnow() + datetime.timedelta(hours=5, minutes=30)

W = 1200
SKY0 = "#03070c"
SKY1 = "#0a1824"
HUD = "#3dff8f"       # phosphor green
HUD_DIM = "#1d7a47"
AMBER = "#ffb020"
CYAN = "#4ee6ff"
RED = "#ff5468"
TXT = "#d7ffe6"
MUTED = "#5f8f75"


def defs(h):
    return f'''<defs>
  <radialGradient id="sky" cx=".5" cy=".55" r=".75"><stop offset="0" stop-color="{SKY1}"/><stop offset="1" stop-color="{SKY0}"/></radialGradient>
  <radialGradient id="vig" cx=".5" cy=".5" r=".72"><stop offset=".6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".65"/></radialGradient>
  <pattern id="scan" width="4" height="3" patternUnits="userSpaceOnUse"><rect width="4" height="1" fill="{HUD}" opacity=".035"/></pattern>
  <filter id="glow" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="2.2" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
  <filter id="bigglow" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="6" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
  <clipPath id="frame"><rect width="{W}" height="{h}" rx="16"/></clipPath>
</defs>'''


def frame_open(h):
    return f'<rect width="{W}" height="{h}" rx="16" fill="url(#sky)"/><g clip-path="url(#frame)">'


def frame_close(h):
    corners = []
    L = 26
    for (x, y, dx, dy) in [(18, 18, 1, 1), (W - 18, 18, -1, 1), (18, h - 18, 1, -1), (W - 18, h - 18, -1, -1)]:
        corners.append(f'<path d="M{x},{y + dy * L} L{x},{y} L{x + dx * L},{y}" fill="none" stroke="{HUD}" stroke-width="2" opacity=".7"/>')
    return (f'<rect width="{W}" height="{h}" fill="url(#scan)"/><rect width="{W}" height="{h}" fill="url(#vig)"/></g>'
            f'{"".join(corners)}<rect x=".5" y=".5" width="{W - 1}" height="{h - 1}" rx="15.5" fill="none" stroke="#12301f"/>')


def P(s, x, y, font="mono-med", size=15, fill=HUD, cls="", style="", anchor="start", tracking=0.0):
    w = width(s, font, size, tracking=tracking)
    if anchor == "middle":
        x = x - w / 2
    elif anchor == "end":
        x = x - w
    d, _ = text_path(s, font, size, x=x, y=y, tracking=tracking)
    c = f' class="{cls}"' if cls else ""
    st = f' style="{style}"' if style else ""
    return f'<path{c}{st} d="{d}" fill="{fill}"/>', w
