"""Flexible door profiles, sail finishes and targa crown sections."""
from blanks import *
from targa import tx
from door_glass import fit
def seals():
    def channel(y,h,i):
        def frame(d,start,depth):
            l=104+i+d;r=1135-i-d;b=164+i+d
            return punch_xz(r-l,540,27-d,(l+r)/2,start+depth,b+270,depth).common(box(94,640,155,1060,78,446))
        q=frame(0,y,h).cut(frame(8,y-1,h+2))
        q=edge_round(q,1.65,lambda e:e.BoundBox.YLength<.01 and e.BoundBox.ZMin<600)
        q=q.cut(frame(1.55,y+2,h-4).cut(frame(5.55,y+1,h-2)))
        return q.fuse(frame(7,y+h-2,1.5).cut(frame(10,y+h-3,4)))
    def run(x,z,dx,dz,w):
        q=profile([V(x+a,b,z) for a,b in [(0,-7),(w-4,-7),(w,-10),(w+2,-9),(w,-3),(w,6),(w+3,8),
                     (w+2,9),(w-4,7),(0,7)]],[1.6,1,.75,.7,1,1,.7,.7,1,1.6],V(dx,0,dz))
        hole=profile([V(x+a,b,z) for a,b in [(3,-4),(w-3,-4),(w-3,4),(3,4)]],2.5,V(dx,0,dz))
        return q.cut(hole)
    post=fit(run(113,4,561,408,18))
    sail=moved(spun(run(1117,13,tx-1146,393,14),X,16),V(0,761,633.2))
    hands('DoorSeal',[('G35',channel(675,10,9),-85*Y,dark),('G36',channel(665,9,1),O,rubber),
         ('G37',sail,73*X,rubber),('G45',post,-73*X,rubber)],{'condition':'Free profiles. No compression model.'})
def crown(points,r=0):
    ref=1059.4;radius=(635**2+21**2)/42
    a=math.degrees(math.asin(635/radius))
    c=V(0,0,ref-radius)
    q=Part.Face(outline([V(tx+x,0,z) for x,z in points],r)).revolve(c,X,2*a)
    return spun(q,X,-a,c)
def top(q):
    # Folded edge strips and compressed-barb section on the aft rail.
    aft=crown([(-12,1045),(-2,1045),(-2,1057),(-8,1057),(-12,1060),(-14,1059),(-11,1054)],1)
    aft=aft.cut(crown([(-10,1047),(-4,1047),(-4,1054),(-9,1054)],1.4))
    wrap=crown([(10,1060),(156,1060),(156,1060.9),(10,1060.9)],.33)
    trim=crown([(157,1060),(159,1060),(159,1061.5),(173,1061.5),(173,1059.9),(175,1059.9),
               (175,1063.2),(157,1063.2)],.56)
    export('BarFinish',[('G39',aft,-90*X,rubber),('G43',wrap,90*Z,dark),('G44',trim,82*X,alloy)],
          {'transverse_crown_mm':21,'facing_mm':.9})
    def ledge(a,b,z,h):
        return screen_blank(41,736+a,591.5+b,655,0,z,h)
    def ring(i,z,h):
        return ledge(33-i,35-i,z,h).cut(ledge(18+i,19+i,z-1,h+2)).common(box(694,-592,-2,106,1184,16))
    front=ring(0,0,7).cut(ring(2,1.6,3.8)).fuse(ring(3,7,2))
    front=moved(spun(front,Y,-34),V(34,0,637)).common(box(500,-591.5,800,350,1183,500))
    export('Header',[('G38',front,O,rubber)],{'bulb_height_mm':9})
def sails(q):
    def bare(key):return spun(moved(q[key+'R'],V(0,-761,-633.2)),X,-16)
    def fit_sail(a):return moved(spun(a,X,16),V(0,761,633.2))
    a=bare('G40');b=bare('G41');c=bare('G42')
    for h in [65,170,275,380]:
        x=1139+(tx-6-1139)*h/419+25
        a=a.cut(cyl(x,-1,h,2.4,9,Y))
    for x in [1242,1344,1437,1541,1650]:a=a.cut(cyl(x,-1,24,2,10,Y))
    b=edge_round(b,.8,lambda e:e.BoundBox.YMin>7.09 and e.Length>158)
    for x in [1200,1330,1460,1590,1720]:
        c=c.fuse(box(x-6,2.1,9,12,2,6)).cut(cyl(x,1,12,1.75,4,Y))
    c=edge_round(c,.7,lambda e:e.BoundBox.YMin>6.09 and e.Length>185)
    hands('Sail',[('G40',fit_sail(a),O,dark),('G41',fit_sail(b),55*Y,alloy),('G42',fit_sail(c),-35*Z,zinc)],
           {'inclination_deg':16,'option':'Bright trim with dark facing. Material grain omitted.'})
if __name__=='__main__':
    q=originals('glazing');seals();top(q);sails(q)
