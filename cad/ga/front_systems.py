"""External wipers, ventilation, washer circuit and tunnel fuel feeds, 1974 US study."""
from assembly import check_fit
from bench import *
from tub_check import shape
from cowl_services import local,tube
import sweep_layout as sw

black='#303438'
rubber='#44494c'
alloy='#a2a8aa'
bronze='#b39c65'
blue='#83a8b6'
beige='#b2aa88'
arms='Windshield wiper arms'
blades='Windshield blades'
vent='Fresh air distribution'
drain='Plenum drains'
water='Washer system'
fuel='Tunnel fuel lines'

def orient(q,basis,point):
    m=App.Matrix()
    for i in range(3):
        for j in range(3):setattr(m,'A'+str(i+1)+str(j+1),float(basis[i,j]))
    return moved(q.transformed(m),V(*point))


def wipers():
    for hand,row in [('L','P435-18'),('R','P435-29')]:
        state=sw.placement(hand)
        length=sw.setup(hand)[2]
        def put(k,name,q,g,col,offset,r=row):
            add('Sweep'+k+hand,name+' '+hand,r,orient(q,*state[g]),col,offset*Z,
                blades if g=='blade' else arms)
        # Upper shaft step is at local Z=17. Recess the underside for the boss.
        base=slab(35,18,8,-3,8,8).fuse(cyl(0,0,-3.8,10,8.8))
        base=base.cut(cyl(0,0,-6,5.15,8.1)).cut(cyl(0,0,-5,4.1,13))
        for s in (-1,1):
            lug=slab(20,3.2,1.4,-2,10,28,7.25*s)
            base=base.fuse(lug)
        base=base.fuse(cyl(33,-9.5,3,2,19,Y))
        put('Head','Clamping head and hinge pin',base.removeSplitter(),'head',black,35)
        spring=tube(0,0,5,4.2,7.2,1.2).cut(box(-.55,3,4,1.1,6,4))
        put('Lock','Spindle lock washer',spring,'head',alloy,60,'P435-48')
        nut=hexagon(13,6.2,5.8).fuse(cyl(0,0,12,6.4,1.5)).cut(cyl(0,0,5,4.15,7.5))
        put('Nut','Domed spindle nut',edge_round(nut,1.3,lambda e:e.BoundBox.ZMin>13.49),
            'head',alloy,82,'P436-03')
        # Capped spring channel, tapered steel strip and central adapter.
        def section(x,w,d,h):
            return outline([V(x,y,z+h) for y,z in [(-w,-d),(w,-d),(w,d),(-w,d)]],.75)
        stem=Part.makeLoft([section(*s) for s in [(0,5.25,4.1,0),(16,5.25,5,1),
              (64,7,5,9),(112,5,3,13),(length-34,3.5,1.85,10),(length,3.5,1.85,6)]],True,True)
        stem=stem.fuse(cyl(0,-5.25,0,4.6,10.5,Y)).cut(cyl(0,-7,0,2.12,14,Y))
        stem=stem.cut(box(23,-3.5,-12,65,7,17))
        stem=stem.fuse(Part.makeSphere(6,V(length,0,4))).cut(Part.makeSphere(4.1,V(length,0,0)))
        put('Arm','Hinged channel and tapered wiper arm',stem,'arm',black,109)
        # Wiping edge follows the quartic crown. Keep 0.40 mm numerical
        # separation so that the two reference meshes do not flicker.
        u,y,a,b=state['contact']
        def edge(x):
            s=state['slope']
            c=1/(1+s*s)**.5
            h=-sw.ball
            for _ in range(6):
                d=c*(x-s*h)
                h=(sw.crown(u+a*d,y+b*d)-sw.crown(u,y)-sw.ball+.4)/c-s*x
            points=[(-.36,h),(.36,h),(1.3,h+2.4),(.8,h+3.2),(.8,h+4.3),
                    (3.5,h+4.3),(3.5,-18),(-3.5,-18),(-3.5,h+4.3),
                    (-.8,h+4.3),(-.8,h+3.2),(-1.3,h+2.4)]
            return outline([V(x,i,j) for i,j in points],0)
        lip=Part.makeLoft([edge(x) for x in range(-175,176,10)],True,True)
        put('Lip','350 mm molded wiping edge',lip.removeSplitter(),'blade',rubber,18,'P435-40')
        bridge=slab(346,8,3,-18,1.8)
        for s in (-1,1):
            arch=strip([V(x*s,-3,z) for x,z in [(36,-17),(50,-12),(117,-12),(135,-17)]],6*Y,2,4)
            bridge=bridge.fuse(arch)
        arch=strip([V(x,-3,z) for x,z in [(-91,-12),(-68,-8),(-15,-6),(15,-6),(68,-8),(91,-12)]],6*Y,2.6,7)
        bridge=bridge.fuse(arch).fuse(cyl(0,0,-6,2.1,5)).fuse(Part.makeSphere(4))
        put('Bridge','Articulated blade carrier and adapter',bridge.removeSplitter(),'blade',black,60,'P435-40')

from math import sin,cos,tan,acos,radians
def path(points,radius):
    # Replace corners by tangent arcs. Reject reversals and insufficient lands.
    start=points[0]
    edges=[]
    for a,b,c in zip(points,points[1:],points[2:]):
        u=(b-a).normalize()
        v=(c-b).normalize()
        theta=acos(max(-1,min(1,u.dot(v))))
        d=radius*tan(theta/2)
        first=b-d*u
        last=b+d*v
        mid=b-(u-v).normalize()*radius*(1/cos(theta/2)-1)
        assert (first-start).dot(u)>.001 and d<(c-b).Length,(b,d,start)
        edges.extend([Part.makeLine(start,first),Part.Arc(first,mid,last).toShape()])
        start=last
    return Part.Wire(edges+[Part.makeLine(start,points[-1])])

def run(points,radius,ri,ro):
    wire=path(points,radius)
    def section(r):
        return Part.Wire([Part.makeCircle(r,points[0],points[1]-points[0])])
    return wire.makePipeShell([section(ro)],True,False).cut(wire.makePipeShell([section(ri)],True,False))

def length_fit(layout,radius,length,lo,hi):
    for _ in range(32):
        mid=(lo+hi)/2
        pts=layout(mid)
        if path(pts,radius).Length>length:hi=mid
        else:lo=mid
    assert abs(path(pts,radius).Length-length)<.0001
    return pts

def world(x,y,z):return V(*(sw.origin+sw.C@[x,y,z]))
def distribution():
    for s,hand,row in [(-1,'L','P376-58'),(1,'R','P376-59')]:
        center=V(-28,321*s,561)
        def fit(k,name,q,col,offset):
            add('Flap'+k+hand,name+' '+hand,row,moved(q,center),col,offset,vent)
        # Split demister outlet, transverse collars and rocking vane.
        def shell(t):
            w=slab(73-2*t,78-2*t,13-t,-33+t,62-t)
            w=edge_round(w,9-t,lambda e:e.BoundBox.ZMax<-32.9+t)
            lid=slab(49-2*t,83-2*t,23-t,22,30+t)
            return w.fuse(lid)
        q=shell(0).fuse(slab(52,86,24,34,2))
        q=q.fuse(slab(76,81,14,18,2))
        for sign in [-1,1]:
            q=q.fuse(cyl(0,sign*20,-4,18,38,sign*Y))
            q=q.fuse(cyl(0,sign*52,-4,19,2,sign*Y))
        q=q.cut(shell(2)).cut(bore(0,-60,-4,16,120))
        q=q.fuse(box(-23,-1,30,46,2,22))
        q=q.fuse(cyl(-40,0,-4,6,6,X)).fuse(cyl(34,0,-4,6,6,X))
        fit('Case','Distribution box with divided outlet',q.cut(cyl(-43,0,-4,3.25,86,X)).removeSplitter(),black,54*Z)
        vane=spun(slab(65,43,5,-.9,1.8),X,36)
        fit('Vane','Butterfly and spindle',moved(vane,-4*Z).fuse(cyl(-45,0,-4,3,87,X)),rubber,57*X)
        lever=slab(12,36,5,-1,2,0,12).cut(cyl(0,0,-2,3.15,4)).cut(cyl(0,24,-2,1.9,4))
        lever=spun(spun(lever,Y,90),X,57*s)
        fit('Lever','Cable lever',moved(lever,V(-42,0,-4)),bronze,-54*X)
        bracket=strip([V(x,-20,z) for x,z in [(-36.5,9),(-36.5,31),(-54,31)]],40*Y,1.5,2)
        bracket=moved(bracket,-2.25*X)
        for y in [-12,12]:bracket=bracket.cut(cyl(-47,y,26,2.7,10))
        fit('Tab','Folded mounting ear',bracket,bronze,-42*X+58*Z)
        start=world(88+s*34,97*s,-102)
        end=center-58*s*Y-4*Z
        way=[start,start+26*s*Y,V(start.x,169*s,533),V(start.x,198*s,533),end-23*s*Y,end]
        duct=run(way,21,16,18)
        # Formed end cuffs and annular ribs on the straight leads.
        for a,b in [(start,1),(end,-1)]:
            for i in ([0,12] if b==1 else [0]):
                p=a+i*b*s*Y
                cuff=cyl(*p,19.6,7 if not i else 2,b*s*Y).cut(cyl(*p,17,8,b*s*Y))
                duct=duct.fuse(cuff)
        add('FlapDuct'+hand,'Flexible blower connector '+hand,'P376-57',duct.removeSplitter(),rubber,-62*Z,vent)

def drains():
    axis=world(88,-114,-108)
    down=V(*(-sw.C[:,2]))
    # Fit the left drop to the length noted for the short cut hose.
    def drop(d):
        return [axis,axis+18*down,V(-94,-114,507),V(-94,-114,500-d)]
    right=length_fit(drop,16,75,1,50)
    cross=right[-1]-19*Z
    add('RainShort','75 mm drain to tee','P376-20',run(right,16,8,10),rubber,33*Y,drain)
    q=cyl(0,0,-19,10,38).fuse(bore(0,-19,0,10,19))
    for z in [-16,13]:q=q.fuse(cyl(0,0,z,11,3))
    q=q.fuse(bore(0,-16,0,11,3))
    q=q.cut(cyl(0,0,-20,8,40)).cut(bore(0,-20,0,8,20))
    add('RainTee','Three-way drain junction','P376-22',moved(spun(q,Z,180),cross),beige,50*Y,drain)
    start=axis+228*Y
    left=[start,start+18*down,V(-94,114,504),V(-94,-28,493),cross+42*Y,cross+19*Y]
    add('RainCross','Right drain and cross hose','P376-21',run(left,16,8,10),rubber,-40*Y,drain)
    def tail(d):
        return [cross-19*Z,V(-94,-114,371),V(-108,-147,312),V(-179,-148,197),V(-235,-145,120-d)]
    end=length_fit(tail,21,400,-25,93)
    socket=moved(tube(0,0,-14,6,10,14),end[0])
    add('RainTail','400 mm lower drain','P376-25',run(end,21,6,8).fuse(socket).removeSplitter(),rubber,-77*Z,drain)

def washers():
    def hose(k,name,points,row='P440-28',ri=2,ro=3.5,r=12):
        add('Jet'+k,name,row,run(points,r,ri,ro),black if ri>2 else blue,38*Z,water)
    # Later 1974 black nozzles and non-return valve. Fit to both punched seats.
    at=V(-225,-265,607)
    q=bore(0,-16,0,3.5,32).fuse(bore(0,-7,0,6,14)).fuse(cyl(0,0,-16,3.5,16))
    q=q.fuse(bore(0,-1,0,6.7,2)).cut(bore(0,-17,0,2,34)).cut(cyl(0,0,-17,2,17))
    add('JetValve','Three-way check valve body','P440-19',moved(q,at),beige,-35*Y,water)
    for s,hand in [(-1,'L'),(1,'R')]:
        jet=slab(14,10,4.8,.65,7)
        jet=edge_round(jet,3,lambda e:e.BoundBox.ZMin>7)
        jet=jet.fuse(cyl(0,0,-10,4.2,11)).fuse(cyl(0,0,-21,3.4,13))
        jet=jet.fuse(cyl(0,0,-19,3.8,2)).cut(cyl(0,0,-23,1.6,28))
        jet=jet.cut(cyl(0,0,4,.65,9,X))
        add('JetTip'+hand,'Black spray nozzle '+hand,'P440-14',
            local(moved(jet,V(87,332*s,0))),black,64*Z,water)
        hose('Branch'+hand,'Washer branch '+hand,[world(87,332*s,-21),world(87,332*s,-43),
             V(-225,332*s,607),at+16*s*Y])
    hose('Switch','Return from column valve',[at-16*Z,V(-225,-265,563),
         V(-101,-261,552),V(-79,-237,515),V(27,-235,522),V(47,-349,518)])
    add('JetUnion','Bottle outlet ferrule','P440-29',moved(hexagon(17,0,10).cut(cyl(0,0,-1,6.15,12)),
        V(-148,526,381)),alloy,-38*Z,water)
    hose('Supply','Bottle to column valve',[V(-148,526,380),V(-148,526,352),V(-88,431,358),
        V(-99,420,434),V(-108,148,434),V(-113,-270,434),V(-86,-364,467),V(-85,-392,518),V(48,-395,518)])
    top=V(-320,526,566)
    normal=V(-sin(radians(54)),0,cos(radians(54)))
    joint=V(-491,432,564.5)
    hose('Air','Pressure cap line',[top+41*normal,top+53*normal,V(-398,465,586),
         V(-442,432,574.3),joint],'P440-23',2.1,4,9)
    hose('Spare','Pressure hose toward spare wheel',[joint,V(-506,432,561.5),V(-567,384,378),
        V(-740,224,369),V(-740,153,346)],'P440-25',2.1,4,16)

def tunnel():
    rear=shape('TubC05')
    for k,s,y,station,od,stock,rigid,hose in [
            ('Feed',-1,54,38,10,390,'P152-15','P152-04'),
            ('Return',1,94,66,8,440,'P152-24','P152-10')]:
        t=radians(26)
        direction=V(sin(t),0,-cos(t))
        start=V(-234+16*(1-cos(t)),y,149-16*sin(t))+direction*39
        entry=V(-219,station,43)
        def loop(w):
            if s<0:
                return [start,start+direction*11.5,V(-221,4,99),V(-248,-48,98),V(-246,y-w,84),V(-241,y-w,43),
                        V(-241,station,43),entry]
            return [start,start+direction*29,V(-248,y+s*85,76),V(-246,y+s*w,76),V(-241,y+s*w,43),
                    V(-241,station,43),entry]
        pts=length_fit(loop,10 if s<0 else 14,stock,120,260)
        q=run(pts,10 if s<0 else 14,od/2-.5,7.5 if s<0 else 6)
        add('Loop'+k,str(stock)+' mm '+k.lower()+' service hose',hose,q,rubber,-70*Z,fuel)
        line=[entry,V(700,station,43),V(933,station,26),V(1160,station,26)]
        q=run(line,95,od/2-1,od/2)
        add('Tunnel'+k,k+' pipe through center tunnel',rigid,q,beige,60*s*Y,fuel)
        # Straight lower wall is X=1079.8 to 1081.0. Model the upper
        # flange outside the wall and a long push-in rubber barrel.
        r=od/2
        sleeve=lathe([(r+.12,-16),(r+3.3,-16),(r+3.85,-14.5),(r+3.85,0),
                      (r+6.2,.2),(r+6.2,1.8),(r+5.6,2.4),(r+.12,2.4)],
                     [.28,.35,.45,.16,.35,.32,.4,.25])
        add('Sleeve'+k,str(od)+' mm rear fuel line sleeve','P153-62' if s<0 else 'P153-61',
            moved(spun(sleeve,Y,90),V(1081,station,26)),rubber,70*X,fuel)
        rear=rear.cut(cyl(1050,station,26,od/2+4,45,X))
    add('PortRear','Rear firewall with trial fuel passages','P297-53',rear,'#89a5b1',150*X,'Tunnel apertures')

if __name__=='__main__':
    if 'wipers' in sys.argv:
        wipers()
        save_study('WiperSweep',.06,check_fit)
    else:
        distribution()
        drains()
        washers()
        tunnel()
        save_study('FrontCircuits',.06,check_fit)
