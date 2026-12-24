"""Late 914-4 wedge-pin strut, stepped spindle, cartridge and hub retention."""
from axial import *
def strut():
    tube=lathe([(9.1,43),(16,43),(18.75,46),(18.75,68),(25.5,90),(25.5,286),
                (26,286),(26,303),(22.5,303),(22.5,101),(0,101),(0,82),(9.1,82)],
               [0,1,1.4,2.1,3,0,0,.6,0,.7,0,0,0])
    tube=tube.cut(cyl(-30,9,58,4.25,60,X))
    s=upright(tube)
    # Lands use the inner and outer bearing bores. Retain the radial lip land,
    # tapered web, back-face abutments, undercuts and keyed end.
    spindle=lathe([(0,573),(31,573),(31,598),(24,611),(22,620),(19,629),(19,647.5),
                  (14.48,647.5),(14.48,664),(14.1,665),(14.1,670),(9.2,696),
                  (8.71,699),(8.71,715.15),(7.8,716),(7.8,731),(7.1,732),(0,732)],
                  [0,1.2,2.8,3,1.2,.8,.22,0,.35,.35,.6,.6,.25,.14,0,.2,0,0])
    spindle=spindle.cut(box(-2.2,-10,714.9,4.4,4.1,21))
    s=s.fuse(wheel(spindle))
    # Forward caliper ears. The two M10 clearance holes are 76 mm apart.
    web=profile([V(x,600,z) for x,z in [(-610,105),(-601,98),(-537,114),(-493,139),
        (-500,175),(-587,202),(-610,195),(-610,181),(-588,161),(-588,139),(-610,119)]],5,15*Y)
    for z in [112,188]:
        web=web.fuse(cyl(-597,596,z,13,22,Y)).cut(cyl(-597,594,z,6.4,28,Y))
    # Three tabs at the spindle root carry the late 914-4 splash plate.
    face=ring(26,53,611,620)
    for x,y in [(-44,0),(22,38),(22,-38)]:
        face=face.cut(cyl(x,y,607,4.15,17))
    # The recess around the spindle needs a positive overlap with the forging.
    face=face.fuse(ring(19,32,612,619))
    s=s.fuse(web).fuse(orient(face,hub,Y,-X))
    for x,z in [(-44,0),(22,38),(22,-38)]:
        s=s.cut(cyl(-510-x,609,150+z,4.15,12,Y))
    # Forged rear steering arm with taper seat and a raised boss for the rod end.
    arm=profile([V(x,y,118) for x,y in [(-532,562),(-487,551),(-397,537),(-382,534),
        (-376,554),(-426,560),(-498,590),(-523,587)]],6,16*Z)
    arm=arm.fuse(cyl(eye.x,eye.y,116,16,21)).cut(Part.makeCone(7.3,5.5,24,eye-5*Z,Z))
    s=s.fuse(arm)
    # Formed brake hose tab on the inboard wall.
    tab=strip([V(-12,y,z) for y,z in [(-24,191),(-27,191),(-27,219),(-51,219)]],24*X,2,2.1)
    tab=tab.cut(cyl(0,-41,216,5.6,7)).cut(box(-3,-52,216,6,12,7))
    return s.fuse(upright(tab)).cut(upright(cyl(0,0,101,22.5,204))).removeSplitter()
def suspension():
    axle('Strut',strut(),'Wedge-pin strut and spindle',('P226-10','P226-12'),dark)
    pin=cyl(-20,9,58,4.1,51,X).fuse(cyl(-22,9,58,5,2,X))
    axle('Wedge',upright(pin),'Ball joint wedge pin','P227-14',zinc,(75,0,0))
    axle('WedgeWasher',upright(orient(ring(4.15,7.5,20,21.6),9*Y+58*Z,X)),'Wedge pin washer','P227-18',steel,(103,0,0))
    axle('WedgeNut',upright(orient(nut(4.15,13,21.6,29.8),9*Y+58*Z,X)),'Wedge pin locknut','P227-26',zinc,(130,0,0))
    q=lathe([(0,-16),(18,-16),(20,-14),(20,7),(25,7),(25,12),(20,13),(20,15),
             (22,18),(22,22),(18,24),(19,28),(18,31),(12,34),(11,40),(9,41),(9,76),(8,77),(0,77)],
             [0,1,.5,0,1,.5,0,.7,1.3,1.4,1.1,1.1,1,1,1,.5,.3,.3,0])
    q=q.cut(cyl(-19,9,58,4.3,38,X))
    axle('Ball',upright(q),'Lower ball joint and boot','P226-49',iron,(0,0,-145))
    lock=ring(20.2,26,-15,-7)
    for a in range(0,360,90):lock=lock.cut(spun(box(22,-3,-16,6,6,10),Z,a))
    axle('BallNut',upright(lock),'Slotted ball joint retainer','P226-62',zinc,(0,0,-203))
    q=lathe([(0,104),(20,104),(22,108),(22,303),(27,303),(27,315),(10,315),
             (10,518),(7,518),(7,571),(6,572),(0,572)],[0,1.2,2,0,1.1,1,0,0,0,0,0,0])
    axle('Insert',upright(q),'Boge insert and gland','P226-17',steel,(0,0,178))
    p=[(10.3,422),(19,422)]
    for i in range(5):p.extend([(21,424+15*i),(22,430+15*i),(17,434+15*i),(17,436+15*i)])
    p.extend([(19,500),(10.3,500)])
    axle('Buffer',upright(lathe(p,.8)),'Damper compression stop','P226-27','#b88951',(0,0,240))
    dust=lathe([(29,270),(30,270),(30,276),(29.4,279),(29.4,509),(26,513),
                (10.3,513),(10.3,511.5),(25,511.5),(28,508),(28,279),(29,275)])
    axle('Shield',upright(dust),'Telescoping dust shield','P226-29',iron,(0,0,282))
    plate=slab(135,84,25,545,8,tower.x,tower.y)
    for x,y in [(-55,0),(50,-25),(50,25)]:plate=plate.cut(cyl(tower.x+x,tower.y+y,542,5.4,14))
    plate=plate.fuse(cyl(-455,543,539,30,31)).cut(upright(cyl(0,0,510,7.5,60))).cut(upright(cyl(0,0,551,16,38)))
    axle('TopMount',plate,'Three-hole strut top mount','P226-32',dark,(0,0,328))
    axle('TopNut',upright(nut(7.1,22,551,563)),'Strut retaining nut M14','P226-38',zinc,(0,0,390))
    washer=ring(8.8,15,715.3,718).fuse(box(-1.9,-10,715.3,3.8,3.8,2.7))
    axle('Thrust',wheel(washer),'Keyed thrust washer','P228-15',steel,(0,280,0))
    clamp=nut(7.96,24,718.1,729.2).cut(box(-.65,7.6,717,1.3,10,14)).cut(cyl(-15,9.8,723.5,2.25,30,X))
    axle('HubNut',wheel(clamp),'Split spindle clamp nut',('P228-17','P228-20'),zinc,(0,339,0))
    cap=lathe([(20.15,724),(20.15,730),(21.5,730),(21.5,732),(19,733),(19,736.4),
               (16,739.4),(0,739.4),(0,738),(15.8,738),(17.7,735.8),(17.7,732.3),(18.85,731),(18.85,724)],
               [0,0,.45,.6,.65,1.2,1.8,0,0,.8,1,.7,.6,0])
    axle('HubCover',wheel(cap),'Grease cap','P228-35',iron,(0,407,0))
if __name__=='__main__':suspension();finish('corner')
