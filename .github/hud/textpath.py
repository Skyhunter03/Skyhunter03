"""Turn a string into SVG path data with a given TTF, so the SVG renders the same everywhere."""
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

import os
FONTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts")
_cache = {}


def font(name):
    path = {
        "mono": f"{FONTS}/GeistMono-Regular.ttf",
        "mono-med": f"{FONTS}/GeistMono-Medium.ttf",
        "mono-bold": f"{FONTS}/GeistMono-Bold.ttf",
        "sans": f"{FONTS}/Geist-Regular.ttf",
        "sans-med": f"{FONTS}/Geist-Medium.ttf",
        "sans-semi": f"{FONTS}/Geist-SemiBold.ttf",
        "sans-bold": f"{FONTS}/Geist-Bold.ttf",
        "sans-black": f"{FONTS}/Geist-Black.ttf",
    }[name]
    if path not in _cache:
        _cache[path] = TTFont(path)
    return _cache[path]


def _num(v):
    """Two decimals is far below a pixel; drops float noise like 60.650999999999996."""
    s = f"{v:.2f}".rstrip("0").rstrip(".")
    return "0" if s in ("", "-0") else s


def text_path(s, fontname, size, x=0.0, y=0.0, tracking=0.0):
    """Return (d, advance_width). y is the baseline."""
    f = font(fontname)
    gs = f.getGlyphSet()
    cmap = f.getBestCmap()
    upem = f["head"].unitsPerEm
    scale = size / upem
    pen = SVGPathPen(gs, ntos=_num)
    cx = 0.0
    for ch in s:
        gname = cmap.get(ord(ch))
        if gname is None:
            gname = cmap.get(ord("?"))
        g = gs[gname]
        tp = TransformPen(pen, (scale, 0, 0, -scale, x + cx, y))
        g.draw(tp)
        cx += g.width * scale + tracking
    return pen.getCommands(), cx - (tracking if s else 0)


def width(s, fontname, size, tracking=0.0):
    return text_path(s, fontname, size, tracking=tracking)[1]
