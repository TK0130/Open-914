"""Manual steering gear, rubber disc and standard articulated tie rods."""
from axial import *
center=V(-365,0,105)
drive=V(-365,-135,105)
uj1=V(-161,-281,350)
uj2=V(24,-378,468)
wheel_axis=unit(V(1,0,.46))
lower_axis=unit(uj1-drive)
mid_axis=unit(uj2-uj1)
def inputshaft(s):return orient(s,drive,lower_axis,Y)
def rack(s):return orient(s,center,Y,X)
def steer(k,q,name,row,c,shift=(0,0,0),pair=False):
    save(k,q,name,row,c,shift,'Steering rack',pair)
def boxbody():
    p=[(0,-309),(9.5,-309),(9.5,-219),(15,-219),(15,-194),(20,-192),(20,-167),
       (22,-160),(19,-120),(18,-99),(18,99),(20,113),(20,142),(18,147),
       (17,182),(20,186),(20,192),(15,194),(15,219),(9.5,219),(9.5,309),(0,309)]
    body=rack(lathe(p,[0]+[.68]*(len(p)-2)+[0]))
    pinion=inputshaft(lathe([(0,-25),(21,-25),(25,-19),(25,27),(23,31),(19,32),
        (19,38),(12,38),(12,43),(0,43)],[0,2,2,2,1,.8,.5,0,0,0]))
    body=body.fuse(pinion).cut(box(-392,-124,54,52,33,25.6))
    for y in (-107,107):
        ear=slab(34,33,8,79.6,15,-370,y)
        body=body.fuse(ear).cut(cyl(-370,y,75,5.2,24))
    flange=slab(19,68,8,43,5)
    for v in [-24,24]:flange=flange.cut(cyl(0,v,42,4.35,8))
    body=body.fuse(inputshaft(flange))
    return body.removeSplitter()
def boots():
    # Follow the rack axis. Keep an open shell and two end cuffs.
    outer=[(22,185),(22,195),(18,198)]
    for i in range(9):
        z=198+11.5*i
        outer.extend([(26,z+3.6),(26,z+6.6),(18,z+11.5)])
    outer.extend([(12,306),(12,312)])
    inner=[(r-1.45,z) for r,z in outer[::-1]]
    return rack(lathe(outer+inner,[0]+[.78]*(len(outer)-2)+[0,0]+[.66]*(len(inner)-2)+[0]))
def linkage():
    steer('Rack',boxbody(),'Manual steering gear','P230-03',iron)
    steer('Bellows',boots(),'Rack gaiter','P230-19',rubber,(0,105,0),True)
    for code,y,r,row,d in [('Wide',189,22.25,'P230-20',43),('Narrow',309,12.25,'P230-21',192)]:
        steer('Band'+code,rack(ring(r,r+1.3,y-1.3,y+1.3)),'Gaiter retaining band',row,zinc,(0,d,0),True)
    # Fork at the rack, horizontal pivot pin, threaded-length adjustment and outer joint.
    fork=rack(ring(9.65,14,312,322)).fuse(rack(cyl(0,0,316,14,8)))
    for x in (-14,9):
        tab=profile([V(center.x+x,y,center.z+z) for y,z in [(318,-10),(338,-10),(346,-6),
                     (346,6),(338,10),(318,10)]],3,5*X)
        fork=fork.fuse(tab)
    fork=fork.cut(cyl(-384,335,105,5.15,38,X)).fuse(rack(cyl(0,0,309,9.35,8)))
    steer('Fork',fork,'Inner tie rod clevis','P230-43',iron,(0,221,0),True)
    trunnion=cyl(-373.5,335,105,10.8,17,X).cut(cyl(-375,335,105,5.15,20,X))
    steer('TieBush',trunnion,'Tie rod pivot bush','P230-18',zinc,(0,246,0),True)
    bolt=cyl(-382,335,105,5,35,X).fuse(orient(hexagon(16,0,5),V(-382,335,105),-X))
    steer('ForkBolt',bolt,'Clevis pivot bolt','P230-44',steel,(-86,236,0),True)
    p=V(-365,335,105)
    end=V(eye.x,eye.y,93)
    v=unit(end-p)
    rod=orient(lathe([(0,11.65),(6,11.65),(8,18),(8,35),(10,38),(10,130),
                      (8.5,134),(8.5,157),(7.5,159),(0,159)]),p,v)
    rod=rod.fuse(orient(hexagon(19,139,9),p,v))
    steer('TieRod',rod,'Tie rod and adjusting flats','P230-23',steel,(0,262,0),True)
    ball=lathe([(0,-14),(11,-14),(15,-11),(16,-5),(16,4),(14.6,8),(13,10),
            (15,13),(14,18),(10,21),(6.6,22),(5.2,44),(5,44),(5,60),(0,60)],
            [0,2,2,1,1,1,1,1,2,1,.4,0,0,0,0])
    outer=moved(ball,end).fuse(orient(ring(8.65,12.8,150,187),p,v)).fuse(orient(cyl(0,0,161,12.8,42),p,v))
    steer('RodEnd',outer,'Outer tie rod ball joint','P230-37',dark,(0,310,-72),True)
    cast=nut(5.15,17,137.1,149)
    for deg in range(0,180,60):cast=cast.cut(spun(box(-12,-1.4,144,24,2.8,8),Z,deg))
    steer('RodNut',moved(cast,V(eye.x,eye.y,0)),'Castellated tie rod nut','P230-38',zinc,(0,310,67),True)
if __name__=='__main__':linkage();finish('steering')
