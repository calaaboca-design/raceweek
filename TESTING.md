# Checks before saying a new version is live

Automatic checks only catch broken data. Eduardo finds problems by looking at the page, so look at it the same way.

## 1. Build
- Raise `src/version.txt` (see README, Version number)
- `python3 src/build.py` (writes `index.html` at the root; note the version it prints)
- `python3 tools/check_build.py` must say "automatic checks passed"

## 2. Look at the page (phone width about 390 px, and a computer screen)
- [ ] Country screen: it stays in English. Pick Japan, go back, pick Brazil: still English, then Portuguese inside.
- [ ] Country search finds "Brazil" and a few other countries.
- [ ] Next session countdown shows, with the right series and circuit.
- [ ] The dot moves around the circuit outline without jumping off the track.
- [ ] World map has no broken pieces (Russia across the date line, Alaska, New Zealand).
- [ ] Series picker: All, Clear and Done stay on top while scrolling; no sideways scroll bar anywhere.
- [ ] Calendar and This weekend tabs both work; try a date in the middle of a long event (Dakar, Le Mans, Nürburgring 24h).
- [ ] Where to watch shows for the chosen country.
- [ ] A finished event leaves the calendar when it ends and shows in Results; an event with recorded results opens to the full classification.
- [ ] Footer shows `RACEWEEK · <version>` matching `src/version.txt`, and the time zone sentence names the zone in words (e.g. "Brasília / São Paulo · Horário Padrão de Brasília (GMT-3)").
- [ ] Time zones: pick United States: the Time zone menu shows and changing it moves every time (hero, calendar, This weekend). Pick Japan: no menu, times in Japan time. Pick Other country: times in the device's zone.
- [ ] Every new country in the picker gets a zone in `Z1` or a list in `ZM` (`tpl.html`); `check_build.py` fails otherwise.

## 3. When circuit maps change
- `python3 tools/tracksheet.py` and look at every outline in `tracks.html`.
- A venue can use a different layout per series (Daytona: oval for NASCAR, road course for IMSA). Check every series at that venue.

## 4. Publish
- Push to `main`, then `python3 tools/wait_for_pages.py`. Say the site is live only after it prints `LIVE:` for that commit.
- Tell Eduardo the version, so he can check the footer himself (a hard refresh, Ctrl + F5, shows the newest copy).

## When a bug is found
Name the kind of bug, list every place it can happen, check them all, and say which ones were checked.
