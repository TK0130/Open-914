"""Windshield in the inclined U03 frame. Distances in millimetres."""
from pathlib import Path
import sys, math
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'fitments'))
from common914 import *
from body_tools import screen_blank

here=Path(__file__).resolve().parent
def install(q):return moved(spun(q,Y,-34),V(34,0,637))

def height(u,y):
    # The pane wraps more at the shoulders than in front of the driver.
    t=(u-8)/732
    r=(y/677)**2*(1+.235*t)
    return 4+(31-21*t+32*t*(1-t))*(1-r)* (1+.55*r)

def controls(d):
    return np.linalg.inv([[math.comb(d,i)*t**i*(1-t)**(d-i)
                           for i in range(d+1)] for t in np.linspace(0,1,d+1)])

def cap(offset):
    # Biquartic graph, with the same basis and parameter range on every ply.
    samples=np.array([[height(u,y) for y in np.linspace(-715,715,5)]
                      for u in np.linspace(-35,795,5)])
    z=controls(4)@samples@controls(4).T
    surf=Part.BSplineSurface()
    surf.buildFromPolesMultsKnots([[V(-35+i*207.5,-715+j*357.5,z[i,j]+offset)
        for j in range(5)] for i in range(5)],[5,5],[5,5],[0.,1.],[0.,1.],False,False,4,4)
    return surf.toShape().extrude(-Z*100)

def blank(a):
    # Radiused transition into the pillar, with tangent continuity through
    # the lower and upper corners. 'a' indexes nested outlines in the glazing plane.
    b,w=655+a,585.5+a
    x0,x1=18-a,730+a
    m=b-35
    t=w-37
    def p(x,y):return V(x,y,-15)
    def bez(*pts):
        c=Part.BezierCurve();c.setPoles([p(x,y) for x,y in pts])
        return c.toShape()
    slope=(b-w)/(x1-60-(x0+107))
    def half(s):
        return [
            bez((x0,0),(x0,s*m/4),(x0+6,s*m/2),(x0+20,s*3*m/4),(x0+68,s*m)),
            bez((x0+68,s*m),(x0+74,s*(m+m/32)),(x0+85,s*(b+22*slope)),(x0+107,s*b)),
            Part.makeLine(p(x0+107,s*b),p(x1-60,s*w)),
            bez((x1-60,s*w),(x1-34,s*(w-26*slope)),(x1-24,s*(t+20)),(x1-22,s*t)),
            bez((x1-22,s*t),(x1-22+t/30,s*2*t/3),(x1,s*t/3),(x1,0))]
    edges=half(1)+half(-1)[::-1]
    f=Part.Face(Part.Wire(edges))
    q=f.extrude(Z*75)
    if q.Volume<0:q.reverse()
    return q

def band(a,b):return blank(a).cut(blank(b))

def layer(q,lo,hi):
    return q.common(cap(hi)).cut(cap(lo))

def parts():
    pane=layer(blank(10),-6,0)
    yield 'G01',pane.cut(layer(band(11,9.6),-3.38,-2.62))
    def bed(a):return screen_blank(41,730,585.5,655,a,-7.8,60)
    # Existing U04 channel, with a recessed centre and two contact lands.
    bead=bed(8).cut(bed(2)).common(cap(-6))
    yield 'G02',bead.cut(bed(6.6).cut(bed(3.4)).common(cap(-8)))
    metal=layer(band(17,3),0,1.5).cut(layer(band(15,5),-.2,.75))
    metal=metal.fuse(layer(band(14.5,13.5),-3.2,1.15))
    joint=layer(band(18,2),1.5,2.8).cut(layer(band(16.6,3.4),1.2,2.15))
    yield 'G04',metal.common(box(-20,-700,-14,135,1400,75))
    yield 'G06',joint.common(box(680,-19,-14,100,38,75))
    for side,k in [('L',-1),('R',1)]:
        yield 'G03'+side,metal.common(box(116,1 if k>0 else -701,-14,685,700,75))
        yield 'G05'+side,joint.common(box(98,560 if k>0 else -690,-14,34,130,75))

if __name__=='__main__':
    for key,q in parts():
        s=verify(install(q),key)
        print(key,len(s.Faces),s.Volume,s.optimalBoundingBox(False),flush=True)
        s.exportBrep(str(build/('glass-'+key+'.brp')))
