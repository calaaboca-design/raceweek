"""Rebuild index.html. Edit these, then run: python3 build.py  (i18n.py = UI text in 6 languages; osm/*.json = circuit outlines fetched from OpenStreetMap by osmfetch.py)
 - gen.py: race dates + estimated session times (local times per circuit)
 - official.json: official session times, key "<series>-<round>" (series keys: f1 f2 f3 motogp moto2 moto3 wec fe indycar nascar imsa wrc dakar wsbk supercars supergt dtm classic) -> [[session, UTC ISO "YYYY-MM-DDTHH:MMZ"], ...]
   sessions: f1 fp1 fp2 fp3 sq sprint quali race | motogp fp1 prac quali sprint race | wec hyper race
   others: prac feature quali race quali1 race1 quali2 race2 start power prologue stage1 finish superpole spr; "=Name" = literal label
 - watch.json: where to watch per country/series
 - meta.json: {"checked": "YYYY-MM-DD"} date of last automatic check
"""
import json,subprocess,os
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
seen={}
for e in ev:
    k=f'{e["s"]}-{e["r"]}'
    if e["r"]==0:
        seen[k]=seen.get(k,0)+1; k+=f'x{seen[k]}'
    e["id"]=k
ev.sort(key=lambda e:e["ss"][-1][1])
meta=json.load(open("meta.json"))
t=open("tpl.html").read()
j=lambda x:json.dumps(x,ensure_ascii=False,separators=(',',':'))
o=t.replace('__DATA__',j(ev)).replace('__MAPS__',open('maps.json').read()).replace('__WATCH__',j(json.load(open('watch.json')))).replace('__CHECKED__',meta["checked"]).replace('__I18N__',j(__import__('i18n').T))
open("index.html","w").write(o)
print("built:",len(ev),"events,",sum(1 for e in ev if e.get("o")),"with official times")
