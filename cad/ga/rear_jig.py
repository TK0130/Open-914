"""Separate static body-side alternative. No alignment, travel or load case."""
from returns_fit import *
from shim_kit import local,picks,shim

lower=[(1450,111),(1490,111),(1510,112),(1540,119),(1560,124),
       (1590,134),(1610,141),(1675,163),(1700,172),(1720,180),(1800,216),(1900,250)]
seat=122
datum=V(1576,710,seat)
centres=[datum+spun_point for spun_point in
         [V(v.x,-v.y,0) for v in (local(*picks[k]) for k in ('toe','top','large'))]]

def pad():
    # PP318IL / IR: flared outer corner, three drawn pads on a hollow tray.
    flange=[(1475,608),(1594,608),(1596,683),(1585,710),(1510,730),(1474,724),(1466,690)]
    q=profile([V(x,y,138.1) for x,y in flange],9,2.2*Z)
    base=[(1482,618),(1587,618),(1591,683),(1581,705),(1510,725),(1479,720),(1471,690)]
    def draw(stations):
        return Part.makeLoft([outline([V(1532+(x-1532)*k,670+(y-670)*k,z)
                        for x,y in base],11*k) for z,k in stations],True,True)
    q=q.fuse(draw([(138.2,1),(137,.98),(126,.929),(124.8,.916),(124.3,.90)]))
    q=q.cut(draw([(141,.973),(138,.951),(127.5,.897),(126.5,.88)]))
    for v in centres:
        boss=lathe([(0,0),(11,0),(12,.8),(12,2.3),(11,5),(11,15.2),(10,16.2),(0,16.2)],
                   [0,0,.28,.32,.6,.4,.25,0])
        q=q.fuse(moved(boss,v)).cut(Part.makeCylinder(4.25,20,v-Z))
        q=q.cut(Part.makeCone(5.25,4.25,1,v))
    fold=strip([V(1483,y,z) for y,z in [(616,139.2),(609.1,139.2),(609.1,195)]],103*X,2.2,4)
    q=q.cut(box(1483,605,136,103,9,6)).fuse(fold)
    for x in (1485,1581):
        rib=profile([V(x,y,z) for y,z in [(609,139),(609,187),(622,174),(641,139)]],2,2.2*X)
        q=q.fuse(rib)
    return q.removeSplitter()

def populate():
    for key,make in [('R08',pad),('R07',lambda:moved(spun(inner(True),X,90),V(pivot_x,419.2,74))),
                     ('R06',lambda:rail(join,True,598,lower).common(box(1000,300,-50,1463,520,800))),
                     ('Shim',lambda:moved(spun(shim(3),X,180),datum))]:
        right=make()
        print(key,right.optimalBoundingBox(False),len(right.Solids),right.isValid(),flush=True)
        for s,n in [('R',1),('L',-1)]:
            r=rows[key+s] if key!='Shim' else dict(name='3 mm example shim '+s,row='P242-23',
                                                   color='#b1b8c1',offset=(0,0,-55))
            q=right if n==1 else right.mirror(O,Y)
            add('Jig'+key+s,r['name']+' (trial)',r['row'],q,r['color'],V(*r['offset']),'Rear mount trial')
if __name__=='__main__':
    populate()
    save_study('Mounts',.035,check_fit)
