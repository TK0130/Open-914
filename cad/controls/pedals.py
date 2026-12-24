"""Floor-hinged 914 controls and foot boards, PET 702-00 and 807-00."""
from common import *

def pedals():
    def item(k,label,row,q,c,d,group='Pedal cluster'):
        add(k,label,row,q,c,d,group)
    # Footboard coordinates. Local X is the face normal and Z follows the rake.
    def rake(q):return moved(spun(q,Y,-24),V(24,0,9))
    def board(k,label,row,q,c,d):
        item(k,label,row,rake(q),c,d,'Footboards')
    pedal_y=[-410,-277]
    plank=yz(0,[(-530,4),(-530,110),(-423,268),(-135,268),(-109,224),(-111,4)],
             [20,68,36,26,24,13],9)
    slots=[panel(-10,y,171,35,124,14,38) for y in pedal_y]
    fix=[(-482,51),(-151,242),(-168,29)]
    holes=[axle(-8,y,z,3.4,32) for y,z in fix]
    plank=trim(plank,slots+holes+[panel(-10,-173,4,95,36,4,35),panel(-10,-173,136,32,32,15,38)])
    for y,z in fix:
        plank=plank.cut(Part.makeCone(3.4,7,3.6,V(5.5,y,z),X))
    board('ToeBoard','Driver pedal board with countersinks and arm slots','P339-11',plank,'#393637',80*X)
    for i,y in enumerate(pedal_y):
        collar=panel(-1.6,y,171,41,130,17,12.4).cut(panel(-4,y,171,29,118,12,18))
        collar=collar.cut(panel(-.1,y,171,48,138,19,9.2).cut(panel(-1,y,171,34.5,123.5,14,12)))
        board('PedalEdge'+str(i+1),'Rubber pedal slot edge '+str(i+1),'P339-11',collar,welt,118*X)
    stop=panel(9.25,-444,180,20,56,5,13)
    stop=trim(stop,[panel(8,-444,h,6,13,2.8,19) for h in (167,193)])
    board('ClutchStop','Slotted clutch pedal travel stop','P339-12',roll(stop,1.5,0,22.25),liner,116*X)
    # Passenger support is a shaped heel block. No mirrored driver pedal slots.
    passenger=yz(-22,[(120,12),(511,12),(518,104),(409,232),(145,232),(114,214)],
                 [13,18,45,35,25,20],39)
    passenger=roll(passenger,11,0,17)
    # Shallow backing relief leaves full-height ribs between the pockets.
    for y in (177,270,363,447):
        passenger=passenger.cut(panel(-26,y,116 if y<430 else 83,68,180 if y<430 else 111,23,25))
    board('FootBlock','Passenger foot support insert','P339-43',passenger,'#484647',85*X)
    # Stamped pedal cradle with side upstands, cross-shaft bearings and pilots.
    hub=rake(Part.Vertex(V(-94,0,94))).Point
    x,z=hub.x,hub.z
    base=strip([V(a,-386,b) for a,b in [(-165,32),(-165,8.5),(-61,8.5),(-61,21)]],234*Y,2.5,4.8)
    for y in [-372,-238]:
        web=xz(y,[(-157,8.1),(-128,67),(-77,67),(-65,8)],[2,14,15,2],3)
        base=base.fuse(web).fuse(pipe(V(x,y-6,z),V(x,y+9,z),17,12))
        base=base.cut(cyl(x,y-9,z,12,21,Y))
    for y in [-194,-356]:
        base=base.cut(cyl(-151,y,0,3.8,18))
    item('PedalCradle','Bent bearing bracket with two bored webs','P282-24',base.removeSplitter(),steel,-105*Z)
    item('PedalShaft','Clutch cross shaft','P282-54',cyl(x,-437,z,8,226,Y),alloy,-124*Y)
    for i,y in enumerate([-378,-244]):
        b=pipe(V(x,y-.1,z),V(x,y+15.15,z),11.85,8.18)
        item('CradleBush'+str(i+1),'Outer cross-shaft bushing '+str(i+1),'P282-53',b,zinc,(-1 if i==0 else 1)*80*Y)
    for key,y,row in [('Clutch',-410,'P282-56'),('Brake',-277,'P283-03')]:
        sleeve=pipe(V(x,y-18,z),V(x,y+18,z),15,10.9 if key=='Brake' else 8.15)
        if key=='Brake':
            item('BrakeSleeve','Brake pedal bushing','P283-04',pipe(V(x,y-17.9,z),V(x,y+17.9,z),10.72,8.15),zinc,88*Y)
        # Arms pass through the board independently. Keep the threaded
        # clutch height adjustment as two removable pieces.
        arm=strip([V(u,y-6,v) for u,v in [(-88,103),(-77,141),(-44,153),(32,167),(52,191),(51,222)]],12*Y,10,14)
        arm=rake(arm).fuse(sleeve).cut(cyl(x,y-20,z,10.9 if key=="Brake" else 8.15,40,Y))
        plate=panel(54,y,223,54,74,9,4)
        if key=='Clutch':
            shoe=plate.fuse(panel(46,y,223,18,14,4,9))
            arm=arm.cut(rake(panel(44,y,223,21,15,4.5,17))).cut(rake(panel(53.85,y,223,56,76,9,8)))
            item('ClutchHead','Upper clutch pedal and adjustable shoe','P282-61',rake(shoe),steel,96*X)
        else:arm=arm.fuse(rake(plate))
        item(key+'Arm',key+' pedal arm and pivot boss',row,arm.removeSplitter(),dark,72*X)
        # A wraparound rubber lip, recessed center and opposing diagonal tread.
        pad1=roll(panel(51,y,223,63,83,12,14),3,0,65)
        pad1=pad1.cut(panel(46,y,223,55,75,9.5,12.35)).cut(panel(43,y,202,24,69,6,15))
        for a in [-1,1]:
            for i in range(-2,3):
                groove=panel(63.7,y+14*a,223+10.5*i,30,3,1.45,4)
                pad1=pad1.cut(spun(groove,X,39*a,V(0,y+14*a,223+10.5*i)))
        pad1=pad1.cut(axle(63.2,y,223,10.5,4))
        item(key+'Pad','Chevron tread sleeve for '+key.lower(),'P283-02',rake(pad1),pad,135*X)
    # Long floor-hinged accelerator with a flared two-hole metal foot.
    gas=panel(25,-173,118,51,211,8,12)
    gas=roll(gas,3,0,37)
    for y in range(-193,-151,5):gas=gas.cut(panel(34.7,y,120,2.7,192,1.3,5))
    gas=gas.fuse(cyl(30,-197,16,8,48,Y)).cut(cyl(30,-204,16,3.3,64,Y))
    gas=gas.fuse(axle(15,-173,136,10,12)).cut(axle(11,-173,136,5.9,10))
    item('GasPedal','Accelerator with longitudinal tread and hinge eye','P281-05',rake(gas),pad,114*X)
    pivot=rake(Part.Vertex(V(30,-173,16))).Point
    shoe=slab(44,83,6,7.1,3,pivot.x,-173)
    for y in [-202,-147]:
        shoe=shoe.fuse(xz(y,[(pivot.x-20,9),(pivot.x-10,pivot.z+10),(pivot.x+10,pivot.z+10),
                             (pivot.x+20,9)],[2,8,8,2],3.4))
        shoe=shoe.cut(cyl(pivot.x+12,y-6 if y<-180 else y+9,5,3.3,9))
    shoe=shoe.cut(cyl(pivot.x,-212,pivot.z,3.25,76,Y))
    item('GasFoot','Accelerator pivot support','P281-05',shoe,alloy,-68*Z)
    item('GasPin','Accelerator hinge spindle','P281-05',cyl(pivot.x,-205,pivot.z,3,65,Y),zinc,80*Y)
    item('ThrottleLink','Accelerator push rod','P281-32',rake(axle(-79,-173,136,4.2,99)),zinc,-90*X)
