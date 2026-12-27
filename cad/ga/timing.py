"""GA cam, follower and pushrod geometry in the engine frame. Millimetres."""
from common import *
cam_z=-98.
shaft_y=318.
shaft_z=-29.
cup_z=-56.5
ball=5.
palm=50.
stud_x=(23,101)
# Half of a bank, paired intake and exhaust. The four lobes serve both banks.
def ways(bank_x=-20,ball_z=cup_z):
    for s,letter in [(-1,'A'),(1,'B')]:
        for kind,cam,head,end in [('I',38,40,34),('E',86,84,102)]:
            # Cam lobes stay in the case frame as the head moves.
            x=s*cam-bank_x
            p=V(x,palm,cam_z)
            dx=s*end-x
            dz=ball_z-cam_z
            d=V(dx,sqrt(260**2-dx**2-dz**2),dz)
            yield kind+letter,s*head,p,d/260
def align(q,p,n):
    b=q.copy()
    b.Placement=App.Placement(p,App.Rotation(Z,n)).multiply(b.Placement)
    return b
def tunnel(p,n,start,length,r):return Part.makeCylinder(r,length,p+n*start,n)
def on_y(p,n,y):return p+n*((y-p.y)/n.y)
def axes(s,bank_x=-20):
    for k,x,p,n in ways(bank_x):
        pt=p+bank_x*X
        yield V(s*pt.x,s*pt.y,pt.z),V(s*n.x,s*n.y,n.z)
def follower_train(bank_x=-20,ball_z=cup_z):
    # Both pushrod ends share a 5 mm spherical radius. Drill the entire
    # 270 mm rod, including the noses, for the oil feed.
    tube=lathe([(9.5,0),(12,0),(12,1.2),(10.65,1.2),(10.65,4.6),
        (12,4.6),(12,6),(10.45,7),(10.45,157),(11.3,191),(12.55,199),
        (14.1,199),(14.1,200.5),(12.55,200.5),(12.55,204),(14.1,204),
        (14.1,205.6),(13,206),(13,208),(11.7,208),(11.7,202),(10.4,192),
        (9.5,157)],.16)
    rod_body=lathe([(1.5,0),(4.2,0),(4.2,6),(5.7,7),(5.7,253),(4.2,254),(4.2,260),(1.5,260)],.35)
    rod_body=joined(rod_body,[Part.makeSphere(ball,V(0,0,z)) for z in (0,260)])
    rod_body=rod_body.cut(cyl(0,0,-7,1.5,274))
    shoe=lathe([(0,14.65),(11.6,14.65),(11.985,15.05),(11.985,42.7),
                (10.9,43.5),(10.9,46.5),(11.985,47.3),(11.985,63.8),
                (11.2,64.65),(10.8,64.65),(9.95,63.4),(9.95,50.15),(0,50.15)],.22)
    shoe=trim(shoe,[Part.makeSphere(5.13,V(0,0,palm)),axle(-15,0,45,1.35,30)])
    for key,x,p,n in ways(bank_x,ball_z):
        def emit(k,title,row,q,color,delta):
            bank(k+key,title+' '+key,row,q,color,delta,'GA pushrods',bank_x)
        emit('Tappet','Solid cam follower','P092-31',moved(along(shoe),V(p.x,0,cam_z)),iron,V(0,72,-85))
        emit('Push','Hollow pushrod','P092-30',align(rod_body,p,n),bright,V(0,315,-125))
        start=p+24*n
        emit('Tube','Pushrod protection tube','P092-43',align(tube,start,n),gold,V(0,170,-185))
        for k,z,r,col,row in [('Inner',2.9,12.16,'#25282a','P092-53'),('Outer',202.25,14.06,'#336956','P093-01')]:
            seal=Part.makeTorus(r,1.45,start+z*n,n)
            emit('Seal'+k,k+' pushrod tube seal',row,seal,col,V(0,110 if k=='Inner' else 241,-185))

def gear_blank(n,pitch,phase):
    # Approximate helical flanks, opposite hands. Phase at mid-face.
    def end(x):
        pts=[]
        tilt=(x+138.5)*.26/pitch*(1 if n==56 else -1)
        for i in range(n):
            for f,r in [(-.315,pitch-2.7),(-.12,pitch+1.85),(.12,pitch+1.85),(.315,pitch-2.7)]:
                a=2*pi*(i+phase+f)/n+tilt
                pts.append(V(x,r*sin(a),r*cos(a)))
        return Part.makePolygon(pts+[pts[0]])
    return Part.makeLoft([end(-142.6),end(-134.4)],True,True)
def camshaft(envelope=None):
    def emit(k,label,q,c,d,row='P092-15'):
        put(k,label,row,moved(q,cam_z*Z),c,d,'GA camshaft')
    spine=turn([(0,-142),(10,-142),(10,-133.8),(26,-133.8),(26,-131),
                (12.5,-131),(12.5,-107),(9.4,-104),(9.4,-16),(12.5,-13),
                (12.5,13),(9.4,16),(9.4,107),(12.5,110),(12.5,132),(0,132)])
    # Inspection pose. The lobes are indexed away from both flat followers.
    # No claim of stock duration, timing or simultaneous operating phase.
    lobes=[]
    for xc in (-86,-38,38,86):
        if envelope is not None:
            lobes.append(envelope(xc))
            continue
        # Tangents from base circle to a round nose, with 7.5 mm radial rise.
        b=14.5;tip=7.3;ecc=22-tip
        a=(b-tip)/ecc;t=sqrt(1-a*a)
        def pt(u,z):return V(xc-10,u,z*(1 if xc in (-86,38) else -1))
        l,r=pt(-b*t,b*a),pt(b*t,b*a)
        u,v=pt(-tip*t,ecc+tip*a),pt(tip*t,ecc+tip*a)
        cam=Part.Face(Part.Wire([arc(l,pt(0,-b),r),line(r,v),arc(v,pt(0,22),u),line(u,l)])).extrude(20*X)
        lobes.append(roll(roll(cam,.55,0,xc-10),.55,0,xc+10))
    shaft=joined(spine,lobes)
    holes=[axle(-146,19*cos(i*2*pi/5),19*sin(i*2*pi/5),3.13,16) for i in range(5)]
    shaft=trim(shaft,holes+[box(-144,-2,-12,8,4,24)]+[cyl(x,0,-14,1.55,28) for x in ((-119,0,121) if envelope is None else (-119,0))])
    emit('Cam','Four-lobe camshaft',shaft,iron,V(0,0,-138))
    wheel=gear_blank(56,98*2/3,0)
    wheel=trim(wheel,[axle(-145,0,0,10.18,15),axle(-145,0,0,54,4).cut(axle(-146,0,0,27,6)),
                      axle(-136,0,0,54,3).cut(axle(-137,0,0,27,5))]+holes)
    emit('CamGear','Cam wheel with five mounting holes',wheel,alloy,V(-174,0,-138))
    for i in range(5):
        fastener=turn([(0,-144.6),(4.7,-144.6),(4.7,-142.69),(3,-142.69),(3,-130.9),
                       (4,-130.9),(4,-129.35),(0,-129.35)],.2)
        emit('CamFast'+str(i+1),'Cam wheel rivet '+str(i+1),moved(fastener,V(0,19*cos(i*2*pi/5),19*sin(i*2*pi/5))),turned,V(-246,0,-138))
    crankgear=gear_blank(28,98/3,.5).cut(axle(-145,0,0,20.09,14))
    put('TimingPinion','Crankshaft cam drive wheel','P083-08',crankgear,gun,-122*X,'GA camshaft')


    # Component references from the bearing-set breakdown. The catalog's
    # standalone set number is engine-range dependent, so do not infer a PN.
    for j,(x,width) in enumerate([(121,19.6),(0,23.6),(-119,22.8)],1):
        a,b=x-width/2,x+width/2
        lip=[(14.85,b),(14.85,b-.32),(13.75,b-.32),(13.75,a+.32),(14.85,a+.32),(14.85,a)]
        shell=turn([(12.55,a),(12.55,x-1.2),(13,x-.9),(13,x+.9),(12.55,x+1.2),(12.55,b)]+
                   (lip if j==3 else [(13.75,b),(13.75,a)]))
        shell=shell.cut(bore(x,-15,0,1.5,30))
        for side,half in zip('RL',halves(shell,Y)):
            row={1:'P141-62',2:'P142-03',3:'P142-07' if side=='L' else 'P142-11'}[j]
            emit('CamBearing'+str(j)+side,'Camshaft bearing '+str(j)+' '+side,half,bright,V(0,98 if side=='R' else -98,-138),row)
