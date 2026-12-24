"""Late single-piece hand lever, PET 701-10 items 2/1 and 3/1."""
from common import *
def park():
    y=-592
    def put(k,name,pn,q,c,d):
        add('Park'+k,name,pn,q,c,d,'Parking brake')
    # Pressed paired cheeks straddle the notched segment. The upper bend
    # brings the grip over the front edge of the driver cushion.
    piv=V(849,y,97)
    side=[(874,74),(876,110),(859,122),(756,136),(644,176),(597,170),
          (598,151),(640,153),(754,113),(815,97),(831,73)]
    cheeks=[xz(y+t,side,[12,15,16,61,40,4,5,31,57,12,13],2.2) for t in (-10,7.8)]
    cap=xz(y-9,[(601,169),(644,175),(756,135),(846,122),(846,119),
                 (755,132),(644,172),(601,166)],[0,40,60,0,0,60,40,0],18)
    end=V(476,y,144)
    elbow=V(630,y,165)
    u=unit(elbow-end)
    neck=pipe(end,elbow,9.3,4.5)
    arm=cheeks[0].multiFuse([cheeks[1],cap,neck])
    arm=arm.cut(cyl(849,y-16,97,9,32,Y))
    for a,h in [(777,122),(804,116),(829,107)]:arm=arm.cut(cyl(a,y-12,h,3.4,24,Y))
    put('Lever','Late parking brake lever','P277-10',arm.removeSplitter(),welt,75*Z)
    def along(q):
        return moved(spun(q,Y,90-math.degrees(math.atan2(u.z,u.x))),end)
    grip=lathe([(9.55,-1),(12,-1),(13.3,4),(13,105),(14,112),(14,116),(9.55,116)],
               [0,1.5,4,4,2,1,0])
    put('Grip','Molded handbrake grip','P277-29',along(grip),pad,-80*X)
    button=lathe([(0,-17),(5.4,-17),(6.3,-14),(6.3,-1.6),(4,-1.6),(4,12),(0,12)],
                 [0,2,2,.4,.35,.4,0])
    put('Button','Thumb release button','P277-28',along(button),alloy,-126*X)
    put('Rod','Release pushrod, straight section','P277-13',along(cyl(0,0,12.2,2.35,122)),zinc,-65*X)
    # Each cheek bears on its own flanged sleeve.
    for s,n in [(-1,'Out'),(1,'In')]:
        a=piv+Y*s*7.55
        bearing=pipe(a,a+Y*s*4,8.85,5.1).fuse(pipe(a+Y*s*2.6,a+Y*s*4,11,5.1))
        put('Bush'+n,'Parking brake pivot bush '+n,'P277-24',bearing,zinc,s*55*Y)
    # Chassis-side ratchet, tooth relief and concentric pivot ferrule.
    segment=xz(y-3,[(789,89),(793,65),(808,50),(855,55),(875,81),(866,110),(833,117),(804,106)],
               [11,13,12,12,18,12,18,11],6)
    segment=segment.cut(cyl(849,y-6,97,5.4,12,Y))
    for a in range(5,51,6):
        tooth=xz(y-5,[(781,95),(796,96),(782,101)],.3,10)
        segment=segment.cut(spun(tooth,Y,-a,piv))
    put('Sector','Parking brake locking segment','P277-31',segment,steel,-72*Z)
    put('Pin','Pivot on inner longitudinal','P277-07',cyl(849,-608.6,97,4.94,31,Y),alloy,-60*Y)
