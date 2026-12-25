"""Fetch circuit outlines from OpenStreetMap into osm/<venue>.json.
Usage: python3 src/osmfetch.py [venue name ...]   (no names = every venue in C that has no file yet)
Existing files are never overwritten: delete a file first to fetch it again.
The Nürburgring Nordschleife is too big for one OSM request, so it is fetched as six tiles and merged
(a single request returned only about half the lap). Host: api.openstreetmap.org (overpass-api.de keeps dropping)."""
import json,math,subprocess,sys,time,xml.etree.ElementTree as ET,os
HERE=os.path.dirname(os.path.abspath(__file__))
def get(lo0,la0,lo1,la1):
    url=f"https://api.openstreetmap.org/api/0.6/map?bbox={lo0:.5f},{la0:.5f},{lo1:.5f},{la1:.5f}"
    r=subprocess.run(["curl","-sS","-m","120","-A","race-calendar-builder/1.0","-o","/tmp/osm.xml","-w","%{http_code}",url],capture_output=True,text=True)
    return (ET.parse("/tmp/osm.xml").getroot() if r.stdout=="200" else None), r
C={"Autodrom Most":(50.5194,13.6072),"Automotodrom Brno":(49.2033,16.4444),"Autopolis":(33.0369,130.9969),"Autódromo de Goiânia":(-16.7196,-49.1934),
"Barber Motorsports Park":(33.5317,-86.6194),"Brands Hatch":(51.3569,0.2631),"Bristol Motor Speedway":(36.5157,-82.2570),"Bugatti Circuit":(47.9563,0.2075),
"Canadian Tire Motorsport Park":(44.0481,-78.6756),"Chang International Circuit":(14.9581,103.0844),"Charlotte Motor Speedway":(35.3520,-80.6828),
"Chicagoland Speedway":(41.4747,-88.0573),"Circuit Ricardo Tormo":(39.4859,-0.6306),"Circuito de Jerez":(36.7086,-6.0341),"Circuito del Jarama":(40.6170,-3.5850),
"Cremona Circuit":(45.0800,10.3000),"DEKRA Lausitzring":(51.5340,13.9286),"Darlington Raceway":(34.2950,-79.9054),"Daytona International Speedway":(29.1852,-81.0705),
"Donington Park":(52.8306,-1.3750),"Dover Motor Speedway":(39.1897,-75.5302),"EchoPark Speedway":(33.3839,-84.3170),"Fuji Speedway":(35.3717,138.9256),
"Hidden Valley Raceway":(-12.4440,130.9080),"Homestead-Miami Speedway":(25.4517,-80.4089),"Indianapolis Motor Speedway (oval)":(39.7950,-86.2347),
"Iowa Speedway":(41.6767,-93.0119),"Kansas Speedway":(39.1157,-94.8311),"Las Vegas Motor Speedway":(36.2719,-115.0103),"Mandalika Circuit":(-8.8956,116.3013),
"Martinsville Speedway":(36.6339,-79.8517),"Michelin Raceway Road Atlanta":(34.1494,-83.8158),"Michigan International Speedway":(42.0661,-84.2414),
"Mid-Ohio Sports Car Course":(40.6892,-82.6361),"Milwaukee Mile":(43.0197,-88.0108),"Misano World Circuit":(43.9618,12.6835),"Mobility Resort Motegi":(36.5328,140.2275),
"MotorLand Aragón":(41.0783,-0.2032),"Motorsport Arena Oschersleben":(52.0275,11.2797),"Mount Panorama Circuit":(-33.4475,149.5578),
"Nashville Superspeedway":(36.0450,-86.4106),"New Hampshire Motor Speedway":(43.3628,-71.4606),"North Wilkesboro Speedway":(36.1406,-81.0742),
"Okayama International Circuit":(34.9150,134.2211),"Phillip Island Grand Prix Circuit":(-38.5022,145.2333),"Phoenix Raceway":(33.3747,-112.3114),
"Pocono Raceway":(41.0558,-75.5122),"Portland International Raceway":(45.5947,-122.6939),"Richmond Raceway":(37.5925,-77.4194),"Road America":(43.7978,-87.9897),
"Ruapuna Raceway":(-43.5330,172.5200),"Sachsenring":(50.7917,12.6889),"Sandown Raceway":(-37.9492,145.1667),"Sebring International Raceway":(27.4550,-81.3483),
"Sonoma Raceway":(38.1611,-122.4547),"Sportsland Sugo":(38.1406,140.7781),"Sydney Motorsport Park":(-33.8031,150.8708),"Symmons Plains Raceway":(-41.6550,147.2500),
"TT Circuit Assen":(52.9617,6.5236),"Talladega Superspeedway":(33.5669,-86.0656),"Taupō International Motorsport Park":(-38.6600,176.1300),"Texas Motor Speedway":(33.0372,-97.2811),
"The Bend Motorsport Park":(-35.2850,139.5250),"Virginia International Raceway":(36.5683,-79.2056),"Wanneroo Raceway":(-31.6611,115.7908),
"WeatherTech Raceway Laguna Seca":(36.5844,-121.7536),"World Wide Technology Raceway":(38.6503,-90.1356),"Nürburgring Nordschleife":(50.3456,6.9636),"Norisring":(49.4300,11.1200),"Snetterton Circuit":(52.4636,0.9456),"Oulton Park":(53.1797,-2.6136),"Thruxton Circuit":(51.2072,-1.6086),"Knockhill Racing Circuit":(56.1306,-3.5097),"Croft Circuit":(54.4547,-1.5556),"Ridge Motorsports Park":(47.2547,-123.1914),"New Jersey Motorsports Park":(39.3594,-75.0681),"Utah Motorsports Campus":(40.5847,-112.3778)}
only=sys.argv[1:]
for name,(la,lo) in C.items():
    if only and name not in only: continue
    fn=os.path.join(HERE,"osm",f"{name}.json")
    if os.path.exists(fn): continue
    roots=[]
    if "Nordschleife" in name:
        # 3 x 2 tiles covering the whole loop (about 0.14 x 0.14 degrees)
        d=0.07; dl=d/math.cos(math.radians(la)); ok=True
        for i in range(3):
            for j in range(2):
                x0=lo-dl+i*(2*dl/3); y0=la-d+j*d
                root,r=get(x0,y0,x0+2*dl/3,y0+d)
                if root is None: print(name,"tile",i,j,"HTTP",r.stdout,r.stderr[:80]); ok=False; break
                roots.append(root); time.sleep(1)
            if not ok: break
        if not ok: continue
    else:
        d=0.018
        for attempt in range(3):
            dl=d/math.cos(math.radians(la))
            root,r=get(lo-dl,la-d,lo+dl,la+d)
            if root is not None: break
            d*=0.6
        if root is None: print(name,"HTTP",r.stdout,r.stderr[:80]); continue
        roots=[root]
    nodes={n.get("id"):(float(n.get("lon")),float(n.get("lat"))) for root in roots for n in root.iter("node")}
    wmap={}
    for root in roots:
        for w in root.iter("way"): wmap[w.get("id")]=w
    ways=[]
    for w in wmap.values():
        t={x.get("k"):x.get("v") for x in w.iter("tag")}
        if t.get("highway")!="raceway" or t.get("area")=="yes": continue
        nm=(t.get("name","")+" "+t.get("sport","")+" "+t.get("raceway","")+" "+t.get("description","")).lower()
        if any(k in nm for k in("kart","pit","drag","thunder valley","แดรก","motocross","dirt","oval course" if "Speedway" not in name else "@@")): continue
        refs=[nd.get("ref") for nd in w.iter("nd")]
        pts=[nodes[x] for x in refs if x in nodes]
        if len(pts)>1: ways.append(dict(refs=refs,pts=pts,name=t.get("name","")))
    # connected components by shared nodes; keep the longest
    par=list(range(len(ways)))
    def f(i):
        while par[i]!=i: par[i]=par[par[i]]; i=par[i]
        return i
    idx={}
    for i,w in enumerate(ways):
        for x in w["refs"]:
            if x in idx: par[f(i)]=f(idx[x])
            else: idx[x]=i
    def L(p): return sum(math.hypot((p[i][0]-p[i-1][0])*math.cos(math.radians(la)),p[i][1]-p[i-1][1]) for i in range(1,len(p)))*111
    comp={}
    for i,w in enumerate(ways): comp.setdefault(f(i),[]).append(w)
    if not comp: print(name,"no raceway"); continue
    best=max(comp.values(),key=lambda ws:sum(L(w["pts"]) for w in ws))
    km=sum(L(w["pts"]) for w in best)
    json.dump([w["pts"] for w in best],open(fn,"w"))
    print(f"{name}: {len(best)} ways, {km:.1f} km, names={sorted({w['name'] for w in best})[:4]}")
    time.sleep(1)
