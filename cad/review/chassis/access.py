"""Engine lid perimeter, fixed covers, oil-resistant rain tray and drain outlets."""
from mesh_grille import *
def rain():
    x=vx+60
    tray=loft([(199,1072,18,570,x),(222,1098,28,616,x),(222,1098,28,618,x)])
    tray=tray.cut(loft([(195.8,1068.8,16.4,572,x),(218,1094,26,616,x),(218,1094,26,621,x)]))
    tray=tray.fuse(slab(234,1110,34,616,2,x).cut(slab(218,1094,26,615,5,x)))
    for delta,length in [(-38,682),(29,942)]:
        def bead(i):
            return loft([(42-i*3,length-i*3,17-i*1.5,570-i*2,x+delta),
                         (24-i*3,length-23-i*3,10-i*1.5,559-i*2,x+delta)])
        tray=tray.fuse(bead(0)).cut(moved(bead(0),2*Z))
    for k in [-1,1]:
        # Broad pressed mounting pockets at either end.
        cup=lathe([(4,0),(39,0),(47,19),(52,21),(52,23),(45,21),(37,2),(4,2)],[0,4,4,0,0,4,4,0])
        center=V(x-39,418*k,549)
        tray=tray.cut(cyl(center.x,center.y,567,49,12)).fuse(moved(cup,center))
        tray=tray.cut(cyl(x+69,505*k,566,17,11))
        for xx in [x-76,x+62]:
            tab=strip([V(xx-10,k*y,z) for y,z in [(548,617),(554,617),(554,631),(575,631)]],20*X,2,2.4)
            tray=tray.fuse(tab).cut(cyl(xx,564*k,626,3,11))
    funnel=lathe([(7,527),(9,527),(9,531),(10.25,532),(9,535),(9,538),(10.25,539),(9,542),
                  (9,549),(16.4,568),(16.4,572),(21,572),(21,575),(15,575),(7,550)],
                  [0,.7,.4,.4,.6,.4,.4,.6,4,2,0,.7,1.2,1.5,4])
    out=[('B19',tray,O,dark)]
    for k,h in [(1,'R'),(-1,'L')]:out.append(('B20'+h,moved(funnel,V(x+69,505*k,0)),52*Z,rubber))
    export('Rain',out,{'depth_mm':48,'reinforcing_channels':2,'drain_spacing_mm':1010,'funnel_bore_mm':14})
def cover():
    parts=originals('trim')
    a=parts['B13']
    # Press the rows of visible folded vents into the underside channel, leaving the outer skin intact.
    for sign in [-1,1]:
        for pos in [43,129,215,301,368,480,523]:
            for xx in [1554,1631]:
                wide=33 if pos>460 else 48
                a=a.fuse(slab(74,wide,6,639,8,xx,sign*pos)).cut(slab(71.6,wide-2.4,5,640.2,7,xx,sign*pos))
                for offset in [-8,8]:
                    a=a.cut(slab(51,6,2.95,638,5,xx,sign*pos+offset))
        for xx in [vx+22,stop-26]:
            seat=moved(lathe([(2.6,0),(6.2,0),(6.2,2),(4,4.5),(2.6,4.5)],[0,0,.9,.85,0]),V(xx,sign*562,0))
            a=a.fuse(moved(spun(seat,X,180),647*Z))
    strip1=strip([V(xx,-569,z) for xx,z in [(vx-3,648),(vx-3,651),(vx+6,651),(vx+8,650.5)]],1138*Y,1.6,1.18)
    hinge=parts['B21R']
    for y,k in [(415,-1),(455,1)]:
        journal=lathe([(5,0),(9,0),(9,2),(7,4),(5,4)],[0,0,.8,.8,0])
        hinge=hinge.fuse(moved(spun(journal,X,-k*90),V(1397,y,613)))
    hinge=hinge.cut(slab(13,19,6,626,9,1444,435))
    out=[('B13',a,O,steel),('B15',strip1,85*Z,rubber)]
    for h,k in [('R',1),('L',-1)]:out.append(('B21'+h,hinge if k==1 else hinge.mirror(O,Y),-69*Z,zinc))
    export('Hatch',out,{'hinge_slots_mm':47,'vent_bays':5,'underframe':'Slotted underside estimated from replacement and stripped parts'})
    side=parts['B16R'].cut(box(1384,614,633,5,21,3))
    wall=slab(207,93,11,637,10,vx+108,635.5).cut(slab(204.6,90.6,9.8,636,12,vx+108,635.5))
    side=side.fuse(wall)
    for xx in [1430,1578]:
        side=side.fuse(moved(lathe([(3.5,0),(7,0),(7,5),(9,7),(3.5,7)],[0,.4,.7,.3,0]),V(xx,675,640)))
    bead=profile([V(vx,y,z) for y,z in [(582,648),(585.65,648),(585.65,649.5),(592,649.5),(592,652.7),(582,652.7)]],[.5,.4,.3,.8,1.45,1.6],215*X)
    bead=bead.cut(cyl(vx-1,584,650.35,1,220,X))
    hands('SideVent',[('B16',side,O,steel),('B18',bead,33*Z,rubber)],{'cover_width_mm':107})
if __name__=='__main__':
    rain();cover()
