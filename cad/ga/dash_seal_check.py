"""Check the reopened trim against the rolled return, glazing and dashboard."""
from front_comparison import *

strip=read_set(dest/'DashSeal.FCStd')
q=strip['DashStrip']
keys=[k for k,v in data(dest.parent/'cabin/parts.json').items() if v[4]!='Door furniture']
frame=['G01','G02','U01','U03','U04','G03L','G03R','G04','G05L','G05R','G06']
refs={k:shape(k) for k in keys+frame}
gaps={}
for k in ('CrashPad','U04','G01','G02'):
    gaps[k]=round(q.distToShape(refs[k])[0],5)
    print(k,gaps[k],flush=True)
overlap=check(strip,refs)
print('Tests',len(overlap),flush=True)
assert max(overlap.values(),default=0)<.001 and min(gaps.values())>0
(dest/'dash-glass.json').write_text(json.dumps(dict(clearance_mm=gaps,common_mm3=overlap),indent=2)+'\n')
save('DashFit',{**refs,**strip},['dashseal'],'windshield-and-instrument-hood')
