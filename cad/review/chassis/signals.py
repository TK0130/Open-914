"""US indicator and marker details and compartmented rear lamps. Non-optical geometry."""
from blanks import *
from pods import axial
amber='#eb9024'
def indicators(old):
    theta=math.degrees(math.asin(1212.5/3550))
    pos=V(-1112.5,728.5,638-3550+sqrt(3550**2-1212.5**2))
    def off(key):return spun(moved(old[key+'R'],-pos),Y,theta)
    def install(q):return moved(spun(q,Y,-theta),pos)
    a,b,c=map(off,['L14','L15','L16'])
    for k in [-1,1]:
        # Bayonet entry notches and two reinforced mounting posts.
        a=a.cut(box(13,9 if k==1 else -13,-56,4,4,8))
        a=a.fuse(moved(lathe([(2.1,-6),(4,-6),(4.6,0),(4.6,2),(2.1,2)],[0,.5,.6,0,0]),81*k*X))
        b=b.cut(Part.makeCone(3.25,2.3,.95,V(81*k,0,10),-Z))
        c=c.cut(cyl(81*k,0,-1,4.8,5))
    # Recessed longitudinal prismatic texture inside the amber lens.
    for i in range(-5,6):
        y=i*3.4;reach=66*sqrt(1-(y/20)**2)
        b=b.fuse(prism([(-reach,y-1.28,11),(-reach,y,9.9),(-reach,y+1.28,11)],X*(2*reach)))
    def oval(a,b):
        return prism([(a*cos(i*pi/28),b*sin(i*pi/28),-.2) for i in range(56)],.85*Z)
    c=c.cut(oval(89,30).cut(oval(86.5,27.5)))
    hands('Indicator',[('L14',install(a),O,steel),('L15',install(b),60*Z,amber),('L16',install(c),-39*Z,rubber)],
          {'configuration':'US all amber','socket':'Opposed notches. Bulb, electrical contacts and clips omitted.'})
def marker(old):
    a=old['L17R'];b=old['L18R']
    # The lower locating projection seats in the fourth hole on the fender.
    a=a.fuse(cyl(-1031,819,314,4.1,7,Y)).cut(cyl(-1031,818,314,2.4,6,Y))
    for x in [-1056,-1006]:
        a=a.fuse(cyl(x,820,341,3,6,Y)).cut(cyl(x,819,341,2.3,12,Y))
    for z in [315,367]:
        b=b.cut(Part.makeCone(3.3,2.2,1.1,V(-1031,842,z),-Y))
    # Secondary lens array on the back surface.
    for z in range(-16,17,4):
        w=sqrt(27**2-z*z)
        b=b.fuse(prism([(-1031-w,844,340+z),(-1031-w,842.8,341+z),(-1031-w,844,342+z)],2*w*X))
    hands('Marker',[('L17',a,O,alloy),('L18',b,40*Y,amber)],{'stud_pitch_mm':50,'lower_center_offset_mm':27,
          'note':'Purpose of lower hole is inferred. Verify against lamp back.'})
def tail(old):
    body=old['L19R'];clear=old['L20R'];red=old['L21R']
    for x,y,z,r in [(2689,461,526,13),(2689,551,536,7),(2689,609,532,13),(2683,771,534.5,13)]:
        seat=axial([(r,0),(r,-10),(r+2,-10),(r+2,-7),(r+3.5,-6),(r+3.5,-4),(r+2,-3),(r+2,0)],
                   [0,.5,.45,.45,.4,.45,.45,0])
        body=body.fuse(moved(seat,V(x,y,z)))
        body=body.cut(box(x-11,y-2,z-r-4,6,4,8)).cut(box(x-11,y-2,z+r-4,6,4,8))
    # Set the upper wall inside the cross-panel return. Retain the lens and wrap stations.
    body=body.fuse(box(2693,436,579.3,50,212,2.2)).cut(box(2685,424,582.25,58,236,5))
    for old_y,y,length in [(412,410,45),(671,678,66)]:
        for old_z,z in [(498,493),(571,569)]:
            body=body.cut(cyl(2724,old_y,old_z,6.05,19,X))
            body=body.fuse(cyl(2743-length,y,z,2.9,length,X)).fuse(cyl(2740,y,z,5,3,X))
            body=body.cut(Part.makeCone(1.45,.7,.75,V(2743-length,y,z),X))
    for z in range(-42,43,4):
        clear=clear.fuse(prism([(2762,432,533.4+z),(2760.9,432,534.5+z),(2762,432,535.6+z)],56*Y))
    # Raised rectangular reflex field and back-face prisms on the two main zones.
    ring=slab(60,89,4,0,1.2).cut(slab(56,85,2,-1,5))
    red=red.fuse(moved(spun(ring,V(1,1,1),120),V(2765,530,534.5)))
    for y in list(range(504,558,3))+list(range(572,688,5)):
        red=red.fuse(prism([(2762,y-1.22,493),(2760.85,y,493),(2762,y+1.22,493)],83*Z))
    hands('TailLamp',[('L19',body,O,dark),('L20',clear,70*X,'#c0d6df'),('L21',red,87*X,'#ab3334')],
          {'lens_height_mm':106,'application':'US red with clear reverse','note':'Prism patterns for identification only.'})
if __name__=='__main__':
    old=originals('lighting');indicators(old);marker(old);tail(old)
