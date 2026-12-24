"""Scuttle skin, front hood gutter and upper air box in the installed car frame."""
from shape914 import *
from forms import strip
import scuttle

angle=math.degrees(math.atan(.132))
def pose(s):return moved(spun(s,Y,-angle),V(-136,0,642.8))

def wing():
    # y, nose correction, tail correction at u=220 relative to the central
    # grille land. The last stations roll down toward the fender seam.
    table=[(249,0,0),(278,-.1,.15),(348,-1.25,2.5),(425,-3.35,5),
           (510,-6.4,6.8),(575,-9,7.2),(620,-11.1,6.85),(649,-12.2,6.95),
           (666,-12.8,6.55),(681,-13.25,1.2),(697,-13.6,-11.8),
           (711,-13.85,-21),(725,-14.1,-26.9),(738,-14.4,-29.2)]
    wires=[]
    for y,a,b in table:
        path=[V(x,y,z+a) for x,z in [(-14,-6),(-14,-17.4),(.6,-17.4),(.6,-.6),
                                          (260,-.6+260*(b-a)/220)]]
        seed=strip(path,Y,1.2,3)
        wires.append(min(seed.Faces,key=lambda f:f.CenterOfMass.y).OuterWire)
    s=Part.makeLoft(wires,True,False,False,3)
    print('Wing',len(s.Faces),s.Volume,flush=True)
    return verify(s,'wing')

def border():
    # Curve around the lower reveal, then shorten the return beside each
    # pillar foot. The forward corners wrap the two rear fender tangencies.
    aft=[(21.7,0),(22,107),(24.9,218),(30,310),(39.6,400),(55.8,500),
         (71,565),(81,603),(91,635),(93,651),(90,666),(80,679),
         (63,691),(52,702),(44,711),(41,727),(41,746)]
    front=[(-160,680),(-139,680),(-124,684),(-109,694),(-84,717),(-63,731),(-47,735),(-20,735),(51,735)]
    def curve(rows):
        s=Part.BSplineCurve()
        s.interpolate([V(x,y,550) for x,y in rows])
        return s.toShape()
    # Separate tools keep trim intersections away from spline endpoints.
    edge=curve([(x,-y) for x,y in aft[:0:-1]]+aft)
    w=Part.Wire([edge,Part.makeLine(edge.valueAt(edge.LastParameter),V(-170,746,550)),
                 Part.makeLine(V(-170,746,550),V(-170,-746,550)),
                 Part.makeLine(V(-170,-746,550),edge.valueAt(edge.FirstParameter))])
    q=Part.Face(w).extrude(220*Z)
    for k in [-1,1]:
        e=curve([(x,k*y) for x,y in front])
        pts=[e.valueAt(e.LastParameter),V(51,780*k,550),V(-160,780*k,550),e.valueAt(e.FirstParameter)]
        q=q.cut(Part.Face(Part.Wire([e]+[Part.makeLine(a,b) for a,b in zip(pts,pts[1:])])).extrude(220*Z))
    return q

def cowl():
    panel=scuttle.cowl().common(box(-25,-249,-30,260,498,50))
    side=wing()
    panel=panel.fuse(side).fuse(side.mirror(O,Y))
    print('Joined',len(panel.Solids),panel.isValid(),flush=True)
    for k in [-1,1]:
        panel=panel.cut(cyl(87,332*k,-25,4.55,48))
        for y in [436,517,601,664]:panel=panel.cut(cyl(-7,k*y,-40,2.7,24))
    skin=pose(panel).common(border()).removeSplitter()
    # Lower fold lands on the leading wall u=0 of the existing frame box.
    # Split the upstand at the actual underside of the formed skin.
    a=math.radians(34)
    def frame_point(n):
        return V(34-.6*math.cos(a)-n*math.sin(a),-663,637-.6*math.sin(a)+n*math.cos(a))
    wall=strip([V(20.6,-663,684),V(20.6,-663,654),V(24,-663,638),
                frame_point(0),frame_point(-17)],1326*Y,1.2,2.3)
    halves=wall.cut(skin).Solids
    assert len(halves)==2,len(halves)
    return skin.fuse(min(halves,key=lambda q:q.CenterOfMass.z)).removeSplitter()

def airbox():
    # Preserve the double drains and underside duct register. Continue the four
    # walls up to the new grille without lifting the intake and its outlets.
    s=scuttle.plenum()
    tops=[f for f in s.Faces if f.BoundBox.ZLength<.001 and abs(f.CenterOfMass.z+1.2)<.001]
    print('Top lands',len(tops),[f.Area for f in tops],flush=True)
    for f in tops:s=s.fuse(f.extrude(Z*42))
    q=moved(spun(s,Y,-scuttle.slope),V(-136,0,610))
    return q.cut(pose(box(-30,-300,-1.2,290,600,95))).removeSplitter()

if __name__=='__main__':
    for k,fn in [('U02',airbox),('U01',cowl)]:
        if len(sys.argv)>1 and k not in sys.argv[1:]:continue
        q=verify(fn(),k)
        q.exportBrep(str(build/('glass-'+k+'.brp')))
        print(k,q.Volume,len(q.Faces),q.optimalBoundingBox(False),flush=True)
