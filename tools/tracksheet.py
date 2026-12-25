"""Make tracks.html: every circuit outline on one sheet, with the series and rounds that use it.
Open it in a browser after any change to the maps and look at each one (wrong layout, missing parts, stray lines).
Usage: python3 tools/tracksheet.py   (after python3 src/build.py)"""
import json,os,html
src=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","src")
M=json.load(open(os.path.join(src,"maps.json"))); B=json.load(open(os.path.join(src,"mapsbg.json")))
ev=json.load(open(os.path.join(src,"data.json"),encoding="utf-8"))
use={}
for e in ev:
    if e.get("m"): use.setdefault(e["m"],set()).add(f'{e["s"]} {e["r"]}')
cells=[]
for k in sorted(M,key=lambda k:(-len({u.split()[0] for u in use.get(k,[])}),k)):
    bg=f'<path d="{B[k]}" fill="none" stroke="#555" stroke-width="3"/>' if k in B else ""
    cells.append(f'<div><svg viewBox="0 0 400 260">{bg}<path d="{M[k]}" fill="none" stroke="#e11" stroke-width="3"/></svg>'
                 f'<b>{html.escape(k)}</b><small>{html.escape(", ".join(sorted(use.get(k,[]))))}</small></div>')
out=os.path.join(src,"..","tracks.html")
open(out,"w").write('<!doctype html><meta charset="utf-8"><title>Track sheet</title><style>body{background:#111;color:#ddd;font:13px sans-serif;display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:12px;padding:12px}div{background:#1b1b1b;padding:8px}svg{width:100%;background:#000}b,small{display:block}small{color:#999}</style>'+"".join(cells))
print(len(M),"outlines ->",os.path.abspath(out),"(tracks used by more series come first)")
