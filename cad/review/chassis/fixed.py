"""Laminated windshield and rear window. Curved sections retain the R08 chordal edge construction."""
from blanks import *
from targa import gw,wx
lo,hi,narrow,wide=41,730,585.5,655
glass='#85c1d0'
def rim(a,n,h):
    # Chord the outline only. Plane/cylinder trims keep the crown analytic
    # and avoid unstable curve/curve integration on STEP round-trip.
    q=screen_blank(lo,hi,narrow,wide,a,n,h)
    base=min(q.Faces,key=lambda f:f.CenterOfMass.z)
    line=[]
    for e in base.OuterWire.OrderedEdges:
        pts=e.discretize(Number=(25 if e.Length>500 else 10) if isinstance(e.Curve,Part.Circle) else 2)
        if e.Orientation=="Reversed":pts.reverse()
        if line:assert (line[-1]-pts[0]).Length<.001
        line.extend(pts if not line else pts[1:])
    if (line[-1]-line[0]).Length<.001:line.pop()
    solid=Part.Face(Part.makePolygon(line+[line[0]])).extrude(Z*h)
    if solid.Volume<0:solid.reverse()
    assert solid.isValid() and solid.Volume>0,(len(line),solid.Volume)
    return solid

# The lower surface has a shallow transverse crown. Clip each offset
# cylindrical sheet with the same bowed perimeter as the U04 reveal.
bow=12
lam=6
def arch(n,h):
    return arc_panel([(0,-680,n),((0,0,n+bow),(0,680,n)),
        (0,680,n+h),((0,0,n+h+bow),(0,-680,n+h))],X*800)
def strip(a,b):
    return rim(a,-11,48).cut(rim(b,-12,50))

def front():
    def incline(q):return moved(spun(q,Y,-34),V(34,0,637))
    # Inset interlayer between the two glass plies. Step at the edge represents the laminate witness line.
    pane=rim(10,-12,45).common(arch(-4,6)).cut(strip(11,9.6).common(arch(-1.38,.76)))
    glue=strip(9,1).common(box(0,-700,-7.8,800,1400,35)).cut(arch(-4,42))
    glue=glue.cut(strip(7.1,2.9).common(box(0,-700,-8,800,1400,1.25)))
    reveal=strip(17,3).common(arch(2,1.5)).cut(strip(15,5).common(arch(1.9,.85)))
    reveal=reveal.fuse(strip(14.5,13.5).common(arch(-1.2,4.2)))
    joint=strip(18,2).common(arch(3.5,1.3)).cut(strip(16.6,3.4).common(arch(3.2,.95)))
    out=[('G01',pane,30,glass),('G02',glue,0,rubber),('G04',reveal.common(box(0,-700,-12,115,1400,60)),76,alloy),
         ('G06',joint.common(box(680,-19,-10,100,38,55)),123,zinc)]
    for h,k in [('L',-1),('R',1)]:
        out.extend([('G03'+h,reveal.common(box(116,1 if k>0 else -701,-12,685,700,60)),76,alloy),
                    ('G05'+h,joint.common(box(98,560 if k>0 else -690,-10,34,130,55)),123,zinc)])
    export('Windshield',[(key,incline(q),V(-.56,0,.83)*offset,c) for key,q,offset,c in out],
        {'laminate_mm':[2.62,.76,2.62],'crown_mm':12,'note':'Recessed edge illustrates the ply break. Not optical surfaces.'})
def back():
    def cut(a,z,t):return slab(2*gw+2*a,243+2*a,25+a,z,t)
    def install(q):return moved(spun(q,V(1,1,1),120),V(wx+2.4,0,809.5))
    pane=edge_round(cut(10,4,5),1,lambda e:e.BoundBox.ZLength<.01)
    glue=cut(9,0,4).cut(cut(1,-1,8))
    glue=edge_round(glue,1.3,lambda e:e.BoundBox.ZLength<.01)
    block=profile([V(-20.5,y,z) for y,z in [(-133.3,2),(-133.3,10),(-131.5,10),(-131.5,4),(-130.65,4),(-130.65,2)]],.32,41*X)
    for x in [-15,-9,-3,3,9,15]:block=block.cut(cyl(x,-131.5,3,.5,9))
    out=[('G07',install(pane),85*X,glass),('G08',install(glue),O,rubber)]
    for h,k in [('L',-1),('R',1)]:out.append(('G09'+h,install(moved(block,k*406.5*X)),-60*Z,zinc))
    export('RearGlass',out,{'thickness_mm':5,'edge_radius_mm':1,'setting_block_length_mm':41})
if __name__=='__main__':
    back();front()
