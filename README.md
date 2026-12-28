# RACEWEEK

A motorsport calendar for the 2027 season: 30 series, 60 countries, 10 languages, session times in the time zone of the country picked (a Time zone menu for countries with more than one; "Other country" uses the device's zone), circuit maps, where to watch, a this-weekend view and results of finished races.

Live site: https://getraceweek.com (GitHub Pages, from `main`, root folder; the old github.io address redirects there)

## How it is built
- `index.html` at the root is the whole site (one file). It is generated: do not edit it by hand.
- `src/` holds the data and the build script. Everything the build needs is in this repository.
- Build: `python3 src/build.py` writes `index.html` and prints the version shown in the footer.
- Check: `python3 tools/check_build.py`, then the visual checks in [TESTING.md](TESTING.md).
- Publish: push to `main`, then `python3 tools/wait_for_pages.py` waits until that exact commit is live.

## Version number
The footer shows the version from `src/version.txt` (`RACEWEEK · 27.0`). The first number is the season year.
- A new feature or a change people can see: raise the middle number and drop the last one (27.0 → 27.1, 27.1.2 → 27.2).
- A small fix or a data update (times, TV, results): add or raise the last number (27.1 → 27.1.1 → 27.1.2).
- A new season starts at the new year: 28.0.
Change `src/version.txt` in the same commit as the change, then build. A build id (a short fingerprint of the page) is in the `raceweek-build` meta tag, so you can still check that the live page is the newest build.

## Files in `src/`
| File | What it holds |
|---|---|
| `gen.py` | Race dates and estimated session times (local time at each circuit) |
| `official.json` | Official session times in UTC, key `<series>-<round>`; they replace the estimates |
| `watch.json`, `youtube.json` | Where to watch per country and series; free YouTube live streams |
| `maps.py` | Turns circuit outlines into the drawn maps (`maps.json`, `mapsbg.json`) |
| `circuits/` | Outlines from bacinger/f1-circuits (MIT, see `circuits/LICENSE.md`) |
| `osm/`, `osmfetch.py`, `dayroad.py` | Outlines from OpenStreetMap and the scripts that fetch them |
| `venues.py`, `worlddots.py`, `world.json`, `vendor/` | Venues with no outline and the dotted world map |
| `i18n.py`, `i18n_more.py` | Interface text in 10 languages |
| `tpl.html` | Page layout, style and behaviour |
| `results.json` | Results of finished events (key = event id), shown in the Results tab |
| `meta.json` | Date of the last check of the calendars |
| `version.txt` | Version shown in the footer (see Version number) |
| `icon.svg` | The RW logo used as the site icon (embedded in `tpl.html` with a 32 px and a 180 px PNG) |

## Credits
Circuit outlines: [bacinger/f1-circuits](https://github.com/bacinger/f1-circuits) (MIT) and © OpenStreetMap contributors (ODbL).
World map dots: [world-atlas](https://github.com/topojson/world-atlas) (ISC), from Natural Earth (public domain).
