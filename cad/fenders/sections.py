"""Compare vertical extrema in matched transverse cuts through the CAD tessellations."""
from pathlib import Path
import numpy as np,json,csv
folder=Path(__file__).resolve().parent
build=folder.parents[1]/'build'
def high(geom,key,x):
    v,f=geom[key]
    tri=v[f]
    hit=tri[(tri[:,:,0].min(1)<x)&(tri[:,:,0].max(1)>=x)]
    nxt=np.roll(hit,-1,1)
    cross=(hit[:,:,0]<x)!=(nxt[:,:,0]<x)
    start=hit[cross]
    delta=nxt[cross]-start
    z=start[:,2]+delta[:,2]*(x-start[:,0])/delta[:,0]
    if len(z):return round(float(z.max()),2)
def load(filename):
    return {k:(np.array(v),np.array(f)) for k,_,_,v,f,_ in json.loads((build/filename).read_text())
            if k in ('E01L','E01R','E05','L15L','L15R')}
before=load('wing-before.json')
after=load('wing-focus.json')
rows=[]
for x in [-1190,-1170,-1147,-1112,-1100,-1070,-1040,-1000,-970,-900,-800,-700,-600,-510,-410,-300,-200,-145]:
    hood=high(after,'E05',x)
    old=high(before,'E01R',x)
    now=high(after,'E01R',x)
    lens=high(after,'L15R',x)
    assert abs(now-high(after,'E01L',x))<.25
    if lens is not None:assert abs(lens-high(after,'L15L',x))<.25
    rows.append([x,hood,old,now,round(now-hood,2),high(before,'L15R',x),lens])
with (folder/'stations.csv').open('w',newline='') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow(['X_mm','hood_max_Z_mm','previous_fender_max_Z_mm','new_fender_max_Z_mm','new_fender_minus_hood_mm','previous_lens_max_Z_mm','new_lens_max_Z_mm'])
    w.writerows(rows)
print('Model comparison at the indicator datum',rows[2])
