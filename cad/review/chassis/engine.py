"""Upper back wall, heater hose seats and two different engine shelves."""
from pans import *
def wall():
    # Axis on sheet is Y up, Z aft. Rear edge of the cabin turns under the window.
    s=strip([V(-614,y,z) for y,z in [(229,.6),(305,.6),(319,10),(571,10),(584,15),
               (612,15),(622,26),(632,26)]],1228*X,1.2,4)
    for x,w in [(-466,236),(-154,272),(154,272),(466,236)]:
        # Slightly convergent panel sides. Keep the lower return clear of cable ports.
        def die(i):
            def wire(y0,y1,b,t,z):
                return outline([V(x+u,y,z) for u,y in [(-b,y0),(b,y0),(t,y1),(-t,y1)]],[21,21,15,15])
            return Part.makeLoft([wire(338+i,557-i,w/2-17-i,w/2-i,10.6-i*1.2),
                        wire(349+i,545-i,w/2-28-i,w/2-13-i,22-i*1.2)],True,True)
        s=s.fuse(die(0)).cut(die(1))
    for k in [-1,1]:
        for x,y,r in [(540,274,15.5),(64,275,15),(416,598,3.8),(244,593,3),(552,599,4.5)]:
            s=s.cut(cyl(k*x,y,-5,r,34))
        s=s.cut(slab(45,12,5,8,13,k*92,598))
        # Folded harness clips above the panels.
        for x in [170,385]:
            clip=strip([V(k*x,y,z) for y,z in [(605,16.2),(593,16.2),(590,24.4),(573,24.4)]],14*k*X,1.2,2)
            s=s.fuse(clip)
    return moved(spun(s,V(1,1,1),120),1342*X)
def track():
    # Compound edge in plan through two broad, tangent arcs.
    p=[V(x,y,314) for x,y in [(1370,376),(1461,376),(1724,425),(1948,425)]]
    start=p[0];es=[]
    for i,r in [(1,370),(2,630)]:
        a,b,c=p[i-1:i+2];u=unit(a-b);v=unit(c-b);h=u.getAngle(v)/2;d=r/math.tan(h)
        e,f=b+u*d,b+v*d
        es.extend([line(start,e),arc(e,b+unit(u+v)*r*(1/sin(h)-1),f)]);start=f
    return Part.Wire(es+[line(start,p[-1])])
def channel():
    s=strip([V(1370,376+y,314+z) for y,z in [(4,2.4),(4,8.6),(0,8.6),(0,.6),(-14,.6),(-14,8.6),(-10,8.6),(-10,4)]],X,1.2,1.75)
    w=min(s.Faces,key=lambda f:f.CenterOfMass.x).OuterWire
    return track().makePipeShell([w],True,False)
def shelf(right):
    outer=[(1948,492),(1833,492),(1809,458),(1732,458),(1685,509),(1653,581),
           (1572,598),(1412,598),(1370,559)]
    if not right:outer=[(1948,492),(1831,492),(1811,459),(1728,459),(1680,509),(1546,524),(1461,580),(1370,587)]
    path=track();pts=[path.Vertexes[-1].Point]+[V(x,y,314) for x,y in outer]+[path.Vertexes[0].Point]
    body=Part.Face(Part.Wire(path.Edges+[line(a,b) for a,b in zip(pts,pts[1:])])).extrude(-1.2*Z)
    # Local embosses, a turned service hole and sloping shelf reinforcement.
    dies=[(1485,443,14,6,6,123,90),(1446,531,26,14,15,0,0)]
    if right:dies.append((1549,556,12,5,5,117,90))
    body=moved(emboss(moved(body,-314*Z),dies,1.2),314*Z)
    x=1654 if right else 1640
    body=body.cut(cyl(x,449,309,24,15))
    ring=lathe([(21,317),(24.5,317),(29,314),(31,314),(31,312.8),(28.6,312.8),(24.1,315.8),(21,315.8)],
               [0,2,1,0,0,2,.8,0])
    body=body.fuse(moved(ring,V(x,449,0)))
    for x,y,r in ([(1516,493,10.5),(1567,480,12),(1415,512,4)] if right else [(1419,482,4.8),(1595,465,4)]):
        body=body.cut(cyl(x,y,310,r,15))
    flange=strip([V(1841,y,z) for y,z in [(485,313.4),(492,313.4),(492,327)]],103*X,1.2,2.35)
    body=body.cut(box(1841,490,310,103,9,9)).fuse(flange)
    return body.removeSplitter()
def motor():
    # Engine carrier pocket. Large lower opening and two upturned webs.
    s=strip([V(1448,y,z) for y,z in [(406,108),(406,85.25),(498.75,85.25),(498.75,168)]],90*X,2.5,5)
    for k in [-1,1]:
        web=profile([V(1493+k*42.5,y,z) for y,z in [(407,86),(407,109),(471,166),(499,166),(499,86)]],3,k*2.5*X)
        s=s.fuse(web)
    lip=lathe([(26,82),(29,82),(33,84),(37,84),(37,86.5),(32.4,86.5),(28.4,84.5),(26,84.5)],
              [0,1,1,0,0,2,1,0])
    s=s.cut(cyl(1493,450,75,35,22)).fuse(moved(lip,V(1493,450,0)))
    for x in [1458,1528]:s=s.cut(cyl(x,449,80,3.5,16))
    return s.removeSplitter()
if __name__=='__main__':
    back=verify(wall(),'upper wall')
    motor1=verify(motor(),'engine mounting')
    track1=verify(channel(),'track')
    print('wall, motor and channel',flush=True)
    objs=[('R01',back,-90*X,alloy)]
    for k,hand in [(1,'R'),(-1,'L')]:
        for key,q,d,color in [('R09',motor1,-106*Z,zinc),('R10',shelf(k>0),O,steel),('R11',track1,50*Z,dark)]:
            objs.append((key+hand,q if k>0 else q.mirror(O,Y),d,color))
    export('Engine',objs,{'shelf_top_mm':314,'carrier_hole_mm':52,'carrier_identity':'Four-cylinder mount, fit unknown',
           'seal_profile':'Approximate PP350 section, seal excluded'})

