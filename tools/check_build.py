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
m=re.search(r"RACEWEEK · (\d{2}\.\d+(?:\.\d+)?)<",h); need(m,"version in footer missing")
want=open(os.path.join(root,"src","version.txt")).read().strip()
need(not m or m.group(1)==want,f"footer shows {m.group(1) if m else '?'} but src/version.txt says {want}")
need(re.search(r'<meta name="raceweek-build" content="[0-9a-f]{7}">',h),"build fingerprint meta missing")
line=next(l for l in h.split("\n") if l.startswith("const EV="))
ev=json.loads(line[len("const EV="):].rstrip().rstrip(";"))
nodot=[e["id"] for e in ev if "w" not in e]
need(not nodot,f"events with no dot on the world map (they would show a 'map coming soon' text): {nodot[:10]}")
# every country in the picker has a time zone (one in Z1, or a list in ZM), and every zone is a real one
from zoneinfo import ZoneInfo
def jsobj(name):
    l=next(x for x in h.split("\n") if x.startswith(f"const {name}="))
    return l[len(f"const {name}="):l.rindex("]" if name=="C" else "}")+1]
C=[x[0] for x in json.loads(jsobj("C").split(";")[0]) if x[0]!="XX"]
z1=dict(re.findall(r'(\w\w):"([\w/+-]+)"',jsobj("Z1")))
zm_src=h[h.index("const ZM="):h.index("};",h.index("const ZM="))]
zm={k:re.findall(r'\["([\w/+-]+)","',v) for k,v in re.findall(r'(\w\w):\[(.*?\])\]',zm_src,re.S)}
need(not [c for c in C if c not in z1 and c not in zm],f"countries with no time zone: {[c for c in C if c not in z1 and c not in zm]}")
for z in list(z1.values())+[z for l in zm.values() for z in l]:
    try: ZoneInfo(z)
    except Exception: bad.append(f"unknown time zone {z}")
# the calendar lists events in the order they start (an event that ends later must not push an earlier start down)
st=[(e["ss"][0][1],e["ss"][-1][1]) for e in ev]
need(st==sorted(st),"events are not in order of their first session")
series=sorted({e["s"] for e in ev})
need(len(series)>=27,f"only {len(series)} series in data")
print(f"{len(ev)} events, {len(series)} series, version {m.group(1) if m else '?'}")
if bad: print("PROBLEMS:"); [print(" -",b) for b in bad if b]; sys.exit(1)
print("automatic checks passed")
