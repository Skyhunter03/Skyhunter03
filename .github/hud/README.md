# HUD panels

Every image on the profile is an animated SVG built by these scripts. Text is turned into paths with the Geist fonts in `fonts/`, so the panels look the same in every browser and need no web fonts.

## How it runs

`.github/workflows/hud.yml` runs every 4 hours (and on changes here):

1. restores the last good `data.json` from the `hud-output` branch
2. `fetch.py` pulls live data; any source that fails keeps its previous value
   - LeetCode solved count and difficulty split
   - GitHub contribution calendar (public plus anonymised private counts)
   - latest FunFibe release tag
3. `build_all.py` rebuilds every panel
4. the panels and `data.json` are force-pushed as a single commit to `hud-output`, which the README loads from

## Panels

| File | Script | Live data |
|---|---|---|
| `hud-header.svg` | `build_hud_header.py` | LeetCode count, contributions, streak, IST time, day/night sky |
| `hud-radar.svg` | `build_hud_radar.py` | FunFibe version |
| `hud-terrain.svg` | `build_hud_terrain.py` | contribution calendar |
| `hud-flightlog.svg`, `hud-loadout.svg` | `build_hud_log.py` | none |
| `dossier-*.svg` | `build_hud_dossier.py` | FunFibe version |
| `cls-*.svg` | `build_hud_decrypt.py` | LeetCode split |
| `hb-*.svg` | `build_hud_buttons.py` | none |

## Local build

```bash
pip install fonttools
HUD_DATA=.github/hud/sample-data.json HUD_OUT=/tmp/hud python .github/hud/build_all.py
cd .github/hud && python -m unittest test_stats
```
