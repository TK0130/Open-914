"""Compare mesh envelopes in the car frame. Photo picks are approximate."""
from pathlib import Path
import json
import numpy as np
here=Path(__file__).resolve().parent
build=here.parents[1]/'build'
# Side photograph linked in README. No correction for lens or camera pose.
report=dict(hubs_px=[190,774],roof_ends_px=[445,636],wheelbase_mm=2450)
scale=np.ptp(report['hubs_px'])/report['wheelbase_mm']
def mm(v):return round(float(v),2)
for name in ['old','new']:
    k,_,_,v,f,_=json.loads((build/('targa-'+name+'.json')).read_text())[0]
    assert k=='E10'
    v=np.asarray(v);a=v[np.asarray(f)];b=np.roll(a,-1,axis=1)
    length,width,_=np.ptp(v,axis=0)
    sections=[]
    for x in [670,721,850,1010,1150,1294,1340,1450,1510]:
        mask=(a[:,:,0]<x)!=(b[:,:,0]<x)
        p=a[mask]
        if not len(p):continue
        d=b[mask]-p
        pts=p+d*((x-p[:,0])/d[:,0])[:,None]
        sections.append(dict(x=x,crest_z=mm(pts[:,2].max()),width=mm(np.ptp(pts[:,1]))))
    report[name]=dict(length_mm=mm(length),width_mm=mm(width),projection_px=mm(length*scale),
                      signed_difference_px=mm(length*scale-np.ptp(report['roof_ends_px'])),sections_mm=sections)
(here/'dimensions.json').write_text(json.dumps(report,indent=2)+'\n')
