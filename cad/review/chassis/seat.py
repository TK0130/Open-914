"""One of four seat supports, in a local frame with the hinge axis on X=0."""
from forms import *
# Longitudinal floor strip. Stopped draw and small transverse joggle at the rear end.
def brace():
    body=strip([V(x,-28,z) for x,z in [(-469,-1.6),(38,-1.6),(45,-4.8),(65,-4.8)]],56*Y,1.2,3.3)
    def bead(d):
        return loft([(415+2*d,35+2*d,7+d,0,-225),(415+2*d,35+2*d,7+d,-1.9,-225),
                     (413+2*d,33+2*d,6+d,-2.6,-225),(407+2*d,27+2*d,4+d,-6.6,-225),
                     (404+2*d,24+2*d,3+d,-7.3,-225)])
    outside=moved(bead(0),-1.2*Z).common(box(-480,-30,-20,530,60,18.5))
    body=body.fuse(outside).cut(bead(-.55))
    assert abs(body.BoundBox.YLength-56)<.01
    return edge_round(body,2.2,lambda e:e.BoundBox.ZLength>1.1 and (e.CenterOfMass.x>64.99 or e.CenterOfMass.x< -468.99))
def saddle():
    # PP313, continuous crest. Long direction parallel to the moving leaf.
    b=strip([V(-88,y,z) for y,z in [(-29,.75),(-19,.75),(-15,9.75),(15,9.75),(19,.75),(29,.75)]],155*X,1.5,2.6)
    # Local end cuts shorten the welding feet relative to the seat.
    for k in [-1,1]:
        for j in [-1,1]:
            pt=V(-10.5+77.5*k,16*j,-3)
            b=b.cut(profile([pt+V(x*k,y*j,0) for x,y in [(2,-2),(2,20),(-3.2,20),(-3.2,3)]],.6,16*Z))
    return b
def hinge():
    # The fixed leaf is welded on the crest. Offset knuckles straddle the tongue.
    z=17.6
    fixed=slab(11,34,1.15,10.5,4.25,13.2)
    for y in [-17,8.9]:
        a=cyl(0,y,z,7.1,8.1,Y).fuse(box(0,y,10.5,10,8.1,4.25))
        a=a.cut(cyl(0,y-1,z,3.6,11,Y))
        a=a.cut(Part.makeCone(4.25,3.6,.65,V(0,y,z),Y)).cut(Part.makeCone(4.25,3.6,.65,V(0,y+8.1,z),-Y))
        fixed=fixed.fuse(a)
    fixed=fixed.removeSplitter()
    fixed=edge_round(fixed,.35,lambda e:e.BoundBox.ZLength<.001 and e.CenterOfMass.x>17 and e.Length>20)
    tongue=slab(41.5,17,1,15.5,5.5,-20.75)
    mid=cyl(0,-8.5,z,7.1,17,Y)
    mid=edge_round(mid,.4,lambda e:e.Length>40)
    tongue=tongue.fuse(mid).cut(cyl(0,-12,z,3.6,24,Y))
    for x in [-34.5,-14.5]:
        # Minor bores with chamfered starts. M6 thread form is omitted.
        tongue=tongue.cut(cyl(x,0,14,2.5,12)).cut(Part.makeCone(3.55,2.5,1.05,V(x,0,21),-Z))
        tongue=tongue.cut(Part.makeCone(2.95,2.5,.45,V(x,0,15.5),Z))
    tongue=tongue.cut(Part.makeSphere(1.55,V(-1,0,z+8.15)))
    pin=lathe([(0,-17.25),(3.74,-17.25),(3.74,-17.17),(3.47,-16.84),(3.47,16.84),(3.74,17.17),(3.74,17.25),(0,17.25)])
    pin=moved(spun(pin,X,-90),z*Z)
    for a in range(0,41,2):
        leaf=spun(tongue,Y,a,z*Z)
        for key,other in [('fork',fixed),('pin',pin),('riser',riser)]:clear(leaf,other,(a,key))
    return fixed,tongue,pin
if __name__=='__main__':
    riser=saddle()
    fork,leaf,pin=hinge()
    export('Seat',[('C13LI',brace(),-28*Z,steel),('C14LI',riser,12*Z,dark),('C15LI',fork,34*Z,alloy),
                   ('C16LI',leaf,54*Z-18*X,zinc),('C17LI',pin,34*Z-54*Y,dark)],
           {'leaf_angles_deg':list(range(0,41,2)),'pilot_spacing_mm':20,'shaft_diameter_mm':6.94,
            'radial_gap_mm':.13,'common_volume_limit_mm3':.01})
