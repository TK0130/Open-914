"""Sample oriented layer separation normal to each control surface.
Six subdivisions per knot span, including edges and the hip and neck turns.
"""
from seats import *
rows={}
def grid(s):
 a,b,c,d=s.bounds()
 return np.array([[list(s.value(u,v)) for u in np.linspace(a,b,int(b*6+1))] for v in np.linspace(c,d,int(d*6+1))])
g=list(map(grid,map(surface,['outside','inside','foam','cover'])))
for name,a,b in zip(['fiberglass','foam','cover'],g,g[1:]):
 for t in (0,.5,1):
    p=a*(1-t)+b*t
    v,u=np.gradient(p,axis=(0,1))
    norm=np.cross(v,u)
    norm/=np.linalg.norm(norm,axis=2)[:,:,None]
    h=np.sum(norm*(b-a),axis=2)
    assert np.isfinite(h).all() and h.min()>0,(name,t)
    rows[name+' '+str(t)]={'samples':int(h.size),'min_projected_step_mm':float(h.min())}
print(rows)
(folder/'seat-layers.json').write_text(json.dumps(rows,indent=2)+'\n')
