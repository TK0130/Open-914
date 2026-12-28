"""914-4 axle bar and four plunging ball joints. PET 501-00."""
from layout import *
def axles():
    group='Half-shafts'
    def atjoint(key,name,row,q,col,d):
        for end,z,s in [('In',inner,1),('Out',outer,-1)]:
            local=q if s==1 else spun(q,X,180)
            wheelpart('CV'+key+end,('Inner ' if s==1 else 'Outer ')+name,row,
                      moved(local,z*Z),col,V(d.x,d.y*s,d.z*s),group)
    def both(q):return [q,moved(spun(q,X,180),span*Z)]
    end=teeth(33,10.85,11.95,1.7,29)
    end=end.fuse(lathe([(0,-.35),(9.45,-.35),(10.1,.3),(10.1,1.82),(0,1.82)]))
    shaft=lathe([(0,30.5),(11,30.5),(11,32.6),(12.9,32.6),(13.1,37),
        (12.2,44),(12.2,115),(10.42,121),(10.42,134.7),(12.2,141),
        (12.2,374),(10.42,380.3),(10.42,394),(12.2,400),(12.2,471),(13.1,478),
        (12.9,482.4),(11,482.4),(11,484.5),(0,484.5)],
        [0,0,0,.4,.5,1,2,1,1,2,2,1,1,2,1,.5,.4,0,0,0])
    wheelpart('HalfShaft','Drive bar with two 33 spline ends','P242-52',
              moved(joined(shaft,both(end)),inner*Z),iron,50*Z,group)
    # Six alternating tracks through the outer ring and a spherical inner star.
    drum=lathe([(31.15,0),(46,0),(47,1),(47,30.9),(45.9,32),(31.15,32),
                (30.45,30.4),(30.45,1.6)])
    holes=orbit(cyl(39,0,-1,4.3,34),bolts)+orbit(cyl(39,0,-1,5.08,34),pins)
    drum=trim(drum,holes)
    center=16*Z
    star=Part.makeSphere(24.05,center).common(cyl(0,0,1.95,26,28.1))
    star=star.cut(teeth(33,10.85,11.95,1,30,.17))
    grooves=[]
    for i in range(6):
        track=spun(cyl(27,0,-11,8.03,54),X,(-1)**i*5,center)
        grooves.append(radial(track,30+60*i))
    drum=trim(drum,grooves)
    star=trim(star,grooves)
    cv='P242-63'
    atjoint('Race','CV outer race with six tracks',cv,drum,iron,-70*Z)
    atjoint('Star','CV splined ball hub',cv,star,turned,42*Z)
    cage=Part.makeSphere(30.1,center).cut(Part.makeSphere(24.3,center))
    cage=cage.common(cyl(0,0,4.1,31,23.8))
    windows=orbit(panel(13,0,16,18.8,16.25,3.2,25),range(30,360,60))
    atjoint('Cage','CV ball cage',cv,trim(cage,windows),gold,105*Z)
    for i in range(6):
        v=point(30+i*60,27)
        atjoint('Ball'+str(i+1),'CV ball '+str(i+1),cv,Part.makeSphere(7.875,center+v),bright,2.2*v+105*Z)
    clip=ring(13.8,10.22,.18,1.35).cut(box(8,-1,-1,9,2,4))
    clip=trim(clip,[cyl(11.9,v,0,.68,2) for v in [-2.4,2.4]])
    atjoint('Clip','shaft retaining clip','P242-57',clip,gun,-119*Z)
    spring=lathe([(11.3,31.5),(16.8,30.36),(16.8,31.15),(11.3,32.4)])
    atjoint('Spring','conical spring washer','P242-60',spring,turned,145*Z)
    def punched(z,t,ri,ro=47):
        return trim(ring(ro,ri,z,t),holes if z<=32 else
                 orbit(cyl(39,0,31,4.3,6),bolts)+orbit(cyl(39,0,31,5.08,6),pins))
    atjoint('Seal','flange paper gasket','P243-12',punched(-.5,.5,34,46.45),fiber,-147*Z)
    atjoint('Liner','boot joint seal','P243-03',punched(32,.43,31.5,46.45),fiber,165*Z)
    cap=lathe([(30.7,32.43),(47,32.43),(47,34.15),(32.1,34.15),(30.6,40),
               (30.6,47),(31.6,48.4),(31.6,50.4),(29.2,50.4),(29.2,40)],[.2,.35,.35,.6,.8,.5,.5,.5,.35,.8])
    cap=trim(cap,orbit(cyl(39,0,31,4.3,6),bolts)+orbit(cyl(39,0,31,5.08,6),pins))
    atjoint('Cap','boot clamping flange','P242-52',cap,turned,190*Z)
    # Tapered convolutions, continuous inner rubber wall and a neck for the clamp.
    wave=[(29,45),(29,50.65),(31.4,51.2),(34,56),(34,59),(24,66),
          (31,72),(31,75),(21.4,82),(28,88),(28,91),(18,98),(24.2,104),
          (24.2,107),(15.2,115),(13.9,121.2),(13.9,122.8),(13.1,123),
          (13.1,131.1),(14,131.3),(14,133.9)]
    inside=[(10.58,133.9),(10.58,121.3),(12.8,114),(20.8,105.3),
            (14.7,97.7),(24.9,89.25),(18,81.7),(27.6,73.25),(20.55,65.9),
            (30.7,57.25),(27,51.9),(27,45)]
    radii=[.3,.16,.5,2,2,2,2,2,2,2,2,2,2,2,2,.45,.24,.16,.16,.2,.45]+[.3,.6,2,1.2,2,1.2,2,1.2,2,1.2,1,.35]
    boot=lathe(wave+inside,radii)
    atjoint('Boot','molded axle boot','P242-52',boot,rubber,235*Z)
    band=ring(13.86,13.2,123.5,7)
    ear=card(-3,15,127,4,5,1,6).cut(box(14,-5,125.8,2,10,2.4))
    atjoint('Band','boot neck band','P242-52',band.fuse(ear).cut(cyl(0,0,120,13.2,15)),turned,264*Z)
    pin=ring(5,3.25,-10.32,20).cut(box(2,-.46,-11,5,.92,22))
    for j,a in enumerate(pins):
        v=point(a,39)
        atjoint('Dowel'+str(j+1),'split locating pin '+str(j+1),'P243-10',moved(radial(pin,a),v),turned,-185*Z)
    # Use the cap face, not a display gap. Relieve the bolt-head edge
    # to Ø9.2 at 45 degrees while keeping the Ø8.56 through passage.
    cap_face=34.15
    top=cap_face+2.25
    # The cap flares into the boot neck with a 0.6 blend. Relieve only
    # the inside lower corner, retaining the full bolt seat above it.
    plate=lathe([(32.70,cap_face),(46.2,cap_face),(46.2,top),
                 (32.25,top),(32.25,cap_face+.45)]).common(box(-26.5,22,33,53,30,6))
    mouth=lathe([(0,33),(4.28,33),(4.28,top-.32),(5.2,top+.6),(0,top+.6)])
    plate=trim(plate,orbit(moved(mouth,39*X),[60,120]))
    for j,a in enumerate([0,180]):
        atjoint('Bridge'+str(j+1),'paired bolt plate '+str(j+1),'P243-24',radial(plate,a),iron,210*Z)
    screw=lathe([(0,top-45),(3.5,top-45),(3.95,top-44.55),(3.95,top),
                 (6.4,top),(6.4,top+7.2),(5.75,top+7.8),(0,top+7.8)],
                [0,0,0,.35,0,0,0,0])
    socket=teeth(12,3.31,4.05,top+3.25,6)
    screw=screw.cut(socket)
    for j,a in enumerate(bolts):
        atjoint('Screw'+str(j+1),'M8 x 45 multiple tooth screw '+str(j+1),'P243-18',
                moved(screw,point(a,39)),gun,285*Z)
