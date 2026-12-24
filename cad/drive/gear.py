"""Side-shift magnesium transaxle study. Origin at the differential axis."""
from layout import *
# Cross sections normal to X, from the engine face toward the rear.
def section(x,w,h,r,z):
    return moved(spun(rect(w,h,r,0),V(1,1,1),120),V(x,0,z))
def body(rows):
    return Part.makeLoft([section(*row) for row in rows],True,True)
tailfix=[(-49,130),(49,130),(82,71),(82,-27),(43,-90),(-43,-90),(-82,-27),(-82,71)]
def rear_cover(additions):
    thru=[axle(230,u,v,4.4,170) for u,v in tailfix]
    tail=body([(275.75,185,263,69,21),(284,185,263,69,21),(289,162,234,62,19),
               (335,155,212,60,13),(370,128,167,55,10),(384,98,129,44,5)])
    for u,v in tailfix:additions.append(axle(276,u,v,10.5,26))
    tail=joined(tail,additions+[axle(356,0,16,34,38),axle(333,32,-48,18,47)])
    tail=trim(tail,thru+[body([(270,148,212,58,18),(327,139,194,53,13),
                    (361,112,143,49,8),(374,74,96,35,6)])])
    return tail
def gearbox():
    def put(k,n,row,q,c,d):drivetrain(k,n,row,q,c,d)
    # Radiused bell with an open pilot recess, cast mouth, starter boss and webs.
    bell=axis_x(lathe([(0,-196),(165,-196),(165,-181),(157,-180),
        (146,-157),(129,-128),(121,-98),(0,-98)],[0,1,1.8,2,13,11,1,0]),0,0,66)
    mouth=axis_x(lathe([(0,-210),(154,-210),(154,-189),(149,-189),(140,-159),
        (118,-116),(111,-106),(0,-106)],[0,0,.4,.8,6,3,2,0]),0,0,66)
    case=body([(-103,155,240,64,23),(-50,155,240,64,23),(65,153,236,63,22),
               (130,147,221,60,21),(224,157,230,66,21),(238,157,230,66,21)])
    cavity=body([(-95,137,215,56,20),(63,138,221,57,22),(130,132,206,55,21),
                 (223,141,213,59,21),(242,141,213,59,21)])
    ribs=[bell,axle(-196,-132,157,40,56)]
    # Transverse webs around the gear cluster. The end flange receives the studs.
    for x,w,h in [(106,171,251),(158,170,249),(190,176,255),(220,181,259),(230,185,263)]:
        ribs.append(panel(x,0,21,w,h,69,8 if x==230 else 5.3))
    ribs.extend([box(-150,-4,119,386,8,39),box(-133,-5,-109,368,10,31)])
    for s in [-1,1]:
        ribs.append(box(-112,48*s-3.2,85,345,6.4,44))
        for z in (9,67,-41):ribs.append(box(74,70*s-10,z,159,20,5))
    for a in range(0,360,45):
        web=xz(-3,[(-182,205),(-182,226),(-161,208),(-107,184),(-101,176),(-101,161)],1,6)
        ribs.append(spun(web,X,a,V(0,0,66)))
    # Side cover on the crown-wheel side. Opposite seal sits in a cast boss.
    ribs.extend([cyl(0,-84,0,107,30,Y),cyl(0,56,0,87,26,Y),cyl(0,74,0,42,24,Y)])
    fix=[]
    for i in range(10):
        a=(i*36+18)*pi/180
        u,v=97*cos(a),97*sin(a)
        fix.append((u,v))
        ribs.append(cyl(u,-84,v,11,42,Y))
    for u,v in tailfix:ribs.append(axle(205,u,v,10.4,33))
    # Drill the casting after intersecting webs are united.
    case=joined(case,ribs)
    case=case.cut(cavity).cut(mouth).cut(cyl(0,-131,0,109.3,46.95,Y))
    case=trim(case,[cyl(167,-155,-45,28.3,103,Y),axle(-202,-132,157,31,69),axle(-217,0,66,23,149),
            cyl(0,-120,0,87,182,Y),cyl(0,51,0,34.1,62,Y)]
            +[axle(-202,154*cos(a*pi/180),66+154*sin(a*pi/180),5.6,46) for a in [34,144,220,320]]
            +[cyl(u,-90,v,4.15,28,Y) for u,v in fix]
            +[axle(201,u,v,4.4,44) for u,v in tailfix])
    put('GearCase','Side shift transaxle case and clutch bell','P180-36',case,cast,-105*X)
    # Detachable side cover, stepped seal land and radial reinforcing webs.
    cover=ring(107,34.1,84.25,5.8)
    cover=joined(cover,[ring(42,34.1,86,12),ring(78,72,86,9.6)]+
                 orbit(box(40,-2.2,88,55,4.4,8),[18+i*36 for i in range(10)])+
                 [cyl(u,v,84.25,10,11) for u,v in fix])
    cover=trim(cover,[cyl(u,v,82,4.32,20) for u,v in fix])
    put('DiffCover','Ribbed differential side cover','P182-08',spun(cover,X,90),cast,-155*Y)
    for i,(u,v) in enumerate(fix):
        pin=cyl(0,0,67,3.98,36)
        pin=pin.fuse(hexagon(13,96.55,6.25)).fuse(cyl(0,0,96.35,7.7,1.1))
        put('DiffFastener'+str(i+1),'Side cover stud and nut '+str(i+1),'P182-18',
            moved(spun(pin,X,90),V(u,0,v)),gold,-221*Y)
    # Two stepped bearing seats in the intermediate plate.
    rim=panel(238.2,0,21,185,263,69,37.3)
    shaft_bores=[axle(230,0,66,27,55),axle(230,0,0,38,55)]
    thru=[axle(230,u,v,4.4,170) for u,v in tailfix]
    rim=trim(rim,thru+shaft_bores+[axle(230,0,66,30,18),axle(230,0,0,40,17)]+
             [axle(230,u,z,8,61) for u,z in [(-49,-22),(-55,5),(-52,32)]])
    put('GearPlate','Intermediate bearing carrier','P181-36',rim,turned,105*X)
    additions=[]
    for s in [-1,1]:
        # Hollow forked mounting ears, with an open-ended bolt slot on each pad.
        arm=yz(310,[(s*52,81),(s*99,79),(s*195,105),(s*212,102),
                    (s*212,79),(s*179,64),(s*101,13),(s*62,-30)],5,56)
        arm=arm.cut(yz(318,[(s*85,65),(s*123,70),(s*170,82),(s*167,68),(s*85,15)],5,54))
        arm=arm.cut(cyl(338,s*191,51,9,73)).cut(box(329,191 if s>0 else -226,51,18,35,73))
        additions.append(arm)
    tail=rear_cover(additions)
    put('TailCase','Rear cover with forked transmission supports','P184-07',tail,cast,217*X)
    # External side-shift console on the left, with projecting selector ball.
    cup=card(-151,167,-45,109,116,44,52).cut(card(-153,167,-45,98,105,39,45))
    boss=cyl(167,-112,-45,28,51,Y)
    cup=joined(cup,[boss,card(-105,167,-45,97,109,36,14)])
    cup=trim(cup,[cyl(167,-165,-45,12.15,130,Y)]+
             [cyl(x,-162,z,4.35,120,Y) for x,z in [(137,-20),(197,-20),(167,-80)]])
    cup=cup.cut(case).removeSplitter()
    put('ShiftConsole','Recessed side shift bearing bracket','P194-30',cup,cast,-98*Y)
    lever=cyl(167,-137,-45,7.45,68,Y).fuse(cyl(167,-138,-45,13.6,15,Y))
    lever=lever.fuse(cyl(167,-131,-45,6.8,36)).fuse(Part.makeSphere(9,V(167,-131,-9)))
    put('ShiftBall','Exterior shift finger and ball','P194-40',lever,turned,-169*Y)
    seal=moved(spun(ring(12,7.5,99,7),X,90),V(167,0,-45))
    put('ConsoleSeal','Side shift seal 15 x 24 x 7','P194-32',seal,rubber,-139*Y)


    # 305-00 open carrier. Z in this section maps to vehicle Y.
    barrel=lathe([(16.35,-73),(22,-73),(22,-48),(33,-39),(44,-34),
             (68,-34),(68,-25),(44,-25),(44,15),(39,29),(22,42),(22,73),
             (16.35,73),(16.35,33),(21,31),(32,21),(35,12),(35,-13),
             (30,-23),(19,-30),(16.35,-32)],
             [.4,.6,2,2,2,.7,.7,1,3,3,2,.5,.35,.75,1,1,3,3,2,1,.75])
    barrel=trim(barrel,orbit(cyl(56,0,-38,6.2,20),range(15,360,30))+
                [axle(-60,0,0,8.15,120),card(-60,0,0,47,37,14,120)])
    put('DiffCarrier','Open differential carrier with twelve ring gear holes','P197-08',
        spun(barrel,X,-90),iron,80*Y)
    cross=lathe([(0,-43.9),(7.25,-43.9),(8,-43.15),(8,43.15),(7.25,43.9),(0,43.9)])
    cross=cross.cut(axle(-11,0,31,2.5,22))
    put('DiffCrossPin','Differential cross pin','P197-20',spun(cross,Y,90),turned,95*X+80*Y)
