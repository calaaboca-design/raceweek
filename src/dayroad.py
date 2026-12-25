# Builds osm/Daytona International Speedway|road.json (IMSA road course) from an OSM extract saved at /tmp/day.xml
# fetch: curl -A race-calendar-builder/1.0 -o /tmp/day.xml "https://api.openstreetmap.org/api/0.6/map?bbox=-81.085,29.172,-81.056,29.198"
import xml.etree.ElementTree as ET, json, math, os
r=ET.parse('/tmp/day.xml').getroot()
nodes={n.get('id'):(float(n.get('lon')),float(n.get('lat'))) for n in r.iter('node')}
ban=('Pit Lane','Road Course Pit Lane','Daytona Flat Track','2021 NASCAR chicane','Dogleg','West Horseshoe')
ways=[]
for w in r.iter('way'):
    t={x.get('k'):x.get('v') for x in w.iter('tag')}
    if t.get('highway')!='raceway' or t.get('name') in ban: continue
    ways.append(([nd.get('ref') for nd in w.iter('nd')],t.get('name',''),t.get('oneway')=='yes'))
cnt={}
for refs,_,_ in ways:
    for i,x in enumerate(refs): cnt[x]=cnt.get(x,0)+(2 if i in(0,len(refs)-1) else 1)
edges=[]
for refs,nm,ow in ways:
    cur=[refs[0]]
    for x in refs[1:]:
        cur.append(x)
        if cnt[x]>=2: edges.append((cur,nm,ow)); cur=[x]
    if len(cur)>1: edges.append((cur,nm,ow))
def L(c): return sum(math.hypot((nodes[b][0]-nodes[a][0])*0.87,nodes[b][1]-nodes[a][1]) for a,b in zip(c,c[1:]))
adj={}
for i,(c,nm,ow) in enumerate(edges):
    adj.setdefault(c[0],[]).append((i,c[-1],c))
    if not ow: adj.setdefault(c[-1],[]).append((i,c[0],c[::-1]))
req={i for i,(c,nm,ow) in enumerate(edges) if nm in('International Horseshoe','Le Mans Chicane')}
print('edges',len(edges),'req',req)
best=[1e9,None]
start=edges[min(req)][0][0]
def dfs(n,used,path,tot,seen):
    if tot>=best[0]: return
    for i,nx,c in adj.get(n,[]):
        if i in used: continue
        if nx==start:
            if req<=used|{i} and tot+L(c)<best[0]: best[0]=tot+L(c); best[1]=path+[c]
            continue
        if nx in seen: continue
        dfs(nx,used|{i},path+[c],tot+L(c),seen|{nx})
dfs(start,set(),[],0,{start})
pts=[]
for c in best[1]: pts+= [nodes[x] for x in (c if not pts else c[1:])]
print(len(pts),best[0]*111)
json.dump(pts,open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'osm','Daytona International Speedway|road.json'),'w'))
