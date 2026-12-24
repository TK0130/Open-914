"""Right sill group with the C08 aperture as the datum. Y up and Z outward."""
from pans import *
import jack
def closure():
    outline2=[(-1275,-58),(-1245,-76),(115,-76),(115,58),(-1247,58),(-1275,34)]
    s=profile([V(x,y,-1.5) for x,y in outline2],4,1.5*Z)
    # Pressings face inward. Leave two unbroken margins around the support.
    features=[(x,-9,16,6.5,6,86,0) for x in (-1190,-991,-791,-599,-394,-196)]
    s=spun(emboss(spun(s,Y,180),[(-x,y,r,h,d,l,a) for x,y,r,h,d,l,a in features],1.5),Y,180)
    # The receiver bottoms on a depressed land rather than passing through the box section.
    s=s.fuse(drawn(71,71,49,49,-1.5,-14.5,8)).cut(drawn(69,69,47,47,0,-13,6.5))
    for y,d in [(58,1),(-76,-1)]:
        # End flanges meet the inner member. Relieve the zone wrapped by the jack reinforcement.
        flange=strip([V(-1242,y+d*a,z) for a,z in [(-5,-.75),(0,-.75),(0,-25)]],1354*X,1.5,2.6)
        flange=flange.cut(box(-60,y-5,-28,120,11,32))
        s=s.fuse(flange)
    return s
def inner(left,front_port=-838):
    s=strip([V(-1275,y,z) for y,z in [(-74.5,-17),(-74.5,-111),(-62,-117),(44,-117),(56.5,-109),(56.5,-17)]],1390*X,1.5,4.8)
    # Opposite repair panels have different port stations.
    for x,w in ([(-1090,72),(-223,58)] if left else [(front_port,68),(-71,54)]):
        collar=slab(w+29,73,29,-123,6, x,-5)
        collar=edge_round(collar,4,lambda e:e.BoundBox.ZMax< -122.99)
        s=s.fuse(collar).cut(slab(w+26,70,27.5,-121.5,10,x,-5))
        s=s.cut(slab(w,42,20.5,-129,15,x,-5))
    for x in ([-762,-458,-131] if left else [-920,-612,-311]):
        s=s.fuse(slab(27,34,4,-121,4.75,x,-4)).cut(slab(24,31,3,-119.5,9,x,-4))
    for x in [-1114,-925,-754,-489,-268,-112]:
        s=s.cut(cyl(x,-79,-55,4,10,Y))
    return s
def threshold():
    s=strip([V(-1150,y,z) for y,z in [(57.875,-110),(63,-110),(63,-59),(67,-54),(67,-39),
                                               (64,-34),(64,17),(58,23),(49,23)]],1074*X,1.25,2.9)
    for x in [-1010,-774,-538,-302,-103]:
        s=s.cut(cyl(x,59,2,3.5,12,Y))
    for x,r in [(-876,5),(-513,5),(-162,11)]:
        s=s.cut(cyl(x,56,-80,r,12,Y))
    return s
def rocker():
    # Beaded upper lip, rolled lower edge, offset square access and stepped rear trim.
    s=strip([V(-1155,y,z) for y,z in [(64.2,26),(64.2,40),(59,50),(48,60.5),
                 (-49,60.5),(-67,57.5),(-77,44),(-79,7),(-84,3)]],1692*X,1,3.5)
    s=s.cut(slab(37,38,4,52,15,0,0))
    s=s.cut(profile([V(x,y,-10) for x,y in [(-1170,-98),(-1170,-56),(-848,-56),(-834,-77),(-821,-98)]],5,90*Z))
    for x in [-753,-215,417]:
        s=s.cut(cyl(x,-88,27,3.35,18,Y))
    for x in [-1115,-925,-754,-540,-329,-115,99,315,481]:
        s=s.cut(cyl(x,58,32,3,12,Y))
    for x in [-1140,521]:
        for y in [-25,25]:s=s.cut(cyl(x,y,54,2.7,12,Z))
    return s
if __name__=='__main__':
    group=[('C06',inner(False),-118*Z,steel),('C07',closure(),O,dark),('C10',threshold(),70*Y,alloy),
           ('C08',jack.receiver(),105*Z,zinc),('C09',jack.plate(),54*Z,steel),
           ('B11',rocker(),169*Z,alloy),('B12',jack.cap(),245*Z,rubber)]
    for hand in 'RL':
        out=[]
        for k,s,d,c in group:
            if hand=='L':
                if k=='C06':s=inner(True)
                s=spun(s,Y,180) if k in ('C08','C09','B12') else s.mirror(O,Z)
                d=V(d.x,d.y,-d.z)
            out.append((k+hand,s,d,c))
        export('Sills'+hand,out,{'recess_mm':13,'nominal_register_mm':30,'cover_access_mm':[37,38]})
