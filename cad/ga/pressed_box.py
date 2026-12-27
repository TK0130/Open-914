"""GA rocker box study. Local coordinates follow the right-hand cylinder head."""
from bank_core import *
from timing import ways,align,shaft_y,shaft_z
from rockers import rocker
import math

rail_z=-22.
# Looking at +Y from outside, positive local X appears on the left.
# Bottom left of the reference image and upper right use larger bends.
radii=[20.,39.,20.,39.]
def rim(y,inset=0):
    return outline([V(i*(140-inset),y,rail_z+j*(55-inset))
                    for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]],
                   [r-inset for r in radii])
def pad(y,inset,depth):
    return Part.Face(rim(y,inset)).extrude(depth*Y)
def cork():
    return pad(308,0,4).cut(pad(307,8,6))

def skin(inner=False,profile=pad,wall=6.65):
    # Paired draws describe the two skins, including the hollow bail lands.
    t=1.15 if inner else 0
    face=359.6-t
    start=310 if inner else 312
    q=profile(start,wall+t,face-start)
    q=roll(q,16.5-t,1,face)
    lands=[]
    for x in [-69,69]:
        # Drawn pads with broad shoulders, divided by a groove for the bail.
        cap=card(353,x,rail_z,29-2*t,76-2*t,8-t,10.4-t)
        cap=roll(cap,4.8-t,1,363.4-t)
        cap=cap.cut(axle(x-18,365.1,rail_z,3.5+t,36))
        lands.append(cap)
    return joined(q,lands)

def cover(profile=pad,wall=6.65):
    # The flat flange overlaps the draw and folds back around the cork.
    flange=profile(312,-2.3,1.15)
    skirt=profile(308.85,-2.3,3.4).cut(profile(308,-1.15,5))
    out=joined(skin(False,profile,wall),[flange,skirt])
    q=out.cut(skin(True,profile,wall)).removeSplitter()
    return roll(roll(q,.85,1,313.15),.36,1,308.85)

def bail():
    # Preserve the two hinge bores. Follow the offset of the stamped seats.
    pts=[V(x,y,z) for x,y,z in [(-129,282,-9),(-147,282,-9),(-147,350,rail_z),
        (-131,365.1,rail_z),(131,365.1,rail_z),(147,350,rail_z),(147,282,-9),(129,282,-9)]]
    edges=[];prev=pts[0]
    for a,b,c in zip(pts,pts[1:],pts[2:]):
        u,w=unit(a-b),unit(c-b)
        h=u.getAngle(w)/2
        t=7/math.tan(h)
        start=b+t*u;end=b+t*w
        edges.extend([line(prev,start),arc(start,b+unit(u+w)*7*(1/sin(h)-1),end)])
        prev=end
    edges.append(line(prev,pts[-1]))
    return Part.Wire(edges).makePipeShell([Part.Wire([Part.makeCircle(2.45,pts[0],X)])],True,False)

def make_box():
    group='GA stamped covers'
    for key,title,row,q,color,dy in [('Cork','Continuous cork gasket','P090-53',cork(),'#bc8952',115),
        ('Cover','Stamped steel valve cover','P090-52',cover(),'#44494d',196),
        ('Bail','Formed cover retaining wire','P090-54',bail(),turned,272)]:
        bank('Form'+key,title,row,q,color,dy*Y,group,bank_x)

if __name__=='__main__':
    make_box()
    save_study('PressedBox',.035,check_fit)
