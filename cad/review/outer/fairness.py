"""Compare corresponding exterior patch edges in the construction nets."""
from flank import *
def seam_stats(f,g,u,v):
    distances=[];angles=[]
    for t in np.linspace(0,1,241):
        a=u(t);b=v(t)
        distances.append((f.value(*a)-g.value(*b)).Length)
        m=math.degrees(f.normal(*a).getAngle(g.normal(*b)))
        angles.append(min(m,180-m))
    return dict(edge_max_mm=max(distances),normal_mean_deg=float(np.mean(angles)),normal_max_deg=max(angles),worst_at=float(np.argmax(angles)/240))
checks={}
for rear in [False,True]:
    p=wingnet(rear)
    left,right,band,rim=[surface(a,u,v) for a,b,u,v,label in p.patches]
    for k,f,g,u,v in [('forward',left,band,lambda t:(1,t),lambda t:(0,t)),
                      ('aft',band,right,lambda t:(1,t),lambda t:(0,t)),
                      ('rolled lip',band,rim,lambda t:(t,1),lambda t:(t,0))]:
        r=seam_stats(f,g,u,v)
        print(p.key,k,r)
        checks[p.key+' '+k]=r
(here/'joins.json').write_text(json.dumps(checks,indent=2)+'\n')

