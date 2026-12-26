"""1974 US 914 tank. All coordinates in mm in the revised front bay frame."""
from assembly import check_fit
from bench import *
from tub_check import shape,read_set

black='#34383c'
enamel='#292c32'
rubber='#49464a'
steel='#a4afb3'
zinc='#cdb687'
group='Fuel storage'
hold='Tank retention'
neck='Filler and vent'
level='Tank sender'
top=514.
seam=-298.
fill=V(-216,321,top)
stay=V(-231,39,top)
sender=V(-340,166,top)
# Transverse stations. Lower aft edge recedes around the steering shaft.
# y, front, rear shoulder, rear haunch, heel, bottom height
table=[
 (-414,-411,-115,-118,-163,181),(-365,-411,-115,-118,-163,181),
 (-339,-411,-118,-140,-192,181),(-315,-410,-132,-213,-305,206),
 (-276,-409,-171,-220,-328,245),(-237,-406,-176,-215,-329,246),
 (-200,-398,-176,-215,-329,245),(-158,-380,-176,-202,-327,240),
 (-123,-374,-176,-140,-256,225),(-96,-374,-176,-119,-163,181),
 (90,-374,-176,-119,-163,181),(144,-390,-176,-119,-163,181),
 (170,-396,-150,-119,-163,181),(197,-407,-109,-117,-163,181),
 (355,-411,-109,-117,-163,181),(414,-411,-109,-117,-163,181)]
def pressing(t):
    def wire(row,d=0,side=0):
        y,front,rear,haunch,heel,bottom=row
        y+=side
        f=front+t+d
        a=rear-t-d
        b=bottom+t+d
        u=top-t-d
        # Long crown, tapered forward wall and shallow lower draw.
        p=[(min(f,-414+t+d),u),(a,u),(haunch-t-d,357),
           (heel-t-d,b),(f+7,b),(f,329)]
        return outline([V(x,y,h) for x,h in p],[42-t,34-t,34-t,21-t,20-t,28-t])
    def end(row,s):
        return [wire(row,(27-t)*(1-cos(i*pi/12)),-s*(27-(27-t)*sin(i*pi/12))) for i in range(7)]
    return Part.makeLoft(end(table[0],-1)[::-1]+[wire(r) for r in table[1:-1]]+end(table[-1],1),True,True)

def circle(at,r,z,h):
    return cyl(at.x,at.y,at.z+z,r,h)
def ring(at,ri,ro,z,h):
    return circle(at,ro,z,h).cut(circle(at,ri,z-1,h+2))
def bolts(at,n,r):
    return [at+r*V(cos(a),sin(a),0) for a in [2*pi*i/n+pi/n for i in range(n)]]
fill_fix=bolts(fill,8,40)
level_fix=bolts(sender,5,26)
def pierce(q,centres,r,z,h):
    return q.cut(Part.makeCompound([circle(p,r,z,h) for p in centres]))
def storage():
    inner=pressing(1)
    # Pinch flange follows the raised steering channel on the underside.
    outline_yz=[(-423,top+9),(423,top+9),(423,172),(-101,172),
                (-130,217),(-146,224),(-166,259),(-203,266),
                (-271,267),(-307,212),(-311,196),(-335,172),(-423,172)]
    flange=profile([V(seam-1,y,z) for y,z in outline_yz],
                   [36,36,36,8,5,5,6,5,5,4,5,6,36],2*X)
    q=pressing(0).fuse(flange).cut(inner)
    print('Gross cavity litres',inner.Volume/1e6,flush=True)
    # Seat rings extend below the sheet for the tapped fasteners.
    for at,outer,bore,fix in [(fill,47,32,fill_fix),(sender,32,21,level_fix)]:
        q=q.fuse(circle(at,outer,-12,12)).cut(circle(at,bore,-13,15))
        q=pierce(q,fix,2.55,-13,16)
    # Stand beneath the single inboard reservoir ear.
    post=moved(lathe([(0,0),(15,0),(15,2),(9,6),(9,28),(0,28)],
                     [0,.6,.6,2,.6,0]),stay)
    q=q.fuse(post).cut(circle(stay,3.1,12,18))
    # Outlet bosses only. No assumption about the hose paths below the tank.
    for y,r in [(54,7),(94,5)]:
        at=V(-234,y,181)
        q=q.fuse(circle(at,r+5,-10,13)).cut(circle(at,r,-11,16))
    add('FuelCell','Pressed steel tank with steering recess and pinch seam','P148-02',
        q.removeSplitter(),black,-86*Z,group)
    return inner.Volume/1e6

def supports():
    for s,hand,row in [(1,'R','P148-07'),(-1,'L','P148-05')]:
        # Slots straddle the pinch seam. Three pairs of relief pockets
        # open onto the outer bearing surface, as on the RH block in PET.
        q=profile([V(x,414,z) for x,z in [(-326,398),(-277,398),(-280,261),(-322,261)]],5,26.4*Y)
        q=q.cut(box(seam-2,413,251,4,12,159))
        for x in (-312,-289):
            for z in (286,329,372):
                q=q.cut(bore(x,426,z,7.5,16))
        if s<0:q=q.mirror(O,Y)
        add('FuelBuffer'+hand,'Slotted side buffer '+hand,row,q,rubber,s*95*Y,hold)
    # Derive the front strap landing from the surviving upper face of F04.
    panel=read_set(dest/'SpareFit.FCStd',{'StowDivider'})['StowDivider']
    face=next(f for f in panel.Faces if isinstance(f.Surface,Part.Plane)
              and f.Surface.Axis.x>.97 and f.Area>25000 and f.BoundBox.ZMax>520)
    n=face.Surface.Axis
    c=face.Surface.Position
    def land(h):
        return V(c.x+(.8-n.z*(h-c.z))/n.x,-13,h)
    rail=strip([land(482),land(506),V(-414,-13,514.8),V(-335,-13,514.8),
                V(-321,-13,531.8),V(-275,-13,531.8),V(-261,-13,514.8),
                V(-180,-13,514.8),V(-76,-13,464),V(-76,-13,428)],26*Y,1.6,5)
    # The arched bridge carries the strap across the standing joint.
    pad=strip([V(x,-15,h) for x,h in [(-330,515.5),(-322,515.5),(-314,529.5),
                 (-282,529.5),(-274,515.5),(-266,515.5)]],30*Y,3,3.1)
    # Folded clevis ears on the band. Hardware modelled without threads.
    for x in (-300.1,-297.5):
        rail=rail.fuse(profile([V(x,y,z) for y,z in [(-11,532),(11,532),(11,549),(-11,549)]],
                               [0,0,4,4],1.6*X))
    rail=rail.cut(cyl(-311,0,541.5,3.25,26,X))
    def cross(q):return moved(spun(q,Y,90),V(-301.4,0,541.5))
    screw=hexagon(10,-4,4).fuse(cyl(0,0,0,3,12))
    nut=hexagon(10,6.8,5).cut(cyl(0,0,6,3.05,7))
    add('FuelTension','M6 x 12 strap screw','P148-27',cross(screw),zinc,-50*X+115*Z,hold)
    add('FuelNut','M6 strap nut','P148-21',cross(nut),zinc,55*X+115*Z,hold)
    for i,z in enumerate((0,5.5)):
        lock=ring(O,3.1,5.9,z,1.3).cut(box(-.4,2,z-1,.8,5,4))
        add('FuelLock'+str(i+1),'B6 split ring '+str(i+1),'P148-15',
            cross(lock),steel,(45*i-22)*X+115*Z,hold)
    add('FuelBridge','Strap bridge over tank joint','P148-13',pad,rubber,57*Z,hold)
    add('FuelBand','Centre restraining strap and end tabs','P148-09',rail,'#8e8274',99*Z,hold)

def fasten(centres,tag,z,length,offset):
    filler=tag=='Filler'
    for i,p in enumerate(centres,1):
        washer=ring(p,2.65,5,z,1)
        head=cyl(0,0,0,4.25,5).cut(hexagon(4,2.5,3)) if filler else hexagon(8,0,3.5)
        bolt=moved(head.fuse(cyl(0,0,-length,2.5,length)),p+(z+1)*Z)
        name='Fuel'+tag
        g=neck if filler else level
        add(name+'Washer'+str(i),tag+' 5.3 washer '+str(i),'P149-17' if filler else 'P421-13',
            washer,steel,offset*Z,g)
        add(name+'Fix'+str(i),tag+' M5 x '+str(length)+' screw '+str(i),'P149-12' if filler else 'P421-15',
            bolt,zinc,(offset+28)*Z,g)

def vessel(t):
    # Aft inboard cutback skirts the fresh-air trough. Recess around
    # the cap has an open centre down to the lower mounting flange.
    plan=[(-421+t,26+t),(-246-t,26+t),(-246-t,55+t),(-227-t,55+t),
          (-227-t,252+t),(-129-t,252+t),(-129-t,389-t),
          (-235-t,389-t),(-235-t,404-t),(-421+t,404-t)]
    p=profile([V(x,y,542+t) for x,y in plan],[22,7,9,7,10,12,15,5,6,22],Z*(36-2*t))
    p=edge_round(p,8-t,lambda e:e.BoundBox.ZLength<.001)
    well=slab(116+2*t,112+2*t,48+t,538,46,fill.x,fill.y)
    q=p.cut(well)
    return edge_round(q,3-t,lambda e:e.BoundBox.ZLength<.001 and
                      -276<=e.BoundBox.XMin and e.BoundBox.XMax<=-156 and
                      e.BoundBox.YMin>262 and e.BoundBox.YMax<379)
def expansion():
    gasket=pierce(ring(fill,32,47,0,2),fill_fix,2.8,-1,4)
    add('FuelFlangeSeal','Eight-hole filler neck gasket','P148-57',gasket,rubber,34*Z,neck)
    # Peripheral weld lip follows the perimeter of the two pans.
    env=vessel(0)
    lip=max(env.slice(Z,560),key=lambda w:w.Length)
    lip=Part.Face(lip.makeOffset2D(3)).extrude(2*Z).cut(slab(116,112,48,538,46,fill.x,fill.y))
    reservoir=env.fuse(lip).cut(vessel(1))
    # The neck is integral to item 18. Keep the fuel bore open through
    # the mounting plate and leave the vapour volume separate.
    neckwall=moved(lathe([(28,2),(47,2),(47,5),(32,5),(30,11),(30,61),
                          (32,63),(32,67),(28,67)],[0,.8,.8,1,1,1,.7,.7,.7]),fill)
    neckwall=pierce(neckwall,fill_fix,2.75,0,7)
    # Bolt heads need room inside the drawn cup.
    collar=ring(fill,45.7,47,4,25).fuse(ring(fill,45.7,63.5,27.5,1.8))
    reservoir=reservoir.fuse(collar).fuse(neckwall)
    for x,y in [(-285,26),(-345,404)]:
        base=y-20 if y<200 else y-3
        reservoir=reservoir.fuse(bore(x,base,554,4,23)).cut(bore(x,base-1,554,2.4,25))
    ear=slab(39,24,6,542,3,-238,39).cut(circle(stay,3.3,26,7))
    reservoir=reservoir.fuse(ear)
    clip=ring(stay,3.1,5.9,31,1.3).cut(box(stay.x-.4,stay.y+2,544,.8,5,4))
    bolt=circle(stay,3,16.3,16).fuse(moved(hexagon(10,32.3,4),stay))
    add('FuelStayLock','Expansion tank B6 split ring','P149-26',clip,steel,142*Z,neck)
    add('FuelStayBolt','Expansion tank M6 x 16 screw','P149-20',bolt,zinc,175*Z,neck)
    add('FuelExpansion','Expansion reservoir and recessed filler neck','P148-60',
        reservoir,enamel,100*Z,neck)
    fasten(fill_fix,'Filler',5,15,147)
    add('FuelCapSeal','Fuel cap sealing ring','P149-09',ring(fill,26,32,67,2),rubber,195*Z,neck)
    cap=lathe([(0,69),(33,69),(33,58),(36,58),(37.5,78),(34,81),(0,81)],
              [0,.7,.6,.7,1.5,2,0])
    for i in range(32):
        cap=cap.cut(spun(cyl(38,0,58,2,19),Z,11.25*i))
    add('FuelCap','Fluted fuel cap','P149-04',moved(cap,fill),steel,232*Z,neck)

def gauge():
    seal=pierce(ring(sender,21,32,0,1.5),level_fix,2.8,-1,4)
    add('FuelSenderSeal','Five-hole sender seal','P421-12',seal,rubber,240*Z,level)
    tube=lathe([(0,-305),(18,-305),(20,-303),(20,1.5),(32,1.5),
                (32,4.5),(18,4.5),(16,9),(0,9)],[0,1,1,0,.5,.5,1,1,0])
    tube=tube.cut(cyl(0,0,-303,19,303))
    for x,y in [(-8,0),(6,-7),(6,7)]:
        tube=tube.fuse(box(x-.4,y-3.15,8,.8,6.3,10))
    tube=pierce(moved(tube,sender),level_fix,2.8,0,7)
    add('FuelSender','Tubular fuel level sender','P421-10',tube,steel,320*Z,level)
    fasten(level_fix,'Sender',4.5,12,361)

if __name__=='__main__':
    storage()
    supports()
    expansion()
    gauge()
    save_study('FuelTank',.09,check_fit)
