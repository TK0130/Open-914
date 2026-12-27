"""GA D-Jet service parts. Local coordinates, nozzle at Z=0. No vehicle pose."""
from fuel_rails import spacing
from bench import save_study
from common import *
from carrier import nut
from timing import align
green='#178453'
zinc='#a6a798'
fuel='P123-16'
reg='P121-42'

def injector():
    # Station trace of Bosch 0 280 150 019 scaled at the nozzle seat.
    body=lathe([(0,0),(3.52,0),(4.22,.88),(4.22,8.1),(6.58,8.1),
        (6.58,11),(5.92,11.35),(5.92,12.65),(6.58,13),(6.58,14.5),
        (7.5,15.3),(7.5,24.4),(6.42,25.6),(9.25,25.6),(11.46,27.5),
        (11.46,35.5),(10.46,35.5),(10.46,44.1),(11.46,44.1),
        (11.46,51.25),(0,51.25)],
        [0,.8,.8,.12,.45,.23,.25,.25,.23,.42,.6,.6,.25,.76,1.6,.2,.18,.18,.2,.42,0])
    body=body.cut(cyl(0,0,-1,2.85,1.88)).fuse(cyl(0,0,-.28,.63,1.3)).removeSplitter()
    # Connector bore, rim and two flat contacts on an inclined axis.
    direction=V(0,-cos(pi/7),sin(pi/7))
    origin=V(0,-6.1,55.9)
    def plug(q):return align(q,origin,direction)
    cap=lathe([(0,51.25),(11.55,51.25),(11.55,53.1),(9.15,55.1),
        (9.15,58.1),(8.05,60.05),(0,60.05)],[0,.35,1.15,.82,.86,.78,0])
    socket=slab(15,10.7,2,0,12.9)
    lip=roll(slab(16.25,11.9,2.5,10.45,2.6),.62,2,13.05)
    cavity=slab(12.45,8.2,1.22,4.4,11)
    socket=socket.fuse(lip)
    cap=cap.fuse(plug(socket)).cut(plug(cavity)).removeSplitter()
    cap=cap.cut(box(-24,-28,40,48,56,11.25)).cut(axle(-15,0,57.15,1.58,30))
    nipple=lathe([(2.8,60.05),(3.76,60.05),(3.76,68.3),(4.42,68.6),
        (4.42,69.25),(3.53,74.3),(2.8,74.3)],[0,.12,.16,.17,.2,.25,.16])
    items=[
        ('Can','Nozzle and stepped solenoid case',fuel,body,'#484947',-15*Z),
        ('Socket','Green terminal housing',fuel,cap,green,16*Z),
        ('Inlet','Beaded fuel inlet',fuel,nipple,zinc,34*Z),
        ('Seat','Inner valve seat','P122-35',lathe([(4.25,3),(6.8,3),(6.8,8.1),(4.25,8.1)],.36),rubber,-38*Z),
        ('Cushion','Outer support ring','P122-44',lathe([(10.5,35.8),(15.5,35.8),(16,36.4),
            (16,43.2),(15.5,43.8),(10.5,43.8)],[.27,.42,.42,.42,.42,.27]),'#272625',-26*Z)]
    for i,x in enumerate([-3,3],1):
        tab=slab(2.7,.62,.21,4.4,6.85,x,0).cut(cyl(x,-1,9.24,.53,2,Y))
        items.append(('Pin'+str(i),'Terminal blade '+str(i),fuel,plug(tab),brass,16*Z+direction*24))
    # Index the injectors under the branch bores only for bench comparison.
    for sign,hand in [(-1,'L'),(1,'R')]:
        for dx,pos in [(-1,'F'),(1,'A')]:
            at=V(dx*spacing/2,sign*49,-120)
            for stem,label,row,q,col,d in items:
                if sign>0:q=spun(q,Z,180)
                add('Jet'+stem+hand+pos,label+' '+hand+pos,row,moved(q,at),col,
                    V(dx*11,sign*(14-d.y),d.z),'GA injectors')

def pressure():
    at=V(152,0,-62)
    def part(key,label,q,col,d,row=reg):
        add('DReg'+key,label,row,moved(q,at),col,d,'D-Jet pressure regulator')
    # DS 11194 replacement photo proportions using the hose ends for scale.
    lower=lathe([(0,-27),(13.8,-27),(17.6,-24.8),(18.65,-22),
        (18.65,-2.6),(24.2,-2.6),(25.4,-1.75),(25.4,0),(0,0)],
        [0,1.9,2,2.4,.65,.5,.6,.35,0])
    lower=lower.cut(cyl(0,0,-28,2.8,10)).cut(cyl(0,-21,-15.7,2.8,11,Y))
    part('Cup','Regulator lower pressing',lower,zinc,-10*Z)
    cap=lathe([(0,0),(25.4,0),(25.4,1.2),(24.1,2.1),(19.25,2.1),
        (18.6,3.4),(18.6,19.5),(14.3,26.7),(5,26.7),(5,28.1),(0,28.1)],
        [0,.35,.61,.73,.71,.48,5.3,3,.33,.24,0])
    part('Cap','Rolled regulator cover',cap,'#bcc0b6',9*Z)
    tail=lathe([(2.8,0),(5.25,0),(5.25,9.4),(4.95,10.2),(3.8,10.2),
        (3.8,22.4),(4.28,22.9),(4.28,23.7),(3.7,26.4),(2.8,26.4)],.16)
    part('Tail','Axial outlet and mounting stem',align(tail,-27*Z,-Z),turned,-24*Z)
    stub=lathe([(2.8,0),(5.05,0),(5.05,4.2),(3.8,4.45),(3.8,17.3),
        (4.4,17.75),(4.4,18.52),(3.75,21.3),(2.8,21.3)],.17)
    stub=align(stub,V(0,-16,-15.7),-Y).cut(cyl(0,0,-24,18.65,16))
    part('Inlet','Radial pressure inlet',stub,turned,-23*Y-10*Z)
    part('Adjust','Socket adjuster',cyl(0,0,28.1,2.93,7.5).cut(moved(hexagon(3,0,4),33*Z)),gun,34*Z)
    part('Lock','Adjuster locknut',nut(10,3.04,28.1,4.7),turned,20*Z)
    part('Insulator','Outlet insulator',lathe([(5.35,-30),(10.65,-30),(10.65,-27),(5.35,-27)],.36),
         rubber,-38*Z,'P122-60')
    part('Nut','Outlet retaining nut',nut(17,5.4,-35.6,5.6),gold,-55*Z,'P122-58')

if __name__=='__main__':
    injector()
    pressure()
    save_study('Injection',.025)
