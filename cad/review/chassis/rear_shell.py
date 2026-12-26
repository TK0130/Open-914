"""Rear shock pockets, side closing panels, gutter and heat shield."""
from pans import *
def tower(relieved=False):
    # The footprint is rounded rectangular. The damper land is slightly aft of the opening in the back wall.
    rows=[(213,190,59,436,2075,558),(213,190,59,438.2,2075,558),(198,178,54,438.2,2075,558),
        (187,163,50,444,2075,558),(178,155,49,459,2075,558),(161,145,50,537,2075,558),
        (153,138,50,548,2075,558),(139,129,52,556,2075,558),(116,113,50,560,2075,558)]
    if relieved:
        # Retain the top landing and the inner edge of each section.
        trims=[56,56,51,45,40,0,0,0,0]
        rows=[(a,b-d,r,z,x,y-d/2) for (a,b,r,z,x,y),d in zip(rows,trims)]
    flange=slab(*rows[0][:3],436,2.2,2075,rows[0][-1])
    body=loft(rows[2:]).fuse(flange)
    inner=loft([(a-4.4,b-4.4,r-2.2,z-2.2,x,y) for a,b,r,z,x,y in rows[2:]])
    body=body.cut(inner)
    collar=lathe([(15,560),(51,560),(45,563),(42,569),(40,577),(36,581),(15,581)],
                 [0,0,4,5,4,3,0])
    clearance=lathe([(0,553),(54,553),(49,558),(43,561),(40,567),(37,576),(34,578.8),(0,578.8)],
                    [0,0,2,3,5,3,1,0])
    body=body.fuse(moved(collar,V(2075,558,0))).cut(moved(clearance,V(2075,558,0)))
    body=body.cut(cyl(2075,558,549,15,40))
    # Side extension of the ribbed forward partition with the large service aperture.
    hood=strip([V(x,452,z) for x,z in [(1973,451),(1973,509),(1911,608),(1897,611)]],(156 if relieved else 207)*Y,1.5,12)
    n=unit(V(99,0,62));a=V(1942,558,558.5)
    hood=hood.cut(Part.makeCylinder(40,46,a-23*n,n))
    # Join at the open front of the pressing with the inward folded lower return.
    hood=hood.fuse(strip([V(x,500,z) for x,z in [(1973,470),(1973,437),(2012,437)]],(98 if relieved else 116)*Y,1.5,4.5))
    return body.fuse(hood).removeSplitter()
def side(relieved=False):
    # Shallow outward kick to clear the wide rear pan. The weatherstrip ledge stays continuous.
    sect=strip([V(1960,y,z) for y,z in [(680.1,303),(680.1,590),(682.5,605),
               (702,605),(702,619),(710,619)]],X,1.2,3.4)
    wire=min(sect.Faces,key=lambda f:f.CenterOfMass.x).OuterWire
    # Smooth offset of the rear section, exact tangent to a straight transition.
    theta=math.atan(.19);r=100;start=V(2375,680.1,303)
    def vec(a):return V(r*sin(a),r*(1-cos(a)),0)
    end=start+vec(theta)
    stop=end+V(151,151*.19,0)
    path=Part.Wire([line(V(1960,680.1,303),start),arc(start,start+vec(theta/2),end),line(end,stop),
               arc(stop,stop+vec(theta)-vec(theta/2),stop+vec(theta)),
               line(stop+vec(theta),V(2668,(stop+vec(theta)).y,303))])
    s=path.makePipeShell([wire],True,False)
    crop=prism([(x,649,z) for x,z in [(1950,434),(2340,434),(2444,310),(2690,310),(2690,656),(1950,656)]],132*Y)
    s=s.common(crop)
    if relieved:
        # Circular lower runout tangent to a short horizontal land.
        s=s.cut(cyl(1940,640,150,344,110,Y))
    # Cup lies against the inboard side. Opening clears the cup insert.
    s=s.cut(cyl(2246,657,536,16,51,Y))
    for x in [2025,2170,2324]:
        s=s.cut(cyl(x,694,601,2.6,13))
    for x in [2060,2150,2335]:
        h=62 if relieved and x==2060 else 94
        center=508+(94-h)/2
        tool=spun(slab(22,h,10,0,6),X,-90)
        inner=spun(slab(19.6,h-2.4,8.8,0,6),X,-90)
        s=s.fuse(moved(tool,V(x,680.7,center))).cut(moved(inner,V(x,679.5,center)))
    s=s.cut(cyl(2616,690,477,12,38,Y))
    return s.removeSplitter()
def closing(relieved=False):
    p=[(1368,315),(1678,315),(1874,437),(1923,437),(1890,595),(1865,609),
       (1510,635),(1368,635)]
    side=profile([V(x,z,0) for x,z in p],[4,31,25,5,5,19,30,5],1.2*Z)
    ribs=[(1475,474,147,211),(1642,473,135,209),(1811,513,145,122)]
    if relieved:
        # Continuous wheel-centred crown, no subtraction of a tire solid.
        side=side.cut(cyl(1940,150,-2,344,6))
        ribs[1:]=[(1642,520,130,118),(1811,549,135,66)]
    for x,y,w,h in ribs:
        side=side.fuse(moved(drawn(w,h,w-18,h-23,1.2,11,14),V(x,y,0)))
        side=side.cut(moved(drawn(w-1.2,h-1.2,w-19.2,h-24.2,0,9.8,12.8),V(x,y,0)))
    side=side.cut(cyl(1441,461,-4,15,22)).cut(cyl(1602,534,-4,5,22))
    side=side.fuse(strip([V(1380,y,z) for y,z in [(322,.6),(315,.6),(315,16)]],(244 if relieved else 260)*X,1.2,3))
    side=side.fuse(strip([V(1374,y,z) for y,z in [(630,.6),(635,.6),(635,13)]],126*X,1.2,2.8))
    return moved(spun(side,X,90),631*Y)
def heatshield():
    # Ribbed, dropped pan below the low luggage floor. Shape based on PET 801-10, item 17.
    path=[(2397,222),(2434,266),(2475,279),(2641,279),(2687,254),(2704,232)]
    s=strip([V(x,-446,z) for x,z in path],892*Y,1,18)
    tools=[(2555,y,13,5,5,114,90) for y in [-403,-300,-200,-100,0,100,200,300,403]]
    s=moved(emboss(moved(s,-279.5*Z),tools,1),279.5*Z)
    for k in [-1,1]:
        for y in [-350,350]:
            # Open mounting holes in the inclined hems.
            s=s.cut(cyl(2550+139*k,y,195,3.3,105))
    return s
if __name__=='__main__':
    shapes=[('R12',tower(),130*Z,zinc),('R13',side(),124*Y,steel),('R14',closing(),125*Y,alloy)]
    out=[('R05',heatshield(),-100*Z,dark)]
    for k,hand in [(1,'R'),(-1,'L')]:
        for key,s,d,c in shapes:out.append((key+hand,s if k==1 else s.mirror(O,Y),V(d.x,k*d.y,d.z),c))
    export('RearSides',out,{'shock_aperture_mm':30,'forward_wall_service_hole_mm':80,'heat_shield':'PET outline only',
                            'gutter_reference_mm':1359,'hand':'Left is mirrored. Side-specific attachments unknown.'})
