"""Photo proportions in a straight-on frame and orthographic CAD projections.

Manual pixel picks on the 1920 x 1279 Marshall Goldman image. Coordinates
below are in a half-size crop of rows 544:980. No source photo is distributed.
"""
from pathlib import Path
import numpy as np
import json
folder=Path(__file__).resolve().parent
meshes=folder.parents[1]/'build/master-mesh'
def vertices(key):
    with np.load(meshes/(key+'.npz')) as a:return a['v']
chrome=vertices('B01')
pad=vertices('B02')
guard=vertices('B03R')
slats=vertices('B04R')
span=np.ptp(pad[:,1])
width=892-61
def center(a):return .5*(a[:,1].max()+a[:,1].min())
def proportion(lo,hi,model):
    return dict(photo_px=[lo,hi],model_mm=round(float(model),2),
        photo_percent=round(100*(hi-lo)/width,2),model_percent=round(100*float(model)/span,2))
def leading_x(v,level,y):
    # Intersect triangles at a common height, then interpolate along the front outline.
    with np.load(meshes/'B01.npz') as file:t=v[file['f']]
    t=t[(t[:,:,2].min(1)<level)&(t[:,:,2].max(1)>=level)]
    b=np.roll(t,-1,axis=1)
    cross=(t[:,:,2]<level)!=(b[:,:,2]<level)
    start=t[cross]
    d=b[cross]-start
    pts=(start+d*((level-start[:,2])/d[:,2])[:,None]).reshape(-1,2,3)
    pair=pts[(pts[:,:,1].min(1)<y)&(pts[:,:,1].max(1)>=y)]
    v0=pair[:,0];d=pair[:,1]-v0
    return float(np.min(v0[:,0]+d[:,0]*(y-v0[:,1])/d[:,1]))
bow=round(leading_x(chrome,233,727)-leading_x(chrome,233,0),2)
assert 68<bow<75
out=dict(image_crop=[0,544,1920,980],scale=.5,reference_span=proportion(61,892,span),
         rubber_height=proportion(38,80,np.ptp(pad[:,2])),
         face_height=proportion(80,157,np.ptp(chrome[:,2])),
         grille_width=proportion(129,250,np.ptp(slats[:,1])),
         grille_height=proportion(81,151,np.ptp(slats[:,2])),
         grille_center_spacing=proportion(189,766,2*center(slats)),
         guard_center_spacing=proportion(278,677,2*center(guard)),
         x_setback_at_y727_z233_mm=bow)
(folder/'proportions.json').write_text(json.dumps(out,indent=2)+'\n')
print(out)
