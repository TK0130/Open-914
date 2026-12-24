"""Boxed wishbones, front retainers, longitudinal torsion bars and rear carrier."""
from axial import *
a=V(-858.945609,315.5,-17)
b=V(-397.629174,363,5)
d=unit(b-a)
span=(b-a).Length
def pivot(s):return orient(s,a,d,Y)
def lower():
    q=pivot(ring(12.8,21.5,-49,span+16))
    # Drawn hollow lateral beam and diagonal tube. Cut the torsion bore last.
    def beam(i):
        wires=[]
        for t,w,h in [(0,82,38),(.23,73,33),(.81,53,19),(.94,45,12)]:
            p=V(-499-24*t,351+(foot.y-351)*t,2+22*t)
            wires.append(outline([p+V(j*(w/2-i),0,k*(h/2-i)) for j,k in [(-1,-1),(-1,1),(1,1),(1,-1)]],4-i*.5))
        return Part.makeLoft(wires,True,True)
    q=q.fuse(beam(0).cut(beam(2.2)))
    bearer=upright(ring(20.35,35,-7,7))
    q=q.fuse(bearer)
    p0=a+d*65;p1=V(-526,503,15)
    q=q.fuse(bar(p0,p1,10.5).cut(bar(p0,p1,8.4)))
    # Paired pierced ears for the optional stabilizer drop link.
    for x in (-496,-474):
        tab=profile([V(x,y,z) for y,z in [(420,11),(427,43),(443,49),(457,36),(461,9)]],4,3*X)
        q=q.fuse(tab.cut(cyl(x-2,440,35,5.5,8,X)))
    q=q.cut(pivot(cyl(0,0,-52,12.8,span+73)))
    q=q.cut(upright(cyl(0,0,-30,26.4,23))).cut(upright(cyl(0,0,7,28,40)))
    q=q.cut(upright(cyl(0,0,-11,20.35,26)))
    return q.removeSplitter()
def carrier():
    # Main tubular crossmember and rack pedestals.
    q=bar(V(-416,-363,58),V(-416,363,58),19).cut(cyl(-416,-364,58,15.8,728,Y))
    for y in (-107,107):
        support=strip([V(x,y-15,z) for x,z in [(-429,62),(-429,78),(-354,78),(-354,58),(-410,58)]],30*Y,3.2,4)
        q=q.fuse(support.cut(cyl(-370,y,50,5.5,34)))
    sleeve=pivot(ring(26.5,31,span-42,span+21))
    stand=profile([V(x,348,z) for x,z in [(-434,23),(-430,82),(-417,125),(-379,125),(-374,31),(-390,17)]],5,30*Y)
    stand=stand.fuse(cyl(b.x,363,119,19,11)).cut(cyl(b.x,363,75,6.25,58))
    stand=stand.cut(box(-381,340,86,20,48,30))
    stand=stand.fuse(sleeve).cut(pivot(cyl(0,0,span-58,26.5,110)))
    return q.fuse(stand).fuse(stand.mirror(O,Y)).removeSplitter()
def bracket():
    plate=profile([V(a.x+x,a.y+y,17) for x,y in [(-78,0),(-3,-55),(16,-52),(20,52),(-3,55)]],8,4*Z)
    for x,y in [(0,38.5),(0,-38.5),(-62,0)]:plate=plate.cut(cyl(a.x+x,a.y+y,15,5.7,9))
    shell=pivot(ring(26.5,30,-33,13))
    return plate.fuse(shell.fuse(box(a.x-24,a.y-12,8,31,24,10))).cut(pivot(cyl(0,0,-45,26.5,72)))
if __name__=='__main__':
    axle('Wishbone',lower(),'Lower wishbone',('P223-40','P223-43'),iron,(0,0,-88))
    axle('ArmClamp',bracket(),'Front pivot bracket','P223-47',dark,(-65,0,-99))
    axle('CrossTube',carrier(),'Front axle carrier','P223-04',iron,(0,0,-187),False)
    p=[(0,-46),(10.85,-46),(11.6,-45),(11.6,-17),(9,-14),(8.95,span-12),
       (11.5,span-8),(11.5,span+35),(10.8,span+36),(0,span+36)]
    barstock=lathe(p,[0,0,.4,1.2,1.7,1.7,1.2,.45,0,0])
    axle('Torsion',pivot(barstock),'17.9 mm torsion bar',('P224-02','P224-04'),zinc,(-567,0,0))
    lever=profile([V(x,y,span+22) for x,y in [(-19,-16),(10,-20),(49,-11),(49,10),(12,17),(-18,18)]],7,13*Z)
    lever=lever.cut(cyl(0,0,span+21,11.7,16)).cut(cyl(38,0,span+21,5.3,17))
    axle('Adjust',pivot(lever),'Torsion bar adjuster','P224-07',dark,(83,0,-97))
    for k,lo,hi,shift in [('Front',-33,13,-153),('Rear',span-42,span+16,172)]:
        bush=lathe([(21.6,lo),(25,lo),(26.4,lo+1.5),(26.4,hi-1.5),(25,hi),(21.6,hi)],.45)
        axle(k+'PivotBush',pivot(bush),k+' rubber wishbone bushing',('P223-40','P223-43'),rubber,(shift,0,-108))
    finish('arms')
