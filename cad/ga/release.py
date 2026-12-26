"""Front compartment release and late spring study, in the hood trial frame."""
from assembly import check_fit
from bench import *

zinc='#c2a564'
steel='#8a8881'
black='#39383a'

def path_edges(points,r):
    edges=[]
    start=points[0]
    for i,p in enumerate(points[1:-1],1):
        a,b=unit(points[i-1]-p),unit(points[i+1]-p)
        h=a.getAngle(b)/2
        d=r/math.tan(h)
        left,right=p+d*a,p+d*b
        edges.extend([line(start,left),arc(left,p+unit(a+b)*r*(1/sin(h)-1),right)])
        start=right
    return edges+[line(start,points[-1])]

def sweep(edges,r):
    u=edges[0]
    ring=Part.Wire([Part.makeCircle(r,u.valueAt(u.FirstParameter),u.tangentAt(u.FirstParameter))])
    return Part.Wire(edges).makePipeShell([ring],True,True)

def assists():
    # Same saddle level as the existing F06 tower. Index the centre notch.
    bracket=strip([V(-444,y,z) for y,z in [(584,557),(601,557),(601,575)]],42*X,2,3)
    for x in (-435,-423,-411):
        tool=profile([V(x+u,596,w) for u,w in [(-4.4,578),(-2.9,565.5),(2.9,565.5),(4.4,578)]],
                     [0,2.8,2.8,0],10*Y)
        bracket=bracket.cut(tool)
    for x in (-438,-408):
        bracket=bracket.cut(cyl(x,590,555,2.8,5))
    # A tangent lead at each end of the helix keeps the wire a single solid.
    # Long single OCC helices can silently lose turns during approximation.
    turn=moved(spun(Part.makeHelix(4,32,11.5),Y,90),V(-397,600,573.2))
    coil=Part.Wire([moved(turn.Edges[0],i*32*X) for i in range(6)])
    assert abs(coil.Length-48*math.hypot(4,2*pi*11.5))<.005
    first,last=coil.Edges[0],coil.Edges[-1]
    p=first.valueAt(first.FirstParameter)
    q=last.valueAt(last.LastParameter)
    eye=spun(Part.Vertex(V(173,7,-62)),Y,-7.95).Point+V(-349.5,616,599.2)
    a=path_edges([V(-415,609,567.4),V(-423,609,567.4),V(-423,586,567.4),
                  p-14*first.tangentAt(first.FirstParameter),p],4.2)
    b=path_edges([q,q+14*last.tangentAt(last.LastParameter),V(eye.x,614,eye.z),
                  V(eye.x,626.5,eye.z)],5)
    spring=sweep(a+coil.Edges+b,1.65)
    nominal=pi*1.65**2*sum(e.Length for e in a+coil.Edges+b)
    print("coil volume and path estimate",spring.Volume,nominal,flush=True)
    assert abs(spring.Volume/nominal-1)<.001
    for s,n in [('R',1),('L',-1)]:
        def emit(key,name,row,t,col,delta):
            add('Assist'+key+s,name+' '+s,row,t if n>0 else t.mirror(O,Y),col,delta,'Front hood assistance')
        emit('Seat','Three-notch spring anchor on wheelhouse','P297-06' if n>0 else 'P297-05',
             bracket,'#b4382c',-47*Z)
        emit('Coil','Late hood tension spring with bent leads','P314-09',spring,black,-n*46*Y)

def register(q):
    return moved(spun(moved(q,V(0,-19.5,-29.5)),Y,-20.55),V(-1050,0,402.4))

def latch():
    def emit(k,name,q,d,col=zinc):
        add('Release'+k,name,'P314-36',register(q),col,d*X,'Lower hood lock')
    def blank(points,r,x,t):
        return profile([V(x,y,z) for y,z in points],r,t*X)
    def slot(y,z,w,h):
        return moved(spun(slab(h,w,w/2-.01,-23,48),Y,90),V(0,y,z))
    def shaft(y,z,r,x,t):return cyl(x,y,z,r,t,X)
    # Supplier view from the mechanism side. Origin at the crossbar.
    # Front pressing, flared mouth, spring window and stepped safety channel.
    shell=blank([(-31,10),(-8,10),(-3,-5),(3,-5),(8,10),(12,10),(12,-44),(-31,-44)],
                [2,1.1,2.6,2.6,1,1,2,2],-13,1.7)
    shell=shell.cut(blank([(-8,-26),(2,-22),(5,-29),(-5,-33)],1,-17,10))
    channel=strip([V(x,y,-43) for x,y in [(-12.15,10),(-12.15,13),(-17,16),(-17,33),
                    (-12.15,36),(-12.15,39),(1,39)]],53*Z,1.7,2.2)
    channel=channel.cut(blank([(16,-46),(25,-34),(43,-34),(43,-46)],1,-23,27))
    shell=shell.fuse(channel)
    # Turned return at the cable end, relief for the wire.
    end=strip([V(x,y,-43) for x,y in [(-12.15,-26),(-12.15,-31),(8.5,-31)]],53*Z,1.7,2.5)
    end=end.cut(cyl(4,-36,-36,3,10,Y))
    shell=shell.fuse(end)
    for n,y in [(-1,-31),(1,39)]:
        ear=blank([(y-n,-2),(y+14*n,-2),(y+14*n,-22),(y-n,-30)],
                  [1,3,2,1],-.8,1.7)
        shell=shell.fuse(ear.cut(slot(y+7*n,-12,6.9,12)))
    flange=strip([V(x,-22,z) for x,z in [(-12.15,-41),(-12.15,-44),(0,-44),(0,-49)]],
                 32*Y,1.7,2.2)
    toe=blank([(-22,-47),(10,-47),(10,-68),(-6,-68)],[1,1,3,3],-.85,1.7)
    shell=shell.fuse(flange).fuse(toe.cut(slot(2,-57,6.9,12)))
    pivots=[(-15,0),(-11,-18)]
    for y,z in pivots:
        seat=shaft(y,z,6.1,-11.5,2.1)
        shell=shell.fuse(seat).cut(shaft(y,z,2.7,-16,23))
    emit('Case','Lower latch pressing with three mounting slots',shell.removeSplitter(),-47)
    fork=blank([(-22,8),(-12,8),(-4,11),(2,10),(3,6),(-4,5),(-6,1),(-4,-3.6),
                (5,-3.6),(6,-7),(-3,-11),(-17,-8),(-22,-4)],
               [3,3,3,2,1,1.6,2,2,1,1.5,3,3,3],-3,5.6)
    emit('Fork','Rotary striker fork',fork.cut(shaft(-15,0,2.7,-7,16)),13,'#b49a64')
    trigger=blank([(-18,-14),(-8,-11.8),(-2,-12),(5,-17),(5,-23),(-2,-19),
                   (-5,-21),(-5,-38),(-16,-41),(-19,-35),(-14,-25),(-21,-23)],
                  [2,3,2,3,1,2,1,3,3,3,3,2],-2,4)
    trigger=trigger.cut(shaft(-11,-18,2.7,-5,12)).cut(shaft(-11,-36,2.25,-5,12))
    emit('Lever','Cable-operated detent lever',trigger,24)
    strap=blank([(-23,1),(-21,6),(-12,8),(-8,4),(-4,-18),(-7,-24),(-16,-25),(-19,-20)],
                [3,3,4,3,5,3,3,4],3,2)
    for i,(y,z) in enumerate(pivots):
        strap=strap.cut(shaft(y,z,2.7,-2,15))
        pin=lathe([(0,-14.5),(3.1,-14.5),(3.9,-13.8),(3.9,-13),(2.5,-13),
                   (2.5,5.1),(3.9,5.1),(3.9,6.1),(3,6.7),(0,6.7)])
        emit('Pivot'+str(i+1),'Peened pivot '+str(i+1),moved(spun(pin,Y,90),V(0,y,z)),64+16*i,steel)
    emit('Bridge','Two-pivot retainer',strap,46)
    clamp=shaft(-11,-36,2.1,-3,5.1).fuse(shaft(-11,-36,4.4,2.1,5.3))
    clamp=clamp.cut(cyl(4,-18,-36,1.05,15,Y))
    clamp=clamp.fuse(moved(spun(hexagon(7,7.3,3),Y,90),V(0,-11,-36)))
    emit('Clamp','Release wire pinch bolt and trunnion',clamp,43,steel)
    # Return coils only. End-leg bends and installed loads remain unknown.
    for key,pitch,turns,r,p in [('Fork',1.16,17,2.6,V(-4,-26,-17)),('Lever',1.05,9,2,V(-5,-26,-30))]:
        spring=sweep(Part.makeHelix(pitch,turns*pitch,r).Edges,.45)
        if key=='Lever':spring=spun(spring,X,-90)
        emit(key+'Spring',key+' return coil',moved(spring,p),33,'#685c47')

def cable_shapes(corner,lead=-314):
    def vehicle(y):return register(Part.Vertex(V(4,y,-36))).Point
    # LHD trial, outboard under the gutter, then through towards the dash.
    route=[vehicle(lead),corner,V(-756,-569,460),V(-519,-629,524),
           V(-336,-629,522),V(-238,-608,513),V(-148,-603,494)]
    finish=V(74,-603,425)
    sleeve=path_edges([vehicle(-57),*route,finish],59)
    tube=sweep(sleeve,3.1).cut(sweep(sleeve,1.65))
    wire=sweep(path_edges([vehicle(-3),*route,finish+44*unit(finish-route[-1])],59),.78)
    assert abs(tube.Volume/(pi*(3.1**2-1.65**2)*sum(e.Length for e in sleeve))-1)<.001
    return tube,wire

def release_wire():
    tube,wire=cable_shapes(V(-884,-380,398))
    for key,title,row,q,col,dy in [('Tube','Front release guide tube','08',tube,'#e3dac1',-65),
                                  ('Wire','Front release solid pull wire','07',wire,'#8e9697',38)]:
        add('Release'+key,title,'P315-'+row,q,col,dy*Y,'Front release cable')

if __name__=='__main__':
    latch()
    release_wire()
    assists()
    save_study('Release',.06,check_fit)
