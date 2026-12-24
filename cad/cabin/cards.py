"""807-05, cards, armrests and bins. See also 804-00 for release handles."""
from core import *

def cards():
    for side,sign in [('L',-1),('R',1)]:
        left=side=='L'
        row='P342-15' if left else 'P342-31'
        rel='P324-43' if left else 'P324-44'
        def item(key,name,shape,col,off,pn=row):
            add(key+side,name+' '+side,pn,shape.mirror(O,Y) if left else shape,col,
                V(0,sign*off,0),'Door furniture')
        # Recesses land behind the crank escutcheon and the release flange.
        outline_pts=[(137,192),(1053,192),(1096,361),(1107,591),(161,591),(137,500)]
        radii=[56,52,205,20,23,124]
        def blank(y,t):
            return xz(y,outline_pts,radii,t)
        holes=[cyl(313,656,485,12,32,Y),card(656,323,341,85,57,10,34)]
        # Backside clip pilots. Kept under the unbroken face covering.
        pilots=[(190,237),(364,213),(554,213),(775,213),(984,213),(1060,361),
                (1079,522),(164,399),(198,550)]
        fixings=[(503,395),(725,395),(932,395)] if left else [(469,551),(518,360),(899,299)]
        backing=trim(blank(673,3.2),holes+[cyl(x,670,z,4.4,10,Y) for x,z in pilots+fixings])
        item('DoorBoard','Pierced door card backing',backing,'#927352',82)
        cover=roll(blank(666.35,6.55),2.8,1,666.35)
        item('DoorSkin','Padded vinyl field',trim(cover,holes+[cyl(x,663,z,3.5,13,Y) for x,z in fixings]),vinyl,145)
        # Wrapped upper bolster and the return above the door pressing.
        cap=yz(163,[(667,591.3),(680,591.3),(680,636),(713,636),(713,646),
                    (680,648),(661,639),(658,611)],[3,3,4,2,4,24,17,18],937)
        cap=roll(roll(cap,3.5,0,163),3.5,0,1100)
        item('DoorRail','Rolled waist pad with top return',cap,pad,114)
        # Recessed release. A drawn cup with a stepped rim, an operating
        # paddle with a folded lip and a separate pivot-end lock tab.
        bowl=card(657,323,341,99,71,13,8.8).fuse(card(665,323,341,83,55,9,14))
        bowl=roll(bowl,2.6,1,657).cut(card(653,323,341,77,49,7,23))
        item('ReleaseCup','Recess for inside release',bowl,welt,180,rel)
        paddle=profile([V(x,y,328) for x,y in [(293,663),(295,659),(337,661),
                 (337,666),(300,666),(300,674),(293,674)]],[2,2,2,2,2,1,1],26*Z)
        item('ReleaseLever','Folded interior release paddle',roll(paddle,1.2,2,354),satin,216,rel)
        item('ReleaseLock','Inside lock tab',roll(card(662,348,341,13,36,3,13),2,1,662),liner,212,rel)
        if left:
            # Tapered pocket with an open top and continuous side and bottom walls.
            def binform(y,t,i):
                return xz(y,[(438+i,404),(995-i,404),(954-i,224+i),(490+i,224+i)],
                          [5,5,31-i,35-i],t)
            q=roll(binform(610,56,0),10,1,610).cut(roll(binform(614,48,4),6,1,614))
            item('MapBin','Tapered storage box',q,'#383638',227,'P342-51')
            ring=slab(565,60,9,404.2,6,716,636).cut(slab(547,48,6,403,10,716,637))
            item('MapRim','Frame around storage box',ring,welt,247,'P342-56')
            lid=slab(573,67,13,410.5,42,716,632)
            lid=roll(roll(lid,10,2,452.5),4,2,410.5)
            item('MapLid','Padded storage box lid',lid,pad,275,'P342-63')
        else:
            pts=[(500,346),(931,294),(919,227),(562,227)]
            box1=xz(612,pts,[9,18,24,35],54)
            core=xz(616,[(505,351),(928,300),(915,231),(566,231)],[5,12,20,31],46)
            q=roll(box1,9,1,612).cut(roll(core,5,1,616))
            item('PassengerBin','Sloping lower pocket',q,pad,215,'P343-20')
            # Swept pull rises from the raked arm pad to the upper door.
            arm=xz(604,[(489,378),(927,325),(935,294),(501,346)],[12,14,9,9],62)
            arm=roll(arm,7,1,604)
            pull=strip([V(455,y,z) for y,z in [(660,554),(608,526),(598,496),(615,402),(634,361)]],
                       34*X,22,27)
            pull=spun(pull,Y,-10,V(471,630,554))
            mount=card(645,471,552,47,51,10,21)
            grip=arm.fuse(pull).fuse(mount).removeSplitter()
            item('DoorPull','Passenger pull and arm pad',grip,pad,268,'P343-24')
