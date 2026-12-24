"""Nested seat channels and tilt frame. See 808-00 and the repo rail image."""
from common import *
def runners():
    for s in ('L','R'):
        group='Seat runners'
        frame='P354-14' if s=='L' else 'P354-24'
        def emit(k,label,pn,q,c,d):companion(k,label,pn,q,c,d,group,s)
        # Match both pairs of existing hinge centers. The slope follows
        # the long, nearly planar contact region of the seat shell.
        def pitch(q):return angular(q,math.degrees(math.atan(.067)),V(995,0,27.5))
        for tag,y in [('Inner',220),('Outer',455)]:
            title=tag.lower()+' runner'
            pn='P353-61' if (y==220)==(s=='R') else 'P353-62'
            def fold(pts,x,length,t,r):
                return strip([V(x,y+v,z) for v,z in pts],length*X,t,r)
            # Formed lower U with returned lips. The upper shoe wraps both
            # lips without filling the channel. Relief holes in the bottom.
            rail=fold([(-17,47),(-17,53),(-11,53),(-11,28.5),(11,28.5),
                       (11,53),(17,53),(17,47)],545,445,1.9,2.25)
            rail=trim(rail,[cyl(x,y,24,3.45,12) for x in [552,582,961,981]]+
                      [cyl(618,y,22,7.6,12),cyl(909,y,22,7.6,12)])
            if tag=='Outer':
                rail=trim(rail,[box(610+i*16,y+8,38,7,6,6) for i in range(17)])
            # Free standing runner carriers have two pierced pads at the rear
            # tongue and front crossmember. Keep their neutral faces horizontal.
            rail=pitch(rail)
            if tag=='Outer':rail=rail.cut(cyl(571,420,69,4.25,74,Y))
            def shoe(a,b,h):
                return xz(y-10,[(a,h),(b,h),(b,28+.067*(995-b)),(a,28+.067*(995-a))],.6,20)
            rail=rail.multiFuse([shoe(546,591,49.85),shoe(954,986,21.12)])
            rail=trim(rail,[cyl(x,y,z,3.6,17) for x,z in [(552,47),(582,47),(960.5,19),(980.5,19)]])
            emit(tag+'Lower','Tilt frame '+title,frame,rail,'#5b6369',-86*Z)
            # Slider, return hems and crown. M6 clearance holes at each end.
            upper=fold([(-14,46.5),(-14,43.5),(-21,43.5),(-21,57),(-13,57),
                        (-13,68.4),(13,68.4),(13,57),(21,57),(21,43.5),(14,43.5),(14,46.5)],
                       598,416,1.6,2.1)
            bores=[(644,3.3),(673,3.3),(943,3.3),(972,3.3)]
            upper=trim(upper,[cyl(x,y,63,r,12) for x,r in bores]+
                       [slab(27,9,4.4,63,10,x,y) for x in [725,816,891]])
            emit(tag+'Slider','Upper seat rail, '+title,pn,pitch(upper),'#879399',87*Z)
        for index,a in enumerate([620,905],1):
            bridge=strip([V(x,232,z) for x,z in [(a-15,32),(a-15,40.5),(a+15,40.5),(a+15,32)]],
                         211*Y,1.7,3)
            bridge=trim(bridge,[slab(16,50,7.7,38,10,a,y) for y in (285,390)])
            emit('SeatTie'+str(index),'Seat frame transverse tie '+str(index),frame,pitch(bridge),dark,-61*Z)
        # Articulated height sector attached at the front crossmember.
        lock=xz(482,[(506,27),(538,27),(558,57),(548,96),(524,110),(505,88)],
                  [5,4,7,9,10,8],4)
        lock=trim(lock,[cyl(x,480,z,4,9,Y) for x,z in [(518,39),(537,62)]])
        for j in range(4):
            lock=lock.cut(card(480,506+3*j,55+11*j,17+4*j,6,2.8,10))
        emit('HeightSector','Notched seat height sector','P354-35',moved(lock,-15*X),steel,72*Y)
        # Release rod and curved operating arm, ending ahead of the cushion.
        rod1=cyl(571,427,79,4,75,Y)
        handle=xz(495,[(448,79),(476,78),(503,66),(551,80),(576,73),(580,84),
                    (551,92),(503,78),(478,89),(448,89)],[1,7,10,9,4,4,8,9,8,1],5)
        emit('SeatLatch','Seat adjuster actuating shaft','P355-46' if s=='L' else 'P355-51',
             moved(rod1.fuse(handle),-10*Z),alloy,103*Y)
        grip=roll(card(487,429,84,64,25,10,21),4,1,487).cut(box(445,494,77,25,7,14))
        emit('SeatGrip','Seat adjuster grip','P355-56',moved(grip,-10*Z),welt,-92*X)
