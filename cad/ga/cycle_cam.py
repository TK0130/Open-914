"""Timing trial cam. The support function describes the flat follower, not a radial trace."""
from assembly import check_fit
from timing import *
from bench import save_study
import cycle

def lobe(x):
    k='I' if abs(x)==38 else 'E'
    h,w=cycle.profiles[k]
    op,cl,_,_=cycle.spec[k]
    center=math.radians((cycle.order['AR' if x<0 else 'BR'][1]+(op+cl)/2)/2)
    pts=[]
    for i in range(360):
        t=math.radians(i)
        f,d,_=cycle.law(((t-center+pi)%(2*pi)-pi)/w)
        r=cycle.base+h*f
        slope=h*d/w
        pts.append(V(x-10,r*cos(t)-slope*sin(t),r*sin(t)+slope*cos(t)))
    curve=Part.BSplineCurve()
    curve.interpolate(Points=pts,PeriodicFlag=True)
    # Split the periodic curve for stable area and centroid integration.
    edges=[]
    for i in range(8):
        a=curve.copy()
        a.segment(curve.FirstParameter+(curve.LastParameter-curve.FirstParameter)*i/8,
                  curve.FirstParameter+(curve.LastParameter-curve.FirstParameter)*(i+1)/8)
        edges.append(a.toShape())
    return Part.Face(Part.Wire(edges)).extrude(20*X)

if __name__=='__main__':
    camshaft(lobe)
    q,(_,row,col,d,_)=parts['GACam']
    # Finish the aft oil bore in vehicle coordinates. A single-part STEP
    # export otherwise discards the top-level assembly translation.
    q=q.cut(cyl(1558+121,0,118-14,1.55,28))
    parts.clear()
    add('GACycleCam','Four-lobe cam, timing study',row,q,col,V(*d),'GA cam timing study')
    save_study('CycleCam',.018,check_fit)
