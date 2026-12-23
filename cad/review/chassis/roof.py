"""Late panel underside. Hollow transverse ribs, liner recesses and side retainers."""
from blanks import *
from lids import slab
def crown(d,t):
    a=V(663,-650,1072-d);b=V(663,0,1097-d);c=V(663,650,1072-d)
    return Part.Face(Part.Wire([arc(a,b,c),line(c,c-t*Z),arc(c-t*Z,b-t*Z,a-t*Z),line(a-t*Z,a)])).extrude(682*X)
def build_top():
    prior=originals('exterior')
    a=prior['E10'];b=prior['E11']
    for x in [710,1309]:
        def beam(i):
            return crown(5,21-i*2.5).common(box(x-21+2.5*i,-600+2.5*i,1000,42-5*i,1200-5*i,120))
        a=a.fuse(beam(0)).cut(beam(1))
        for k in [-1,1]:
            # Latch seats in the molded cross rails. Corner cutouts leave the liner clear.
            a=a.fuse(slab(38,88,9,1048,13,x,520*k))
            for y in [496,544]:
                a=a.cut(cyl(x,k*y,1045,3.5,19)).cut(cyl(x,k*y,1046,6,5))
            b=b.cut(slab(94,132,24,1040,74,x,k*552))
    b=b.common(slab(540,1136,58,1040,100,1009))
    edge=crown(8,1.7).common(slab(540,1136,58,1040,100,1009)).cut(slab(526,1122,51,1040,100,1009))
    for x in [710,1309]:
        for k in [-1,1]:edge=edge.cut(slab(94,132,24,1040,74,x,k*552))
    b=b.fuse(edge)
    # Seven conical retainer seats per side. Through holes continue as blind side stud sockets.
    rail=strip([V(711,y,z) for y,z in [(612.75,1055),(612.75,1061.25),(637.25,1061.25),(637.25,1055)]],586*X,1.5,1.9)
    for i in range(7):
        x=729+i*550/6
        rail=rail.cut(cyl(x,625,1057,2.2,9)).cut(Part.makeCone(3.5,2.2,1.3,V(x,625,1060.5)))
        for k in [-1,1]:a=a.cut(cyl(x,k*625,1059,1.8,8))
    # Retaining foot, hollow bulb and two glass wipes.
    points=[(615,1060.5),(635,1060.5),(635,1053),(641,1044),(638,1043),(631,1049),
            (621,1049),(611,1044),(610,1046),(615,1053)]
    seal=profile([V(712,y,z) for y,z in points],[.6,.6,3,1,.7,2,2,.8,.9,3],584*X)
    cavity=profile([V(710,y,z) for y,z in [(617,1058),(633,1058),(633,1054),(630,1051),(620,1051),(617,1054)]],1.8,588*X)
    seal=seal.cut(cavity)
    out=[('E10',a,100*Z,dark),('E11',b,-96*Z,alloy)]
    for k,hand in [(1,'R'),(-1,'L')]:
        for key,q,d,c in [('E12',rail,50,zinc),('E13',seal,110,rubber)]:
            out.append((key+hand,q if k>0 else q.mirror(O,Y),k*d*Y-55*Z,c))
    export('Roof',out,{'type':'Late removable roof','fasteners_per_rail':7,'rail_length':586,'liner':'GA application pending'})
if __name__=='__main__':build_top()
