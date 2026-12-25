"""Check Group 8 on independently registered observations. All lengths in mm."""
from pathlib import Path
import json,math,sys

here=Path(__file__).resolve().parent

def compare(points):
    study=json.loads((here/'mount-check.json').read_text())
    known={'front_recess','rear_recess','bead','seat','head','pivot_face','other_pilot_1','other_pilot_2'}
    for side,row in points.items():
        if side not in ('L','R') or set(row)-known:raise ValueError(side)
        for key,p in row.items():
            if p is not None and (len(p)!=3 or not all(type(x) in (float,int) and math.isfinite(x) for x in p)):
                raise ValueError((side,key))
    def get(s,k):return points.get(s,{}).get(k)
    def residual(a,b,target):
        return round(math.dist(a,b)-target,4) if a and b else None
    def delta(a,b):
        return [round(x-y,4) for x,y in zip(a,b)] if a and b else None
    result={k:residual(get('L',k),get('R',k),d) for k,d in [('front_recess',1184),('rear_recess',1272)]}
    for s,n,other in [('R',1,'L'),('L',-1,'R')]:
        m=study[s]
        c=m['group8_c']
        seat,head,bead=[get(s,k) for k in ('seat','head','bead')]
        x,z=m['pivot_xz']
        result[s]=dict(diagonal=residual(get(s,'front_recess'),get(other,'rear_recess'),1760),
            gauge_projection=residual(seat,head,182),measured_c=residual(bead,head,846),
            trial_c=residual(bead,c['head_mm'],846),seat_delta=delta(seat,c['candidate_seat_mm']),
            pivot_delta=delta(get(s,'pivot_face'),[x,n*m['inner_abs_y'][1],z]),
            other_pilot_deltas=[delta(get(s,'other_pilot_'+str(i+1)),[*p,m['land_z'][i]])
                                for i,p in enumerate(m['pilot_xy'][:2])])
    return result

if __name__=='__main__':
    points=json.loads(Path(sys.argv[1]).read_text(encoding='utf-8-sig')) if len(sys.argv)>1 else {}
    print(json.dumps(compare(points),indent=2))
