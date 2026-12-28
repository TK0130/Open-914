"""Late four-lug sport steel wheel. Axial Z is positive outboard."""
from common914 import *
def tire(envelope=False):
    # Outer section, molded ribs, shoulders, casing, bead heels and toe clearance.
    outer=[(-69,205),(-78,217),(-82.5,246),(-82.5,255),(-80,270),(-77,280),
           (-74,294),(-70,306),(-63,315),(-53,320),(-44,321.4)]
    for z in [-35,-12,12,35]:
        r=323-.0008*z*z
        outer.extend([(z-2.6,r),(z-1.55,r-6.5),(z+1.55,r-6.5),(z+2.6,r)])
    outer+=[(-z,r) for z,r in outer[10::-1]]
    inner=[(69,191),(55,191),(54,201),(63,211),(71,228),(74,252),(67,282),(58,303),(38,308)]
    p=outer+inner+[(-z,r) for z,r in inner[::-1]]
    rad={i:r for i,r in enumerate([5,21,40,24,24,14,30,19,16,20,24])}
    rad.update({len(outer)-1-i:r for i,r in list(rad.items())})
    for i in range(11,27):rad[i]=.75
    for i,r in enumerate([2,2,4,18,22,45,60,12,27]):
        rad[len(outer)+i]=r;rad[len(p)-1-i]=r
    q=turn(p,rad)
    if envelope:return q
    if envelope:return q
    # Opposed shoulder notches. The central ribs stay continuous.
    tools=[]
    for s in [-1,1]:
        tool=spun(box(312,-1.35,-22,20,2.7,44),X,13*s)
        tools.extend(polar(at(tool,z=60*s),6*i+(1.5 if s>0 else 0)) for i in range(60))
    return q.cut(Part.makeCompound(tools))
def rim(crowned=False,swept=False):
    # Dish drawn into a double-hump drop-center barrel. Recesses in the
    # pressing alternate with the four raised ribs around the wheel mounting pad.
    p=[(40,36.25),(40,86),(38,92),(31,101),(21,115),(19,134),(21,158),(24,168),
       (22,175),(-13,175),(-35,186),(-46,186),(-49,188),(-52,186),(-74,187),
       (-76,201),(-80,201),(-80,204),(-73,204),(-69.85,190.5),(-52,189.5),
       (-49,190.6),(-46,189.5),(-34,189.5),(-12,178.5),(28,178.5),(42,189.5),
       (46,190.5),(50,189.5),(69.85,190.5),(73,204),(80,204),(80,201),(76,201),
       (74,187),(52,186),(46,187),(43,186),(30,174),(29,169),(25,155),
       (23,134),(25,117),(36,102),(44,90),(45,84),(45,42),(49,40),(49,36.25)]
    r={1:4,2:7,4:11,5:45,6:24,7:5,8:2,9:4,10:5,12:1,14:1.2,15:1,18:2,19:2,21:2,
       23:5,24:6,25:5,26:4,27:1.4,29:2,30:2,33:1,34:2,36:2,38:4,39:5,40:20,41:35,42:9,43:10,44:7,45:4,46:1.6}
    if crowned:
        # Rear brake comparison. Preserve the mounting pad, ET40 and the
        # entire barrel. The pressing rises from the bolt circle, then
        # returns to the vent band. The original recessed study stays available.
        p[2:8]=[(40,91),(43,98),(48,109),(49,125),(41,147),(24,168)]
        p[40:46]=[(46,148),(53,126),(52,108),(46,96),(45,90),(45,84)]
        r.update({1:0,2:7,3:16,4:12,5:18,6:26,7:5,40:28,41:21,42:14,43:13,44:5,45:0})
    q=turn(p,r)
    if crowned:
        limit=turn([(44,34),(44,89),(52,108),(53,126),(46,148),(32,167),(74,167),(74,34)],{1:5,2:14,3:20,4:22})
        # Both pieces are surfaces of revolution. The full web contains
        # all vent and bolt cuts and the limit encloses every trimmed rib.
        if swept:return q,limit
    for i in range(4):
        # Radiused raised ribs, elongated tooling holes and ball-seat reliefs.
        rib=Part.makeLoft([rect(40,91,13,22,0,103),rect(37,82,13,34,0,100),
                rect(32,69,12,45,0,86),rect(23,57,9,51,0,80)],True,True)
        if crowned:
            rib=Part.makeLoft([rect(42,111,13,41,0,100),rect(36,98,12,50,0,96),
                    rect(28,86,10,58,0,92),rect(20,60,8,62,0,85)],True,True)
            rib=rib.common(limit)
        rib=rib.cut(box(-40,20,-3,80,72,43))
        q=q.fuse(polar(rib,45+90*i))
        tool=cyl(65,0,38,7.8,12).fuse(Part.makeCone(7.8,12,3.6,V(65,0,41.5)))
        q=q.cut(polar(tool,90*i))
        q=q.cut(polar(slab(7,15,3.35,30,36 if crowned else 26,0,55),45+90*i))
    # Punch eight curved ventilation openings.
    def end(r,a):return V(r*math.cos(math.radians(a)),r*math.sin(math.radians(a)),0)
    t=12.8
    edges=[arc(end(138,-t),end(138,0),end(138,t)),line(end(138,t),end(155,t)),
           arc(end(155,t),end(155,0),end(155,-t)),line(end(155,-t),end(138,-t))]
    slot=Part.Face(Part.Wire(edges)).extrude(70*Z)
    slot=edge_round(slot,4,lambda e:e.BoundBox.ZLength>60)
    q=q.cut(Part.makeCompound([polar(slot,22.5+i*45) for i in range(8)]))
    return q.cut(cyl(164,0,0,4.2,55)).removeSplitter()
def bolt():
    q=turn([(24,5.65),(24.5,6.1),(41,6.1),(45.8,11.3),(48,11.3),(48,0),(24,0)],{2:1,3:1})
    h=hexagon(19,47.9,12.6)
    h=edge_round(h,.8,lambda e:e.BoundBox.ZMin>60)
    return q.fuse(h)
def cap():
    return turn([(49.2,38),(49.2,42),(51,42),(53,37),(68,35),(70,32),(71,25),
                 (71,0),(68.9,0),(68.9,25),(67.6,32),(66,33.4),(51,35.3)],{1:.6,2:.7,3:.9,4:2,5:2,6:4,9:2,10:2,11:.6})
if __name__=='__main__':
    for k,fn in [('Rubber',tire),('Sport',rim),('Lug',bolt),('Cap',cap)]:
        if len(sys.argv)==1 or k in sys.argv:put(k,fn())
