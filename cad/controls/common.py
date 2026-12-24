"""Vehicle coordinates in mm. Reuse the chassis and dashboard forming tools."""
from pathlib import Path
import sys
dest=Path(__file__).resolve().parent
sys.path.insert(0,str(dest.parent/'cabin'))
from core import *
stage=build/'controls'
stage.mkdir(exist_ok=True)
def angular(q,angle,p):
    return spun(q,Y,angle,p)
def rod(a,b,r):
    return Part.makeCylinder(r,(b-a).Length,a,unit(b-a))
def pipe(a,b,r,bore):
    d=unit(b-a)
    return rod(a,b,r).cut(rod(a-d,b+d,bore))
def block(x,y,z,w,h,d,r):
    return slab(w,h,r,z,d,x,y)
def companion(k,name,pn,q,color,delta,group,side):
    sign=1 if side=='R' else -1
    add(k+side,name+' '+side,pn,q if sign>0 else q.mirror(O,Y),color,V(delta.x,sign*delta.y,delta.z),group)
