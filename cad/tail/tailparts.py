"""Shared assembly coordinates and per-part interchange for the 1974 rear fittings."""
from pathlib import Path
import sys,json,math
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'fitments'))
from common914 import *
from forms import strip,lathe,loft,rounded
here=Path(__file__).resolve().parent
old=here.parent/'review/chassis'
def source(group):return read_doc(old/group/(group+'.FCStd'))
def save(k,q):
    s=verify(q,k)
    s.exportBrep(str(build/('tail-'+k+'.brp')))
    print(k,len(s.Faces),round(s.Volume,3),s.optimalBoundingBox(False),flush=True)
def getpart(k):return Part.read(str(build/('tail-'+k+'.brp')))
X0=1385.
end=2735-math.sqrt(1588**2-1359**2)
edge=end-222
cx=edge+107.5
# The four-cylinder torsion bars cross in plan, at two separate levels.
def spring(side):
    z=621+side*3.5
    # Short opposing legs in the outboard brackets. The two bends are R10.
    p=V(1410,-397*side,z)
    r=V(1444,397*side,z)
    d=(r-p);d.normalize()
    n=V(d.y*side,-d.x*side,0)
    a=p-10*n;b=r+10*n
    path=Part.Wire([line(a-10*d-9*n,a-10*d),
                    arc(a-10*d,a+math.sqrt(50)*(n-d),p),
                    line(p,r),arc(r,b+math.sqrt(50)*(d-n),b+10*d),
                    line(b+10*d,b+10*d+20*n)])
    start=path.OrderedEdges[0].valueAt(0)
    section=Part.Wire([Part.makeCircle(2.65,start,path.OrderedEdges[0].tangentAt(0))])
    return path.makePipeShell([section],True,False)
