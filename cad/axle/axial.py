"""Shared local axes. Global X aft, Y right, Z up. All dimensions in mm."""
from pathlib import Path
import sys
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'fitments'))
from common914 import *
from forms import strip,lathe,clear,prism,unit
dark='#373e43'
iron='#596771'
steel='#acb7bf'
zinc='#bba274'
rubber='#282d31'
records={}
def orient(q,p,d,ref=None):
    q=q.copy()
    if ref is None:rot=App.Rotation(Z,d)
    else:rot=App.Rotation(ref,V(),d,'ZXY')
    q.Placement=App.Placement(p,rot).multiply(q.Placement)
    return q
def bar(p,q,r):
    return Part.makeCylinder(r,(q-p).Length,p,unit(q-p))
def ring(ri,ro,a,b):
    return cyl(0,0,a,ro,b-a).cut(cyl(0,0,a-1,ri,b-a+2))
def nut(ri,af,a,b):
    h=hexagon(af,a,b-a)
    return h.common(Part.makeCone(af/2+(b-a),af/2-.35,b-a,V(0,0,a),Z)).cut(cyl(0,0,a-1,ri,b-a+2))
def save(k,s,label,row,col,delta,group,pair=False):
    for hand,n in ([('R',1),('L',-1)] if pair else [('',1)]):
        key=k+hand
        shape=verify(s if n==1 else s.mirror(O,Y),key)
        print(key,len(shape.Faces),round(shape.Volume,2),flush=True)
        shape.exportBrep(str(build/('ax-'+key+'.brp')))
        records[key]=[label+(' '+hand if hand else ''),row if isinstance(row,str) else row[hand=='R'],col,
                      [delta[0],n*delta[1],delta[2]],group]
def finish(file):
    (build/('ax-'+file+'.json')).write_text(json.dumps(records,indent=1))
def getpart(key):return Part.read(str(build/('ax-'+key+'.brp')))
def axle(k,s,label,row,col,delta=(0,0,0),pair=True):
    save(k,s,label,row,col,delta,'Front suspension',pair)
# Right corner. Spindle at the rotor axis. Tube and lower pin incline to the tower.
hub=V(-510,0,150)
tower=V(-455,543,556)
axis=unit(tower-V(-510,574,150))
foot=tower-axis*((556-24)/axis.z)
eye=V(-382,544,119)
def upright(q):return orient(q,foot,axis,X)
def wheel(q):return orient(q,hub,Y,X)
def journal(z):return foot+axis*z
