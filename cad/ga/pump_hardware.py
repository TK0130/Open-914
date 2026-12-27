"""PET 201-10 pump strap hardware and four candidate S12/9 hose clip positions."""
from front_comparison import *
from bench import save_study
from assembly import check_fit

def mounts():
    # Retain the existing strap holes and the shelf end of each anti-vibration mount.
    pump=zipfile.ZipFile(dest/'EngineServices.FCStd')
    for i,x in enumerate([1478,1520],1):
        def item(k,label,r,q,c,d):
            add('Strap'+k+str(i),label+' '+str(i),'P154-'+r,q,c,d,'Pump strap fittings')
        # The 35 mm under-head length and M5 shank are PET dimensions.
        bolt=lathe([(0,-3.5),(2,-3.5),(4.25,-2.9),(4.75,-2.15),(4.75,0),
                    (2.5,0),(2.5,34.45),(1.95,35),(0,35)],[0,.4,.8,.6,.14,0,0,0,0])
        bolt=bolt.cut(box(-6,-.64,-4,12,1.28,2.3))
        item('Screw','M5 x 35 slotted pan screw','33',moved(along(bolt),V(x,451.5,217)),bright,-51*Y)
        square=slab(8,8,.33,0,4).common(lathe([(0,0),(4.3,0),(5.8,.67),(5.8,3.33),
                                                (4.3,4),(0,4)])).cut(cyl(0,0,-1,2.5,6))
        item('Square','M5 square nut','35',moved(along(square),V(x,460.5,217)),turned,54*Y)
        # 1.6 mm washer, 1.5 mm lock and the existing nut move the nut down 3.1 mm.
        # Extend only 2.5 mm to clear the curved strap at the stud tip.
        def local(k,label,r,q,c,z):
            item(k,label,r,moved(q,V(x,470,0)),c,z*Z)
        b=lathe([(0,281.1),(2.4,281.1),(3,281.7),(3,291.8),(9.5,291.8),(10,292.3),
                 (10,311.8),(9.5,312.8),(3,312.8),(3,325),(2.3,325.7),(0,325.7)])
        local('Buffer','Rubber hanger with extended lower stud','37',b,rubber,70)
        local('Washer','6.4 mm flat washer','48',ring(6,3.2,288.4,1.6),turned,-36)
        lock=ring(5.8,3.12,286.9,1.5).cut(box(2.5,-.35,286,5,.7,4))
        local('Lock','B6 split ring','42',lock,iron,-52)
        low=moved(unpack(pump,'PumpNut'+str(i)),-3.1*Z)
        item('Nut','Lower M6 hanger nut','38',low,bright,-77*Z)

def clips():
    # Local bore Z, ears pointing +X, captive square plate at the far ear.
    wrap=ring(6.5,6,-4.5,9).cut(box(4,-3,-5,5,6,10))
    tabs=[xz(y,[(4.9,-4.5),(13.3,-4.5),(13.3,4.5),(4.9,4.5)],
             [.15,1.4,1.4,.15],.5) for y in [-3.5,3]]
    band=joined(wrap,tabs).cut(cyl(0,0,-5,6,10)).cut(bore(9.7,-6,0,1.68,12)).removeSplitter()
    screw=lathe([(0,-5.9),(2,-5.9),(2.8,-5.3),(2.8,-3.5),(1.5,-3.5),
                 (1.5,6.6),(1.1,7),(0,7)],[0,.35,.5,.12,0,0,0,0])
    screw=moved(along(screw.cut(box(-3,-.41,-6.2,6,.82,1.45))),9.7*X)
    retainer=card(3.5,9.7,0,6.1,6.8,.85,2.25).cut(bore(9.7,2,0,1.5,6))
    poses=[('D','Pump delivery',V(1415,456,254),90),('R','Pump return',V(1415,456,239),-90),
           ('Rail','Rail hose',V(1391,351,387),0),('Reg','Regulator hose',V(1391,351,422),0)]
    for tag,title,p,angle in poses:
        def orient(q):
            return axis_x(spun(q,Z,angle),0,0,0) if angle else along(q)
        for suffix,label,q,c,d in [('Band','S12/9 band',band,turned,42*Z),
                                   ('Screw','slotted screw',screw,bright,-34*Y),
                                   ('Plate','retaining plate',retainer,iron,29*Y)]:
            add('Clip'+tag+suffix,title+' '+label,'P153-53',moved(orient(q),p),c,
                (App.Rotation(Y,90).multVec(App.Rotation(Z,angle).multVec(d))
                                          if angle else App.Rotation(X,-90).multVec(d)),'Fuel hose clips')
if __name__=='__main__':
    mounts()
    clips()
    save_study('PumpHardware',.038,check_fit)
