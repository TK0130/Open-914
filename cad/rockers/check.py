"""Check both service assemblies and surrounding active car geometry."""
from cover import *
from itertools import combinations,product
doc=read_doc(here/'Rockers.FCStd')
master=here.parent/'master'
active={r['key'] for r in json.loads((master/'parts.json').read_text()) if r['base']}
old=read_doc(master/'Open914.FCStd')
rest={k:q for k,q in old.items() if k in active and k not in doc}
parts={**rest,**doc}
bounds={}
def bb(k):
    if k not in bounds:bounds[k]=parts[k].optimalBoundingBox(False)
    return bounds[k]
report={}
def pair(a,b):
    s,t=parts[a],parts[b]
    if not s.BoundBox.intersect(t.BoundBox):return
    ab,cd=bb(a),bb(b)
    depth=min(min(getattr(ab,c+'Max'),getattr(cd,c+'Max'))-max(getattr(ab,c+'Min'),getattr(cd,c+'Min')) for c in 'XYZ')
    if depth<-.0001:return
    vol=0.
    if depth>.0001:
        common=s.common(t)
        vol=sum(abs(q.Volume) for q in common.Solids)
        if vol>.001:print('HIT',a,b,vol,common.optimalBoundingBox(False),flush=True)
    report[a+' '+b]=round(vol,6)
for a,b in combinations(doc,2):pair(a,b)
print('Within service set',len(report),flush=True)
for a,b in product(doc,rest):pair(a,b)
gaps={}
for h in 'LR':
    # A clear square test bar only evaluates access with the cap removed.
    y0=724 if h=='R' else -850
    bar=box(jack_x-11.1125,y0,76-11.1125,22.225,126,22.225)
    for k in ('B11','C08','C09'):clear(bar,parts[k+h],k+h)
    for axle in 'FR':
        k='Rubber'+axle+h
        gap=doc['B11'+h].distToShape(parts[k])[0]
        gaps[k]=round(gap,3)
        assert gap>0
print('Total',len(report),max(report.values()),gaps,flush=True)
assert max(report.values())<.001
(here/'check.json').write_text(json.dumps(dict(common_volume_mm3=report,tire_distance_mm=gaps,bar_width_mm=22.225),indent=1,sort_keys=True)+'\n')
