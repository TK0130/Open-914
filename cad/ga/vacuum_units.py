"""GA D-Jet sensor and overrun valve. Local axes follow the published sections."""
from front_comparison import *
from bench import save_study
from assembly import check_fit
from core import axis_x
from pressure import spring
from carrier import nut

sensor=V(1814,468,440)
valve=V(1694,352,513)
zinc='#b6a477'
cast='#999b96'
copper='#b27645'
oxide='#4b4b4c'
sense='GA pressure sensor'
limit='GA deceleration valve'
def component(prefix,group,loc,row):
    def build(k,n,q,c,d,r=row):
        add(prefix+k,n,r,axis_x(q,*loc),c,App.Rotation(Y,90).multVec(d),group)
    return build

def pressure_sensor():
    item=component('Map',sense,sensor,'P387-24')
    # Register the housing halves at the four rivet lands.
    ears=[(x,y) for x in [-30,30] for y in [-30,30]]
    def rim(z):
        q=cyl(0,0,z,39,5)
        for x,y in ears:
            q=q.fuse(slab(15,15,5,z,5,.92*x,.92*y))
        return trim(q,[cyl(x,y,z-1,2.24,7) for x,y in ears])
    body=lathe([(0,-57),(21,-57),(24,-53),(24,-25),(32,-21),
        (33,-5),(33,0),(0,0)],[0,2,3,2,2,0,0,0])
    nose=lathe([(0,-80),(3.8,-80),(4,-79.5),(4,-64),(7,-63),(9,-56),(9,-55),(0,-55)])
    body=joined(body,[moved(nose,6*X),rim(-5),slab(14,29,4,-52,31,-18,0)])
    body=trim(body,[cyl(0,0,-53,17.8,34),cyl(0,0,-20,28.4,22),
                    cyl(6,0,-82,2.6,32),box(-32,-11,-49,16,22,14)])
    item('Body','Sensor casting and 8 mm sensing port',body,cast,-52*Z)
    connector=slab(17,21.7,2,-48.95,13.9,-24.6)
    connector=connector.fuse(slab(2.7,24.4,1,-50,16,-32))
    connector=trim(connector,[box(-35,-9.5,-47.3,15,19,10.6),cyl(0,0,-53,17.8,34)])
    item('Socket','Keyed four-way socket',connector,rubber,-30*X-52*Z)
    for i,y in enumerate([-7.2,-2.4,2.4,7.2],1):
        item('Pin'+str(i),'Sensor blade '+str(i),box(-31,y-.38,-44.25,11,.76,4.5),brass,-46*X-52*Z)
    item('Bobbin','Transformer bobbin',lathe([(4.3,-49),(15,-49),(15,-46),(7,-46),(7,-25),
          (15,-25),(15,-22),(4.3,-22)],.35),rubber,-28*Z)
    for i,z in enumerate([-45.8,-35.3],1):
        item('Winding'+str(i),'Winding envelope '+str(i),lathe([(7.1,z),(14.6,z),(14.6,z+10.1),(7.1,z+10.1)],.65),
             copper if i==1 else '#8a522f',(-24+7*i)*Z)
    item('Core','Sliding armature',lathe([(0,-46),(3.9,-46),(3.9,-18),(6,-17),(6,-15),(0,-15)]),gun,-6*Z)
    for i,z in enumerate([-15,-8],1):
        cell=lathe([(0,z),(8,z),(22,z+2.5),(23.4,z+3.05),(23.4,z+3.95),
                    (22,z+4.5),(8,z+7),(0,z+7)],[0,.8,1,.3,.3,1,.8,0])
        item('Cell'+str(i),'Aneroid capsule '+str(i),cell,zinc,(4+12*i)*Z)
    back=joined(rim(0),[cyl(0,0,3,32,17),cyl(0,0,18,26,7),cyl(0,0,23,11.4,7)])
    for x,y in ears:back=back.fuse(cyl(x*.65,y*.65,17,3.8,7))
    back=trim(back,[cyl(0,0,-1,28.4,18),cyl(0,0,16,24,6),cyl(0,0,20,8.7,13)]+
          [cyl(x,y,12,1.5,18) for x,y in [(0,23),(-18,14)]])
    item('Cover','Vented end cover',back,'#858b89',104*Z)
    item('Plate','Part-load stop plate',trim(ring(26.9,8.2,1.5,2),[cyl(x*.49,y*.49,1,2,4) for x,y in ears]),turned,40*Z)
    diaphragm=lathe([(4.9,9),(12,9),(15,7),(17,7),(20,10),(23,10),(25,8),(28,8),
                      (28,8.4),(25.2,8.4),(23.2,10.4),(19.8,10.4),(16.8,7.4),(15.2,7.4),(12.2,9.4),(4.9,9.4)],.1)
    item('Diaphragm','Corrugated full-load diaphragm',diaphragm,copper,58*Z)
    item('Stop','Concentric adjuster and stop',lathe([(0,-1),(3.8,-1),(3.8,5),(4.8,5),(4.8,10),
        (7,10),(7,19),(8.5,19),(8.5,28),(0,28)]).cut(box(-9,-1,26,18,2,4)),brass,78*Z)
    for i,(x,y) in enumerate(ears,1):
        rivet=lathe([(0,-6.6),(2.7,-6.6),(3.5,-5),(2.16,-5),(2.16,5),(3.5,5),(2.7,6.6),(0,6.6)])
        item('Rivet'+str(i),'Housing rivet '+str(i),moved(rivet,V(x,y,0)),turned,(130+i*4)*Z)

def deceleration():
    item=component('Over',limit,valve,'P127-08')
    # End port = manifold, side = clean air, small control nipple = manifold.
    lower=lathe([(5,-24),(19,-24),(22,-21),(23,-3),(27,-2),(27,0),
        (21.8,0),(20.7,-20),(18.2,-22.7),(5,-22.7)],.4)
    neck=bore(0,-41,-12,5,21)
    q=lower.fuse(neck).cut(bore(0,-43,-12,4.1,27)).removeSplitter()
    item('Inlet','Air-side pressing and radial port',q,zinc,-56*Z)
    item('End','Manifold end tube',ring(5,4.08,-42,31),turned,-74*Z)
    item('Seat','Poppet and pushrod',joined(cyl(0,0,-11,7.7,1.9),[cyl(0,0,-10,1.85,9.5)]),oxide,-30*Z)
    item('Guide','Pushrod guide',ring(5.25,1.9,-3,2.5),brass,-15*Z)
    item('Membrane','Regulating diaphragm',lathe([(0,-.5),(15,-.5),(20,0),(26.6,0),
         (26.6,.55),(20,.55),(15,.05),(0,.05)]),rubber,10*Z)
    item('Perch','Diaphragm backing plate',cyl(0,0,.05,14,1.5),turned,22*Z)
    item('Spring','Regulator spring',moved(spring(9.8,.84,21,6),2.4*Z),iron,39*Z)
    item('Washer','Upper spring perch',ring(13,2,24.25,1.8),turned,52*Z)
    shell=lathe([(21,.55),(27,.55),(27,2.8),(23,3.5),(19,8),(17.6,33),
          (14,37),(6.1,37),(6.1,35.6),(13.3,35.6),(16.2,32.4),(17.6,7.5)],.5)
    item('Can','Control chamber pressing',shell,'#ab9e7d',68*Z)
    item('Stem','Vacuum signal and hollow adjuster',lathe([(1.5,26.05),(5.95,26.05),
          (5.95,50),(2.5,50),(2.5,65),(1.5,65)],.16),turned,88*Z)
    item('Lock','Adjuster locknut',nut(17,6,37,6.4),brass,107*Z)
if __name__=='__main__':
    pressure_sensor()
    deceleration()
    save_study('VacuumUnits',.04,check_fit)
