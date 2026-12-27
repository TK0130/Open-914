"""GA oil filler and breather on the current crankcase pad, PET 114-05."""
from front_comparison import *
from bench import save_study
from assembly import check_fit
from carrier import nut
from ga_exhaust import sweep
from front_systems import path,run
from pressure import spring
pad=datum+V(28,0,140)
base='GA breather box'
fill='GA oil filler'
pcv='GA crankcase valve'
black='#353737'
def item(k,n,r,q,c,d,group=base):
    add('Vent'+k,n,r,moved(q,pad),c,d,group)

def housing():
    # VW 021 115 487. The catalog gives the envelope only.
    gasket=slab(105,62,7,0,3).cut(slab(86,45,5,-1,5))
    item('Cork','105 x 62 x 3 breather gasket','P099-41',gasket,'#ab8257',-35*Z)
    row='P099-26'
    cup=slab(100,58,8,3,21).fuse(slab(105,62,7,3,3))
    cup=joined(cup,[slab(103,61,9,20,2),cyl(-18,0,23,20,5),cyl(31,0,23,14,3),cyl(-44,0,23,3,22)])
    cup=trim(cup,[slab(96,54,6,2,20),cyl(-18,0,19,16.35,11),cyl(31,0,19,9.6,9)])
    item('Box','Rolled breather housing with filler and PCV seats',row,cup,gun,-11*Z)
    shield=slab(82,44,4,11,1)
    shield=trim(shield,[cyl(-18,0,9,16.3,5)]+[slab(20,3,1.4,10,3,x,y) for x in [-26,0,26] for y in [-15,-9,-3,3,9,15]])
    shield=joined(shield,[slab(3,12,1,11,1,i*42,0) for i in (-1,1)])
    item('Baffle','Separator baffle trial',row,shield,turned,-22*Z)
    clip=sweep([V(8,y,z) for y,z in [(-43,-4.5),(-52,-4.5),(-52,26.1),(52,26.1),(52,-4.5),(43,-4.5)]],2.1,6)
    item('Bail','Bent breather retaining wire','P099-44',clip,turned,52*Y)

def filler():
    def neck(k,n,r,q,c,d,x=-18):item(k,n,r,moved(q,x*X),c,d,fill)
    pipe=lathe([(12.7,8),(15.5,8),(16,9),(16,17),(14.45,18),(14.45,21.5),(16,22),
       (16,28),(19,28),(19,35),(17,36),(17,57),(26.5,89),(26.5,105),(27.5,106),
       (27.5,109),(26.5,110),(26.5,118),(28,119),(28,122),(23,122),(23,89),(12.7,57)],
       [1,.4,.35,.28,.28,.28,.35,.3,.5,.5,.8,6,7,.43,.4,.4,.4,.3,.35,.48,.5,7,5])
    foot=slab(28,14,5,28,4,-18,0).cut(cyl(-26,0,27,3.3,6))
    pipe=pipe.fuse(foot).cut(cyl(0,0,26,12.7,9)).removeSplitter()
    neck('Neck','Hollow flared oil inlet with M6 lug','P099-13',pipe,black,38*Z)
    neck('Ring','Inlet O-ring','P099-04',Part.makeTorus(15.4,.93,V(0,0,19.75)),rubber,18*Z)
    neck('Washer','Lug washer','P099-15',ring(6,3.2,32,1.5),turned,48*Z,-44)
    neck('Lock','B6 split lock washer','P099-17',ring(5.6,3.14,33.5,1.6).cut(box(0,-.5,33,7,1,3)),iron,58*Z,-44)
    neck('Nut','M6 retaining nut','P099-19',nut(10,3.12,35.1,5),turned,69*Z,-44)
    lid=lathe([(28.15,115),(30.6,115),(30.6,134),(28,138),(0,138),(0,133),(24,133),(28.15,130)],
              [.5,.68,2,2,0,0,1,1])
    ribs=orbit(slab(3.2,3.1,1.4,116,16,30.9,0),[j*30 for j in range(12)])
    neck('Cap','Ribbed oil cap','P099-05',joined(lid,ribs),vinyl,94*Z)
    neck('Seat','Cap sealing liner','P099-05',ring(22.9,17.5,122,11),rubber,74*Z)

def crank_valve():
    def at(k,n,r,q,c,d):item(k,n,r,moved(q,31*X),c,d,pcv)
    valve='P099-47'
    stem=lathe([(6,12),(12,12),(12,18),(9.4,18),(9.4,38),(7,40),(6.5,41),
                 (6.5,58),(6.9,59),(6.5,61),(4.8,61),(4.8,36),(6,34)])
    at('PCV','Crankcase metering valve',valve,stem,'#b99f75',73*Z)
    at('Poppet','Tapered plunger',valve,lathe([(0,13),(5.7,13),(5.7,15),(3,18),(2,30),(0,30)]),gun,22*Z)
    at('Spring','PCV spring envelope',valve,moved(spring(4.3,.43,15,5),17.4*Z),iron,43*Z)
    at('Gasket','Valve sealing ring','P099-35',ring(12,9.5,18,4),rubber,78*Z)
    ridges=orbit(cyl(13.6,0,26.4,.75,8.2),[j*12 for j in range(30)])
    at('Retainer','Knurled valve collar','P099-52',joined(ring(13.7,9.5,26,9),ridges),black,96*Z)
    # 10 inch run from the 13 mm PCV nipple, intake end left for registration.
    pts=[V(0,0,49),V(0,0,102),V(0,99,102),V(126,99,102)]
    pts[-1]=V(126+254-path(pts,25).Length,99,102)
    assert abs(path(pts,25).Length-254)<1e-5
    q=run(pts,25,6,9.3).cut(cyl(0,0,48,6.96,14))
    at('Hose','9 PCV outlet 10 in','P099-63',q,'#9c4938',134*Z)
if __name__=='__main__':
    housing()
    filler()
    crank_valve()
    save_study('OilFiller',.042,check_fit)
