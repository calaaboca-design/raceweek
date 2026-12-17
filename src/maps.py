import json,math,glob,os
base="/home/user/bacinger/f1-circuits/circuits/"
def path(fn):
    g=json.load(open(base+fn+".geojson"))
    geom=g["features"][0]["geometry"]
    cs=geom["coordinates"]
    if geom["type"]=="Polygon": cs=cs[0]
    if geom["type"]=="MultiLineString": cs=[p for l in cs for p in l]
    lat0=sum(c[1] for c in cs)/len(cs); k=math.cos(math.radians(lat0))
    pts=[(c[0]*k,-c[1]) for c in cs]
    xs=[p[0] for p in pts]; ys=[p[1] for p in pts]
    w=max(xs)-min(xs); h=max(ys)-min(ys); W,H,P=400,260,20
    s=min((W-2*P)/w,(H-2*P)/h); ox=(W-w*s)/2; oy=(H-h*s)/2
    q=[(round((x-min(xs))*s+ox,1),round((y-min(ys))*s+oy,1)) for x,y in pts]
    out=[q[0]]
    for p in q[1:]:
        if abs(p[0]-out[-1][0])+abs(p[1]-out[-1][1])>=1.5: out.append(p)
    return "M"+"L".join(f"{x:g} {y:g}" for x,y in out)
M={"Bahrain International Circuit":"bh-2002","Jeddah Corniche Circuit":"sa-2021","Albert Park":"au-1953","Suzuka":"jp-1962",
"Shanghai International Circuit":"cn-2004","Miami International Autodrome":"us-2022","Circuit Gilles Villeneuve":"ca-1978",
"Circuit de Monaco":"mc-1929","Algarve International Circuit":"pt-2008","Silverstone":"gb-1948","Red Bull Ring":"at-1969",
"Spa-Francorchamps":"be-1925","Hungaroring":"hu-1986","Monza":"it-1922","Madring":"es-2026","Baku City Circuit":"az-2016",
"Istanbul Park":"tr-2005","Marina Bay":"sg-2008","Circuit of the Americas":"us-2012","Autódromo Hermanos Rodríguez":"mx-1962",
"Interlagos":"br-1940","Las Vegas Strip Circuit":"us-2023","Lusail International Circuit":"qa-2004","Yas Marina":"ae-2009",
"Autódromo Oscar y Juan Gálvez":"ar-1952","Mugello":"it-1914","Circuit de Barcelona-Catalunya":"es-1991",
"Sepang International Circuit":"my-1999","Autodromo Enzo e Dino Ferrari":"it-1953","Watkins Glen International":"us-1956","Indianapolis Motor Speedway":"us-1909","Circuit de Nevers Magny-Cours":"fr-1960","Autódromo do Estoril":"pt-1972","Circuit Zandvoort":"nl-1948","Hockenheimring":"de-1932","Circuit Paul Ricard":"fr-1969","Nürburgring":"de-1927"}
def opath(fn):
    ls=json.load(open(fn))
    allp=[p for l in ls for p in l]
    lat0=sum(p[1] for p in allp)/len(allp); k=math.cos(math.radians(lat0))
    xs=[p[0]*k for p in allp]; ys=[-p[1] for p in allp]
    w=max(xs)-min(xs) or 1e-9; h=max(ys)-min(ys) or 1e-9; W,H,P=400,260,20
    s=min((W-2*P)/w,(H-2*P)/h); ox=(W-w*s)/2; oy=(H-h*s)/2
    out=""
    for l in ls:
        q=[(round((x*k-min(xs))*s+ox,1),round((-y-min(ys))*s+oy,1)) for x,y in l]
        o=[q[0]]
        for p in q[1:]:
            if abs(p[0]-o[-1][0])+abs(p[1]-o[-1][1])>=1.5: o.append(p)
        if o[-1]!=q[-1]: o.append(q[-1])
        out+="M"+"L".join(f"{x:g} {y:g}" for x,y in o)
    return out
def center(f):
    if f.startswith("osm:"):
        allp=[p for l in json.load(open("osm/"+f[4:]+".json")) for p in l]
    else:
        g=json.load(open(base+f+".geojson"))["features"][0]["geometry"]; cs=g["coordinates"]
        allp=cs[0] if g["type"]=="Polygon" else [p for l in cs for p in l] if g["type"]=="MultiLineString" else cs
    return [round(sum(p[1] for p in allp)/len(allp),3),round(sum(p[0] for p in allp)/len(allp),3)]
ev=json.load(open("data.json")); maps={}; LLc={}
for e in ev:
    f=M.get(e["c"])
    of="osm/"+e["c"]+".json"
    if not f and os.path.exists(of):
        f="osm:"+e["c"]
        if f not in maps: maps[f]=opath(of)
        e["m"]=f; e["ll"]=LLc.setdefault(f,center(f)); continue
    if f:
        if f not in maps: maps[f]=path(f)
        e["m"]=f; e["ll"]=LLc.setdefault(f,center(f))
print(len(maps),"maps;", sum('m' in e for e in ev),"of",len(ev),"events;",sum(len(v) for v in maps.values()),"bytes")
print("missing:",sorted({e["c"] for e in ev if "m" not in e}))
json.dump(ev,open("data.json","w"),ensure_ascii=False,separators=(',',':'))
json.dump(maps,open("maps.json","w"),separators=(',',':'))
