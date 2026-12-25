"""Trial 1974 steel spare installation, lower bulkhead and front tow attachment."""
from assembly import check_fit
from bench import *
from tub_check import shape,read_set
from front_bay import pan

tilt=13.71
wheel=V(-733,0,196.245)
bolt_x=-723.
eye_x=-973.
paint='#b44635'
gold='#c2a970'
steel='#879aa1'
wheels='Spare wheel installation'
towing='Front tow attachment'
floor='Spare wheel panels'

def divider():
    # Preserve the original top return and wheelhouse end flanges. Re-form
    # the lower centre within the two outside seams. Dimensions are trials.
    old=shape('F04')
    z=472.
    cut=box(-570,-382,100,290,764,z-100)
    surround=old.cut(cut)
    # Recover the flat section between the old pressed fields.
    section=next(w for w in old.slice(Z,z) if w.BoundBox.YLength>740)
    b=section.optimalBoundingBox(False)
    top=(b.XMin+b.XMax)/2
    slope=math.tan(math.radians(12.55))
    def station(y,base,d):
        # The shoulders lead back to the preserved upper return. A small
        # offset across Y represents the two paired pressed stiffeners.
        mid=base+7+d
        path=[(base,167),(base,183),(mid,216),(mid,335),(top-11+d,422),
              (top-4*slope,468),(top+2*slope,474)]
        if abs(y)==382:path=[(top+(h-z)*slope,h) for _,h in path]
        return outline([V(x+u,y,h) for u,q in [(-.615,path),(.615,path[::-1])]
                        for x,h in q],0)
    table=[(0,-393,0),(26,-393,0),(34,-393,4),(45,-393,4),(53,-393,0),
           (95,-393,0),(143,-408,0),(184,-428,0),(203,-443,0),
           (216,-456,4),(228,-470,4),(239,-482,0),(263,-512,0),(291,-529,0),
           (310,-532,0),(353,-532,0),(382,-532,0)]
    stations=[station(a,b,c) for a,b,c in [(-a,b,c) for a,b,c in table[:0:-1]]+table]
    sheet=Part.makeLoft(stations,True,True).common(cut)
    # Interrupted feet straddle the existing reinforcement beads.
    for y,x in [(-335,-532),(-47,-393),(32,-393),(335,-532)]:
        foot=strip([V(a,y-15,h) for a,h in [(x,180),(x,158.6),(x+13,158.6)]],30*Y,1.2,3)
        sheet=sheet.fuse(foot)
    return surround.fuse(sheet).removeSplitter()

def tow():
    # Folded saddle with relieved leg ends, centered beneath the pan.
    q=strip([V(-56,y,z) for y,z in [(-34,-24),(-34,-1.25),(34,-1.25),(34,-24)]],112*X,2.5,4.25)
    for n in (-1,1):
        q=q.cut(profile([V(n*x,-45,z) for x,z in [(35,-28),(62,-28),(62,-6),(56,-6)]],3,90*Y))
    q=moved(q,V(eye_x,0,44.8))
    lug=moved(shape('F12'),(eye_x+1118)*X)
    add('StowSaddle','Front towing lug bracket','P292-07',q,steel,-95*Z,towing)
    add('StowEye','Two-hole front tow lug','P291-13',lug,gold,-168*Z,towing)

def install(q):
    # The outside of the rim faces down. Pitch the rear shoulder up over the shelf.
    return moved(spun(spun(q,X,180),Y,-tilt),wheel)
def spare():
    road=read_set(dest.parent/'fitments/Road.FCStd')
    add('StowRim','Spare 5.5J x 15 ET40 sport steel wheel','P251-29',install(road['Sport']),
        '#bac1c6',230*Z,wheels)
    add('StowTire','Spare 165 R15 radial tire','P251-02',install(road['Rubber']),
        '#34383c',320*Z,wheels)
    for key,k,label,h in [('Bridge','F02','Welded spare wheel bridge',50),('Nut','F02N','Captive bridge nut',23)]:
        add('Stow'+key,label,'S24',moved(shape(k),(bolt_x+942)*X),gold,h*Z,wheels)
    # Dish over the centre opening with a level screw seat. The underside
    # bears on the hub face. The diameter clears the four vented ribs.
    cup=install(lathe([(0,26),(26,26),(36,37),(46,37),(46,40),(35,40),
                       (24,29),(0,29)],[0,3,3,1,.6,3,3,0]))
    level=wheel.z-18
    cap=cyl(bolt_x,0,level-13,13,13).common(install(cyl(0,0,-40,22,67)))
    cup=cup.fuse(cap).cut(cyl(bolt_x,0,level-38,5.5,50))
    add('StowCup','Spare wheel centre clamp study','S24',cup,gold,404*Z,wheels)
    stud=lathe([(0,38),(3.6,38),(4.2,39),(4.2,level),(10,level),
                (10,level+2),(0,level+2)],[0,0,.3,.3,.4,.4,0])
    stud=stud.fuse(hexagon(17,level+2,6))
    add('StowBolt','Spare wheel retaining screw study','S24',moved(stud,bolt_x*X),steel,456*Z,wheels)
def make():
    tow()
    spare()
    add('StowDivider','Front bulkhead with lower spare relief','P297-16',divider(),paint,175*X,floor)
    add('StowPan','Spare well and tow saddle land','P291-04',pan(spare=True),paint,-80*Z,floor)
if __name__=='__main__':
    make()
    save_study('SpareFit',.09,check_fit)
