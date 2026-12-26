"""Type 4 original-style oil pump. Coordinates relative to the crank axis."""
from common import *
from timing import cam_z

zc=cam_z-12.5
mounts=[(y,zc+z) for y in (-29,29) for z in (-29,29)]
posts=[(y,zc+z) for y in (-22.6,22.6) for z in (-13,13)]
front=-175
def pump_pad():
    return [panel(front,0,zc,78,78,9,16)], [
        axle(-176,0,zc,35.16,32)]+[axle(-176,y,z,4.1,23) for y,z in mounts]

def rotor():
    # Nine crests in the teardown. Rounded tooth tops, arc flanks and
    # root fillets form a display profile, not a cutting specification.
    edges=[]
    for i in range(9):
        def pt(a,r):
            t=(a+i*40)*pi/180
            return V(-185,r*sin(t),r*cos(t))
        p=[pt(a,r) for a,r in [(-20,9.55),(-14.7,9.75),(-11.9,10.45),(-8.9,12.5),
                              (-4.3,14.66),(0,14.78),(4.3,14.66),(8.9,12.5),
                              (11.9,10.45),(14.7,9.75),(20,9.55)]]
        edges.extend(arc(*p[j:j+3]) for j in range(0,10,2))
    return Part.Face(Part.Wire(edges)).extrude(24*X)

def spring_lock(r,b,h):
    return ring(r,b,0,h).cut(box(b-.4,-.4,-1,r,.8,h+2))
def pump():
    def emit(k,title,row,q,col,dx):
        put('Pump'+k,title,row,q,col,V(dx,0,0),'GA oil pump')
    def pattern(x,d,r):return [axle(x,y,z,r,d) for y,z in mounts]
    def at(q,y,z):return moved(q,V(0,y,z))
    def ax(q,x,y,z):return axis_x(q,x,y,z)
    def center(x,r,h):return axle(x,0,zc,r,h)
    plate=panel(-181.6,0,zc,74,74,8,6)
    plate=joined(plate,[center(-181.6,34.95,20.72),panel(-181,0,zc,89,21,3,5.4),
        axle(-191,0,cam_z,18.3,10.6),axle(-191,0,cam_z-25,18.3,10.6),
        panel(-191,0,zc,36.6,25,3.3,10.5),axle(-193.1,0,cam_z,10,4)])
    bores=[axle(-185.10,0,z,14.94,25) for z in (cam_z,cam_z-25)]
    holes=[axle(-187,y,z,3.06,27) for y,z in posts]
    holes[0]=axle(-186,*posts[0],4.08,27)
    plate=trim(plate,pattern(-182,8,4.3)+holes+bores+[axle(-191.8,0,cam_z,7.08,12),
        axle(-189,0,cam_z-25,7.08,12),bore(-173,-46,zc,5.2,92)])
    emit('Body','Oil pump casting with twin gear pockets','P096-05',plate,cast,-251)
    gasket=trim(panel(-175.54,0,zc,74,74,8,.49),pattern(-176,2,4.32)+[center(-176,35.08,2)])
    emit('FlangeSeal','Oil pump flange gasket','P096-07',gasket,fiber,-213)
    gear=rotor()
    drive=joined(gear,[axle(-191.5,0,0,6.985,47.3),box(-144.35,-1.87,-6.55,7.25,3.74,13.1)])
    emit('Drive','Oil pump drive gear and cam tang','P096-08',at(drive,0,cam_z),turned,-155)
    idler=gear.cut(axle(-188,0,0,.552*12.7,29))
    emit('Idler','Oil pump idler gear','P096-09',at(idler,0,cam_z-25),turned,-155)
    # The pin and the four internal studs are supplied with the lid / body.
    pin=turn([(0,-188.7),(6.63,-188.7),(.55*12.7,-188.35),(.55*12.7,-153.6),(6.55,-153.2),(0,-153.2)])
    emit('Pin','Oil pump idler pin','P096-11',at(pin,0,cam_z-25),gun,-120)
    collar=at(turn([(7.08,-160.8),(10,-160.8),(10,-155.2),(9.8,-154.9),(9.8,-147),(9.4,-146.6),(7.08,-146.6)]),0,cam_z)
    lid=joined(center(-160.8,34.25,4.4),[axle(-157,0,cam_z-25,9.1,4.3),collar,
        panel(-157,0,zc,14,24,4,2.2)]+[axle(-157,y,z,6.3,1.3) for y,z in posts])
    lid=trim(lid,[axle(-162,0,z,7.08,18) for z in (cam_z,cam_z-25)]+
            [axle(-162,y,z,3.19,8) for y,z in posts]+[axle(-162,*posts[0],4.08,5.2),axle(-162,0,zc,2.55,10)])
    emit('Lid','Oil pump inner cover','P096-11',lid,mag,-84)
    emit('Sleeve','Locating sleeve','P096-17',at(turn([(3.22,-164.5),(4,-164.5),(4,-157),(3.22,-157)]),*posts[0]),gun,-102)
    seal=at(turn([(34.3,-160.72),(34.88,-160.72),(34.88,-158.4),(34.3,-158.4)],.16),0,zc)
    emit('Ring','Pump cover sealing ring','P096-10',seal,rubber,-98)
    for i,(y,z) in enumerate(posts,1):
        def item(k,name,row,q,c,d):emit(k+str(i),name+' '+str(i),row,at(q,y,z),c,d)
        item('Tie','Inner cover stud','P096-05',turn([(0,-186),(2.7,-186),(3,-185.7),(3,-147.3),(2.72,-147),(0,-147)]),gun,-204)
        item('Lock','B6 spring washer','P096-12',ax(spring_lock(5.65,3.13,1.45),-155.6,0,0),turned,-62)
        nut=joined(hexagon(10,0,4.6),[cyl(0,0,4,4.8,1.8)]).cut(cyl(0,0,-1,3.1,8))
        item('Nut','M6 self-locking nut','P096-14',ax(nut,-154,0,0),turned,-43)
    for i,(y,z) in enumerate(mounts,1):
        def item(k,name,row,q,c,d):emit(k+str(i),name+' '+str(i),row,at(q,y,z),c,d)
        item('Stud','M8 x 32 mounting stud','P077-57',turn([(0,-192.7),(3.5,-192.7),(4,-192.2),(4,-179),
              (3.7,-178.6),(3.7,-174),(4,-173.6),(4,-161.2),(3.5,-160.7),(0,-160.7)]),gun,-190)
        item('Washer','B8 mounting washer','P078-03',ax(spring_lock(7.5,4.1,1.95),-183.65,0,0),turned,-283)
        item('Mount','M8 flange nut','P078-05',ax(hexagon(13,0,6.4).cut(cyl(0,0,-1,4.1,9)),-190.2,0,0),turned,-313)
