"""1974 914 pivot stack and lamp carrier. All coordinates in the revised front bay frame."""
from assembly import check_fit
from bench import *
from tub_check import read_set,rows
from stations_fit import dx_f
import nose_panel
pivot=V(-991+dx_f,0,457)
beam=V(-1148+dx_f+6.8,522,492)
steel='#929ea5'
gold='#bcaa73'
red='#bd4936'
black='#323739'
pockets='Lamp mounting panels'
hardware='Lamp pivot hardware'
bearing='Lamp pivots'
optics='Moving headlamps'
points={'Inner':[(-15,-63),(15,-63),(0,-34)],'Outer':[(0,-51),(0,-25)]}

def both(k,name,row,q,col,d,group):
    for s in 'RL':
        a=q if s=='R' else q.mirror(O,Y)
        add('Lift'+k+s,name+' '+s,row if isinstance(row,str) else row[s],a,col,
            d if s=='R' else V(d.x,-d.y,d.z),group)

def end_trial(web):
    # The old rear-facing tabs run through the lens arc. Keep the lower
    # port field and the lamp shelf lands. Trial draw beneath each brow.
    for n in (1,-1):
        web=web.cut(box(-1160,431 if n>0 else -731,234,200,300,200))
        def section(y,depth):
            x=-1080.6
            # A closed thin section preserves the mating edges of the lower field.
            pts=[(x-.6,234),(x-.6,243),(x-depth-.6,318),(x-depth-.6,367),
                 (x-depth-10,367),(x-depth-10,368.2),(x-depth+.6,368.2),
                 (x-depth+.6,318.4),(x+.6,243.4),(x+.6,234)]
            return outline([V(u,y*n,z) for u,z in pts],[0,0,0,2,0,0,3.2,0,0,0])
        # Keep a flat lap at the inboard edge. The original plan bend is
        # applied downstream at Y 457, before mirroring the assembly.
        profiles=[section(y,d) for y,d in [(431,0),(442,7),(457,16),(485,24),
                                           (530,36),(575,44),(615,46),(625,46)]]
        end=Part.makeLoft(profiles,True,True)
        for z in (270,338):end=end.cut(cyl(-1160,565*n,z,7,145,X))
        web=web.fuse(end)
    return web.removeSplitter()

def panels(s):
    # Extend the splash cheek to carry the two-hole pivot. The old pocket
    # stops at Z 326. Continue its plane across to the back return.
    cheek=profile([V(x,631.4,z) for x,z in [(-914,316),(-902,316),(-883,340),
           (-860,351),(-860,437),(-865,440),(-900,440),(-914,420)]],
           [2,3,7,3,2,2,7,9],Y*1.2)
    s=s.fuse(cheek)
    for tag,y in [('Inner',388),('Outer',631.4)]:
        for x,z in points[tag]:
            s=s.cut(cyl(pivot.x+x,y-1,pivot.z+z,4.4,4,Y))
    both('Well','Headlamp casing with pivot lands',{'R':'P297-27','L':'P297-24'},
         s.removeSplitter(),red,Y*122,pockets)

def pivot_set(tag):
    inner=tag=='Inner'
    y=389.2 if inner else 631.4
    sign=1 if inner else -1
    # Local +Z points toward the carrier. Backing plate sits outside
    # the well. Screws enter from the trunk or wheelhouse.
    def install(k,name,row,q,c,d,g):
        a=moved(spun(q,X,-90*sign),V(pivot.x,y,pivot.z))
        both(tag+k,name,row,a,c,d*sign*Y,g)
    def plate(path,r,z,t):
        return profile([V(x,-sign*h,z) for x,h in path],r,Z*t)
    if inner:
        path=[(-24,-72),(24,-72),(24,-60),(8,-28),(-8,-28),(-24,-60)]
        radii=[6,6,5,5,5,5]
        arm=[(-24,-72),(24,-72),(24,-60),(9,-28),(9,8),(-9,8),(-9,-28),(-24,-60)]
        rr=[6,6,6,16,7,7,16,6]
    else:
        path=[(-9,-60),(9,-60),(9,-16),(-9,-16)]
        radii=6
        arm=[(-9,-60),(9,-60),(9,-11),(-9,-11)]
        rr=7
    back=plate(path,radii,-3.2,2)
    main=plate(arm,rr,0,4.5)
    # Keep the outboard plate clear of the rotating tube by stepping its
    # upper neck outside the wall. The fitted shoulder faces the sleeve.
    if not inner:
        neck=plate([(-8,-15.5),(8,-15.5),(8,6.5),(-8,6.5)],4,-5.7,5)
        bridge=plate([(-7,-16),(7,-16),(7,-9),(-7,-9)],1.5,-4,8)
        main=main.fuse(neck).fuse(bridge).removeSplitter()
    end=21.6 if inner else .45
    rootz=4.5 if inner else -.7
    shoulder=lathe([(0,rootz-.3),(7,rootz-.3),(7,end-.6),(6.4,end),(3.95,end),
                    (3.95,end+10.8),(3.35,end+11.4),(0,end+11.4)])
    main=main.fuse(shoulder)
    # A plain minor diameter represents the male thread. The coaxial
    # tapping in the bracket is a clearance proxy, with no thread mesh.
    for i,(x,h) in enumerate(points[tag],1):
        pt=V(x,-sign*h,0)
        main=main.cut(moved(cyl(0,0,-7,2.55,13),pt))
        back=back.cut(moved(cyl(0,0,-4,3.35,8),pt))
        # Recessed head and ten inward teeth on the J6.4 lock washer.
        screw=lathe([(0,-2.9),(4.7,-2.9),(5,-2.6),(5,0),(2.48,0),
                     (2.48,9.6),(2.1,10),(0,10)],[0,.2,.2,.2,.18,0,0,0])
        screw=screw.cut(hexagon(4,-4,2.9))
        washer=lathe([(3.2,0),(5.5,0),(5.5,.7),(3.2,.7)])
        for a in range(0,360,36):
            washer=washer.cut(spun(box(2.9,-.19,-1,1.45,.38,3),Z,a))
        for key,q,code,c,off in [('Screw',screw,'44',steel,-94),('Washer',washer,'48',gold,-68)]:
            q=moved(q,-3.9*Z)
            install(key+str(i),tag+' pivot '+key.lower()+' '+str(i),'P444-'+code,moved(q,pt),c,off,hardware)
    install('Plate',tag+' pivot backing plate','P444-'+('42' if inner else '40'),back,gold,-39,bearing)
    install('Pin',tag+' pivot bracket and journal','P444-'+('38' if inner else '34'),main.removeSplitter(),steel,36,bearing)
    # Flanged replaceable sleeve. PET supplies only the parent bracket row.
    z=21.92 if inner else .55
    sleeve=lathe([(4,z),(6.4,z),(6.4,z+.8),(5.45,z+.8),(5.45,z+9),(4,z+9)],
                 [.12,.23,.15,.12,.25,.2])
    install('Bush',tag+' pivot bushing','P444-'+('38' if inner else '34'),sleeve,'#e2d4af',69,bearing)

def pod(ref):
    for k in ('L01','L02','L03'):
        r=rows[k+'R']
        q=moved(ref[k+'R'],App.Rotation(Y,-60).multVec(X*6.8))
        both(k,r['name'].removesuffix(' R'),{s:rows[k+s]['row'] for s in 'RL'},q,r['color'],
             {'L01':-95*X,'L02':-140*X,'L03':-40*X}[k],optics)
    # Work in the deployed beam frame. Keep the bellcrank, rod journal
    # and cross tube registered to the previous linkage throughout.
    def closed(q):return spun(moved(q,beam),Y,-60,pivot)
    frame=moved(spun(ref['L05R'],Y,60,pivot),-beam)
    for sign in (-1,1):
        frame=frame.cut(box(-8,sign*99-13,-26,11,26,61))
        ear=box(3,-102 if sign<0 else 91,-14,2,11,28)
        frame=frame.fuse(ear)
    for y in (-111,98):
        frame=frame.cut(cyl(150.2,y,-35,5.5,13,Y))
    both('L05','Shortened lamp carrier and reamed tube',{'R':'P444-26','L':'P444-24'},
         closed(frame.removeSplitter()),gold,Z*80,optics)
    # Rolled black surround. The front opening follows the sealed beam
    # band. The shallow tapered wings wrap the sides of the aiming bowl.
    mask=turn([(91.8,-12),(97,-12),(100,-10),(100,-7),(97.5,-7),(96.5,-9.5),
               (93,-9.5),(93,-6.5),(91.8,-6.5)],[.45,1.3,1,.45,.4,.45,.35,.4,.3])
    for n in [-1,1]:
        wing=profile([V(x,n*103.4,z) for x,z in [(-7,-39),(-7,33),(23,31),(104,-8),
                         (125,-22),(125,-43),(60,-53),(10,-49)]],
                     [5,4,8,8,6,6,8,6],1.4*n*Y)
        if n<0:wing=wing.cut(cyl(81.33,-106,.3,11.3,4,Y))
        for x in (36,48,60):
            wing=wing.cut(moved(spun(slab(6,28,2.9,-2,5),X,90),V(x,n*104,-23)))
        for x,h in [(10,-21),(98,-24)]:wing=wing.cut(cyl(x,n*104-3,h,2.2,7,Y))
        link=profile([V(x,n*y,-15) for x,y in [(-10,96),(-10,102),(-7,104.8),
                       (5,104.8),(5,103.4),(-5,103.4),(-7,101),(-7,96)]],
                       [0,1,1,0,0,1,1,0],30*Z)
        mask=mask.fuse(wing.fuse(link))
    both('L04','Black headlamp surround with vented cheeks',{'R':'P445-20','L':'P445-19'},
         closed(mask.removeSplitter()),black,-180*X,optics)

def make():
    ref=read_set(dest/'FrontBayFit.FCStd')
    panels(ref['BayPocketR'])
    for tag in points:pivot_set(tag)
    pod(ref)
    nose_panel.pressing(end_trial)
    q,_=parts.pop('NosePanel')
    add('LiftNose','Front panel with formed lamp reliefs','P297-07',q,red,-95*X,pockets)

if __name__=='__main__':
    make()
    save_study('LampMount',.085,check_fit)
