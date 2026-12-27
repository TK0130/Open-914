"""GA spring hardware at nominal installed positions. Dimensions in mm."""
from rail_fit import *
from math import sin, tan

wire_r=.8
bail_r=2.45
groove_y=324.
groove_z=-76.15

def formed(points,r,bends):
    """Constant round section with circular tangent bends on a spatial polyline."""
    pts=[V(*pt) if isinstance(pt,tuple) else pt for pt in points]
    edges=[];prev=pts[0]
    for a,b,c,R in zip(pts,pts[1:],pts[2:],bends):
        u,w=unit(a-b),unit(c-b)
        h=u.getAngle(w)/2
        t=R/tan(h)
        start=b+t*u
        if (start-prev).dot(b-a)<=0 or t>=(c-b).Length:raise ValueError((a,b,c,t))
        end=b+t*w
        edges.extend([line(prev,start),arc(start,b+unit(u+w)*R*(1/sin(h)-1),end)])
        prev=end
    edges.append(line(prev,pts[-1]))
    section=Part.Wire([Part.makeCircle(r,pts[0],unit(pts[1]-pts[0]))])
    return Part.Wire(edges).makePipeShell([section],True,False)

def bail():
    # The two straight lands seat at the bottoms of the 3.5 mm radius grooves.
    # The wire is bowed outwards between the seats. Keep the hinge pins coaxial.
    y=361.6+bail_r
    v=[(-129,282,-9),(-148,282,-9),(-148,350,-55),(-131,368,-55),
       (-93,368,-55),(-81,y,-55),(-57,y,-55),(-42,372,-55)]
    pts=v+[(0,382,-55)]+[(-x,a,b) for x,a,b in reversed(v)]
    radii=[5,13,16,12,8,8,24]
    return formed(pts,bail_r,radii+[116]+radii[::-1])

def finger(code):
    _,x,p,n=next(row for row in tracks(bank_x) if row[0]==code)
    # Project the horizontal contact flats into the individual mouth planes.
    along=unit(n.cross(Z))
    up=unit(along.cross(n))
    midpoint=p+(232+wire_r)*n+10.9*up
    return [midpoint+i*9.525*along for i in (-1,1)]

def spring():
    def hook(x):return V(x,groove_y,groove_z)
    pts=[hook(-116),hook(-96.6),V(-97.5,312,-78),*finger('EA'),
         V(-84,298,-80),V(-55,298,-80),*finger('IA'),
         hook(-28.5),hook(29.5),*finger('IB'),
         V(53,298,-80),V(79,298,-80),*finger('EB'),
         V(115,311,-78),hook(119),hook(101)]
    return formed(pts,wire_r,[1.9,5,2.4,2.4,2.5,2.5,2.4,2.4,1.9,1.9,2.4,2.4,2.5,2.5,2.4,2.4,5,2.2])

def clips():
    for name,row,part,color,offset in [('Bail','P090-54',bail(),turned,330),('Spring','P092-50',spring(),brass,161)]:
        bank('Clip'+name,'Formed valve cover bail' if name=='Bail' else 'Four-finger tube retaining spring',
             row,part,color,Y*offset,'GA retaining wires',bank_x)
    blocks=get('ShaftBench')
    for k,q in blocks.items():
        if 'Block' not in k:continue
        h=k[-1];s=1 if h=='R' else -1
        p=q.optimalBoundingBox(False).Center
        at=V(p.x-10,s*(groove_y-.14),datum.z+groove_z)
        tool=Part.makeCylinder(.94,20,at,X).fuse(Part.makeBox(20,1.88,4,at-.94*Y-4*Z))
        add(k.replace('Bench','Clip'),'Slotted rocker bearing '+k[-3:],'P093-16',
            q.cut(tool).removeSplitter(),alloy,V(0,90*s,-36),'GA slotted bearings')
if __name__=='__main__':
    clips()
    save_study('ClipSet',.025,check_fit)
