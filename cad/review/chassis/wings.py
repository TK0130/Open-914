"""Re-form each arch from three tangent arcs per quadrant, including the inward return."""
from blanks import *
def arch(s,x,radii,angles,reset=False):
    # Upper chord, shoulder and nearly vertical skirt tangent. Dimensions from normalized traces.
    steps=list(zip(radii,map(math.radians,angles[:-1]),map(math.radians,angles[1:])))
    h=166+sum(r*(cos(a)-cos(b)) for r,a,b in steps)
    w=sum(r*(sin(b)-sin(a)) for r,a,b in steps)
    print('opening',x,w*2,h)
    if reset:
        s=s.cut(box(x-398,785,152,796,65,412)).fuse(box(x-398,825,166,796,1,398)).removeSplitter()
    for k in (1,-1):
        start=V(x,0,h)
        edges=[];rims=[]
        for r,a,b in steps:
            def radial(t):return V(k*sin(t),0,cos(t))
            c=start-radial(a)*r
            edges.append(arc(start,c+radial((a+b)/2)*r,c+radial(b)*r))
            lip=[(0,808),(0,828),(3.5,831.5),(9,831.5),(17,826),(18,826),(18,825),
                 (16.7,825),(8.7,830.5),(3.9,830.5),(1,827.6),(1,808)]
            wire=outline([start+radial(a)*u+Y*y for u,y in lip],[0,3,4,5,0,0,0,0,4,3,2,0])
            rims.append(Part.Face(wire).revolve(c,k*Y,math.degrees(b-a)))
            start=c+radial(b)*r
        foot=V(x,0,166)
        tool=Part.Face(Part.Wire(edges+[line(start,foot),line(foot,V(x,0,h))])).extrude(65*Y)
        s=s.cut(moved(tool,785*Y))
        for rim in rims:s=s.fuse(rim)
    return s.removeSplitter()
def wings():
    q=originals('exterior')
    a=arch(q['E01R'],-510,[760,220,380],[0,14,55,90])
    # Two horizontal studs and the separate, larger lower hole visible on both stripped wings.
    for x,z,r in [(-1031,314,5),(-1056,341,3.3),(-1006,341,3.3),(-1031,341,17.8)]:
        a=a.cut(cyl(x,818,z,r,26,Y))
    # Matched bosses on the turn-signal pan pass through the wing at the aperture ends.
    from lids import cyl as drill
    for k in [-1,1]:
        center=V(-1112.5,728.5,638-3550+sqrt(3550**2-1212.5**2))
        a=a.cut(moved(spun(drill(81*k,0,-14,4.9,24),Y,-math.degrees(math.asin(1212.5/3550))),center))
    b=arch(q['E02R'],1940,[1590,180,350],[0,7,55,90],True)
    for s,name,ranges in [(a,'E01',[(-1116,-919),(-101,87)]),(b,'E02',[(1152,1501),(2370,2483)])]:
        for x0,x1 in ranges:
            s=s.fuse(strip([V(x0,y,z) for y,z in [(825.5,180),(825.5,166.5),(808,166.5),(808,171)]],(x1-x0)*X,1,2.4))
            for x in range(x0+26,x1-15,77):s=s.cut(cyl(x,817,160,2.3,15))
        hands('Fender' if name=='E01' else 'Quarter',[(name,s,O,steel)],{'arch_axis_X':-510 if name=='E01' else 1940,
              'outline':'Tangent arc approximation. Center and belt stations retained from prior shell.'})
if __name__=='__main__':wings()
