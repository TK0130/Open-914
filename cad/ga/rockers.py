"""Paired rocker assemblies, positioned from the installed valve tips."""
from timing import *
from valves import tip

def head_mounts(head):
    # Pad reliefs follow the existing lower head nuts.
    pads=[];bores=[]
    for s in (-1,1):
        for u in stud_x:
            x=s*u
            adj=s*(16 if u==23 else 110)
            post=bore(x,266,shaft_z,8.85,39.8)
            post=post.cut(bore(adj,265,-39,11.5,43))
            pads.append(post)
            bores.append(bore(x,249,shaft_z,3.64,62))
    return head.fuse(tuple(pads)).cut(tuple(bores))
def spacer():
    path=Part.makeHelix(5.65,22.6,11.6)
    section=Part.Wire([Part.makeCircle(1.2,V(11.6,0,0),path.Edges[0].tangentAt(0))])
    return path.makePipeShell([section],True,True)
def rocker(x,end,n,axial_socket=False):
    # Elliptical web bulges behind the shaft. Recesses leave a raised rim
    # on the forging, a drilled boss for the adjuster and a relieved cup.
    sy=shaft_y;sz=shaft_z
    pivot=roll(roll(axle(x-7.6,sy,sz,13.4,15.2),.7,0,x-7.6),.7,0,x+7.6)
    web=yz(x-5.4,[(313,-28),(318,-20),(329,-4),(331,4),(341,4),(342,-9),(337,-23),
                (329,-33),(321,-38)], [3,5,7,2,2,7,9,9,4],10.8)
    eye=along(lathe([(0,329.2),(8,329.2),(9,330.2),(9,341.2),(8,342.2),(0,342.2)]))
    foot=Part.makeLoft([rect(w,h,r,z,u,y) for w,h,r,z,u,y in [
        (11,17,5,-29,x,322),(11,15,5,-40,x,318),
        (11,13,5,-48,x+.39*(end.x-x),314),(11,11,4,-56,end.x,end.y+2)]],True,True)
    cup=Part.makeSphere(7.75,end+n*1.1)
    q=joined(pivot,[web,moved(eye,V(x,0,3)),foot,cup])
    # Align the pole with the bore so the socket lip is a latitude in STEP.
    socket=Part.makeSphere(5.13,end,n) if axial_socket else Part.makeSphere(5.13,end)
    cuts=[axle(x-10,sy,sz,10.035,20),bore(x,326,3,5.07,22),
          socket,tunnel(end,n,-14,13.5,5.93),
          cyl(x,sy,-48,1.1,13)]
    for start in (x-6,x+4):
        cuts.append(yz(start,[(327,-18),(333,-7),(338,-8),(334,-20),(331,-24)],2,2))
    return trim(q,cuts)
def rockers():
    spring=spacer()
    def emit(k,title,row,q,c,d):
        bank(k,title,row,q,c,d,'GA rockers')
    for s,letter in [(-1,'A'),(1,'B')]:
        center=62*s
        tag=' '+letter
        def seat(q):return moved(q,V(center,shaft_y,shaft_z))
        bar=turn([(3.3,-47.5),(9.38,-47.5),(9.98,-46.9),(9.98,-13.8),(9.5,-13),
                (9.5,13),(9.98,13.8),(9.98,46.9),(9.38,47.5),(3.3,47.5)],.15)
        bar=trim(bar,[bore(u,-12,0,3.62,24) for u in (-39,39)]+[cyl(u,0,-12,1.25,24) for u in (-22,22)])
        emit('RockerShaft'+letter,'Drilled rocker shaft'+tag,'P093-12',seat(bar),turned,V(105*s,420,0))
        emit('Spread'+letter,'Rocker spacing spring'+tag,'P093-13',seat(axis_x(spring,-11.3,0,0)),iron,V(0,435,0))
        for i,u in enumerate(stud_x):
            x=u*s
            code=letter+str(i+1)
            tag=' '+code
            direction=V((-1 if i==0 else 1)*s*74,470,0)
            washer=turn([(10.1,-.75),(13,-.75),(13,.75),(10.1,.75)],.13)
            emit('SideWasher'+code,'Rocker thrust washer'+tag,'P093-19',
                 seat(moved(washer,(13.49 if x>center else -13.49)*X)),bright,direction)
            block=card(305.9,x,shaft_z,15.2,25,3,24.7)
            block=trim(block,[axle(x-9,shaft_y,shaft_z,10.05,18),bore(x,304,shaft_z,3.63,29)])
            emit('BearingBlock'+code,'Rocker shaft mounting block'+tag,'P093-16',block,alloy,direction)
            fast=along(lathe([(0,250),(3,250),(3.5,250.5),(3.5,266),(3.15,267),(3.15,322),
                              (3.5,323),(3.5,340),(3,340.5),(0,340.5)]))
            emit('RockerStud'+code,'Rocker mounting stud'+tag,'P090-15',moved(fast,V(x,0,shaft_z)),gun,V(0,365,0))
            ring1=ring(6.2,3.6,330.7,1.7).cut(box(3,-.45,330,5,.9,4))
            emit('RockerRing'+code,'B7 split washer'+tag,'P090-18',moved(along(ring1),V(x,0,shaft_z)),turned,direction+Y*69)
            nut=hexagon(11,332.5,5.5).cut(cyl(0,0,332,3.56,7))
            emit('RockerNut'+code,'M7 mounting nut'+tag,'P090-20',moved(along(nut),V(x,0,shaft_z)),turned,direction+Y*103)
    for k,x,p,n in ways():
        kind='Inlet' if k[0]=='I' else 'Exhaust'
        offset=V(37 if x>0 else -37,478,0)
        emit('Lever'+k,kind+' rocker arm '+k,'P093-22' if k[0]=='I' else 'P093-29',rocker(x,p+260*n,n),cast,offset)
        start=tip+(.15 if k[0]=='I' else .20)
        screw=lathe([(0,start),(3.8,start),(4.9,start+.42),(5,start+1.2),(5,352.6),
                     (4.25,353.35),(0,353.35)])
        screw=screw.cut(box(-6,-.85,351.2,12,1.7,4))
        emit('Adjust'+k,'Slotted valve adjuster '+k,'P093-38',moved(along(screw),V(x,0,3)),turned,offset+Y*47)
        nut=hexagon(14,342.3,6.8).cut(cyl(0,0,342,5.06,8))
        emit('Locknut'+k,'M10 x 1 adjuster locknut '+k,'P093-47',moved(along(nut),V(x,0,3)),gun,offset+Y*88)
