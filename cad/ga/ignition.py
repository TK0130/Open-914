"""1974 GA ignition. Local axes at the distributor clamp and coil bottom."""
from front_comparison import *
from bench import save_study
from assembly import check_fit
from core import axis_x
from forms import strip
from carrier import nut
from ga_exhaust import sweep

post=V(1430,118,367)
can=V(1308,63,415)
red='#9c4c32'
brown='#794431'
caprow='P395-12'
dizzy='GA distributor'
hv='GA ignition coil'
tower={1:(-15,-15),4:(-15,15),3:(15,15),2:(15,-15),0:(0,0)}
def distribute():
    def item(k,n,q,c,d,r='P394-60'):
        add('Dist'+k,n,r,moved(q,post),c,d,dizzy)
    stem=lathe([(6.2,-35),(12.3,-35),(13.45,-34),(13.45,-21),(11.7,-20.6),(11.7,-17.2),
        (13.45,-16.8),(13.45,2),(20,2),(20,6),(29,10),(32,13),(32,54),(33.6,55),
        (33.6,59),(29.6,59),(29.6,15),(24,12),(6.2,12)],[0,.45,.3,.2,.2,.2,.2,.25,.5,.5,1.2,1.7,.5,.5,.3,.2,.8,1,0])
    stem=trim(stem,[box(-13,-37,20,26,13,10),box(-17,24,43,13,14,5)])
    item('Body','Distributor housing and grooved stem',stem,alloy,-26*Z)
    tor=Part.makeTorus(13.05,1.32,V(0,0,-18.9))
    item('Seal','Distributor sealing ring',tor,rubber,-65*Z,'P395-49')
    shank=joined(cyl(0,0,-41,6.05,107),[cyl(0,0,-43,11.2,7),box(-9,-3,-46,18,4,4)])
    item('Shaft','Drive shaft and offset dog',shank,gun,-88*Z)
    clamp=ring(19.9,13.76,-1.8,3.8).fuse(slab(26,41,7,-1.8,3.8,0,31))
    clamp=trim(clamp,[cyl(0,0,-3,13.76,6),slab(9,20,4.4,-3,6,0,37),box(-1,-22,-3,2,13,6)])
    item('Clamp','Slotted clamp plate',clamp,turned,-51*Z,'P395-47')
    board=slab(25,27,2,20.3,9.4,0,-23).fuse(slab(29,12,3,18,14,0,-39))
    board=board.cut(box(-12,-46,20,24,9,10))
    item('Trigger','D-Jet pulse sender and socket',board,'#433f39',-48*Y,'P396-34')
    for i,x in enumerate([-7,0,7],1):
        item('Contact'+str(i),'Trigger blade '+str(i),box(x-.48,-44,22,.96,7,5),brass,-66*Y,'P396-34')
    item('Plate','Breaker carrier plate',ring(29,6.45,36,2.4),turned,28*Z)
    item('Cam','Breaker cam and rotor drive',joined(ring(8.5,6.1,38.4,21),[
        slab(18,18,6,42,10).cut(cyl(0,0,41,6.1,13))]),gun,46*Z)
    # Dual chamber vacuum unit. The advance tube is vented on this throttle.
    bell=lathe([(0,-14),(13,-14),(24,-10),(27,-4),(27,0),(30,.5),(30,3),
          (27,4),(24,9),(10,14),(4,14),(4,16),(2,16),(2,32),(0,32)])
    bell=bell.fuse(cyl(0,17,-27,2.5,20))
    bell=trim(bell,[cyl(0,0,8,1.1,26),cyl(0,17,-29,1.4,24)])
    origin=V(0,66,43)
    q=axis_x(bell,*origin)
    leg=slab(12,36,3,34,3,-9,46).cut(cyl(0,0,33,32.1,6))
    q=q.fuse(leg).removeSplitter()
    item('Cell','Dual vacuum unit with advance and retard ports',q,'#b2a67c',56*Y,'P396-13')
    condenser=lathe([(0,0),(8,0),(9,1),(9,31),(8,32),(4,32),(4,36),(0,36)])
    item('Condenser','Condenser and insulator',moved(condenser,V(38,-23,14)),turned,48*X,'P396-19')
    # Keep rotor and carbon brush individually visible beneath the cap.
    rotor=joined(cyl(0,0,59.6,10.6,17.5),[slab(30,14,5,68,10,6,0)])
    rotor=trim(rotor,[cyl(0,0,58,6.15,8.3)])
    item('Rotor','Rotor moulding',spun(rotor,Z,-135),red,64*Z)
    item('Strip','Rotor contact strip',spun(slab(29,6,2,78,1.4,9,0),Z,-135),brass,78*Z)
    cap=lathe([(29.75,59),(34.4,59),(34.4,63),(32.5,64),(32.5,88),(30.5,92),
        (26,95),(0,95),(0,90),(25,90),(29.75,86)],[.32,.46,.45,.3,1.8,1,1.1,0,0,1.1,.7])
    holes=[]
    for i,(x,y) in tower.items():
        top=122 if i==0 else 118
        q=lathe([(0,89),(9.5,89),(9.5,96),(8.05,101),(8.05,top-3),(8.55,top-2.6),
                 (8.55,top-1),(7.9,top),(0,top)],[0,.5,.5,1,.25,.3,.3,.2,0])
        cap=cap.fuse(moved(q,V(x,y,0)))
        holes.extend([cyl(x,y,84,3.9,19),cyl(x,y,102,5,24)])
        postlug=lathe([(0,84),(3.65,84),(3.65,102),(4.7,102),(4.7,top-4),
                    (3.67,top-4),(3.67,104),(0,104)])
        item('Tower'+str(i),'HT socket '+(str(i) if i else 'coil'),moved(postlug,V(x,y,0)),brass,130*Z,caprow)
    item('Cap','Five-tower distributor cap',trim(cap,holes),brown,102*Z,caprow)
    item('Brush','Centre carbon brush',cyl(0,0,79.4,2.65,4.6),gun,91*Z,caprow)
    for s,h in [(-1,'F'),(1,'A')]:
        clip=strip([V(x,-4,z) for x,z in [(32.8,21),(37,24),(42,43),(40,60),(36,66),(33.3,67)]],8*Y,1.05,3)
        item('Clip'+h,'Cap retaining spring '+h,clip if s>0 else spun(clip,Z,180),iron,s*50*X,'P396-38')
def coil():
    def item(k,n,q,c,d,r='P394-05'):
        add('Spark'+k,n,r,moved(along(q),can),c,App.Rotation(X,-90).multVec(d),hv)
    tin=lathe([(0,0),(24,0),(27.5,3),(27.5,100),(29,101),(29,105),(25.5,106),(25.5,99),(0,99)],
              [0,1.4,1.2,.45,.62,.74,.24,.24,0])
    item('Can','12 V coil can and lip',tin,'#464a4e',-56*Z)
    lid=lathe([(0,99),(25.2,99),(25.35,106),(22.6,111),(11,111),(8.8,116),
        (8.8,139),(9.2,139.6),(9.2,141),(8.5,142),(5,142),(5,112),(0,112)])
    lid=trim(lid,[cyl(x,0,104,2.7,12) for x in [-17,17]])
    item('Head','Insulating head and high tension tower',lid,'#272926',36*Z)
    item('HT','Coil secondary socket',ring(4.86,3.68,112,24),brass,54*Z)
    for s,h in [(-1,'1'),(1,'15')]:
        x=s*17
        item('Stud'+h,'Primary post '+h,cyl(x,0,104,2.47,21),brass,48*Z)
        item('Nut'+h,'Primary nut '+h,moved(nut(8,2.53,112.2,4.3),x*X),turned,64*Z)
        tab=slab(6.3,21,1.4,111,1.2,x,6.5).cut(cyl(x,0,110,2.55,4))
        item('Tab'+h,'Primary blade '+h,tab,brass,42*Z)
    strap=ring(29.2,27.6,30,30).cut(box(-4,25,29,8,9,32))
    for s in [-1,1]:
        ear=slab(34,2,0.8,30,30,20*s,30)
        ear=ear.fuse(slab(2,7,0.4,30,30,s*5.1,27.9))
        strap=strap.fuse(ear).cut(bore(s*30,26,45,3.3,10))
    strap=strap.cut(cyl(0,0,29,27.6,32)).removeSplitter()
    item('Band','Restraining strap with pierced feet',strap,turned,52*Y,'P394-17')
if __name__=='__main__':
    distribute()
    coil()
    save_study('Ignition',.038,check_fit)
