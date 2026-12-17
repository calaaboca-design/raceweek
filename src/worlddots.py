"""Build a dotted world map (Mercator) from world-atlas land-110m (Natural Earth, public domain).
Writes world.json: {"d": svg path of dots, "step": grid step}. Coordinates: x = lon, y = -mercator(lat) in degrees."""
import json, math
topo = json.load(open('vendor/land-110m.json'))
sx, sy = topo['transform']['scale']; tx, ty = topo['transform']['translate']
arcs = []
for a in topo['arcs']:
    x = y = 0; pts = []
    for dx, dy in a:
        x += dx; y += dy; pts.append((x*sx+tx, y*sy+ty))
    arcs.append(pts)
def ring(ix):
    out = []
    for i in ix:
        p = arcs[i] if i >= 0 else arcs[~i][::-1]
        out.extend(p if not out else p[1:])
    # unwrap longitudes so rings crossing the date line stay continuous (may extend past ±180)
    u = [out[0]]
    for x, y in out[1:]:
        px = u[-1][0]
        while x - px > 180: x -= 360
        while px - x > 180: x += 360
        u.append((x, y))
    return u
polys = []
for g in topo['objects']['land']['geometries']:
    ps = g['arcs'] if g['type'] == 'MultiPolygon' else [g['arcs']]
    for p in ps: polys.append([ring(r) for r in p])
M = lambda lat: math.degrees(math.log(math.tan(math.pi/4 + math.radians(lat)/2)))
iM = lambda y: math.degrees(2*math.atan(math.exp(math.radians(y))) - math.pi/2)
def inside(lon, lat, r):
    c = False; j = len(r)-1
    for i in range(len(r)):
        xi, yi = r[i]; xj, yj = r[j]
        if (yi > lat) != (yj > lat) and lon < (xj-xi)*(lat-yi)/(yj-yi)+xi: c = not c
        j = i
    return c
bb = [(min(p[0] for p in P[0]), max(p[0] for p in P[0]), min(p[1] for p in P[0]), max(p[1] for p in P[0])) for P in polys]
def land(lon0, lat):
    for P, (a, b, c, d) in zip(polys, bb):
        for lon in (lon0, lon0 + 360, lon0 - 360):
            if a <= lon <= b and c <= lat <= d and inside(lon, lat, P[0]) and not any(inside(lon, lat, h) for h in P[1:]): return True
    return False
STEP = 2.5
Y0 = -M(78)
rows = []
yi = 0
while Y0 + yi*STEP <= -M(-56):
    lat = iM(-(Y0 + yi*STEP)); xi = 0; run = None
    while xi < 360/STEP:
        if land(-180 + (xi+.5)*STEP, lat):
            if run is None: run = xi
        elif run is not None:
            rows.append(f"M{run} {yi}h{xi-1-run}.5"); run = None
        xi += 1
    if run is not None: rows.append(f"M{run} {yi}h{xi-1-run}.5")
    yi += 1
d = "".join(rows)
json.dump({"d": d, "step": STEP, "y0": Y0, "rows": yi}, open('world.json', 'w'))
print(len(d), "chars")
