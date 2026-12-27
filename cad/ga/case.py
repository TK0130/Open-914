"""Split engine case. Model the mains from the same stations as the crank."""
from common import *
from timing import axes,tunnel,cam_z
from pump import pump_pad
from pressure import pressure_pad
from filtration import filter_pad
from sump import sump_pad

def crankcase(breather=None,bank_x=-20,half_pitch=62,pattern=stud_grid,paths=axes):
    # Keep the original study reproducible. An alternate pad supplies
    # the cast features and aperture together, before splitting the case.
    if breather is None:
        pads=[slab(97,78,11,86,52,28,0),slab(105,86,12,131,9,28,0)]
        openings=[slab(74,56,8,75,80,28,0)]
    else:
        pads,openings=breather()
    # Front fan end, deep sump, cast centre seam and flywheel end shield.
    shell=yz(-166,[(-79,70),(-49,95),(49,95),(79,70),(89,34),(89,-57),
        (69,-94),(69,-147),(-69,-147),(-69,-94),(-89,-57),(-89,34)],12,317)
    webs=[panel(-167,0,-22,30,249,6,319),slab(306,151,22,-151,9,-4,0),
          axle(148,0,0,164.5,9),axle(156,0,0,164.5,29.8),
          *pads,
          axle(-171,0,0,41,10),axle(-170,0,cam_z,36,11),axle(-153,0,cam_z,72,30)]
    for x in (-149,-119,-71,0,71,119,142):
        webs.append(panel(x-2,0,-20,184,244,35,4))
    for s in [-1,1]:
        face=card(72,bank_x*s,0,247+2*(half_pitch-62),119,25,38)
        webs.append(face if s==1 else moved(face,-182*Y))
        for p,n in paths(s,bank_x):
            webs.extend([bore(p.x,33 if s==1 else -94,cam_z,17.4,61),tunnel(p,n,16,30,17)])
    # Cut the common crank bay, oil return spaces and cam tunnel before
    # restoring the bearing partitions. Leave a full flywheel-end bulkhead.
    q=joined(shell,webs)
    q=trim(q,[axle(155,0,0,150,40),axle(142,0,0,43,20),
              panel(-143,0,-1,149,161,31,279),panel(-140,0,-96,121,84,11,275),
              *openings,cyl(-18,0,-160,43,30)])
    baffles=[]
    for a,b in [(-162,-146),(-130,-108),(-12,12),(111,131)]:
        baffles.append(panel(a,0,-15,157,206,24,b-a))
    q=joined(q,baffles)
    drills=[axle(-174,0,0,25.04,37),axle(-146,0,0,35.04,288),
            axle(132,0,0,41,27),axle(-172,0,cam_z,13.8,310),axle(-145,0,cam_z,68.5,14.48),axle(-146,0,cam_z,25,17),
            axle(-173,0,0,31,11),axle(-174,0,cam_z,26,18)]
    for s in (-1,1):
        drills.extend([bore(x,72 if s==1 else -122,0,50.13,50) for x in (bank_x*s-half_pitch,bank_x*s+half_pitch)])
        drills.extend([bore(x+bank_x*s,81 if s==1 else -116,z,6.07,35) for x,z in pattern(half_pitch)])
    for x in (-119,0,121):
        for z in [-63,63]:
            drills.append(bore(x,-113,z,5.25,226))
    for s in (-1,1):
        for p,n in paths(s,bank_x):
            drills.extend([bore(p.x,0 if s==1 else -77,cam_z,12.06,77),tunnel(p,n,22.6,40,13.75)])
    for a in [34,144,220,320]:
        drills.append(axle(146,154*cos(a*pi/180),154*sin(a*pi/180),5.6,46))
    for x in [-135,-85,-40,98,135]:
        drills.append(bore(x,-20,97,3.55,40))
    for pattern in (pump_pad,sump_pad,pressure_pad,filter_pad):
        pads,holes=pattern()
        q=q.fuse(tuple(pads))
        drills.extend(holes)
    q=q.cut(tuple(drills))
    for side,s in [('R',1),('L',-1)]:
        part=q.common(box(-210,0 if s==1 else -190,-185,430,190,370))
        put('Case'+side,'Split crankcase '+side,'P077-08',part,mag,s*245*Y,'GA crankcase')
