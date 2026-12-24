"""US side shift, PET 701-05. Keep the factory tunnel removable covers."""
from common import *
def shift():
    group='Gearshift'
    def sub(key,label,row,shape,col,d):
        add(key,label,row,shape,col,d,group)
    x,y=301,-18
    # The original study has four pilot holes. Item 20 specifies three M8s.
    fix=[(222,-47),(222,14),(381,y)]
    from fit_center import read
    tunnel=read('Cabin')['C03']
    for a,b in [(222,-47),(222,16),(381,-47),(381,16)]:
        tunnel=tunnel.fuse(cyl(a,b,86,4,1.2))
    tunnel=tunnel.removeSplitter()
    # Recessed reinforcement doubler under the opening, with three deep bosses.
    ring=slab(188,93,21,83.9,2,301,-16).cut(slab(121,77,28,82,7,301,-18))
    for i,(a,b) in enumerate(fix,1):
        tunnel=tunnel.cut(cyl(a,b,78,4.4,14))
        ring=ring.fuse(cyl(a,b,74.5,8,10)).cut(cyl(a,b,73,4.08,15))
        q=moved(hexagon(13,91.1,5.3),V(a,b,0))
        q=roll(q,.65,2,96.4).fuse(cyl(a,b,76.1,3.9,15.1))
        sub('ShiftScrew'+str(i),'M8 x 15 gearshift flange screw '+str(i),'P274-40',q,zinc,115*Z)
        washer=cyl(a,b,89.95,8.1,1.1).cut(cyl(a,b,89,4.2,4))
        sub('ShiftRing'+str(i),'B8 lock washer '+str(i),'P274-44',washer,alloy,86*Z)
    # Internal rigid conduits stop short of the firewall. Cable routing
    # outside the passenger cell is beyond this study.
    for key,b,h,r,start in [('Clutch',-65,41,6.4,61),('Throttle',-51,27,4.6,93)]:
        route=pipe(V(start,b,h),V(1318,b,h),r,r-1.1)
        sub(key+'Tube',key+' cable conduit in tunnel','P291-14',route,alloy,-100*Z)
    for i,a in enumerate((136,687,1142),1):
        tie=yz(a,[(-79,16),(-79,54),(-58,54),(-38,31),(-38,16)],3,2)
        tie=trim(tie,[axle(a-2,-65,41,6.7,6),axle(a-2,-51,27,4.9,6)])
        sub('TubeSupport'+str(i),'Pierced conduit stay '+str(i),'P291-14',tie,steel,-145*Z)
    rod1=pipe(V(345,y,42),V(1258,y,42),10.5,8.7)
    sub('SelectorRod','Forward selector tube in tunnel','P274-52',rod1,'#767b7a',-124*Z)
    forky=xz(y-16,[(289,61),(289,76),(310,79),(353,49),(350,36),(334,36)],
             [7,6,8,8,5,5],32)
    forky=forky.cut(box(280,y-11.2,31,39,22.4,60)).cut(cyl(301,y-19,68,4.3,38,Y))
    forky=forky.cut(axle(344.9,y,42,10.6,25))
    sub('SelectorFork','Offset selector clevis','P274-18',forky,steel,-66*Y)
    sub('ShiftPivot','Shift foot spacer sleeve','P274-17',pipe(V(301,y-16,68),V(301,y+16,68),4,2.7),zinc,73*Y)
    add('C03','Center tunnel with three-point shift mounting','P291-14',tunnel,'#546e78',-118*Z,'Center structure')
    sub('ShiftDoubler','Under-tunnel reinforcement with fastener bosses','P291-14',ring.removeSplitter(),steel,-66*Z)
    flange=slab(194,94,16,87.3,2.6,301,-16)
    flange=trim(flange,[cyl(a,b,86,4.5,7) for a,b in fix])
    def crown(i):
        return loft([(137-4*i,73-4*i,24-2*i,89-i*4,301,y),
                     (129-4*i,65-4*i,23-2*i,98-i,302,y),
                     (111-4*i,57-4*i,24-2*i,111-i,308,y),
                     (72-4*i,54-4*i,25-2*i,117-2*i,304,y)])
    base=flange.fuse(crown(0)).cut(crown(1))
    collar=lathe([(20,115.4),(25.5,115.4),(23,124),(23,134),(25,135),(25,139),
                  (20,139)],[0,.8,2,.6,.6,.9,0])
    base=base.fuse(moved(collar,V(x,y,0))).cut(cyl(x,y,112,20,32))
    for a in (278,336):base=base.cut(cyl(a,-68,99,3.1,98,Y))
    sub('ShiftHousing','Drawn shift tower with rolled collar','P274-02',base.removeSplitter(),alloy,60*Z)
    # Annular guide and lower socket with relief for the cross pin.
    bearing=lathe([(11,116),(19.7,116),(19.7,134),(18,136),(13,136),(11,134)],
                  [.8,.7,.8,.7,.5,.7])
    sub('LeverGuide','Shift lever guide bushing','P274-15',moved(bearing,V(x,y,0)),liner,-35*Z)
    # Tangent bend from the short upright to the rearward rake.
    bend=math.radians(28)
    def pt(a):return V(x+38*(1-cos(a)),y,205+38*sin(a))
    end=pt(bend)+V(sin(bend),0,cos(bend))*161
    path=Part.Wire([line(V(x,y,83),pt(0)),arc(pt(0),pt(bend/2),pt(bend)),line(pt(bend),end)])
    tube=path.makePipeShell([Part.Wire([Part.makeCircle(7.7,V(x,y,83),Z)])],True,False)
    foot=roll(cyl(x,y,55,10.7,56),3,2,55)
    lever=tube.fuse(foot).cut(cyl(x,y-13,68,4.1,26,Y))
    sub('GearLever','Side-shift lever with cross-bored foot','P274-16',lever.removeSplitter(),welt,82*X)
    # Section through the boot lip, two convolutions and conical neck.
    outer=[(36,119),(37,124),(26,142),(31,148),(31,154),(23.5,161),(27,168),(27,175),(12,208),(10,211)]
    inner=[(r-1.65,h) for r,h in reversed(outer)]
    boot=lathe(outer+inner,[0,2,2.9,2,2,2.8,2,2,1,0,0,1,2,2,2.4,2,2,2.8,1.8,0])
    sub('ShiftGaiter','Hollow molded gear lever bellows','P274-35',moved(boot,V(x,y,0)),pad,120*Z)
    def knob(q):return moved(spun(q,Y,28),end)
    grip=lathe([(8.25,-24),(12,-24),(14,-13),(22,-2),(23,9),(19,18),(15,21),(0,21),
                (0,2),(8.25,2)],[0,2,6,13,14,9,4,0,0,0])
    # Dog-leg gate. Reverse and first share the left plane.
    cuts=[slab(13,1.1,.48,20.35,2,0,t) for t in (-8,0,8)]+[slab(1.1,17,.5,20.35,2)]
    sub('ShiftKnob','Five-speed knob with recessed dog-leg gate','P274-38',knob(trim(grip,cuts)),welt,155*Z)
