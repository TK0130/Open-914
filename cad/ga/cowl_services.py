"""1974 US cowl services. Millimetres in the corrected front bay."""
from assembly import check_fit
from bench import *
from tub_check import read_set
from math import atan,atan2,degrees,radians,hypot
from front_comparison import check
from wipe_path import *

black='#31373e'
grey='#51585e'
steel='#aeb6b8'
yellow='#bca36c'
red='#b34835'
ivory='#d9d6b7'
air='Air inlet box'
fan='Fresh air blower'
base='Wiper frame'
drive='Wiper linkage'
wash='Washer bottle'
pipes='Fuel tank fittings'
def local(q):
    return moved(spun(q,Y,-alpha),V(*origin))
def place(k,name,row,q,color,offset,group):
    add(k,name,row,local(q),color,offset,group)
def tube(x,y,z,ri,ro,h):
    return cyl(x,y,z,ro,h).cut(cyl(x,y,z-1,ri,h+2))
def frame(w,h,r,z,d,t,x):
    return slab(w,h,r,z,d,x).cut(slab(w-2*t,h-2*t,r-t,z-1,d+2,x))

def intake():
    # Cowl local Z=0 is the outer skin. The 16 turned louvres end at -4.6.
    seal=frame(128,310,11,-9,7.8,4.5,87).fuse(frame(132,312,14,-6,3,5,87))
    place('AirSeal','Late inlet perimeter seal','P376-10',seal.removeSplitter(),grey,110*Z,air)
    grille=slab(119,313,10,-11,2,87)
    slots=[slab(45,6,2.8,-12,4,x,y) for x in (61,113) for y in range(-144,145,9)]
    place('AirScreen','Removable slotted intake grille','P376-12',grille.cut(slots),steel,83*Z,air)
    outside=loft([(108,265,15,-78,88),(116,271,13,-54,88),(126,304,10,-14,87)])
    inside=loft([(104,261,13,-76,88),(112,267,11,-54,88),(122,299,8,-9,87)])
    rim=slab(130,318,11,-16,5,87)
    bottom=slab(114,273,16,-80,4,88)
    q=outside.fuse(rim).fuse(bottom).cut(inside)
    q=q.cut(cyl(88,0,-85,46,12))
    for sign in (-1,1):
        y=sign*114
        q=q.fuse(cyl(88,y,-108,10,29)).fuse(cyl(88,y,-106,11,3))
        q=q.cut(cyl(88,y,-109,8,36))
    place('AirBox','Tapered inlet trough with paired drain stubs','P376-06',q.removeSplitter(),black,43*Z,air)
    for i,(s,y) in enumerate(itertools.product((-1,1),(-90,0,90)),1):
        clip=strip([V(88+s*x,y-5,z) for x,z in [(55,-75.5),(59,-75.5),(59,-80.5),(53,-80.5)]],10*Y,1,1.4)
        # Individual sprung tabs on the lower seam.
        place('AirClip'+str(i),'Trough spring clip '+str(i),'P376-07',clip,yellow,54*s*X,air)
def blower():
    place('AirRing','Fan inlet sealing ring','P376-31',tube(88,0,-83,46,52,3),grey,-25*Z,fan)
    # Twin tangential outlets. Trim the stubs against the rotor cavity.
    case=cyl(88,0,-121,61,38).fuse(cyl(88,0,-104,63,3))
    for s in (-1,1):
        x=88+34*s
        case=case.fuse(cyl(x,0,-102,18,97,s*Y)).fuse(cyl(x,s*90,-102,19,3,s*Y))
    case=case.cut(cyl(88,0,-119,59,34)).cut(cyl(88,0,-90,46,10))
    for s in (-1,1):
        case=case.cut(cyl(88+34*s,0,-102,16,100,s*Y))
    case=case.cut(cyl(88,0,-125,18,10))
    place('AirScroll','Twin outlet centrifugal fan housing','P376-26',case.removeSplitter(),grey,-100*Z,fan)
    rotor=tube(88,0,-92,48,54,2).fuse(cyl(88,0,-117,54,2))
    blades=[]
    for j in range(32):
        blade=slab(11,1.6,.7,-115,23,137)
        blades.append(spun(spun(blade,Z,24,V(137,0,0)),Z,j*360/32,V(88,0,0)))
    rotor=rotor.fuse(blades).fuse(tube(88,0,-115,17,20,25)).cut(cyl(88,0,-121,17,36))
    rotor=rotor.fuse(tube(88,0,-85,4,20,2)).fuse(tube(88,0,-91,16.5,19,7))
    place('AirWheel','Forward curved fan wheel','P376-37',rotor.removeSplitter(),black,-56*Z,fan)
    motor=moved(lathe([(0,-130),(14,-130),(16,-128),(16,-122),(22,-122),(22,-121),
                       (16,-121),(16,-88),(12,-85),(4,-85),(4,-79),(0,-79)]),88*X)
    place('AirMotor','Blower motor and shaft','P376-37',motor,steel,-155*Z,fan)

def disc(p,r,z,h):
    return cyl(p.real,p.imag,z,r,h)
def bar(p,q,z,h,w,b1=0,b2=0):
    a=abs(q-p)
    obj=slab(a+w,w,w/2-.02,z,h,a/2)
    if b1:obj=obj.cut(cyl(0,0,z-1,b1,h+2))
    if b2:obj=obj.cut(cyl(a,0,z-1,b2,h+2))
    return moved(spun(obj,Z,phase(q-p)),V(p.real,p.imag,0))
def wipers():
    drop=12.  # Distance below the first sweep, measured along the spindle axes.
    frame_row='P435-10'
    def fixed(k,name,q,col=steel,z=-55,row=frame_row):
        if k in ('Frame','Motor'):q=moved(q,-drop*Z)
        place('Wipe'+k,name,row,q,col,z*Z,base)
    def moving(k,name,q,col=yellow,z=-90):
        place('Wipe'+k,name,frame_row,moved(q,-drop*Z),col,z*Z,drive)
    # Rigid tubular carrier. The motor bolts against a saddle beneath it.
    rail=bore(207,-182,-86,9,364).cut(bore(207,-183,-86,7,366))
    saddle=slab(60,72,9,-99,5,201,-33).cut(disc(gear,6,-100,8))
    # A continuous clearance through the tube for the geared output.
    rail=rail.fuse(saddle).cut(disc(gear,6,-105,42))
    for hand,p in [('L',left),('R',right)]:
        y=p.imag
        arm=bar(p,207+y*1j,-89,6,23,5.2)
        bush=tube(104,y,-37,5.2,9,48+drop).fuse(tube(104,y,-36,5.2,13,19+drop))
        # Journal terminates above the crank. The drop bracket clears its swing.
        lower=tube(104,y,-84,5.2,10,39)
        rail=rail.fuse(arm).fuse(lower)
        rail=rail.fuse(box(87,y-4,-85,9,8,63)).fuse(bush)
        def ring(k,name,row,z,r,h,c):
            fixed(k+hand,name+' '+hand,tube(104,y,z,9.1,r,h),c,50 if z>=-10 else -32,row)
        ring('Seat','Lower spindle grommet','P435-44',-16,13.8,4.8,black)
        ring('Lower','Lower dished washer','P435-42',-17,13,1,steel)
        ring('Grommet','Upper spindle grommet','P435-45',-10,13.3,5,black)
        ring('Upper','Upper dished washer','P435-42',-5,13.8,1,steel)
        nut=hexagon(23,-4,6).cut(cyl(0,0,-5,9.1,8))
        fixed('Nut'+hand,'Spindle clamping nut '+hand,moved(nut,V(104,y,0)),yellow,83,'P435-46')
        cover=lathe([(14,-5),(15,-5),(15,1),(11,6),(9.1,6),(9.1,3),(13.8,3),(14,1)])
        fixed('Cap'+hand,'Spindle weather cap '+hand,moved(cover,V(104,y,0)),black,107,'P435-47')
        shaft=disc(p,5,-87,104+drop).fuse(disc(p,4,17+drop,10))
        crank=bar(p,p+end-left,-44,6,14).fuse(shaft)
        crank=crank.fuse(disc(p+end-left,3.5,-64 if hand=='L' else -54,22 if hand=='L' else 12))
        moving('Lever'+hand,'Wiper spindle and lever '+hand,crank,steel,75)
    fixed('Frame','Wiper carrier and journal sleeves',rail.removeSplitter(),grey)
    motor=disc(gear,29,-134,35).fuse(disc(gear,31,-106,4))
    motor=motor.fuse(bore(204,-149,-126,24,98)).fuse(bore(204,-148,-126,25,5))
    motor=motor.fuse(bore(204,-154,-126,10,7)).fuse(disc(gear,10,-138,6))
    fixed('Motor','Wiper motor and reduction gear',motor,black,-169,'P435-09')
    out=bar(gear,pin,-73,6,15).fuse(disc(gear,5,-99,28)).fuse(disc(pin,3.5,-69,12))
    moving('Crank','Motor crank and output journal',out,yellow,-134)
    moving('Rod','Short wiper drive link',bar(pin,end,-63,5,13,3.65,3.65),steel,-111)
    moving('Tie','Parallel wiper coupling rod',bar(end,end+right-left,-53,5,13,3.65,3.65),grey,-73)

def bottle():
    # Transverse sections normal to X. Deep moulded tail behind the tower.
    rows=[(-334,538,47,64),(-330,538,79,88),(-319,538,110,116),
          (-302,538,127,129),(-271,528,138,142),(-195,503,147,148),
          (-145,475,140,146),(-111,449,114,137),(-97,441,82,113),(-91,440,45,78)]
    def skin(t):
        stations=[]
        for i,(x,h,w,d) in enumerate(rows):
            dx=t if i==0 else -t if i==len(rows)-1 else 0
            stations.append((d-2*t,w-2*t,min(w,d)*.455-t,x+dx,-h,526))
        return spun(loft(stations),Y,90)
    at=V(-320,526,566)
    def neck(q):return moved(spun(q,Y,-54),at)
    # Flat sealing land in the angled shoulder with a 2 mm inner offset.
    def shoulder(t):
        return skin(t).cut(neck(box(-90,-90,9-t,180,180,90)))
    body=shoulder(0).fuse(neck(cyl(0,0,-25,20,42))).cut(shoulder(2)).cut(neck(cyl(0,0,-31,16,50)))
    body=body.fuse(neck(tube(0,0,11,16,22,3)))
    # Moulded side ear with a clearance hole and lower hose connection.
    ear=slab(40,31,7,518,6,-290,458).cut(cyl(-290,451,514,3.4,15))
    body=body.fuse(ear).fuse(cyl(-148,526,380,6,29)).cut(cyl(-148,526,378,3,38))
    cap=lathe([(20.4,15),(24,15),(24,24),(21,27),(7,27),(7,31),(4,31),
               (4,41),(2,41),(2,21),(20.4,21)],[0,.6,1,2,1,1,.5,.4,.3,0,.5,0])
    for i in range(24):cap=cap.cut(spun(cyl(24.8,0,14,1.5,12),Z,15*i))
    # The insert seats on the mouth, leaving a central air passage.
    cap=cap.fuse(tube(0,0,17,2,19,5))
    add('WashTank','Pressurized washer bottle with mounting ear','P440-02',body,ivory,86*Y,wash)
    add('WashCap','Pressure cap with air inlet','P440-02',neck(cap),black,-56*X+98*Z,wash)

def connections():
    # The two circular seats come directly from FuelCell. Smooth tapers
    # represent the tube ends. All thread and hose engagement is provisional.
    def line(r):
        a=V(0,0,-22)
        t=radians(26)
        c=V(16*(1-cos(t)),0,-22-16*sin(t))
        b=V(16*(1-cos(t/2)),0,-22-16*sin(t/2))
        e=c+V(sin(t),0,-cos(t))*39
        path=Part.Wire([Part.makeLine(O,a),Part.Arc(a,b,c).toShape(),Part.makeLine(c,e)])
        return path.makePipeShell([Part.Wire([Part.makeCircle(r)])],True,False)
    for k,y,r,f,pipe,gasket,nut in [('Feed',54,4.75,7,'P148-36','P148-42','P148-45'),
                                   ('Return',94,4,5,'P148-33','P148-48','P148-49')]:
        at=V(-234,y,171)
        def fit(desc,part,q,color,h):
            add('Pipe'+k+desc,k+' '+desc.lower(),part,moved(q,at),color,-h*Z,pipes)
        fit('Seal',gasket,tube(0,0,-1.5,f-.3,f+2.6,1.5),yellow,28)
        q=line(r).fuse(cyl(0,0,-4,f+2.4,2.5)).fuse(cyl(0,0,-5,r,12))
        q=q.cut(line(r-1)).cut(cyl(0,0,-5,r-1,14))
        fit('Tube',pipe,q,steel,72)
        n=hexagon(2*(f+5),-11,11).cut(cyl(0,0,-12,r+.3,16))
        n=n.cut(cyl(0,0,-4,f+2.8,5.5))
        fit('Union',nut,n.removeSplitter(),yellow,122)
    # Folded screen represented by a thin screen sleeve and rolled end beads.
    screen=lathe([(5,0),(6.8,0),(6.8,6),(6.35,6),(6.35,87),(6.8,87),
                  (6.8,90),(0,90),(0,89),(6,89),(6,2),(5,2)])
    add('PipeStrainer','Feed strainer and seating sleeve','P148-39',
        moved(screen,V(-234,54,171)),'#ad7545',122*Z,pipes)

if __name__=='__main__':
    intake()
    blower()
    wipers()
    bottle()
    connections()
    save_study('CowlServices',.08,check_fit)
