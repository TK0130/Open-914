"""Measure saved CAD projections against the original and independent photographic picks."""
import json,sys
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'review/outer'))
from traces import REAR,OTHER_REAR,rectify,other
build=here.parents[1]/'build'
def envelope(v,f):
    # Project the entire panel at two pixels per mm, then trace the lower wheel-opening edge.
    a=np.rint((v[:,[0,2]]-[1100,0])*2).astype(int)
    im=Image.new('L',(3400,1450))
    draw=ImageDraw.Draw(im)
    for t in a[f].reshape(-1,6).tolist():draw.polygon(t,fill=1)
    data=np.asarray(im)
    idx=np.where(data.any(0))[0]
    return np.c_[1100+idx/2,data[:,idx].argmax(0)/2]
def distances(points,curve):
    p=curve[:-1];d=np.diff(curve,axis=0)
    def nearest(t):
        u=np.sum((t-p)*d,axis=1)/np.sum(d*d,axis=1)
        return np.linalg.norm(t-p-d*np.clip(u,0,1)[:,None],axis=1).min()
    return np.array([nearest(t) for t in points])
def section(data,x):
    v,f=data
    a=v[f];b=np.roll(a,-1,axis=1)
    mask=(a[:,:,0]<x)!=(b[:,:,0]<x)
    p=a[mask];d=b[mask]-p
    return p+d*((x-p[:,0])/d[:,0])[:,None]
result={}
for name in ('before','after'):
    data={k:(np.array(v),np.array(f)) for k,_,_,v,f,_ in json.loads((build/('rear-'+name+'.json')).read_text()) if k in ('E02R','E02L','E08')}
    curve=envelope(*data['E02R'])
    report={}
    for label,pts,scale in [('construction',rectify(REAR),876/2450),('independent',other(OTHER_REAR),584/2450)]:
        e=distances(pts,curve)*scale
        report[label]=dict(samples=len(e),mean_px=round(float(e.mean()),3),max_px=round(float(e.max()),3))
    rows=[]
    for x in [1940,2060,2200,2350,2490,2600,2660,2700,2730]:
        a,b,lid=[section(data[k],x) for k in ('E02R','E02L','E08')]
        assert abs(a[:,2].max()-b[:,2].max())<.25
        rows.append(dict(x=x,crest_z=round(float(a[:,2].max()),2),lid_width=round(float(np.ptp(lid[:,1])),2),
                         lid_top_z=round(float(lid[:,2].max()),2),projected_gap=round(float(a[:,1].min()-lid[:,1].max()),2)))
    report['sections_mm']=rows
    result[name]=report
    print(name,report['independent'],rows[0],rows[-1])
(here/'profiles.json').write_text(json.dumps(result,indent=2)+'\n')
