"""Quick automatic checks on the built index.html (run after python3 src/build.py).
These only catch broken data. They do not replace looking at the page: see TESTING.md."""
import json,re,sys,os
root=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..")
h=open(os.path.join(root,"index.html"),encoding="utf-8").read()
bad=[]
def need(cond,msg):
    if not cond: bad.append(msg)
need('<meta name="description"' in h,"page description meta missing")
need('claude:search' not in h,"claude:search meta still in the published page")
for ph in ("__DATA__","__MAPS__","__MAPSBG__","__WATCH__","__CHECKED__","__YT__","__WORLD__","__WH__","__I18N__","__VER__","__RES__"):
    need(ph not in h,f"placeholder {ph} was not filled")
m=re.search(r"RACEWEEK · ([0-9a-f]{7})",h); need(m,"version in footer missing")
line=next(l for l in h.split("\n") if l.startswith("const EV="))
ev=json.loads(line[len("const EV="):].rstrip().rstrip(";"))
nodot=[e["id"] for e in ev if "w" not in e]
need(not nodot,f"events with no dot on the world map (they would show a 'map coming soon' text): {nodot[:10]}")
series=sorted({e["s"] for e in ev})
need(len(series)>=27,f"only {len(series)} series in data")
print(f"{len(ev)} events, {len(series)} series, version {m.group(1) if m else '?'}")
if bad: print("PROBLEMS:"); [print(" -",b) for b in bad if b]; sys.exit(1)
print("automatic checks passed")
