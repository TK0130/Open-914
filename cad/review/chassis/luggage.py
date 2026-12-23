"""US rear luggage pan and forward closure. Use 778 mm as the nominal forward-wall to tail reference."""
from pans import *
tail=2740;wall=tail-778;rad=6800;center=tail-rad;t=1.2
def roll(wire,width):
    # Short crown flats give the lock and both lamps planar mounting lands.
    # Sweep the constant folded section around tangential curved transitions.
    d=width/2
    pts=[V(tail,0,0),V(tail,204,0),V(tail-10,377,0),V(tail-10-(d-377)*.082,d,0)]
    edges=[];p=pts[0]
    for i in [1,2]:
        a,b,c=pts[i-1:i+2]
        u=unit(a-b);v=unit(c-b);h=u.getAngle(v)/2
        length=31;radius=length*math.tan(h)
        start=b+length*u;end=b+length*v
        edges.extend([line(p,start),arc(start,b+unit(u+v)*radius*(1/sin(h)-1),end)])
        p=end
    edges.append(line(p,pts[-1]))
    side=Part.Wire(edges).makePipeShell([moved(wire,center*X)],True,False)
    return side.fuse(side.mirror(O,Y)).removeSplitter()
def pan():
    # The die has a high landing, sloping transition, and broad, lower lamp-side floor.
    a=strip([V(x,-750,z-t/2) for x,z in [(wall,436),(2347,436),(2441,312),(2750,312)]],1500*Y,t,15)
    p=[(1962,438),(2137,438),(2184,495),(2212,567),(2335,610),(2452,630),(2689,705),(2764,705)]
    a=a.common(profile([V(x,y,240) for x,y in p+[(x,-y) for x,y in p[::-1]]],[0,39,55,47,105,92,66,0]*2,240*Z))
    rim=outline([V(rad+x,0,z) for x,z in [(-112,245),(0,245),(0,353),(-112,353)]],0)
    a=a.cut(box(2600,-750,256,200,1500,95).cut(roll(rim,1444)).common(box(2660,-750,256,125,1500,95)))
    # Stopped longitudinal swages. The two left runs are interrupted on the 1974 example.
    high=[(2146,y,11,6,5,302,90) for y in [-405,-302,-5,292,391]]
    for y in [-203,-104]:
        for x in [2052,2254]:high.append((x,y,11,6,5,98,90))
    for y in [94,193]:high.append((2249,y,11,6,5,96,90))
    for k in [-1,1]:high.append((2277,k*494,14,8,6,112,90))
    a=moved(emboss(moved(a,-436*Z),high,t),436*Z)
    low=[(2576,y,13,7,6,221,90) for y in [-484,-278,-168,-57,53,163,273,480]]
    # Two lower circular draw fields and an isolated third field on the high right landing.
    a=moved(emboss(moved(a,-312*Z),low,t),312*Z)
    for x,y,z,r in [(2590,-378,312,71),(2590,376,312,71),(2081,143,436,76)]:
        # Swage and center patch fitted within the span between the flanking ribs.
        circ=lathe([(0,0),(r,0),(r-7,5),(0,5)],[0,0,3,0])
        recess=lathe([(0,-2),(r, -2),(r-7.5,3.8),(0,3.8)],[0,0,2,0])
        q=V(x,y,z)
        a=a.fuse(moved(circ,q)).cut(moved(recess,q))
        # Rotated square marking on each closed plug. No through drain assumed here.
        d=spun(drawn(48,48,41,41,5,8.5,7),Z,45)
        b=spun(drawn(47,47,40,40,3.8,7.3,6),Z,45)
        a=a.fuse(moved(d,q)).cut(moved(b,q))
    # Drill through the slope normal to the local sheet.
    n=unit(V(124,0,94))
    for k in [-1,1]:
        a=a.cut(Part.makeCylinder(11,22,V(2394,k*329,374)-n*11,n))
        for x in (2240,2315):a=a.cut(cyl(x,k*337,425,3,20))
    return a.removeSplitter()
def partition():
    # Roll one corrugated section along two tangent bends. The ribs continue around the break.
    pts=[(-451,0)]
    for j in range(-3,5):
        y=(j-.5)*101
        pts.extend([(y-14,0),(y-9,6.4),(y+9,6.4),(y+14,0)])
    pts.append((451,0))
    sect=strip([V(wall+.6-x,y,436) for y,x in pts],Z,t,3.3)
    w=min(sect.Faces,key=lambda f:f.CenterOfMass.z).OuterWire
    path=Part.Wire([line(V(wall+.6,0,436),V(wall+.6,0,513)),
                    arc(V(wall+.6,0,513),V(wall+.6-18+18*cos(.285),0,513+18*sin(.285)),
                        V(wall+.6-18+18*cos(.57),0,513+18*sin(.57)))])
    pt=path.Vertexes[-1].Point
    end=pt+V(-sin(.57),0,cos(.57))*99
    path=Part.Wire(path.Edges+[line(pt,end)])
    panel=path.makePipeShell([w],True,False)
    return panel
if __name__=='__main__':
    closure=verify(partition(),'closure')
    print('closure passed',flush=True)
    floor=verify(pan(),'rear floor')
    export('Luggage',[('R02',floor,O,steel),('R03',closure,-105*X+50*Z,alloy)],
           {'centerline_run_mm':778,'rear_land_stations_mm':[204,377],'floor_heights_mm':[436,312],
            'plug_policy':'Raised fields closed, emboss direction inferred'})

