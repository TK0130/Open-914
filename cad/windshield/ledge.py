"""Raised windshield seat and compressed butyl envelope in U03 frame coordinates."""
from shape914 import *

bond=6.2
gauge=1.2
seat=-6-bond

def rim(a):
    return screen_blank(41,730,585.5,655,a,-18,78)
def ring(a,b):
    return rim(a).cut(rim(b))

def bead():
    return layer(ring(8.7,.5).common(blank(9.45)),seat,-6)

def flange():
    # The outside web lands on the aperture wall of the existing U03 box.
    # The inboard edge turns down into the unobstructed opening.
    foot=ring(17,15.8).common(box(-10,-700,-14,800,1400,65)).common(cap(seat+3.6))
    pan=layer(ring(16.4,0),seat-gauge,seat)
    turn=layer(ring(1.2,0),seat-5.5,seat-.5)
    s=pan.fuse(foot).fuse(turn)
    # Retain the old 8 + 8 + 6 stations, moving the clip holes outboard
    # so that the continuous seal does not cross their edges.
    tools=[]
    for k in [-1,1]:
        points=[(41-12.3+45*(y/632.3)**2,y) for y in (53,211,369,527)]
        points.extend((u,667.3-69.5*(u-112.7)/569.6) for u in (184,316,448,580))
        points.extend((742.3-20*(y/560.8)**2,y) for y in (112,276,438))
        for u,y in points:tools.append(cyl(u,k*y,-16,2.2,65))
    return s.cut(Part.makeCompound(tools)).removeSplitter()

if __name__=='__main__':
    for k,fn in [('G02',bead),('U04',flange)]:
        q=verify(install(fn()),k)
        q.exportBrep(str(build/('glass-'+k+'.brp')))
        print(k,q.Volume,len(q.Faces),q.optimalBoundingBox(False),flush=True)
    base=ring(8.7,.5).common(blank(9.45))
    print('Bead footprint outside pane, mm2',base.cut(blank(10)).common(box(0,-690,0,800,1380,1)).Volume,flush=True)
