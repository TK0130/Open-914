"""US PET 701-10, lever 2/1 and bent rod 3/1. Existing pivot datums."""
from brake_controls import coil
from assembly import check_fit
from bench import *
from front_systems import path

def populate():
    center=V(476,-592,144)
    u=V(154,0,21).normalize()
    def put(k,name,row,q,c,d):
        add('HR'+k,name,'P277-'+str(row),q,c,d,'Handbrake release')
    def grip(q):
        return moved(spun(q,Y,90-math.degrees(math.atan2(u.z,u.x))),center)
    # The button finishes 12 mm from the grip datum. The retaining ring
    # and a stationary washer enclose the release spring in the 9 mm bore.
    put('Ring','Button end ring',27,grip(lathe([(2.1,12),(4.22,12),(4.22,13.6),(2.1,13.6)],.15)),brass,-55*X)
    put('Coil','Push button compression spring',26,grip(coil(3.15,.53,2.8,11,14.2)),'#62717b',-26*X)
    put('Washer','Release spring washer',25,grip(lathe([(2.2,45.6),(4.46,45.6),(4.46,46.6),(2.2,46.6)],.12)),alloy,22*X)
    # Hook reaches the near side of the pawl and turns through its eye.
    p=[center+12*u,center+158*u,V(665,-596.85,152),V(743,-596.85,124),
       V(762,-596.85,124),V(762,-587,124)]
    wire=path(p,2.7)
    disk=Part.Wire([Part.makeCircle(1.85,p[0],u)])
    put('Rod','Bent late release rod and hook',13,wire.makePipeShell([disk],True,False),alloy,-38*Y)
    # Teeth are referenced to the saved sector and the forward cheek bore.
    a=profile([V(x,-593.8,z) for x,z in [(757,128),(779,127.4),(785,123),(788,106),
             (793.1,94.9),(786,97),(774,114),(757,119)]],
             [4,5,6,6,.45,2,7,4],3.6*Y)
    def lateral(q):return spun(q,X,-90)
    a=trim(a,[moved(lateral(cyl(0,0,-4,r,8)),V(x,-592,z)) for x,z,r in [(762,124,2.10),(777,122,3.27)]])
    put('Pawl','Handbrake ratchet pawl',16,a,'#bc955a',-23*Z)
    pin=lathe([(0,-12),(4.7,-12),(5,-11.7),(5,-10.1),(3.17,-10.1),
             (3.17,10.1),(4.1,10.1),(4.1,11.05),(3.7,11.45),(0,11.45)])
    put('Bolt','Pawl shoulder pin',17,moved(lateral(pin),V(777,-592,122)),alloy,43*Y)

def check_lever():
    from tub_check import shape
    hits={}
    for k,(q,row) in parts.items():
        for j in ['ParkLever','ParkGrip','ParkButton','ParkSector','ParkPin','ParkBushIn','ParkBushOut']:
            b=shape(j)
            if not b.BoundBox.intersect(q.BoundBox):continue
            v=sum(abs(s.Volume) for s in b.common(q).Solids)
            print(k,j,v,flush=True)
            hits[k+' '+j]=round(v,6)
    assert max(hits.values())<.001
    (dest/'handrelease-lever.json').write_text(json.dumps(hits,indent=2)+'\n')

if __name__=='__main__':
    populate()
    check_lever()
    save_study('HandRelease',.02,check_fit,{k:.17 for k in parts})
