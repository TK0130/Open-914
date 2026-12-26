"""Late 1974 evaporative and cylinder head vent service layouts, not car coordinates."""
from front_comparison import *
from assembly import check_fit
from bench import save_study
from front_systems import run,path
from core import axle
from math import pi
body='GA carbon canister'
trap='GA flashback arrestor'
canister='P149-62'
block='P116-45'
paint='#333636'
charcoal='#555755'
red='#984639'
lengths={}

def tube(i,title,inches,pts,v,group):
    # Last straight is free. Solve its actual length after the tangent bends.
    r=12 if i==3 else 35
    e=(pts[-1]-pts[-2]).normalize()
    pts[-1]=pts[-1]+e*(inches*25.4-path(pts,r).Length)
    assert (pts[-1]-pts[-2]).dot(e)>r
    lengths[i]=round(path(pts,r).Length,4)
    assert abs(lengths[i]-25.4*inches)<.0001
    small=i==3
    if group==trap:pts=[p+700*X for p in pts]
    q=run(pts,r,2 if small else 6,4.5 if small else 9.3)
    q=q.cut(Part.makeCylinder(2.6 if small else 7.12,14,pts[0]-v,v))
    row='P150-09' if small else 'P117-08'
    add('VaporLine'+str(i),str(i)+' '+title+' '+str(inches)+' in',row,q,rubber if small else red,
        (52+18*i)*Z,group)

def carbon():
    def part(k,name,q,c,d):
        add('Vapor'+k,name,canister,along(q),c,d,body)
    # Local Z runs from the twin inlet cap to the radial purge outlet.
    cup=lathe([(38,4),(40,4),(42,12),(42,220),(44,221),(44,224),(39.2,224),
               (39.2,15),(38,12)],[.3,.6,2,.4,.4,.6,.3,.6,.6])
    lugs=[slab(4,6,1.4,z,5,42,0) for z in (104,132)]
    for a in (48,132,228,312):
        for q in lugs:cup=cup.fuse(spun(q,Z,a))
    part('Drum','Canister tube with four pairs of locating tabs',cup,paint,275*Y)
    bottom=lathe([(0,0),(34,0),(38,3),(38,7),(35,7),(33,4),(0,4)],0)
    bottom=joined(bottom,[cyl(-14,0,-25,6.5,26),cyl(-14,0,-24,7,2),
                         cyl(16,0,-21,2.5,23),cyl(16,0,-2,5,4)])
    bottom=trim(bottom,[cyl(-14,0,-26,5.3,34),cyl(16,0,-24,1.55,36)])
    part('Base','Fan and fuel vapor ports',bottom,paint,-55*Y)
    lid=lathe([(36,224),(41,224),(41,227),(38,229),(37,236),(30,243),
               (0,243),(0,240),(29,240),(34,235),(35,228),(36,227)],[.3,.7,.8,.7,1,3,0,0,1,1,.3,.2])
    lid=lid.fuse(axle(-64,0,233,6.5,34)).fuse(axle(-63,0,233,7,2))
    lid=lid.cut(axle(-65,0,233,5.25,42)).removeSplitter()
    part('Lid','Domed purge cap and outlet',lid,paint,325*Y)
    for tag,z,d in [('In',16,-32),('Out',216,36)]:
        part('Pad'+tag,'Filter pad '+tag,cyl(0,0,z,39,4), '#b3aa93',d*Y)
    part('Bed','Activated carbon volume',cyl(0,0,20,39,196),charcoal,0*X)
    tube(1,'Fan feed',35,[V(-14,-13,0),V(-14,-162,0),V(-553,-162,0),V(-553,110,0)],-Y,body)
    tube(2,'Purge to cleaner',25,[V(-52,233,0),V(-200,233,0),V(-200,28,0),V(-480,28,0)],-X,body)
    tube(3,'Tank vapor coupling',4,[V(16,-9,0),V(16,-48,0),V(61,-48,0),V(61,-90,0)],-Y,body)

def arrestor():
    def part(k,name,q,c,d):
        add('Flash'+k,name,block,moved(q,700*X),c,d,trap)
    pot=lathe([(0,-15),(13,-15),(16,-12),(16,2),(19,3),(19,5),(14,5),(14,-10),(12,-13),(0,-13)])
    pot=joined(pot,[axle(-39,0,-5,6.5,78),axle(-38,0,-5,7,2),axle(36,0,-5,7,2)])
    pot=trim(pot,[cyl(0,0,-10,14,17),axle(-42,0,-5,5.35,84)])
    part('Base','Twin cylinder head branches',pot,gun,-41*Z)
    web=cyl(0,0,5,15,.55)
    web=trim(web,[cyl(2.5*x,2.5*y,4,.86,3) for x in range(-5,6) for y in range(-5,6) if x*x+y*y<=26])
    part('Mesh','Perforated screen proxy',web,turned,19*Z)
    cap=lathe([(15.1,5),(19,5),(19,7),(16,8),(15,13),(10,17),(6.5,17),(6.5,38),(7,39),
                (6.5,41),(5.3,41),(5.3,15),(10,15),(13,12),(14,7),(15.1,6)],.24)
    part('Top','Screen cover and clean air port',cap,gun,49*Z)
    tube(4,'To air cleaner',14,[V(0,0,29),V(0,0,157),V(0,119,157),V(0,119,10)],Z,trap)
    tube(5,'Left head vent',18,[V(-27,0,-5),V(-176,0,-5),V(-176,-137,-5),V(-395,-137,-5)],-X,trap)
    tube(6,'Right head vent',30,[V(27,0,-5),V(201,0,-5),V(201,-264,-5),V(560,-264,-5)],X,trap)
if __name__=='__main__':
    carbon()
    arrestor()
    save_study('VaporControl',.05,check_fit)
    (dest/'vapor-lengths.json').write_text(json.dumps(lengths,indent=2)+'\n')
