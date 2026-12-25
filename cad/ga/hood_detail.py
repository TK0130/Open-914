"""Front lid fittings in the revised body trial. Drains retain the F07 frame."""
import hood_web
from assembly import check_fit
from bench import *
red='#ba4434'
gold='#b7a166'
gray='#899398'
def hinges(retrace=False):
    # Left hand E3G-118548, DSCN6060. Scale the two hood slots to the trial
    # 83 mm pitch. Coordinates in the arm side plane, in the R orientation.
    def side(pts,r,y=13,t=2.5):
        return profile([V(x,y,z) for x,z in pts],r,Y*t)
    edge=[(-62,-3),(69,-3),(78,-40),(88,-52),(102,-55),(114,-49),
          (139,-17),(143,-10),(154,-9),(161,-23),(182,-37),(196,-57),
          (194,-70),(167,-73),(122,-88),(93,-88),(69,-78),(51,-49),
          (38,-35),(-61,-17)]
    radii=[6,6,23,19,19,21,9,6,6,11,15,12,7,17,40,43,35,21,28,6]
    if retrace:
        # Opposite views DSCN6060 and E3G-118549. Retain both slot lands,
        # pin and spring eye. See hinge_trace.py for the two image scales.
        edge[2:7]=[(78,-42),(88,-58),(105,-65),(119,-59),(140,-24)]
        radii[2:7]=[26,21,19,18,11]
        edge[12:16]=[(194,-70),(167,-73),(122,-92),(93,-92)]
    arm=side(edge,radii)
    # Turn the cut edge towards the inside of the arm. Stop the rim where
    # the mounting flange and pivot boss take over.
    path=outline([V(x,13.15,z) for x,z in edge],radii)
    inner=path.makeOffset2D(-1.8)
    assert Part.Face(inner).Area<Part.Face(path).Area
    lip=Part.Face(path).cut(Part.Face(inner)).extrude(-4.5*Y)
    lip=lip.cut(box(-80,6,-10,156,12,20)).cut(cyl(148,6,-21,14,12,Y))
    arm=arm.fuse(lip)
    # Rounded turned flange around the mounting shelf and two adjusting slots.
    foot=strip([V(-57,y,z) for y,z in [(-11,-1.25),(14.25,-1.25),(14.25,-7)]],123*X,2.5,3.6)
    arm=arm.fuse(foot)
    arm=arm.cut(box(-21,-14,-5,44,6,7))
    for x in [-41.5,41.5]:
        arm=arm.cut(slab(13,8.5,4.2,-8,14,x,0))
    def bore(r,y,t):return cyl(148,y,-21,r,t,Y)
    arm=arm.fuse(bore(11,12,4)).cut(bore(5.15,8,16))
    # U-shaped raised stiffening land around the throat.
    rib=side([(50,-7),(62,-7),(73,-46),(87,-61),(103,-64),(120,-56),
              (145,-25),(152,-32),(125,-66),(105,-76),(81,-73),(63,-55)],
             [2,2,22,20,20,21,2,2,28,29,26,25],11,2.2)
    if retrace:
        rib=side([(50,-7),(62,-7),(73,-49),(87,-69),(105,-74),(122,-68),
                  (145,-30),(151,-36),(127,-76),(106,-84),(81,-79),(63,-56)],
                 [2,2,22,18,19,19,2,2,24,28,26,20],11,2.2)
    arm=arm.fuse(rib.cut(bore(11.1,9,8)))
    # Upright spring anchor on the rearward tail.
    tab=side([(164,-42),(181,-42),(184,-68),(162,-68)],[3,3,3,3],6,2.2)
    eye=moved(spun(slab(11,6.8,3.3,-9,16),X,90),V(173,8,-62))
    tab=tab.cut(eye)
    arm=arm.fuse(cyl(173,4,-50,5.4,10,Y)).fuse(cyl(173,2,-50,7,2,Y)).fuse(tab).removeSplitter()
    bracket=side([(138,-22),(142,-9),(160,-5),(176,-6),(194,0),(214,-3),
                  (218,-21),(193,-30),(167,-37),(146,-32)],
                 [6,6,8,5,7,7,8,8,9,7],16.5,3)
    bracket=bracket.fuse(bore(10,19,2)).cut(bore(5.1,12,15))
    for x,z in [(174,-24),(205,-12)]:
        bracket=bracket.cut(cyl(x,12,z,5.1,13,Y))
    screw=lathe([(0,6),(6.8,6),(8.1,7.1),(8.1,10.8),(8.8,11.1),
                 (8.8,11.9),(4.98,11.9),(4.98,21.1),(3.95,21.1),(3.95,26.2),(3.1,27),(0,27)])
    screw=screw.common(hexagon(14,4,7).fuse(cyl(0,0,11,12,20)))
    screw=moved(spun(screw,X,-90),V(148,0,-21))
    # Fit bolt rotates with the hinge axis. Its end is a thread envelope.
    for hand,n in [('R',1),('L',-1)]:
        def emit(k,title,row,q,c,offset):
            q=moved(spun(q,Y,-7.95),V(-349.5,616,599.2))
            add('Hinge'+k+hand,title+' '+hand,'P314-'+row,q if n==1 else q.mirror(O,Y),
                c,offset,'Front lid hinges')
        if retrace:
            q=moved(spun(arm,Y,-7.95),V(-349.5,616,599.2))
            add('TraceArm'+hand,'Front hood hinge, revised throat '+hand,
                'P314-05' if n==1 else 'P314-04',q if n==1 else q.mirror(O,Y),
                red,-68*Z,'Hinge profile trial')
            continue
        emit('Arm','Slotted swan-neck hinge arm','05' if n==1 else '04',arm,red,-118*Z)
        emit('Base','Body-side hinge plate','07' if n==1 else '06',bracket,red,n*48*Y-118*Z)
        emit('Pin','Hinge shoulder bolt','08',screw,gray,-n*52*Y-118*Z)

def latch():
    # Local XY is the nose mounting land. Two 6 mm screws at the retained
    # 62 mm trial pitch. The DOMORO marking is not modelled.
    def emit(k,title,q,col,d,row='20'):
        q=moved(spun(q,Y,-20.55),V(-1050,0,402.4))
        add('Hood'+k,title,'P314-'+row,q,col,d,'Front lid latch')
    pad=slab(36,116,7,-2,2)
    for n in [-1,1]:
        pad=pad.cut(cyl(0,n*31,-4,3.6,7))
        pad=pad.cut(slab(17,6,2.9,-4,7,0,n*49))
    emit('Doubler','Front lock reinforcing plate',pad,red,-88*Z,'03')
    plate=profile([V(x,y,-4.3) for x,y in [(-9,-43),(9,-43),(9,-18),(13,-13),(13,15),
                    (9,19),(9,43),(-9,43),(-9,15),(-12,12),(-12,-12),(-9,-15)]],
                   [3,3,2,2,2,2,3,3,1,1,1,1],2.3*Z)
    for n in [-1,1]:
        plate=plate.cut(slab(11,6.8,3.39,-6,8,0,31*n))
    # Returned striker cheeks with riveted crossbar, and the safety catch ears.
    for x in [-8.8,6.5]:
        cheek=profile([V(x,y,z) for y,z in [(-12,-4),(-28,-4),(-25,-30),
                         (-23,-35),(-16,-35),(-14,-31)]],[1,1,2,2.5,2.5,2],2.3*X)
        plate=plate.fuse(cheek)
    plate=plate.cut(cyl(-15,-19.5,-29.5,2.6,30,X))
    for y in [-4.2,13]:
        ear=profile([V(x,y,z) for x,z in [(-9,-4),(11,-4),(10,-13),(6,-18),(-4,-18),(-9,-14)]],
                     [1,1,2,3,2,1],2*Y)
        plate=plate.fuse(ear)
    plate=plate.cut(cyl(1,-8,-11.5,2.35,27,Y)).removeSplitter()
    emit('Catch','Upper latch plate and striker cheeks',plate,gold,-116*Z)
    rail=lathe([(0,-10),(2.55,-10),(3.4,-9.3),(3.4,-8.9),(2.5,-8.9),
               (2.5,8.9),(3.4,8.9),(3.4,9.5),(2.7,10),(0,10)])
    emit('Crosspin','Riveted striker crossbar',moved(spun(rail,Y,90),V(0,-19.5,-29.5)),gray,29*X-116*Z)
    lever=profile([V(10.9,y,z) for y,z in [(-1,-11),(12,-11),(12,-35),(9,-39),
                   (9,-49),(2,-49),(2,-39),(-1,-35)]],[1,1,2,2,1,1,2,2],1.8*X)
    for y in [-1,10.3]:
        flap=profile([V(x,y,z) for x,z in [(-4,-9),(12,-9),(12,-30),(8,-30),
                      (6,-18),(-4,-15)]],[2,1,1,1,1,2],1.7*Y)
        lever=lever.fuse(flap)
    lever=lever.fuse(box(5,2,-49.2,7.5,7,1.8))
    lever=lever.cut(cyl(1,-6,-11.5,2.35,24,Y)).removeSplitter()
    emit('Pawl','Secondary safety catch',lever,gold,31*X-144*Z)
    axle=cyl(1,-5,-11.5,2.2,21,Y).fuse(cyl(1,-6,-11.5,3.2,1.7,Y)).fuse(cyl(1,15.2,-11.5,3.2,1.5,Y))
    emit('Rivet','Safety catch pivot rivet',axle,gray,40*Y-128*Z)
    # Six-turn safety catch torsion coil seen between the two cheeks.
    path=Part.Wire(Part.makeHelix(1.25,7.5,3.6))
    e=path.Edges[0]
    ring=Part.Wire([Part.makeCircle(.52,e.valueAt(e.FirstParameter),e.tangentAt(e.FirstParameter))])
    coil=path.makePipeShell([ring],True,True)
    emit('Coil','Safety catch torsion coil, end legs omitted',
         moved(spun(coil,X,-90),V(1,1.7,-11.5)),gray,-33*Y-139*Z)
    # M6 x 15 as on the pre-1975 branch. Plain thread envelopes.
    for s,n in [('R',1),('L',-1)]:
        t=moved(hexagon(10,-10.7,4),31*n*Y).fuse(cyl(0,n*31,-6.7,3,15))
        emit('Screw'+s,'M6 x 15 upper lock bolt '+s,t,gold,-172*Z,'22')
        plain=lathe([(3.2,-5.1),(6.1,-5.1),(6.1,-4.3),(3.2,-4.3)],.13)
        emit('Flat'+s,'B6.4 latch washer '+s,moved(plain,31*n*Y),gray,-139*Z,'34')
        split=lathe([(3.1,-6.7),(5.9,-6.7),(5.9,-5.1),(3.1,-5.1)],.13).cut(box(0,-.42,-8,8,.84,4))
        emit('Lock'+s,'B6 spring ring, compressed '+s,moved(split,31*n*Y),gray,-151*Z,'28')

def drains():
    # PET 801-15/6. The two hole centres come from the saved F07 floor.
    tube=lathe([(4.1,-35),(4.7,-35),(4.9,-34.7),(4.9,0),
                (6.6,0),(6.6,.8),(5.3,.8),(4.1,-.2)],
               [0,0,0,.08,.12,.12,.45,.45])
    for s,n in [('R',1),('L',-1)]:
        for key,y,row in [('Inner',447,'30'),('Outer',593,'33')]:
            add('BucketDrain'+key+s,key+' bucket drain, suffix provisional '+s,
                'P297-'+row,moved(tube,V(-1094,n*y,172.2)),'#909da2',46*Z,'Headlamp drains')

def populate():
    hood_web.part()
    hinges()
    latch()
    drains()
if __name__=='__main__':
    populate()
    save_study('HoodDetail',.10,check_fit)
