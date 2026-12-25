import json,math,glob,os
base=os.path.join(os.path.dirname(os.path.abspath(__file__)),"circuits")+"/"  # outlines copied from bacinger/f1-circuits (MIT, see circuits/LICENSE.md)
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

def loop(ls,mode="area"):
    """Longest closed loop through the OSM ways (so the outline is one continuous lap and the moving dot never jumps).
    Returns a list of [lon,lat] points, or None if the ways form no loop."""
    key=lambda p:(round(p[0],6),round(p[1],6))
    # close small gaps: snap each way end to the nearest point of another way within ~25 m
    ls=[[list(p) for p in l] for l in ls]; k0=math.cos(math.radians(ls[0][0][1]))
    allpts=[(wi,p) for wi,l in enumerate(ls) for p in l]
    for wi,l in enumerate(ls):
        for end in (0,-1):
            e=l[end]; bd=None
            for wj,p in allpts:
                if wj==wi: continue
                d=math.hypot((p[0]-e[0])*k0*111000,(p[1]-e[1])*111000)
                if d<25 and (bd is None or d<bd[0]): bd=(d,p)
            if bd and bd[0]>0: l[end]=list(bd[1])
    cnt={}
    for l in ls:
        for i,p in enumerate(l):
            k=key(p); cnt[k]=cnt.get(k,0)+(1 if 0<i<len(l)-1 else 2)
    edges=[]
    for l in ls:
        cur=[l[0]]
        for p in l[1:]:
            cur.append(p)
            if cnt[key(p)]>=2 and len(cur)>1: edges.append(cur); cur=[p]
        if len(cur)>1: edges.append(cur)
    def ln(e):
        k=math.cos(math.radians(e[0][1]))
        return sum(math.hypot((b[0]-a[0])*k,b[1]-a[1]) for a,b in zip(e,e[1:]))
    adj={}
    for i,e in enumerate(edges):
        a,b=key(e[0]),key(e[-1])
        if a==b: adj.setdefault(a,[]).append((i,a)); continue
        adj.setdefault(a,[]).append((i,b)); adj.setdefault(b,[]).append((i,a))
    # drop dead ends (pit lanes, run-offs) repeatedly
    while True:
        dead={n for n,v in adj.items() if len(v)==1}
        if not dead: break
        for n in dead:
            for i,nx in adj.pop(n):
                if nx in adj: adj[nx]=[(j,m) for j,m in adj[nx] if j!=i]
    L=[ln(e) for e in edges]; best=[0,None]; steps=[0]
    def area(path):
        pts=[]
        for i,nx in path:
            e=edges[i]
            if key(e[-1])!=nx: e=e[::-1]
            pts.extend(e)
        k=math.cos(math.radians(pts[0][1]))
        return abs(sum(a[0]*k*b[1]-b[0]*k*a[1] for a,b in zip(pts,pts[1:]+pts[:1])))/2
    for i,e in enumerate(edges):
        if key(e[0])==key(e[-1]) and key(e[0]) in adj:
            a=area([(i,key(e[0]))])
            if a>best[0]: best=[a,[(i,key(e[0]))]]
    def dfs(start,node,used,seen,path,tot):
        steps[0]+=1
        if steps[0]>3000000: return
        for i,nx in adj.get(node,[]):
            if i in used: continue
            if nx==start and len(path)>=1:
                p=path+[(i,nx)]; a=area(p) if mode=="area" else tot+L[i]
                if a>best[0]: best[0]=a; best[1]=p
                continue
            if nx in seen: continue
            used.add(i); seen.add(nx); path.append((i,nx))
            dfs(start,nx,used,seen,path,tot+L[i])
            path.pop(); seen.discard(nx); used.discard(i)
    for s in sorted(adj,key=lambda n:-sum(L[i] for i,_ in adj[n])):
        if steps[0]>3000000: break
        dfs(s,s,set(),{s},[],0)
    if not best[1]: return None
    if sum(L[i] for i,_ in best[1]) < 0.35*sum(L): return None
    pts=[]; prev=None
    for i,nx in best[1]:
        e=edges[i]
        if key(e[-1])!=nx: e=e[::-1]
        pts.extend(e if not pts else e[1:])
    return pts

MB={}
def opath(fn,f=None,mode="area",forced=None):
    ways=json.load(open(fn))
    lp=forced or loop(ways,mode)
    allp=[p for l in ways for p in l]
    lat0=sum(p[1] for p in allp)/len(allp); k=math.cos(math.radians(lat0))
    xs=[p[0]*k for p in allp]; ys=[-p[1] for p in allp]
    w=max(xs)-min(xs) or 1e-9; h=max(ys)-min(ys) or 1e-9; W,H,P=400,260,20
    s=min((W-2*P)/w,(H-2*P)/h); ox=(W-w*s)/2; oy=(H-h*s)/2
    def draw(ls):
        out=""
        for l in ls:
            q=[(round((x*k-min(xs))*s+ox,1),round((-y-min(ys))*s+oy,1)) for x,y in l]
            o=[q[0]]
            for p in q[1:]:
                if abs(p[0]-o[-1][0])+abs(p[1]-o[-1][1])>=1.5: o.append(p)
            if o[-1]!=q[-1]: o.append(q[-1])
            out+="M"+"L".join(f"{x:g} {y:g}" for x,y in o)
        return out
    if not lp:
        # no loop: join the ways end to end so the dot never jumps between separate pieces
        ws=[list(w) for w in ways]; cur=ws.pop(0)
        while ws:
            d=lambda a,b:(a[0]-b[0])**2+(a[1]-b[1])**2
            i,rev=min(((i,r) for i in range(len(ws)) for r in (0,1)),key=lambda t:d(cur[-1],ws[t[0]][-1 if t[1] else 0]))
            nx=ws.pop(i); cur+= nx[::-1] if rev else nx
        lp=cur
    if len(ways)>1 and f: MB[f]=draw(ways)
    return draw([lp])
def center(f):
    if f.startswith("osm:"):
        allp=[p for l in json.load(open("osm/"+f[4:].split("|")[0]+".json")) for p in l]
    else:
        g=json.load(open(base+f+".geojson"))["features"][0]["geometry"]; cs=g["coordinates"]
        allp=cs[0] if g["type"]=="Polygon" else [p for l in cs for p in l] if g["type"]=="MultiLineString" else cs
    return [round(sum(p[1] for p in allp)/len(allp),3),round(sum(p[0] for p in allp)/len(allp),3)]
ev=json.load(open("data.json")); maps={}; LLc={}
ROAD={("Daytona International Speedway","imsa"),("Daytona International Speedway","motoamerica")}
for e in ev:
    f=M.get(e["c"])
    of="osm/"+e["c"]+".json"
    if not f and os.path.exists(of):
        f="osm:"+e["c"]
        # road-course layouts at oval venues (longest lap instead of the outer oval)
        road=(e["c"],e["s"]) in ROAD
        if road: f+="|road"
        rf="osm/"+e["c"]+"|road.json"
        if f not in maps: maps[f]=opath(of,f,"length" if road else "area",json.load(open(rf)) if road and os.path.exists(rf) else None)
        e["m"]=f; e["ll"]=LLc.setdefault(f,center(f)); continue
    if f:
        if f not in maps: maps[f]=path(f)
        e["m"]=f; e["ll"]=LLc.setdefault(f,center(f))
print(len(maps),"maps;", sum('m' in e for e in ev),"of",len(ev),"events;",sum(len(v) for v in maps.values()),"bytes")
print("missing:",sorted({e["c"] for e in ev if "m" not in e}))
json.dump(ev,open("data.json","w"),ensure_ascii=False,separators=(',',':'))
json.dump(maps,open("maps.json","w"),separators=(',',':'))
json.dump(MB,open("mapsbg.json","w"),separators=(',',':'))
