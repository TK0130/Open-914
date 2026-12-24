"""Replacement for the two existing window cranks and their rosettes."""
from common import *
def winders():
    # Radial coordinates measured from the installed G27 spindle.
    for side,angle in [('L',9),('R',55)]:
        root=V(313,0,485)
        def locate(q):return moved(spun(q,Y,-angle),root)
        arm=xz(634,[(-87,-9),(-38,-7),(-14,-11),(0,-14),(0,14),(-14,11),(-38,7),(-87,9)],
               [5,14,12,6,6,12,14,5],13)
        arm=roll(roll(arm,4,1,634),3,1,647)
        arm=arm.fuse(cyl(0,633,0,15,26,Y)).fuse(cyl(-84,633,0,10,16,Y))
        arm=arm.cut(cyl(0,629,0,3,40,Y)).cut(cyl(0,629,0,10,9,Y))
        arm=arm.cut(cyl(-84,625,0,3.1,32,Y))
        companion('G33','Tapered window crank','P329-19',locate(arm.removeSplitter()),welt,-92*Y,'Glass and seals',side)
        disk=lathe([(8,660),(16,660),(21,661.2),(23,664),(23,665.8),(11,665.8),(8,664)],
                   [0,4,2,1,.5,2,.6])
        companion('G34','Black crank rosette','P329-23',locate(spun(disk,X,-90)),pad,-42*Y,'Glass and seals',side)
        knob=lathe([(0,609),(9,609),(12.5,611),(12.5,625),(9,630),(8,632),(3,632),
                  (3,646),(0,646)],[0,3,3,3,2,1,.6,.5,0])
        grip=moved(spun(knob,X,-90),-84*X)
        companion('WinderKnob','Window crank spinner and pin','P329-19',locate(grip),pad,-135*Y,'Door furniture',side)
        fast=lathe([(0,633.2),(5,633.2),(5,635),(2.45,638),(2.45,643),(0,643)])
        fast=fast.cut(box(-4,-.6,632,8,1.2,3)).cut(box(-.6,-4,632,1.2,8,3))
        companion('WinderScrew','Countersunk crank retaining screw','P329-21',
                  locate(spun(fast,X,-90)),alloy,-162*Y,'Door furniture',side)
