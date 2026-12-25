"""Write cut curves from saved BReps for a same-scale fit comparison."""
from tub_check import *
pan=read_set(dest/'FrontBay.FCStd')
nose=read_set(dest/'NosePanel.FCStd')
def sections(s,y):
    return [[[round(p.x,4),round(p.z,4)] for p in w.discretize(Deflection=.025)]
            for w in s.slice(Y,y)]
runs=[]
for y,old,new in [(45,'F01','BayPan'),(425,'F07R','BayPocketR')]:
    runs.append(dict(y=y,old=sections(shape(old),y),new=sections(pan[new],y),
                     nose=sections(nose['NosePanel'],y)))
(build/'ga/frontbay-sections.json').write_text(json.dumps(runs))
for r in runs:
    for k in ['old','new','nose']:
        print(r['y'],k,[(min(p[0] for p in w),max(p[0] for p in w),min(p[1] for p in w),max(p[1] for p in w)) for w in r[k]][:5])
