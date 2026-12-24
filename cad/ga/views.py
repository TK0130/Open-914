"""Inspection frames shared with the cabin studio. Edges come from the CAD meshes."""
import json
from pathlib import Path
import numpy as np
from mathutils import Vector
meta=json.loads(Path('cad/ga/parts.json').read_text())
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
        with np.load('build/ga/'+k+'.npz') as data:
            pts=(data['v']+np.array(offsets.get(k,[0,0,0]))) @ m
            low.append(pts.min(0));high.append(pts.max(0))
    lo=np.min(low,axis=0);hi=np.max(high,axis=0)
    width=max(hi[0]-lo[0],(hi[1]-lo[1])*w/h)*1.10
    frames[name]=(keys,((hi+lo)/2) @ m.T,angle,width,w,h)
shot('GAfull',list(meta),(-.78,-.96,.61),2048,1170)
shot('GAbare',select('GA crankshaft','GA piston group'),(-.46,-1,1.1),1280,962)
shot('GAhalf',['GACaseR'],(.45,-1,.46),1216,942)
shot('GAhead',['GAHeadR'],(.36,-1,.66),1190,830)
shot('GArocker',['GAHeadL']+[k for k in select('GA valve gear') if k.endswith('L')],(.24,-1,.66),1190,830)
shot('GAcylinder',['GABarrelAR','GAPistonRF','GARing1RF','GARing2RF','GARing3RF','GAPinRF','GARodRF'],(.5,-.49,1),1640,880,
     {k:[0,160,0] if 'Barrel' in k else [-78,0,0] if 'Pin' in k else [0,15*(3-i),0] for i,k in enumerate(['GARing1RF','GARing2RF','GARing3RF','GABarrelAR','GAPinRF'])})

train=select('GA valve gear')
shot('GAvalves',['GAHeadR']+[k for k in train if k.endswith('R')],(.34,1,.61),1824,900)
shot('GAseats',['GAHeadR']+[k for k in train if k.endswith('R') and k.startswith(('GAInsert','GAValve'))],(.12,-1,.38),1350,776)
shot('GAexhaust',[k for k in train if k.endswith('EAR')],(1,-.42,.41),1230,690)
shot('GAkeepers',[k for k in train if k.endswith('IAR') and k.startswith(('GALock','GARetainer','GASpring'))],(.95,.52,.54),1200,812,
     {'GARetainerIAR':[0,12,0],'GALock1IAR':[11,35,0],'GALock2IAR':[-11,35,0]})
shot('GAcomponents',[k for k in train if k.endswith('IAR')],(.85,-.25,.77),2220,669,
     {'GAValveIAR':[0,-72,0],'GAInsertIAR':[0,-21,0],'GAGuideIAR':[0,-18,0],
      'GASpringIAR':[0,18,0],'GARetainerIAR':[0,42,0],'GALock1IAR':[9,66,0],'GALock2IAR':[-9,66,0]})

drive=select('GA camshaft','GA pushrods','GA rockers')
bank=[k for k in select('GA rockers') if k.endswith('L')]
shot('GATrain',drive+train,(-.92,-.62,.56),2048,1080)
shot('GAbridge',['GAHeadL']+bank+[k for k in train if k.endswith('L')],(-.23,-1,.26),1880,850)
shot('GArock',bank[:12]+[k for k in bank if k.endswith(('IAL','EAL'))],(-.38,-1,-.51),1296,824)
shot('GAcam',select('GA camshaft'),(-.44,-1,.34),1440,874)
shot('GAtube',[k for k in select('GA pushrods') if k.endswith('IAR')],(.92,-.23,.39),1840,650,
     {'GATappetIAR':[0,-40,-7],'GAPushIAR':[0,5,36],'GASealInnerIAR':[0,-16,-2.6],'GASealOuterIAR':[0,23,3.7]})
