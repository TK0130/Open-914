"""PET 809-00/05. Formed instrument support, padded surround and removable trim."""
from core import *
def dash():
    def item(k,label,pn,q,col,dist):
        add(k,label,pn,q,col,dist,'Dashboard')
    # Bent sheet, with separate service cutouts for the controls and bin.
    heater=panel(120,-56,519,182,49,5,105)
    radio=panel(120,147,525,180,57,4,105)
    glove=panel(120,405,529,302,94,7,105)
    vents=[panel(110,610*s,530,54,82,4,105) for s in [-1,1]]
    switches=[-544,-497,-450,-279,-237]
    drill=[axle(120,y,520,8,65) for y in switches]
    col=panel(100,-378,551,122,121,14,118)
    # Two continuous folded edges, with interrupted top flange for the pod.
    support=strip([V(x,-646,z) for x,z in [(108,477),(156,477),(156,582),(105,582)]],1292*Y,1.2,3.4)
    cut=[heater,radio,glove,col,*vents,*drill,box(80,-561,577,146,366,100),
         panel(110,-56,561,60,14,2,60)]
    for y in [-623,-540,-221,-16,145,347,528,623]:
        cut.append(cyl(136,y,468,3.6,17))
        if y not in (-540,-221):cut.append(cyl(133,y,575,3.5,16))
    support=trim(support,cut)
    # Fold the top shelf down onto the carrier and form the two demister slots.
    shelf=strip([V(x,-540,z) for x,z in [(72,617),(101,617),(101,579),(129,579)]],
                1080*Y,1.2,2.8)
    # The relief ahead of the pull-out tray leaves its slide path clear.
    shelf=shelf.cut(box(89,-126,585,20,140,30))
    shelf=shelf.cut(box(93,-565,559,50,378,37))
    for s in [-1,1]:
        shelf=shelf.cut(slab(13,182,6.4,610,16,85,s*346))
        surround=slab(21,194,9,617.8,3,85,s*346).cut(slab(13,182,6.4,615,10,85,s*346))
        item('Demist'+('R' if s>0 else 'L'),'Windscreen demister outlet lip '+('R' if s>0 else 'L'),
             'P379-07' if s>0 else 'P379-06',roll(surround,1,2,620.8),welt,60*Z)
    # Folded supports connect the plate flange to the steel carrier.
    for start in [-554,-312]:
        ear=strip([V(x,start,z) for x,z in [(156,562),(156,579.9),(177,579.9)]],109*Y,1.2,2.6)
        support=support.fuse(ear)
    support=support.removeSplitter()
    item('DashShelf','Upper shelf with twin defrost slots','P358-48',shelf.removeSplitter(),'#393c40',40*Z)
    item('DashCarrier','Folded dashboard carrier with service apertures','P358-48',support,'#60676a',-65*X)
    # Rolled upper pad, with a continuous canted instrument hood. Construct
    # the arch as nested tangential profiles. The rear cut follows the rake
    # of the screen and clears the removable gauge cans.
    rim=xz(-648,[(103,585),(181,585),(199,599),(194,633),(177,647),(103,647)],
           [3,21,22,23,22,5],1296)
    rim=roll(roll(rim,4,1,-648),4,1,648)
    rim=rim.cut(box(45,-566,560,190,376,120))
    # A blind recess opens only towards the seats. Cutting the entire arch
    # with one sloping plane used to expose all three cases to the screen.
    # Front skin and pocket turn separately around the top of the tachometer.
    back=xz(-610,[(104,575),(104,642),(108,693),(114,713),
                  (139,730),(192,755),(241,755),(241,575)],
                 [0,115,74,28,76,60,0,0],460)
    outside=binnacle(103,198,583.5,752,127).common(back)
    outside=edge_round(outside,5,lambda e:e.BoundBox.XMax<104.001 and e.BoundBox.ZLength>45)
    cavity=xz(-596,[(120,548),(120,663),(123,708),(125,718),
                    (140,724),(193,736),(247,736),(247,548)],
                  [0,120,50,6,43,45,0,0],436)
    inside=binnacle(110,178,551,732,140).common(cavity)
    # The glass curves aft at the left A pillar. Sweep the limiting plane
    # across the pod on a skew, leaving a parallel inner return above the cans.
    def rake(q,delta):
        def start(z):return V(93+delta+1.5*(z-700)+.132*242,-620,z)
        tool=profile([start(650),start(770),V(30,-620,770),V(30,-620,650)],0,V(-66,500,0))
        return q.cut(tool)
    hood=rake(outside,0).cut(rake(inside,6.2)).removeSplitter()
    hood=edge_round(hood,7,lambda e:e.BoundBox.XMin>229.99 and e.CenterOfMass.z>710)
    # Shallow relief for the pull-out ash receiver, immediately above HVAC.
    top=rim.fuse(hood).removeSplitter().cut(panel(86,-56,589,139,58,8,156))
    item('CrashPad','Upper dash pad with arched binnacle and ashtray recess','P359-35',top,pad,120*Z)
    # Lower knee bolster, with a turned-in edge and raised cheeks at both ends.
    knee=xz(-650,[(106,474),(174,474),(191,463),(188,446),(160,432),(114,434)],
             [4,19,14,14,25,9],1300)
    for s in [-1,1]:
        end=yz(114,[(s*y,z) for y,z in [(553,464),(584,430),(650,423),(650,582),
                                (570,582),(567,483)]],[7,32,13,12,9,10],65)
        end=roll(end,9,0,179)
        knee=knee.fuse(end)
    # Clearance behind each cheek for the bent support, bead and facing.
    knee=trim(knee,vents+[box(100,-655,475,58,1310,116),box(150,-570,475,17,1140,110)])
    item('KneeRoll','Lower knee pad with upswept end cheeks','P359-11',knee,welt,-95*Z)
    # Front-facing trim and bright lower bead.
    mask=panel(157,-160,528,815,96,4,3.2)
    mask=trim(mask,[heater,radio,col,*drill,panel(110,-56,561,60,14,2,60)])
    item('DashFacing','Switch and heater fascia with column cutout','P358-11',mask,vinyl,85*X)
    item('DashBead','Lower reveal of dash fascia','P358-11',panel(161,0,480,1138,3.8,1.7,4),satin,108*X)
    item('RadioBlank','Removable radio delete plate','P358-25',roll(panel(155,147,525,178.5,55.5,3.5,6),1.8,0,161),liner,135*X)
    # The ashtray is shown fully home. Open mouth, flared front, folded support rails.
    tray=slab(113,130,5,587,27,141,-56).cut(slab(109,126,4,589,35,141,-56))
    grip=roll(panel(196,-56,600,135,32,5,9),3,0,205)
    item('DashAsh','Hollow pull-out ashtray with padded front','P359-31',tray.fuse(grip),vinyl,185*X)
    # Separate thin-wall glove box liner, lid blank, face, handle and key barrel.
    tub=panel(34,405,529,299,91,9,119)
    tub=roll(tub,10,0,34).cut(roll(panel(36.5,405,529,294,86,6.5,126),7.5,0,36.5))
    item('GloveBin','Glove compartment liner with rounded back','P361-57',tub,'#464342',-108*X)
    def lid(q):
        return trim(q,[axle(135,405,551,10.7,42)]+[axle(135,y,500,2.7,42) for y in [377,433]])
    item('GloveDoor','Glove compartment lid','P361-47',lid(panel(154,405,529,300,92,6,4)),welt,93*X)
    item('GloveFace','Glove compartment facing','P358-12',lid(panel(158.15,405,529,299,91,5,2.3)),vinyl,119*X)
    handle=profile([V(x,y,495) for x,y in [(161,370),(181,370),(181,440),(161,440),
                    (161,428),(174,428),(174,382),(161,382)]],[1.6,6,6,1.6,2,3,3,2],10*Z)
    handle=trim(handle,[axle(160,y,500,2.1,11) for y in [377,433]])
    item('GlovePull','Return handle with tapped-hole pilots','P361-51',handle,welt,182*X)
    lock=axis_x(lathe([(0,-17),(10,-17),(10,0),(12,0),(12,4),(10,6),(0,6)]),161,405,551)
    lock=lock.cut(panel(163,405,551,2.5,13,1,9))
    item('GloveBarrel','Slotted glove compartment lock barrel','P361-21',lock,satin,193*X)
    for side,s in [('L',-1),('R',1)]:
        y=s*610
        frame=panel(125,y,530,53,81,3.5,55).fuse(panel(179.5,y,530,64,92,8,7))
        frame=roll(frame,2,0,186.5).cut(panel(110,y,530,47,75,3,90))
        item('Outlet'+side,'End air nozzle housing '+side,'P379-14',frame,welt,134*X)
        louver=box(157,y-23,528.6,5,46,2.8)
        for i in [-16,-8,0,8,16]:
            louver=louver.fuse(slab(21,2,0.9,493,74,168,y+i))
        item('Vanes'+side,'Vertical outlet vanes and pivot bar '+side,'P379-14',louver.removeSplitter(),liner,181*X)
