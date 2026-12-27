"""Check the alternate M8 valve nut at all eight existing GA adjuster stations."""
from records import here,read,save
import FreeCAD as App
import Part
from math import pi
from shaft_check import load
tags=[i+j+k for i in 'IE' for j in 'AB' for k in 'RL']
ga=load(here.parent/'ga','BankService',['GA'+part+k for part in ('Adjust','Locknut') for k in tags])
def cylinder(q):
    return max([f for f in q.Faces if isinstance(f.Surface,Part.Cylinder)],key=lambda f:f.Area)

def check():
    # A continuous annulus within both solids proves a minimum overlap
    # without relying on a boolean across coincident helical edge seams.
    k='PET90007801100'
    nut=load(here,'DriveNuts',[k])[k]
    d=read(here/'DriveNuts.json')[k]['dimensions']
    w=d['height']-.1
    ri,ro=4.4,4.95
    def witness(center,axis):
        p=center-axis*(w/2)
        return Part.makeCylinder(ro,w,p,axis).cut(Part.makeCylinder(ri,w+2,p-axis,axis))
    ring=witness(nut.optimalBoundingBox(False).Center,App.Vector(0,0,1))
    assert ring.isValid() and not ring.cut(nut).Solids
    bound=pi*w*(ro**2-ri**2)
    assert abs(bound-ring.Volume)<1.e-5
    result={}
    for tag in tags:
        screw=ga['GAAdjust'+tag]
        old=cylinder(ga['GALocknut'+tag])
        body=cylinder(screw)
        axis=body.Surface.Axis
        center=old.CenterOfMass
        assert abs(axis.dot(old.Surface.Axis))>.999999
        assert (center-body.Surface.Center).cross(axis).Length<1.e-6
        test=witness(center,axis)
        missing=test.cut(screw)
        assert missing.isValid() and not missing.Solids
        result[tag]=dict(adjuster=2*body.Surface.Radius,oldBore=2*old.Surface.Radius,
                         center=[round(t,5) for t in center],minimumOverlap=round(bound,5))
        print(tag,result[tag],flush=True)
    save(here/'adjuster-check.json',result)

if __name__=='__main__':check()
