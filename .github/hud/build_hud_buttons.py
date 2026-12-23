from hud_common import *
BW, BH = 280, 48
def btn(fn, key, label, col=HUD):
    k, kw = P(key, 0, 0, "mono-med", 11, HUD_DIM, tracking=1.5)
    l, lw = P(label, 0, 0, "mono-bold", 15, TXT, tracking=2)
    a = f'<path d="M0,-10 L8,-5.5 L0,-1 Z" fill="{col}"/>'
    tot = kw + 12 + lw
    x0 = (BW - tot) / 2
    br = "".join(f'<path d="M{x},{y+sy*10} L{x},{y} L{x+sx*10},{y}" fill="none" stroke="{col}" stroke-width="2"/>' for x, y, sx, sy in [(2,2,1,1),(BW-2,2,-1,1),(2,BH-2,1,-1),(BW-2,BH-2,-1,-1)])
    s = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {BW} {BH}" width="{BW}" height="{BH}">'
         f'<defs><linearGradient id="sh" x1="0" x2="1"><stop offset="0" stop-color="{col}" stop-opacity="0"/><stop offset=".5" stop-color="{col}" stop-opacity=".22"/><stop offset="1" stop-color="{col}" stop-opacity="0"/></linearGradient><clipPath id="c"><rect width="{BW}" height="{BH}" rx="4"/></clipPath></defs>'
         f'<rect width="{BW}" height="{BH}" rx="4" fill="{SKY0}"/><rect x=".5" y=".5" width="{BW-1}" height="{BH-1}" rx="3.5" fill="none" stroke="{col}" stroke-opacity=".35"/>'
         f'<g clip-path="url(#c)"><rect x="-120" y="0" width="100" height="{BH}" fill="url(#sh)"><animate attributeName="x" values="-120;-120;{BW+20}" keyTimes="0;.6;1" dur="4s" repeatCount="indefinite"/></rect></g>'
         f'{br}<g transform="translate({x0},{BH/2+4.5})">{k}</g><g transform="translate({x0+kw+12},{BH/2+5.5})">{l}</g>'
         f'<g transform="translate({BW-28},{BH/2+5.5})">{a}<animate attributeName="opacity" values="1;.3;1" dur="1.4s" repeatCount="indefinite"/></g></svg>')
    open(OUT + f'/hb-{fn}.svg', 'w').write(s)
btn("funfibe", "T01", "FUNFIBE"); btn("sentrix", "T02", "SENTRIX"); btn("investin", "T03", "INVESTIN"); btn("flowdesk", "T04", "FLOWDESK", AMBER); btn("termviewer", "T05", "TERMVIEWER")
btn("portfolio", "WEB", "PORTFOLIO"); btn("linkedin", "NET", "LINKEDIN"); btn("leetcode", "DSA", "LEETCODE"); btn("email", "COM", "EMAIL")
print("ok")
btn("open-live", "GO", "OPEN LIVE"); btn("back", "RTB", "BACK TO PROFILE")
