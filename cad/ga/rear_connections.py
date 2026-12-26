"""1974 GA rear connections. All coordinates use the axle-registered car."""
from front_comparison import *
from bench import save_study
from assembly import check_fit
from front_systems import path,run,length_fit
from core import panel
from ga_exhaust import sweep

dark='#363a3f'
shell='#585d61'
warm='#a57750'
hanger='Hanger trial'
heater='Auxiliary heater blower'
feed='Rear fuel plumbing'

def socket():
    # Mouth clearance study. Preserve the nominal sphere and outside diameter.
    q=cyl(2107,-131,130,12,23).cut(Part.makeSphere(9.12,V(2107,-131,141)))
    return q.cut(Part.makeCone(11.22,7.9,10,V(2107,-131,129),Z))

def bracket():
    # Rear view, actual inner flange studs at Y +/-288, Z32. Shell is 2 mm.
    half=[(0,151),(78,151),(99,143),(287,48),(300,35),(300,21),(276,21),
          (235,36),(115,87),(78,97),(0,99)]
    outline=half+ [(-y,z) for y,z in half[-2:0:-1]]
    outline=outline[1:]
    mount=yz(2309,outline,[14,30,15,7,3,4,20,38,24,50,24,38,20,4,3,7,15,30,14],2)
    for s in [-1,1]:
        mount=mount.cut(axle(2307,s*74,133,4.45,7))
        # Side-entry hook at the end of each arm.
        mount=trim(mount,[axle(2306,s*288,32,4.6,9),box(2306,288 if s>0 else -308,27.4,9,20,9.2)])
        def rib(w,l,x1,x2):
            a=spun(rect(l,w,w/2-.2,x1),V(1,1,1),120)
            b=spun(rect(l-9,w-7,(w-7)/2-.2,x2),V(1,1,1),120)
            return moved(spun(Part.makeLoft([a,b],True,True),X,-s*25),V(0,s*179,86))
        mount=mount.fuse(rib(19,164,2309.4,2303)).cut(rib(16,161,2311.4,2305))
    add('BraceTrial','GA stamped muffler hanger - flange registration','P161-08',
        mount, dark, -100*X,hanger)
    # The two washer stacks sit on top of the hanger in this comparison.
    parts_file=zipfile.ZipFile(dest/'GAExhaust.FCStd')
    for side in ['L3','R1']:
        for tag,pet,d in [('Washer','P161-13',-150),('Nut','P161-15',-195)]:
            k='Joint'+tag+side
            add('Brace'+tag+side,tag+' on hanger '+side,pet,moved(unpack(parts_file,k),-2*X),
                turned if tag=='Washer' else brass,d*X,hanger)

def plumbing():
    def part(k,label,row,q,c,d):
        add('Route'+k,label,row,q,c,d,feed)
    def hose(pts,r,length):
        assert abs(path(pts,r).Length-length)<.0001
        return run(pts,r,3.65,6)
    # Preserve the forward run, sleeves and firewall station from FrontCircuits.
    points=[V(-219,66,43),V(700,66,43),V(933,66,26),V(1144,66,26),V(1144,248,26),
            V(1170,300,180),V(1255,363,236),V(1377,363,239),V(1377,394,239)]
    part('Tunnel','Return line through tunnel to rear tee','P152-24',run(points,17,3,4),'#b2aa88',-75*Z)
    line=ring(6,4.12,381,65).cut(cyl(0,0,432,4.8,16))
    part('Tee','65 mm tunnel return connection','P152-37',moved(along(line),V(1377,0,239)),rubber,65*Y)
    # Sockets expand locally at the nipples. Centre-line lengths include engagement.
    def layout(w):
        return [V(1367,456,239),V(1367-w,456,239),V(1367-w,478,239),V(1367-w,478,283),V(1376,478,283)]
    pts=length_fit(layout,10,150,32,72)
    q=hose(pts,10,150).cut(axle(1353,456,239,4.8,15))
    part('Branch','150 mm branch from engine return','P152-40',q,rubber,-55*X)
    shelf=unpack(zipfile.ZipFile(dest/'EngineServices.FCStd'),'PumpShelf')
    for k,y,level,row in [('Pressure',456,387,'P153-19'),('Return',478,422,'P153-35')]:
        pts=([V(1356,y,254),V(1321,y,254),V(1292,432,254),V(1292,432,287)] if k=='Pressure' else [V(1363,y,283)])
        pts.extend([V(1391,y,287 if k=='Pressure' else 283),V(1391,y,level),V(1391,345,level)])
        part(k,k+' line through RH engine shelf',row,run(pts,14,2.6,3.5),iron,75*X)
        shelf=shelf.cut(cyl(1391,y,309,7.5,10))
        seal=lathe([(3.6,307),(6,307),(9.5,310),(9.5,312.8),(7.5,312.8),(7.5,314),
                    (9.5,314),(9.5,316),(6,319),(3.6,319)])
        part('Boot'+k,'Shelf sleeve - '+k,'P153-46',moved(seal,V(1391,y,0)),rubber,48*Z)
    part('Shelf','RH shelf with two fuel line passages','P294-11',shelf,'#89a5b1',128*Z)
    def high(w):
        return [V(1391,358,387),V(1391,263,387),V(1391+w,263,362),V(1391+w,308,362)]
    def low(w):
        return [V(1391,358,422),V(1391,132,422),V(1391+w,-43,414),
                V(1391+w,-267,387),V(1515,-267,387)]
    part('Rail','210 mm hose toward RH rail','P153-31',hose(length_fit(high,18,210,45,160),18,210),
         rubber,87*Z)
    part('Regulator','820 mm hose toward LH regulator','P153-43',hose(length_fit(low,26,820,164,330),26,820),
         rubber,120*Z)

def blower():
    def piece(k,title,q,c,d,row='P169-56'):
        add('Aux'+k,title,row,q,c,d,heater)
    p=V(1712,-479,391)
    def local(k,title,q,c,d,row='P169-56'):
        piece(k,title,moved(q,p),c,d,row)
    # Single tangential discharge. A removable motor plate closes the scroll.
    def scroll(t):
        center=cyl(0,0,-32+t,74-t,64-2*t)
        mouth=slab(112,61-2*t,4,-32+t,64-2*t,-54,43.5)
        return center.fuse(mouth).removeSplitter()
    housing=scroll(0).cut(scroll(2)).cut(cyl(0,0,-36,49,9)).cut(cyl(0,0,27,41,9))
    housing=housing.cut(box(-113,15.5,-30,7,56,60))
    local('Scroll','Pressed blower housing with underside inlet',housing,dark,-87*Z)
    local('Motor','Motor and rolled mounting flange',lathe([(0,32),(50,32),(50,35),(38,35),(38,78),
          (35,82),(20,82),(20,85),(8,85),(8,89),(0,89)]),iron,95*Z)
    local('Rotor','Centrifugal wheel and hub',joined(cyl(0,0,22,59,3),[
          cyl(0,0,24,7,8),ring(59,53,-23,3),
          *[spun(box(52,-1,-21,6.6,1.7,44),Z,i*12) for i in range(30)]]),turned,60*Z)
    # Round 55 mm cuff at the rectangular blower outlet.
    neck=axis_x(ring(27.4,25.6,-145,35),0,43.5,0)
    face=panel(-114,43.5,0,61,64,5,4).cut(axle(-116,43.5,0,25.6,9))
    local('Spout','Single round outlet adaptor',neck.fuse(face),shell,-73*X)
    base=slab(42,14,4,314,8,1628,-485)
    base=joined(base,[box(1610,-489,321,36,8,36),slab(40,87,4,352,7,1628,-447)])
    # Relieve the inside edge at the small rise in the stamped shelf.
    base=base.cut(shape('R10L'))
    piece('Pad','Rubber blower saddle',base,rubber,-63*Z,'P169-57')
    clip=yz(1618,[(-471,359),(-471,424.5),(-400,424.5),(-400,359),
                  (-401.5,359),(-401.5,423),(-469.5,423),(-469.5,359)],
                  [0,4,4,0,0,2.5,2.5,0],17)
    piece('Strap','Bent outlet retaining clip',clip,turned,64*Z,'P169-58')
    def route(top):
        return [V(1585,-435.5,391),V(1480,-435.5,391),V(1450,-435.5,top),
                V(1334,-341,top),V(1334,-341,331)]
    pts=length_fit(route,45,460,468,577)
    piece('Hose','55 x 460 mm auxiliary hot-air hose',run(pts,45,27.5,30.5),warm,125*Z,'P169-60')
    for i,(x,y,z) in enumerate([(1575,-435.5,391)],1):
        band=joined(ring(31.6,30.5,-4.5,9),[slab(16,6,2,-5,10,0,33.7)])
        if i==1:band=spun(band,Y,90)
        piece('Clamp'+str(i),'Hose band '+str(i),moved(band,V(x,y,z)),turned,53*Y,'P170-01')
    for s,h in [(-1,'L'),(1,'R')]:
        x=1334 if s<0 else 1340
        # The lower S duct and fan-shroud port still require a measured section.
        pts=([V(x,-341,346),V(x,-341,264),V(1397,-332,230),V(1397,-253,181),V(1397,-253,150)]
             if s<0 else [V(x,326,346),V(x,326,265),V(1354,329,223),V(1354,329,200)])
        q=run(pts,33,25.5,27.4)
        piece('Pipe'+h,'Hot-air J pipe '+h,q,shell,s*82*Y,'P168-54' if s<0 else 'P168-63')
    piece('Cap','Closed passenger-side inlet',moved(lathe([(27.55,327),(30,327),(30,349),
          (0,349),(0,346),(27.55,346)]),V(1340,326,0)),rubber,81*Z,'P168-63')

if __name__=='__main__':
    bracket()
    plumbing()
    blower()
    add('TrialSocket','Selector socket with flared stem relief','P274-61',socket(),'#e1d8b9',65*Y,'Socket trial')
    save_study('RearConnections',.075,check_fit)
