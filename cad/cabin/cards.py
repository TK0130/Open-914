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
        # 411 837 071 / 072. The upper handle and lower lock share a
        # vertical pivot at the forward end. The exposed pads are fluted.
        bowl=card(654,323,341,100,70,14,11.8).fuse(card(665,323,341,83,55,9,14))
        bowl=roll(bowl,4.5,1,654)
        def pocket(y,w,h,r):
            return outline([V(323+x*w/2,y,341+z*h/2) for x,z in
                            [(-1,-1),(1,-1),(1,1),(-1,1)]],r)
        well=Part.makeLoft([pocket(652,89,56,10),pocket(662,79,48,8),
                            pocket(676,74,44,6)],True,True)
        bowl=bowl.cut(well).cut(cyl(295,668,314.5,2.6,53))
        item('ReleaseCup','Tapered inner door release escutcheon',bowl,welt,180,rel)
        # Chromed return and curved finger blade. The thin witness line
        # under the upper ribbed pad separates it from the lock paddle.
        for top in (True,False):
            z=342 if top else 324
            bearing=cyl(295,668,z,5.7,16)
            elbow=profile([V(x,y,z) for x,y in [(290,670),(290,653),(296,649),
                          (325,649),(325,655),(300,655),(300,670)]],
                          [2,3,4,1.4,1.3,2,2],16*Z)
            arm=bearing.fuse(elbow)
            if top:
                blade=profile([V(x,y,z) for x,y in [(319,649.7),(334,646),(351,642),
                    (365,642),(368,646),(366,650),(355,650),(328,654),(319,654)]],
                    [1.1,8,10,5,4,3,7,8,1],16*Z)
                blade=roll(roll(blade,1.65,2,z+16),1.65,2,z)
                arm=arm.fuse(blade)
            arm=arm.cut(cyl(295,668,z-1,2.45,19))
            # Half-round ribs roll off the free face into the transition.
            arm=arm.multiFuse([cyl(295.6,649,z+1.55+2.14*i,.86,27.5,X)
                              for i in range(7)]).removeSplitter()
            item('ReleaseLever' if top else 'ReleaseLock',
                 'Chrome inside door release' if top else 'Fluted lower lock paddle',
                 arm,'#c8c8c5' if top else '#a9adab',222 if top else 204,rel)
        item('ReleasePivot','Door release pivot pin',cyl(295,668,315,2.3,52),satin,235,rel)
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
            # Rounded arm cap. The handle sweeps out from the upper
            # mounting foot, then blends into the sloping horizontal pad.
            arm=xz(603,[(489,378),(927,325),(935,294),(501,346)],[12,14,9,9],63)
            arm=roll(roll(arm,11,1,603),3,1,666)
            def section(x,y,z,w,h,angle):
                a=math.radians(angle)
                dx=V(cos(a),0,-sin(a))
                tangent=V(sin(a),0,cos(a))
                bank=math.radians(max(0,min(62,(z-480)*1.09)))
                dy=Y*cos(bank)-tangent*sin(bank)
                return outline([V(x,y,z)+dx*(w*u/2)+dy*(h*v/2)
                               for u,v in [(-1,-1),(1,-1),(1,1),(-1,1)]],min(w,h)*.42)
            rows=[(523,628,354,35,33,-24),(510,619,373,32,32,-23),
                  (498,614,398,29,29,-17),(483,611,454,26,27,-12),
                  (475,615,498,27,28,-8),(471,627,522,29,27,-5),
                  (469,654,541,33,26,-3)]
            pull=Part.makeLoft([section(*r) for r in rows],True,False,False,3)
            mount=roll(card(644,469,545,49,58,13,22),8,1,644)
            grip=arm.fuse(pull).fuse(mount).removeSplitter()
            item('DoorPull','Contoured passenger grab handle and arm pad',grip,pad,268,'P343-24')
