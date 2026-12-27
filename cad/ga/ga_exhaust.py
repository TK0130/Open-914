"""1974 GA exhaust and filter study in the registered car frame, millimetres."""
from front_comparison import *
from bench import save_study
from assembly import check_fit
from front_systems import path,run
from timing import ways,on_y
from carrier import nut
from core import panel

tube_color='#928575'
sheet='#a8a499'
paint='#676d71'
collar='#b59a74'
filter_group='Filter and return branch'
muffler_group='GA muffler'
flange_group='Exhaust joints'
# Header axes come from the same local stations and bank transform as castings.py.
def ports(s):
    xs=[sum(on_y(p,n,242).x for _,x,p,n in ways() if x*t>0)/2 for t in (-1,1)]
    return sorted(datum.x+s*(x-20) for x in xs)

def sweep(pts,r,bend):
    wire=path(pts,bend)
    profile=Part.Wire([Part.makeCircle(r,pts[0],pts[1]-pts[0])])
    return wire.makePipeShell([profile],True,False)

def flange(x,s,d,ri,clear):
    # Common outline and pierced pattern, looking aft.
    y=s*334
    q=yz(x,[(y+u,52+v) for u,v in [(-60,-31),(60,-31),(48,11),(13,37),
                                  (-13,37),(-48,11)]],[9,9,12,10,10,12],d)
    holes=[axle(x-1,y+j,52,ri,d+2) for j in (-23,23)]
    holes.extend(axle(x-1,y+j,52+k,clear,d+2) for j,k in pattern)
    return trim(q,holes)
pattern=[(-46,-20),(0,26),(46,-20)]

def exchanger(s,h,xs=None):
    pet='P167-20' if s<0 else 'P167-30'
    def part(k,title,q,c,d,row=pet):
        add('HX'+k+h,title+' '+h,row,q,c,d,'Heat exchanger '+h)
    if xs is None:xs=ports(s)
    necks=[]
    for i,(x,id) in enumerate(zip(xs,'AB')):
        # Dog-leg the forward primary around the second exhaust port.
        y=242*s
        c=305-i*63
        aft=357-i*46
        pts=[V(x,y,118),V(x,y,52)]
        if not i:pts.append(V(x+79,c*s,52))
        pts.extend([V(1715,c*s,52),V(1880,(c+57)*s,52),V(1960,(c+57)*s,52),
                    V(2090,(c+35)*s,52),V(2240,s*aft,52),V(2320,s*aft,52)])
        q=run(pts,30,14.9,16.8)
        part('Pipe'+id,'Formed exhaust primary '+id,q,tube_color,V(0,s*(75-135*i),-95))
        necks.append(sweep(pts[:3],17.05,30))
        part('Seal'+id,'Exhaust port sealing ring '+id,moved(ring(16.96,14.2,118,2),V(x,y,0)),collar,
             62*Z,'P168-08')
        lug=slab(45,76,15,106,8,x,y)
        lug=trim(lug,[cyl(x,y,104,16.8,12)]+[cyl(x,y+t*27,104,4.3,12) for t in (-1,1)])
        part('Ear'+id,'Two-hole port flange '+id,lug,iron,-55*Z)
    # Two pressed halves. Widen at the second port, then follow the S bend.
    stations=[(1454,286,144),(1715,286,144),(1880,331,128),(1960,331,128),
              (2090,309,126),(2165,322,120),(2182,324,110)]
    def skin(t):
        sections=[spun(rect(w-2*t,62-2*t,24-t,x,s*c,52),V(1,1,1),120)
                  for x,c,w in stations]
        return Part.makeLoft(sections,True,True)
    shell=skin(0).cut(skin(1.25))
    # Inboard and outboard pinch weld returns, one on each pressing.
    returns=[]
    for sign in (-1,1):
        lines=[(x,s*(y+sign*(w/2-.4))) for x,y,w in stations]
        poly=lines+[(x,y+s*sign*5.4) for x,y in lines[::-1]]
        returns.append(Part.Face(Part.makePolygon([V(x,y,50.8) for x,y in poly+[poly[0]]])).extrude(2.4*Z))
    shell=joined(shell,returns)
    top=shell.common(box(1420,-500,52,800,1000,65))
    part('Upper','Upper heater jacket with entry reliefs',trim(top,necks),sheet,110*Z)
    part('Lower','Lower heater jacket and seam',shell.common(box(1420,-500,0,800,1000,52)),sheet,-162*Z)
    # Short rear closure sits in the pressing. Both pipes are straight segments here.
    end=panel(2182,s*324,52,110,62,24,1.5)
    for i in range(2):
        a=V(2090,s*(340-i*63),52)
        b=V(2240,s*(357-i*46),52)
        end=end.cut(Part.makeCylinder(17.1,(b-a).Length,a,b-a))
    part('End','Twin exit closing plate',end,iron,76*X)
    entry=panel(1452.5,s*286,52,144,62,24,1.5).cut(axle(1451,s*311,52,28,5))
    part('Front','Air outlet end plate',entry,iron,-60*X)
    part('Rear','Twin port three-bolt flange',flange(2311,s,9,16.8,4.4),iron,55*X)
    add('HXGasket'+h,'GA silencer gasket '+h,'P162-47',flange(2320,s,1.5,17.5,4.5),
        '#766d64',87*X,flange_group)
    # The flapper inlet stations use the duct arc from engine_services.heating.
    fy=s*(540+104-(2-pi/2)*56-(260 if s<0 else 290))
    pts=[V(1314,fy,156),V(1373,fy,156),V(1430,s*311,52),V(1452.5,s*311,52)]
    elbow=run(pts,29,28,29.8).fuse(axis_x(ring(31.5,29.7,1314,5),0,fy,156)).removeSplitter()
    part('Elbow','Hot air connection to flapper',elbow,iron,V(-75,0,85),
         'P167-43')

def muffler():
    def body(k,title,q,color,d):
        add('Silencer'+k,title,'P161-29',q,color,d,muffler_group)
    def drum(t):
        # Rolled transverse can with spun ends. Axis along vehicle Y.
        a=470-t
        r=90-t
        profile=[(0,-a),(r,-a),(r,a),(0,a)]
        return moved(along(lathe(profile,[0,53-t,53-t,0])),V(2512,0,115))
    outer,inner=drum(0),drum(1.5)
    shell=outer.cut(inner)
    for s,h in [(-1,'L'),(1,'R')]:
        body('Flange'+h,'GA silencer inlet flange '+h,flange(2321.5,s,9,16.8,4),iron,105*X)
        for i,off in enumerate([-23,23]):
            y=s*(334+off)
            shell=shell.cut(axle(2380,y,52,16.8,140))
            neck=axis_x(ring(16.8,14.9,2321.5,170),0,y,52)
            body('Port'+h+str(i+1),'Inlet neck '+h+str(i+1),neck,tube_color,V(100,0,65*(2*i-1)))
        for i,(j,k) in enumerate(pattern,1):
            label=h+str(i)
            def fix(tag,title,n,q,color,dx):
                add('Joint'+tag+label,title+' '+label,n,axis_x(q,0,s*334+j,52+k),
                    color,dx*X,flange_group)
            stud=lathe([(0,2299.5),(3.45,2299.5),(4,2300.05),(4,2329.95),(3.45,2330.5),(0,2330.5)])
            fix('Stud','M8 x 31 silencer stud','P161-42',stud,gun,-80)
            fix('Washer','8.4 mm flange washer','P161-13',ring(8,4.2,2309.4,1.6),turned,-118)
            fix('Nut','M8 self-locking flange nut','P161-15',nut(13,4,2302.9,6.5),brass,-155)
    shell=shell.cut(bore(2512,-486,99,24,26))
    body('Can','Transverse silencer casing, open interior',shell,paint,210*X)
    # Folded horizontal lip around the pressed halves, interrupted at outlet.
    seam=slab(191,951,58.5,113.8,2.4,2512,0).cut(slab(180,940,53,113,5,2512,0))
    seam=seam.cut(box(2488,-485,110,48,20,10))
    body('Lip','Folded silencer perimeter seam',seam,iron,116*Z)
    # Existing apron has an R57 opening at Y -585 and Z 99.
    pts=[V(2512,-470,99),V(2512,-585,99),V(2740,-585,99)]
    body('Bend','Left outlet elbow',run(pts,74,22.5,24),iron,-130*Y)
    tip=lathe([(22.5,2740),(24,2740),(24,2846),(24.6,2848),(24,2849),
               (22.9,2849),(22.5,2848)],.28)
    add('SilencerTip','48 mm polished outlet sleeve','P161-41',axis_x(tip,0,-585,99),bright,150*X,muffler_group)

def filtration():
    # KL 11 service replacement. MAHLE table gives a 45 x 64 body, 51.5
    # maximum diameter, 100 overall length and two 8 mm barbs.
    def part(k,title,row,q,c,d):
        add('FuelRear'+k,title,row,q,c,d,filter_group)
    x=1236
    z=269
    radius=31
    start=456+(1422-x)-(2-pi/2)*radius-300
    center=start-37
    def at(q):return moved(along(q),V(x,center,z))
    lower=lathe([(3,-50),(3.5,-50),(4.35,-48),(4.35,-46.8),(4,-46),(4,-33),
                 (5,-32),(22.5,-32),(22.5,0),(21,0),(21,-30),(3,-30)],
                [0,0,.25,.25,.25,.25,.25,2,0,0,1,0])
    upper=lathe([(21,0),(22.5,0),(22.5,32),(5,32),(4,33),(4,46),(4.35,46.8),
                 (4.35,48),(3.5,50),(3,50),(3,30),(21,30)],
                [0,0,2,.25,.25,.25,.25,.25,0,0,0,1])
    for name,title,q,c,d in [('Bowl','Inlet bowl',lower,'#e5dcc1',-80),
                             ('Cap','Outlet cap',upper,'#b0b1a9',80),
                             ('Crimp','Crimped filter rim',lathe([(22.5,-2),(25.75,-2),(25.75,2),(22.5,2)],[0,1,1,0]),bright,40)]:
        part(name,'KL 11 replacement - '+title,'P152-50',at(q),c,d*Y)
    lines=[V(x,start,z),V(x,456,z),V(1422,456,z)]
    assert abs(path(lines,radius).Length-300)<1e-5
    pipe=run(lines,radius,3.5,6)
    # Model expanded ends over the barbs. Do not prescribe installation dimensions.
    pipe=pipe.cut(bore(x,start-1,z,4.45,15)).cut(axle(1405,456,z,5.45,18))
    part('Suction','300 mm filter to pump S hose','P152-57',pipe,rubber,65*Z)
    # Tapered intake end at the 10 mm tunnel feed and 8 mm filter nipple.
    intake=[V(1144,38,26),V(1204,38,26),V(1204,38,173),V(x,155,z),V(x,center-37,z)]
    pipe=run(intake,28,4.5,7.5).cut(axle(1143,38,26,5.08,18))
    part('Intake','Moulded intake hose to filter','P152-47',pipe,rubber,-96*Y)
    # PET 201-10. Unconnected ends face the missing engine bay fuel pipes.
    tee=lathe([(0,-23),(3.6,-23),(4.4,-21),(4,-19),(4,-10),(4.7,-9),
               (4,-8),(4,-6),(5.5,-6),(5.5,6),(4,6),(4,8),(4.7,9),
               (4,10),(4,19),(4.4,21),(3.6,23),(0,23)])
    tee=axis_x(tee,1377,456,239)
    side=lathe([(0,0),(3.6,0),(4.4,2),(4,4),(4,13),(4.7,14),(4,15),(4,22),(0,22)])
    tee=tee.fuse(moved(along(side),V(1377,433,239)))
    tee=trim(tee,[axle(1350,456,239,2.8,55),bore(1377,432,239,2.55,24)])
    part('Tee','Three-way return connector','P152-61',tee,paint,-67*Y)
    for name,length,height,row in [('Bypass',35,239,'P153-06'),('Delivery',80,254,'P152-38')]:
        q=ring(6,3.5,1422-length,length).cut(cyl(0,0,1405,4.45,18))
        if length==35:q=q.cut(cyl(0,0,1386,4.8,15))
        part(name,str(length)+' mm pump '+name.lower()+' hose',row,axis_x(q,0,456,height),rubber,-98*X)

if __name__=='__main__':
    for s,h in [(-1,'L'),(1,'R')]:
        exchanger(s,h)
    muffler()
    filtration()
    save_study('GAExhaust',.08,check_fit)
