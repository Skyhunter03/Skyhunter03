"""Rebuild every HUD panel into $HUD_OUT (default: repo assets/)."""
import os, runpy, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
for name in ["build_hud_header", "build_hud_radar", "build_hud_terrain", "build_hud_log",
             "build_hud_dossier", "build_hud_decrypt", "build_hud_buttons"]:
    print(name, end=": ", flush=True)
    runpy.run_path(os.path.join(HERE, name + ".py"), run_name="__main__")


# Give every panel a <title> so screen readers announce it.
TITLES = {
    "hud-header": "Heads-up display locking onto the name Upmanyu Tripathi",
    "hud-radar": "Radar sweep over four shipped projects",
    "hud-terrain": "3D terrain of the last 12 months of contributions",
    "hud-flightlog": "Flight log of milestones from 2023 to now",
    "hud-loadout": "Tech stack mounted on six wing stations",
}
import glob, html
OUT = os.environ.get("HUD_OUT", os.path.join(HERE, "..", "..", "assets"))
for f in glob.glob(os.path.join(OUT, "*.svg")):
    key = os.path.basename(f)[:-4]
    title = TITLES.get(key) or ("Mission briefing: " + key[8:].title() if key.startswith("dossier-")
             else "Classified panel: " + key[4:] if key.startswith("cls-") else key[3:].replace("-", " ").title() + " button")
    s = open(f).read()
    if "<title>" not in s:
        i = s.index(">") + 1
        s = s[:i] + f'<title>{html.escape(title)}</title>' + s[i:]
        s = s.replace("<svg ", '<svg role="img" ', 1)
        open(f, "w").write(s)
