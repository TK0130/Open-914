"""Tunnel, service covers and seat crossmember. Z=0 at the assumed pan."""
from forms import *
tail=80+math.sqrt(1760**2-1228**2)
def tunnel():
    # Shallow crown and double folded lower seams.
    right=[(71,86.6),(83,76),(91,9),(99,0.6),(118,0.6)]
    path=[V(-232,y,z) for y,z in [(-y,z) for y,z in right[::-1]]+right]
    s=strip(path,(tail+232)*X,1.2,5.5)
    # Slight left offset of the shifter. Elongated cable pass-through alongside.
    s=s.cut(slab(117,73,26,78,15,301,-18))
    for x,y in [(222,-47),(222,16),(381,-47),(381,16)]:
        s=s.cut(cyl(x,y,82,3.5,11))
    s=s.cut(slab(184,24,11.95,80,12,370,44))
    s=s.cut(slab(65,36,17.5,80,12,487,-19))
    for x,w,h,f,side in [(-124,104,87,-7,-1),(tail-102,113,114,7,1)]:
        s=s.cut(slab(w,h,11,82,12,x+f))
        s=s.cut(cyl(x-65*side,0,82,2.15,12))
        s=s.cut(slab(7,29,2,82,12,x+73*side))
    for x in [100,778,1058]:
        for side in [-1,1]:
            s=s.cut(cyl(x,side*108,-2,2.8,7))
    # Local cable and lever openings through the sloping webs.
    for x,z,r,k in [(118,39,12,-1),(934,42,14,-1),(1113,43,9,1)]:
        s=s.cut(cyl(x,69*k,z,r,37,k*Y))
    return s
def lid(front):
    # PET indicates two different parts. Only the rear stamping has a separate photo here.
    w,h=(144,119) if front else (154,138)
    x=-124 if front else tail-102
    d=1 if not front else -1
    s=slab(w,h,20,0,1)
    a,b=(94,76) if front else (103,102)
    u=drawn(a,b,a-13,b-13,0,-5,7)
    top=drawn(a+1,b+1,a-12,b-12,1,-4,8)
    s=s.fuse(moved(u,7*X)).cut(moved(top,7*X))
    # Folded tongue and single screw fixing. Rear center piercing is offset to one side.
    s=s.cut(box(68,-14,-2,11,28,6))
    tongue=strip([V(q,-12,z) for q,z in [(65,.5),(73,.5),(73,-3.5),(81,-3.5)]],24*Y,1,1.55)
    s=s.fuse(tongue)
    s=s.cut(cyl(-65,0,-2,2.8,6))
    if not front:s=s.cut(cyl(40,-19,-8,4.25,7))
    if front:s=spun(s,Z,180)
    return moved(s,V(x,0,87.2))
def beam(bridge_half=None):
    p=[(-58,.65),(-38,.65),(-29,49),(29,49),(38,.65),(58,.65)]
    mid=[(-58,90),(-38,90),(-29,106),(29,106),(38,90),(58,90)]
    if bridge_half:
        mid=[(-bridge_half,90),(-bridge_half+8,90),(-bridge_half+14,106),
             (29,106),(38,90),(58,90)]
    # Constant bend radii along the outboard hats. A narrowed bridge clears the tunnel.
    def section(q,y):
        return strip([V(x+592,y,z) for x,z in q],Y,1.3,3.6)
    def wire(q,y):
        return min(section(q,y).Faces,key=lambda f:f.CenterOfMass.y).OuterWire
    q=[(x,z+6 if z<2 else z) for x,z in p]
    high=[(x,z+21 if z<2 else z) for x,z in p]
    right=Part.Face(wire(p,160)).extrude(Y*310)
    for a,b,i,j in [(p,q,470,502),(q,q,502,566),(q,high,566,604),(high,high,604,612)]:
        segment=Part.makeLoft([wire(a,i),wire(b,j)],True,True) if a!=b else Part.Face(wire(a,i)).extrude(Y*(j-i))
        right=right.fuse(segment)
    ramp=Part.makeLoft([wire(mid,116),wire(p,160)],True,True)
    bridge=Part.Face(wire(mid,-116)).extrude(Y*232)
    right=right.fuse(ramp)
    # End wrap sits against the longitudinal and carries two access cutouts.
    ear=strip([V(565,y,z) for y,z in [(594,49),(612,49),(612,25)]],54*X,1.3,3.6)
    right=right.cut(box(565,608.4,3,54,10,55)).fuse(ear)
    for x in [581,603]:
        right=right.cut(cyl(x,609,33,3.5,6,Y))
    for y in [220,455]:
        for x in (577,607):right=right.cut(cyl(x,y,44,3.5,10))
    right=right.cut(slab(23,101,10,42,12,592,344))
    right=right.cut(cyl(592,560,44,7,10))
    a=bridge.fuse(right).fuse(right.mirror(O,Y))
    for y in (-75,75):a=a.cut(cyl(599 if bridge_half else 592,y,102,3,10))
    return moved(a,-25*X)
if __name__=='__main__':
    export('Cabin',[('C03',tunnel(),O,steel),('C11',lid(True),100*Z,zinc),('C12',lid(False),100*Z,zinc),
                    ('C04',beam(),190*Z,dark)],{'rear_lid_relief_mm':5,'crossmember_clearance_at_axis_mm':2.15,'seat_hole_pitch_mm':30})
