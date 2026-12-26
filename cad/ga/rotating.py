"""Forging, split bearings, piston group and 215 mm clutch interface."""
from common import *

def crankshaft(stations=stations):
    def crank(k,name,row,q,c,d):put(k,name,row,q,c,d,'GA crankshaft')
    # Four offset pins between three mains. The outermost journal carries
    # the fan end. Each web overlaps both adjacent journals axially.
    q=turn([(0,-180),(14,-180),(16,-178),(16,-166),(20,-164),(20,-134),
            (30,-132),(30,-104),(0,-104)]).cut(axle(-181,0,0,5,23))
    pieces=[axle(-17,0,0,30,34),turn([(0,104),(30,104),(30,139),(37,141),(37,163),(0,163)])]
    for x,s,key in stations:
        y=s*throw*(1 if x<0 else -1)
        pieces.append(axle(x-13,y,0,25,26))
    # Carry each cheek 1 mm onto the pin and 2 mm onto the main.
    journals=[(-132,-104,0),(-17,17,0),(104,139,0)]
    for x,s,key in stations:
        journals.append((x-13,x+13,s*throw*(1 if x<0 else -1)))
    journals.sort()
    for (_,a,y0),(b,_,y1) in zip(journals,journals[1:]):
        x0=a-(1 if y0 else 2)
        x1=b+(1 if y1 else 2)
        lo,hi=min(y0,y1),max(y0,y1)
        web=yz(x0,[(lo-29,-15),(lo-13,-31),(hi+11,-31),(hi+29,-14),
                   (hi+29,14),(hi+11,31),(lo-13,31),(lo-29,15)],12,x1-x0)
        pieces.append(roll(roll(web,1.5,0,x0),1.5,0,x1))
    q=joined(q,pieces)
    q=trim(q,[cyl(x,s*throw*(1 if x<0 else -1),-28,2.3,56) for x,s,k in stations]+
           [cyl(x,0,-31,2.1,62) for x in (-119,0,120)]+[axle(145,0,0,10,20)]+
           [axis_x(h,0,0,0) for h in radial_holes(26,6.1,147,18,5)])
    crank('Crank','71 mm crankshaft with drilled pins','P083-04',q,iron,-85*X)
    for i,xc,ri,ro,w,row in [(1,121,30,35,24,'P084-10'),(2,0,30,35,24,'P084-30'),
                             (3,-119,30,35,22,'P084-58'),(4,-154,20,25,15,'P085-15')]:
        a,b=xc-w/2,xc+w/2
        profile=[(ri+.06,a),(ri+.06,xc-1.8),(ri+1.2,xc-1.5),(ri+1.2,xc+1.5),(ri+.06,xc+1.8),(ri+.06,b)]
        profile+=([(39,b),(39,b-2),(ro,b-2),(ro,a+2),(39,a+2),(39,a)] if i==1 else [(ro,b),(ro,a)])
        shell=turn(profile).cut(cyl(xc,0,-42,2.4,84))
        for n,bearing in enumerate(halves(shell,Y) if i==2 else [shell]):
            crank('Main'+str(i)+('AB'[n] if i==2 else ''),'Main bearing '+str(i)+(' AB'[n+1] if i==2 else ''),row,bearing,bright,(75 if not n else -75)*Y)
    wheel=lathe([(11.06,163.1),(39,163.1),(43,166),(48,172),(85,173),(101,166),(138,166),
                 (142,168),(142,189),(140,190.92),(110,190.92),(109,187.05),(69,187.05),
                 (63,182),(42,182),(38,173),(11.06,173)])
    wheel=wheel.fuse(teeth(130,143,148,176,11).cut(cyl(0,0,175,141,14)))
    wheel=trim(wheel,radial_holes(26,6.2,162,12,5)+radial_holes(121,4.1,171,21,6)+
               radial_holes(121,3.85,174,18,3,15))
    crank('Flywheel','215 mm flywheel and 130 tooth starter rim','P083-30',axis_x(wheel,0,0,0),gun,155*X)
    crank('Pilot','Input shaft needle bearing envelope','P083-56',turn([(6.08,172.1),(10.98,172.1),(10.98,186.1),(6.08,186.1)],.25),bright,238*X)
    crank('LockPlate','Flywheel bolt retaining washer','P083-31',axis_x(trim(ring(36,13,173.02,1.2),radial_holes(26,6.3,172,4,5)),0,0,0),turned,188*X)
    bolt=joined(hexagon(17,174.25,6),[cyl(0,0,149.25,6,25.1)])
    for i in range(5):
        crank('FlyBolt'+str(i+1),'M12 flywheel bolt '+str(i+1),'P083-49',axis_x(radial(moved(bolt,26*X),72*i),0,0,0),turned,214*X)

def pistons():
    # Rod in the XY plane. Local Y points from big end to pin.
    beam=yz(-8,[(-6,-14),(30,-14),(108,-10),(131,-13),(131,13),(108,10),(30,14),(-6,14)],2,16)
    for i in (-1,1):
        beam=beam.cut(yz(3 if i>0 else -10,[(32,-9),(115,-6),(115,6),(32,9)],5,7))
    body=joined(beam,[axle(-11.5,0,0,33.5,23),axle(-11.5,rod,0,17,23)]+
               [card(-15,0,z,20,11,3,31) for z in [-29,29]])
    body=trim(body,[axle(-15,0,0,27,30),axle(-15,rod,0,14,30)]+[bore(0,-27,z,3.4,55) for z in [-30,30]])
    shell=turn([(25.06,-11),(26.97,-11),(26.97,11),(25.06,11)])
    bush=turn([(12.04,-11.4),(13.97,-11.4),(13.97,11.4),(12.04,11.4)]).cut(cyl(0,0,-16,1.6,32))
    # Hollow skirt, three discrete lands, internal pin bosses and shallow bowl.
    blank=lathe([(41,-21),(46,-21),(46.92,-20),(46.92,17),(43,17),(43,21.15),(46.9,21.15),
                 (46.9,24),(43.6,24),(43.6,26.15),(46.9,26.15),(46.9,29),(43.6,29),
                 (43.6,30.9),(46.9,30.9),(46.9,34.5),(46.2,pin_height),(33,pin_height),
                 (30,33),(0,33),(0,27),(30,27),(37,24),(41,12)])
    boss=axle(14,0,0,17,32).common(cyl(0,0,-19,46.4,36))
    piston=joined(blank,[boss,spun(boss,Z,180)])
    piston=trim(piston,[axle(-50,0,0,12.05,100),axle(-50,0,-34,20,100)]+
                       [cyl(0,0,18.9,1.25,54,unit(V(cos(i*pi/4),sin(i*pi/4),0))) for i in range(8)])
    pin=turn([(8,-37),(11.5,-37),(12,-36.5),(12,36.5),(11.5,37),(8,37)],.2)
    for xc,s,k in stations:
        sign=1 if xc<0 else -1
        cy=throw*sign
        def place(a,y):
            return moved(a if s==1 else spun(a,Z,180),V(xc,y*s,0))
        def component(key,label,row,q,col,offset):
            put(key+k,label+' '+k,row,q,col,V(-55 if xc<0 else 55,s*offset,0),'GA piston group')
        component('Rod','131 mm connecting rod','P083-63',place(body,cy),iron,104)
        component('Bush','Little end bush','P084-09',place(bush,cy+rod),brass,104)
        for i,q in enumerate(halves(shell,Y)):
            component('Shell'+'AB'[i],'Big end half shell '+'AB'[i],'P085-37',place(q,cy),bright,65-i*55)
        component('Piston','Dished piston, 94 mm kit','P087-07',place(along(piston),cy+rod),bright,217)
        component('Pin','24 mm hollow piston pin','P087-28',place(pin,cy+rod),gun,168)
        for i,(a,w,r) in enumerate([(29.05,1.8,43.72),(24.05,2,43.72),(17.08,4,43.12)]):
            ring1=ring(46.98,r,a,w).cut(box(42,-.24,a-1,8,.48,w+2))
            if i==2:ring1=ring1.cut(ring(48,46,a+1.05,1.9))
            component('Ring'+str(i+1),['Top ring','Second ring','Oil control ring'][i],'P087-21',
                      place(along(radial(ring1,i*120)),cy+rod),oxide,305-i*29)
