"""Saddle gasket, pressed mirror, pivot and flat or convex insert."""
from blanks import *
from lids import slab as faceted
origin=V(291,773,585)
joint=origin+V(0,(94+18)/sqrt(2)+25,(94-18)/sqrt(2)+18)
def head(q):return moved(spun(q,Z,-11),joint)
def mount(q):return moved(spun(q,X,-45),origin)
def shoe(d,z,h):
    return profile([V(x,y,z) for x,y in [(-35+d,-9+d),(-9,-14+d),(35-d,-16+d),(35-d,16-d),(-9,14-d),(-35+d,9-d)]],
             [7-d/2,45,8-d/2,8-d/2,45,7-d/2],h*Z)
def assembly(old):
    pad=shoe(0,49,6).cut(cyl(-45,0,0,53,90,X))
    pad=pad.fuse(shoe(.8,55,1.45).cut(shoe(2.4,54,5)))
    pad=pad.cut(slab(14,3.4,1.65,48,12)).cut(slab(13,3.2,1.5,48,12,24))
    foot=shoe(2.6,55,3.6)
    for x in [-20,20]:
        pad=pad.cut(cyl(x,0,48,3.5,13))
        foot=foot.cut(cyl(x,0,53,3.5,9)).cut(Part.makeCone(6,3.5,2.5,V(x,0,58.6),-Z))
    # Ramp of the die-cast stem and upper swivel neck. Keep the single angled elbow.
    base=old['L23R'].cut(mount(box(-43,-27,48,86,54,11.15)))
    foot=foot.fuse(Part.makeCone(12.2,10.5,11,V(0,0,58.6)))
    foot=foot.fuse(profile([V(x,-5,z) for x,z in [(-30,58.6),(0,58.6),(0,75),(-9,75),(-30,63)]],[1,1,1,3,2],10*Y))
    foot=foot.fuse(moved(lathe([(8,77),(9.6,77),(9.6,79),(8,79)],[0,.45,.45,0]),O))
    base=base.fuse(mount(foot))
    shell=old['L24R']
    shell=shell.fuse(head(moved(spun(lathe([(4,2),(8.5,2),(8.5,4),(7,5),(4,5)],[0,0,.5,.4,0]),X,-90),O)))
    for y in [28,123]:shell=shell.cut(head(cyl(.5,y,-49,1.45,10)))
    rim=old['L25R']
    rim=rim.cut(head(cyl(0,0,0,9.1,5.2,Y)))
    def ring(w,h,r,x,t):
        return head(spun(slab(w,h,r,x,t,75.5),V(1,1,1),120))
    rim=rim.cut(ring(145,85,11,2.3,3.9).cut(ring(143,83,10,2,5)))
    rim=rim.fuse(ring(146,86,11,9,1.2).cut(ring(142,82,9.5,8,4)))
    for k,hand in [(1,'R'),(-1,'L')]:
        if k>0:
            # Recess the back of the convex glass for the adhesive pad. Front crown unchanged.
            glass=old['L26R'].cut(head(spun(faceted(108,56,7,2,4.7,75.5),V(1,1,1),120)))
        else:
            glass=spun(slab(141,81,9,4,3,75.5),V(1,1,1),120)
            glass=head(edge_round(glass,.56,lambda e:e.BoundBox.XLength<.001))
        out=[('L22',mount(pad),-42*Z,dark),('L23',base,O,alloy),('L24',shell,35*Y,steel),
             ('L25',rim,52*X+35*Y,rubber),('L26',glass,93*X+35*Y,'#b0d6da')]
        export('Mirror'+hand,[(key+hand,q if k>0 else q.mirror(O,Y),V(d.x,d.y*k,d.z),c) for key,q,d,c in out],
             {'hand':hand,'glass':'Convex study' if k==1 else 'Flat','pitch_mm':40,'seat_radius_mm':53})
if __name__=='__main__':assembly(originals('lighting'))
