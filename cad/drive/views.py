"""Inspection frames shared with the cabin studio. Edges come from the CAD meshes."""
import json
from pathlib import Path
import numpy as np
from mathutils import Vector
meta=json.loads(Path('cad/drive/parts.json').read_text())
def select(*groups):return [k for k,v in meta.items() if v[-1] in groups]
frames={}
shifts={}
def shot(name,keys,angle,w,h,offsets=None):
    offsets=offsets or {}
    shifts[name]=offsets
    rot=Vector(angle).to_track_quat('Z','Y').to_matrix()
    m=np.array(rot)
    low=[];high=[]
    for k in keys:
        with np.load('build/drive/'+k+'.npz') as data:
            pts=(data['v']+np.array(offsets.get(k,[0,0,0]))) @ m
            low.append(pts.min(0));high.append(pts.max(0))
    lo=np.min(low,axis=0);hi=np.max(high,axis=0)
    width=max(hi[0]-lo[0],(hi[1]-lo[1])*w/h)*1.10
    frames[name]=(keys,((hi+lo)/2) @ m.T,angle,width,w,h)
shot('Drive',list(meta),(-1,-.39,.61),2048,916)
gear=select('Transaxle','Gearbox outputs')
shot('Box',gear,(-.62,-1,.49),1380,892)
shot('Tail',gear,(.95,-.69,.54),1380,892)
shot('Casting',gear,(.5,-1,.41),1850,920,{k:meta[k][3] for k in gear})
hubs=[k for k in select('Rear wheel bearings','Rear hubs') if k.endswith('L')]
shot('Hub',hubs,(.75,-1,.48),1190,855)
shot('WheelEnd',hubs,(1,-.48,.32),1750,690,{k:meta[k][3] for k in hubs})
shot('Star',[k for k in meta if k.endswith('OutL') and k.startswith(('CVStar','CVCage','CVBall'))],(.7,-1,.45),1080,825)
cl=select('Clutch')
shot('Stack',cl,(.55,-1,.41),1450,830,{k:meta[k][3] for k in cl})
cv=[k for k in meta if k.endswith('OutL') and k.startswith('CV')]
shot('Joint',cv,(1,-.56,.39),1940,768,{k:meta[k][3] for k in cv})
shot('Shaft',[k for k in select('Half-shafts') if k.endswith('L')],(1,-.49,.42),1800,605)
