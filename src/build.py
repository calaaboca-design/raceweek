"""Rebuild the site. Edit these, then run: python3 src/build.py  -> writes index.html at the repository root (the published page)
 (i18n.py + i18n_more.py = UI text in 10 languages; circuits/*.geojson = outlines from bacinger/f1-circuits (MIT); osm/*.json = circuit outlines fetched from OpenStreetMap by osmfetch.py)
 - gen.py: race dates + estimated session times (local times per circuit)
 - official.json: official session times, key "<series>-<round>" (series keys: f1 f2 f3 motogp moto2 moto3 wec elms fe indycar nascar imsa wrc dakar wsbk supercars supergt dtm tt n24 pikes goodwood ...) -> [[session, UTC ISO "YYYY-MM-DDTHH:MMZ"], ...]
   sessions: f1 fp1 fp2 fp3 sq sprint quali race | motogp fp1 prac quali sprint race | wec hyper race
   others: prac feature quali race quali1 race1 quali2 race2 start power prologue stage1 (stage2, stage3 ... take the Stage 1 wording with their number) finish superpole spr; "=Name" = literal label
 - watch.json: where to watch per country/series
 - youtube.json: free YouTube live streams per series (country limits, event filter)
 - venues.py: location + kind for venues with no circuit outline (shown on a dotted world map; world.json from worlddots.py)
 - results.json: results of finished events (key = event id), shown in the Results tab
 - meta.json: {"checked": "YYYY-MM-DD"} date of last automatic check
 - version.txt: version shown in the footer (27.1 = new feature or visible change, 27.0.1 = small fix or data update)
"""
import json,subprocess,os,hashlib,sys,re
os.chdir(os.path.dirname(os.path.abspath(__file__)))
ev=json.loads(subprocess.run(["python3","gen.py"],capture_output=True,text=True,check=True).stdout)
open("data.json","w").write(json.dumps(ev,ensure_ascii=False))
subprocess.run(["python3","maps.py"],check=True,capture_output=True)
ev=json.load(open("data.json"))
off=json.load(open("official.json"))
for e in ev:
    k=f'{e["s"]}-{e["r"]}' if e["r"] else None
    if k in off and off[k]:
        e["ss"]=off[k]; e["o"]=1
import math,venues
MP=json.load(open("maps.json")); WD=json.load(open("world.json"))
def wxy(ll):
    lat,lon=ll; y=-math.degrees(math.log(math.tan(math.pi/4+math.radians(lat)/2)))
    return [round((lon+180)/WD["step"]-.5,2),round((y-WD["y0"])/WD["step"],2)]
for e in ev:
    if e.get("m") not in MP:
        e.pop("m",None); e.pop("ll",None)
        if not venues.attach(e): print("no location for",e["s"],e["c"],e.get("city")); continue
    e["w"]=wxy(e["ll"]); e["ll"]=[round(x,4) for x in e["ll"]]
    if e.get("m") in MP: e["x"]=1
    if "ll2" in e: e["w2"]=wxy(e.pop("ll2"))
seen={}
for e in ev:
    k=f'{e["s"]}-{e["r"]}'
    if e["r"]==0:
        seen[k]=seen.get(k,0)+1; k+=f'x{seen[k]}'
    e["id"]=k
# calendar order: by the start of the first session, then by the last one (a long event like the Dakar sits where it starts)
ev.sort(key=lambda e:(e["ss"][0][1],e["ss"][-1][1]))
meta=json.load(open("meta.json"))
t=open("tpl.html").read()
j=lambda x:json.dumps(x,ensure_ascii=False,separators=(',',':'))
o=t.replace('__DATA__',j(ev)).replace('__MAPS__',open('maps.json').read()).replace('__MAPSBG__',open('mapsbg.json').read()).replace('__WATCH__',j(json.load(open('watch.json')))).replace('__CHECKED__',meta["checked"]).replace('__YT__',j({k:v for k,v in json.load(open('youtube.json')).items() if not k.startswith('_')})).replace('__WORLD__',WD['d']).replace('__WH__',str(WD['rows'])).replace('__I18N__',j(__import__('i18n').T)).replace('__RES__',j({k:v for k,v in json.load(open('results.json')).items() if not k.startswith('_')}))
# version shown in the footer comes from version.txt (YY.minor, or YY.minor.patch for small fixes; see README)
ver=open("version.txt").read().strip()
if not re.fullmatch(r"\d{2}\.\d+(\.\d+)?",ver): sys.exit(f"version.txt must look like 27.1 or 27.0.1, not {ver!r}")
# a short fingerprint of the page stays in a meta tag, so the same data always gives the same build id
# and anyone can check on the live site whether the newest build is the one being served
fp=hashlib.sha256(o.encode()).hexdigest()[:7]
o=o.replace('__VER__',ver).replace('<meta charset="utf-8">','<meta charset="utf-8"><meta name="raceweek-build" content="'+fp+'">',1)
root=os.path.join("..","index.html")
open(root,"w").write(o.replace('<meta name="claude:search"','<meta name="description"',1))
print("built:",len(ev),"events,",sum(1 for e in ev if e.get("o")),"with official times; version",ver,"build",fp,"-> index.html")
