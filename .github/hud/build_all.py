"""Rebuild every HUD panel into $HUD_OUT (default: repo assets/)."""
import os, runpy, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
for name in ["build_hud_header", "build_hud_radar", "build_hud_terrain", "build_hud_log",
             "build_hud_dossier", "build_hud_decrypt", "build_hud_buttons"]:
    print(name, end=": ", flush=True)
    runpy.run_path(os.path.join(HERE, name + ".py"), run_name="__main__")
