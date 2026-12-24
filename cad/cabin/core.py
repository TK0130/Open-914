"""1974 LHD cabin. X aft, Y to passenger side and Z up. Dimensions in mm."""
from pathlib import Path
import sys
folder=Path(__file__).resolve().parent
sys.path.insert(0,str(folder.parent/'review/chassis'))
from forms import *
work=build/'cabin'
work.mkdir(exist_ok=True)
parts={}
vinyl='#343638'
pad='#2c2d30'
welt='#202124'
liner='#464649'
recess='#141518'
satin='#aeb4b4'
face='#1c2024'
light='#e2e0d6'
amber='#eb633c'
red='#bd332d'
def add(k,label,row,q,color,delta,group):
    q=verify(q,k)
    print(k,len(q.Faces),flush=True)
    assert k not in parts
    parts[k]=(q,[label.strip(),row,color,list(delta),group])
def roll(a,r,axis,n):
    return edge_round(a,r,lambda e:abs(e.CenterOfMass[axis]-n)<1e-5 and
                      all(abs(v.Point[axis]-n)<1e-5 for v in e.Vertexes))
def yz(x,pts,r,d):
    return profile([V(x,y,z) for y,z in pts],r,d*X)
def xz(y,pts,r,d):
    return profile([V(x,y,z) for x,z in pts],r,d*Y)
def panel(x,y,z,w,h,r,d):
    return moved(spun(slab(w,h,r,0,d),V(1,1,1),120),V(x,y,z))
def card(y,x,z,w,h,r,d):
    return moved(spun(slab(w,h,r,0,d),X,-90),V(x,y,z))
def axis_x(q,x,y,z):
    return moved(spun(q,Y,90),V(x,y,z))
def axle(x,y,z,r,d):
    return cyl(x,y,z,r,d,X)
def trim(q,tools):
    return q.cut(tuple(tools)).removeSplitter() if tools else q


# Shared padded surround profile and removable instrument plate.
def binnacle(x,w,bottom,top,depth):
    return yz(x,[(y-378,z) for y,z in [(-w-7,bottom),(-w+3,top-47),(-w+24,top-13),
                  (-91,top-2),(0,top),(91,top-2),(w-24,top-13),(w-3,top-47),(w+7,bottom)]],
              [0,62,43,445,1150,445,43,62,0],depth)
