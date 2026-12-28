"""914-4 brake operating parts. Positive local Z in the inner housing points
inboard until placement. Diameters at threaded interfaces are envelopes.
"""
from rear_calipers import *

def split_ring(ri,ro,z,h,angle=337):
    blank=outline([V(x,0,y) for x,y in [(ri,z),(ro,z),(ro,z+h),(ri,z+h)]],.075)
    return spun(Part.Face(blank).revolve(O,Z,angle),Z,15)

def coil(radius,wire,pitch,count,z,tails=False):
    path=Part.makeHelix(pitch,pitch*count,radius)
    t=V(0,radius,pitch/(2*pi));t.normalize()
    a=V(radius,0,0)
    es=path.Edges
    if tails:
        b=a+pitch*count*Z
        es=[line(a-4*t,a),*es,line(b,b+11*t)]
        a-=4*t
    disk=Part.Wire([Part.makeCircle(wire,a,t)])
    return moved(Part.Wire(es).makePipeShell([disk],True,True),z*Z)

def gear(teeth,z,h,phase=0):
    # Estimated spur pair on the 11 mm housing centers. Both profiles use
    # the same base pitch. Small root relief on the short pinion teeth.
    m=22/32
    rp=teeth*m/2
    pa=math.radians(20)
    rb=rp*cos(pa)
    root=rp-1.26*m
    tip=rp+.88*m
    def flank(r):
        a=math.acos(min(1,rb/r))
        return pi/(2*teeth)+math.tan(pa)-pa-math.tan(a)+a-.012
    pts=[]
    for i in range(teeth):
        theta=(i+phase)*2*pi/teeth
        def point(r,a):return V(r*cos(theta+a),r*sin(theta+a),z)
        radii=[root]+[max(root,rb)+(tip-max(root,rb))*j/5 for j in range(6)]
        pts.extend(point(r,-flank(r)) for r in radii)
        pts.extend(point(r,flank(r)) for r in reversed(radii))
    return profile(pts,0,h*Z)

def inner_body():
    # Raised seats for the late opposed bleeders. The short drillings
    # terminate at the piston bore and the cones match the nipple ends.
    q=shell(True)
    def port(a):return moved(along(a),V(114,0,39))
    boss=port(lathe([(0,19),(7.5,19),(6.3,35.25),(5.8,35.75),(0,35.75)],
                    [0,.6,.35,.15,0]))
    drill=port(lathe([(0,12),(1.1,12),(1.1,19.45),(2.65,21),(2.65,22.35),
                      (3.58,22.35),(3.58,35.3),(4.03,35.75),(5.2,35.75),(5.2,65),(0,65)]))
    # Lever stop boss, shaft retainer, recess for the end plug.
    stop=bore(137,14,52.4,5.6,13)
    q=joined(q,[*mirror_pair(boss),stop])
    return trim(q,[*mirror_pair(drill),bore(137,19,52.4,2.55,11),
          bore(center,-27,63,9,4.7),bore(center,-22.5,63,8.35,2.78),cyl(center,0,50,7.68,3.1)])

def nipple():
    # Nominal M7 x 1, AF7. Cross hole meets the blind axial passage.
    a=lathe([(0,0),(.9,0),(2.45,1.55),(2.45,3.45),(3,3.45),(3.5,3.95),
         (3.5,14.2),(3,14.7),(3,16.5),(0,16.5)])
    h=hexagon(7,16.5,5.3).common(lathe([(0,16.5),(3.5,16.5),(4.4,17.1),
              (4.4,21.2),(3.5,21.8),(0,21.8)]))
    spout=lathe([(0,21.8),(2.85,21.8),(2.6,23),(2.6,27.6),(3.35,28),
               (3.35,29.2),(2.45,32.8),(2.2,33),(0,33)],
               [0,.1,.15,.16,.16,.18,.13,.12,0])
    q=joined(a,[h,spout])
    return trim(q,[cyl(0,0,2.85,1.1,31),axle(-4,0,2.85,.53,8)])

def cover():
    return lathe([(2.72,25),(4.3,25),(4.3,26.1),(4,26.1),(4.6,28.2),
        (4.6,33.75),(3.55,35),(0,35),(0,33.35),(2.65,33.35),
        (3.45,29.35),(3.45,27.8),(2.72,27.35)],
        [.14,.23,.15,.1,.4,.52,.55,0,0,.23,.2,.18,.13])

def adjusters():
    # Inner screw and offset socket pinion. The nut, cup and return spring
    # are separate so the internal stack is visible with the piston hidden.
    driven=gear(20,50,3)
    pinion=gear(12,50.05,2.9,.5)
    stem=lathe([(0,52.95),(3.45,52.95),(3.45,66.35),(3.15,66.65),(0,66.65)])
    pinion=pinion.fuse(stem).removeSplitter().cut(hexagon(4,59,9))
    nose=lathe([(0,28.5),(4.35,28.5),(5,29.15),(5,50),(0,50)])
    shank=lathe([(0,53),(4.95,53),(4.95,53.32),(3.95,53.32),(3.95,55.02),
                (4.95,55.02),(4.95,55.35),(3.45,56.25),(0,56.25)])
    inside=joined(nose,[driven,shank])
    outside=lathe([(0,28.5),(4.35,28.5),(5,29.15),(5,47.7),(8.7,47.7),
          (8.7,50.65),(5.4,50.65),(5.4,51.9),(3.55,51.9),(3.55,53.85),
          (4,53.85),(4,63.2),(3.35,63.2),(3.35,64.4),(4,64.4),
          (4,66.2),(3.6,66.6),(0,66.6)]).cut(hexagon(4,60.6,7))
    return inside,pinion,outside

def populate():
    def put(key,label,q,delta,c=turned,row=None):
        a=register(q)
        for side,n in [('R',1),('L',-1)]:
            ref=row or ('P258-30' if n==1 else 'P258-27')
            add('BC'+key+side,label+' '+side,ref,a if n==1 else a.mirror(O,Y),
                c,V(-delta.x,n*delta.z,delta.y),'Rear brake controls')
    def inner(key,label,q,d,c=turned,row=None):
        put(key,label,q.mirror(O,Z),d,c,row)
    inner('Inside','Late inner half with valve seats',inner_body(),-113*Z,'#ba955b')
    for tag,s in [('Top',1),('Bottom',-1)]:
        for k,q,ref,label,d,c in [('Bleed',nipple(),'P258-42','M7 x 1 bleeder',48,turned),
                     ('Dust',cover(),'P258-45','Bleeder dust cap',79,rubber)]:
            b=moved(along(q),V(114,19.25,39))
            inner(k+tag,label+' '+tag,b if s==1 else b.mirror(O,Y),s*d*Y-79*Z,c,ref)
    a,b,c=adjusters()
    inner('Scroll','Inner 10 mm adjuster and gear',moved(a,bore_center),-60*Z,gun)
    inner('Pinion','Offset adjuster pinion, 4 mm hex',moved(b,(center+11)*X),24*X-95*Z,gold)
    put('Outer','Outer 10 mm adjuster and M8 stem',moved(c,bore_center),68*Z,gun)
    for tag,s in [('In',-1),('Out',1)]:
        def axial(k,label,q,d,col):
            put(k+tag,label+' '+tag,moved(q if s>0 else q.mirror(O,Z),bore_center),s*d*Z,col)
        cup=lathe([(5.1,29),(9,29),(9,30),(13.4,30),(13.4,33.45),
               (7.1,33.45),(7.1,38),(5.1,38)],.18)
        axial('Nut','Piston adjuster insert',cup,26,gold)
        axial('Spring','Adjuster return spring',coil(9.35,.78,2.5,4,34.3),36,iron)
        axial('Hat','Spring pressure cup',lathe([(5.2,45.13),(11.8,45.13),
              (11.8,41),(13.25,41),(13.25,46.1),(5.2,46.1)],.14),44,turned)
        axial('Circlip','Cup retaining clip',split_ring(12.2,14.36,46.25,1.05),50,gun)
        axial('OSeal','Adjuster shaft seal',Part.makeTorus(4.78 if s<0 else 4.58,.77,
                      V(0,0,54.17 if s<0 else 52.88)),78,rubber)
    # Cover kit. Keep the unverified thread lead out of the solid interfaces.
    plug=lathe([(0,68),(4.45,68),(5,68.55),(5,77),(7.7,77),(7.7,79.25),(7.15,79.8),(0,79.8)])
    inner('Plug','Inner access plug, 4 mm hex',moved(plug.cut(hexagon(4,74,7)),(center+11)*X),
          -161*Z,gold,'P259-05')
    inner('Copper','10 x 14 x 1 sealing ring',moved(ring(7,5,76,1),(center+11)*X),
          -137*Z,'#bb7248','P259-08')
    lock=hexagon(13,58.4,4.6).cut(cyl(0,0,58,4.05,6))
    put('Lock','Outer adjuster locknut AF13',moved(lock,bore_center),139*Z,gold)
    put('Clip','Outer adjuster stop clip',moved(split_ring(3.43,5,63.35,.9),bore_center),151*Z,gun)
    cap=lathe([(4.1,64.65),(7,64.65),(7,65.45),(6.6,65.45),(6.6,69.4),
              (5.6,70.4),(0,70.4),(0,67.1),(4.1,67.1)], [.1,.22,.15,.13,.36,.42,0,0,.18])
    put('Cap','Outer adjuster cover',moved(cap,bore_center),179*Z,rubber,'P259-07')
    shaft=lathe([(0,-20.9),(6,-20.9),(6,-19.7),(7,-19.7),(7,24.7),
             (7.8,25.55),(7.8,44.8),(7,44.8),(7,50),(6.5,50.5),(0,50.5)])
    # Local +Y in this profile faces the piston after rotation around X.
    shaft=shaft.cut(box(-9,5.25,-5.7,18,7,11.4))
    pivot=V(center,0,63)
    def lever(k,label,q,d,c=turned):
        inner(k,label,moved(along(q),pivot),d,c)
    lever('Shaft','Handbrake shaft with cam flat',shaft,-53*Z+57*Y,iron)
    lever('ShaftSeal','Handbrake spindle seal',lathe([(7.05,21.2),(9.2,21.2),(9.2,25.3),
               (7.85,25.3),(7.05,24.4)],.15),19*Y-93*Z,rubber)
    lever('Retainer','Spindle retaining clip',split_ring(6.1,8.22,-20.8,.96),-40*Y-72*Z,gun)
    lever('Welch','Shaft end closure',lathe([(0,-25.3),(7.7,-25.3),(8.9,-24.9),
          (8.9,-22.65),(7.95,-22.65),(7.95,-24.18),(0,-24.18)]),-72*Y-72*Z,turned)
    lever('Seat','Return spring seat',ring(13.8,7.95,25.65,1.3),32*Y-92*Z,gold)
    lever('SpringLever','Parking lever return spring',coil(11.2,1.36,3.62,4,28.54,True),62*Y-93*Z,'#b09a60')
    arm=shoulder([(-10,-9),(18,-6),(39,-12),(49,-10),(49,3),(20,7),(-10,11)],
                 [8,5,4,5,5,4,8],44.85,4.8,.68)
    arm=trim(arm,[cyl(0,0,43,7.04,9),cyl(41,-4,43,3.1,9)])
    lever('Lever','Parking brake cable lever',arm,90*Y-93*Z,'#baa16c')
    # Register the same three cable-end pieces used in the straight layout.
    from parking_cables import clevis_hardware
    jaw,bolt,clip=clevis_hardware()
    for key,label,part,ref,delta,col in [
        ('Fork','Caliper clevis',jaw,None,-144*Y,gold),
        ('Bolt','A6 x 15 x 12 clevis pin',bolt,'P277-56',61*Z,turned),
        ('KL','KL clevis lock',clip,'P277-60',-51*Z,gun)]:
        end=station-160.7*X+596.75*Y+47.25*Z
        right=moved(spun(part,Z,90),end)
        for side,n in [('R',1),('L',-1)]:
            row=ref or ('P277-55' if n==1 else 'P277-54')
            add('BC'+key+side,label+' '+side,row,right if n==1 else right.mirror(O,Y),
                col,V(0,n*delta.y,delta.z),'Rear brake controls')
    inner('Stop','Lever stop pin',bore(137,20,52.4,2.45,30),45*Y-110*Z,iron)
    # A rounded link between cam and adjuster. No swept actuation claim.
    pin=lathe([(0,56.25),(2,56.25),(2.35,56.65),(2.35,57.35),(2,57.75),(0,57.75)])
    inner('Pusher','Cam thrust button',moved(pin,bore_center),-88*Z,turned)

if __name__=='__main__':
    populate()
    save_study('BrakeControls',.025,check_fit,{k:.18 for k in parts})
