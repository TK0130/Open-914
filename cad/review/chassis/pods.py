"""Pop-up light carrier, US sealed beam and motor. Units mm."""
from blanks import *
from winder import turn
P=V(-991,0,457);M=V(-1060,0,301);C=P+V(-65,0,-42)
deployed=P+App.Rotation(Y,60).multVec(C-P)
throw=((deployed-M).Length-(C-M).Length)/2
B=M-unit(C-M)*throw
def axial(points,r=0):return spun(lathe(points,r),Y,90)
def lighting(old):
    origin=V(-1148,522,492)
    def local(key):return moved(spun(old[key+'R'],Y,60,P),-origin)
    beam=local('L01')
    # Hollow reflector and stepped terminal collars. The spherical face retains the earlier J571d envelope.
    void=axial([(0,-23),(37,-18.5),(61,-11),(79,-5),(79,-1),(69,13),(56,30),(41,43),(26,51),(0,51)],
               [0,33,30,2,2,23,22,16,6,0])
    beam=beam.cut(void)
    for y,z in [(-12,0),(12,0),(0,15)]:
        beam=beam.fuse(cyl(59,y,z,4.85,2.3,X))
    band=axial([(84.5,-11.3),(90.5,-11.3),(90.5,1),(89.3,1),(89.3,-9.7),(84.5,-9.7)],
               [.45,2.3,.35,.35,1.1,.35])
    cup=local('L03')
    for angle in [0,120,240]:
        ear=moved(spun(slab(12,11,4,-1.1,2.1),V(1,1,1),120),V(0,0,94.5))
        ear=ear.cut(cyl(-3,0,95,2.2,6,X)).cut(Part.makeCone(3.55,2.2,1.35,V(-1.1,0,95),X))
        band=band.fuse(spun(ear,X,angle))
        fast=axial([(2.2,3),(5,3),(5,7),(4,8),(2.2,8)],[0,0,.8,.55,0])
        cup=cup.fuse(spun(moved(fast,V(0,0,95)),X,angle))
    cup=cup.fuse(axial([(34,62),(39,62),(39,64),(36,64),(36,67),(34,67)],[0,0,.7,.6,.55,0]))
    mask=local('L04')
    for y,z in [(-81,-75),(81,-75),(0,97)]:
        mask=mask.cut(Part.makeCone(3.5,2,1.5,V(-15,y,z),X))
    for y in [103,-104]:
        for x in (34,47,60):
            mask=mask.cut(punch_xz(6,34,2.9,x,y+4,-31,7))
    carrier=local('L05')
    for y in (-98,94):
        ring=turn(157,-35,[(7,y),(9.2,y),(9.2,y+4),(7,y+4)],[0,.7,.7,0])
        carrier=carrier.fuse(ring)
    for y in [-103,98]:
        for x,z in [(70,-3),(95,-10)]:carrier=carrier.cut(cyl(x,y,z,4.5,7,Y))
    parts=[('L01',beam,-87*X,'#c2dee3'),('L02',band,-141*X,alloy),('L03',cup,O,steel),
           ('L04',mask,-202*X,dark),('L05',carrier,104*X,zinc)]
    hands('Pod',[(key,moved(q,origin),d,c) for key,q,d,c in parts],{'pose':'Deployed, separate from closed lift mechanism',
          'lens_radius_mm':152.4,'flange_diameter_mm':178,'root_diameter_mm':168,'terminal_count':3})
def drive(old):
    crank=old['L06R'];rod=old['L07R']
    crank=crank.fuse(turn(M.x,M.z,[(4.2,392.1),(7,392.1),(7,394),(4.2,394)],[0,.5,0,0]))
    crank=crank.cut(cyl((B.x+M.x)/2,391,(B.z+M.z)/2,2,13,Y))
    # Pressed stiffener along the pushrod center, stopping before both sleeve shoulders.
    path=C-B
    angle=-math.degrees(math.atan2(path.z,path.x))
    def band(i):
        return moved(spun(punch_xz(path.Length-29-2*i,8-2*i,3.9-i,path.Length/2,409.7-i,0,1.7),Y,angle),B)
    rod=rod.fuse(band(0)).cut(moved(band(1),-4*Y))
    out=[('L06',crank,-37*Y,zinc),('L07',rod,47*Y,alloy)]
    for i,a in enumerate([B,C]):
        b=turn(a.x,a.z,[(4.5,401.5),(7,401.5),(7,402.9),(5.4,402.9),(5.4,407.9),(5,407.9),
                   (5,407),(4,407),(4,402)], [.25,.3,.3,.16,.15,.12,.2,.21,.18])
        out.append(('L0'+str(i+8),b,20*Y,zinc))
    for i,y,low in [(0,402,361.2),(1,632,332)]:
        q=old['L1'+str(i)+'R']
        q=q.cut(punch_xz(14,29,6.5,-991,y+6,low+45,11))
        q=q.cut(Part.makeCone(1.9,1,.9,V(-991,619 if i else 424,457),Y if i else -Y))
        out.append(('L1'+str(i),q,i*68*Y,steel))
    gear=old['L12R']
    # Cast end cover, radial spokes, motor can seam and recessed cover screws.
    gear=gear.fuse(turn(-1060,301,[(0,320),(12,320),(14,322),(31,322),(34,324),(0,324)],[0,.6,.7,.7,0,0]))
    for i in range(6):
        phi=i*60
        rib=box(-1049,320,299.6,19,3,2.8)
        gear=gear.fuse(spun(rib,Y,phi,M))
        gear=gear.cut(spun(cyl(-1033,318,301,2.05,8,Y),Y,phi,M))
    for z in [340,389]:
        gear=gear.fuse(moved(lathe([(27,z),(28.3,z),(28.3,z+2.7),(27,z+2.7)],[0,.5,.5,0]),V(-1060,348,0)))
    for side in [-1,1]:gear=gear.cut(cyl(-1060+side*18,348,397,2.6,11))
    knob=old['L13R'].cut(cyl(-1060,348,415,9.4,7)).cut(box(-1066,346.8,413,12,2.4,9))
    knob=knob.cut(cyl(-1060,348,406,4.2,6))
    out.extend([('L12',gear,-107*Y,steel),('L13',knob,45*Z,rubber)])
    hands('Lift',out,{'pose':'Closed','motor_throw_mm':throw,'rod_centers_mm':path.Length,'warning':'No motion clearance or load check'})
if __name__=='__main__':
    old=originals('lighting');lighting(old);drive(old)
