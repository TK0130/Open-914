from pathlib import Path
import sys,json,math
folder=Path(__file__).resolve().parent
root=folder.parents[1];build=root/'build'
build.mkdir(exist_ok=True)
sys.path.insert(0,str(folder.parent/'review/chassis'))
sys.path.insert(0,str(folder.parent/'discs'))
from forms import V,X,Y,Z,O,Part,App,verify,arc,line,rect,slab,outline,profile,cyl,box,spun,moved,hexagon,edge_round
from rotors import turn,at,polar
def put(k,q):
    q=verify(q,k)
    q.exportBrep(str(build/('fit-'+k+'.brp')))
    print(k,len(q.Faces),round(q.Volume,2),q.optimalBoundingBox(False),flush=True)
def get(k):return Part.read(str(build/('fit-'+k+'.brp')))
def read_doc(path):
    d=App.openDocument(str(path))
    ret={o.Name:o.Shape.copy() for o in d.Objects if o.TypeId=='Part::Feature'}
    App.closeDocument(d.Name)
    return ret
