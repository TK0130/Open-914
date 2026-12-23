"""Late 914 roof in the master body frame. Coordinates are in mm, X aft and Y right."""
import sys,math
from pathlib import Path
here=Path(__file__).resolve().parent
root=here.parents[1];build=root/'build';build.mkdir(exist_ok=True)
sys.path.insert(0,str(here.parent/'review/chassis'))
from forms import V,O,X,Y,Z,App,Part,arc,line,outline,profile,spun,moved,slab,cyl,box,strip,rounded
# Changing the radius moves the leading and trailing edges, so derive angles from X.
cx,zc,rx,ry=1010.,1101.5,5080.,10000.
pivot=V(cx,0,zc-rx)
def swing(face,x1,x2):
    start,end=[math.degrees(math.asin((x-cx)/rx)) for x in (x1,x2)]
    return spun(face,Y,start,pivot).revolve(pivot,Y,end-start)
def transverse(y,drop=0):
    return zc-ry+math.sqrt(ry*ry-y*y)-drop
def height(x,y):
    return pivot.z+math.sqrt((transverse(y)-pivot.z)**2-(x-cx)**2)
def verify(q,name):
    assert len(q.Solids)==1 and q.isValid() and q.Volume>0,(name,len(q.Solids),q.Volume)
    return q.Solids[0]
def roof_skin():
    # One section through both gutters. The side breaks down in two radiused
    # steps, then rolls inward at the drip lip. Avoid a separate raised border.
    def pt(y,z):return V(cx,y,z)
    def cheek(k):
        p=lambda y,z:pt(y*k,z)
        a=p(607,transverse(607))
        b=p(620,1080.2);c=p(637,1071.8);d=p(652,1070.2)
        e=p(657,1065.7);f=p(657,1062.8);g=p(652.8,1062.8)
        h=p(649,1066);i=p(636,1067.3);j=p(618,1076.1)
        m=p(607,transverse(607,4.6))
        return [arc(a,p(614,1082.35),b),line(b,c),line(c,d),arc(d,p(655.4,1068.9),e),
                line(e,f),line(f,g),arc(g,p(651.6,1065.1),h),line(h,i),line(i,j),
                arc(j,p(613,1077.88),m)]
    def curve(drop):
        return arc(pt(-607,transverse(607,drop)),pt(0,zc-drop),pt(607,transverse(607,drop)))
    edges=[curve(0),*cheek(1),curve(4.6),*cheek(-1)]
    face=Part.Face(Part.Wire(Part.sortEdges(edges)[0]))
    q=swing(face,661,1517)
    # Clip the four ends of the turned lips to small plan radii.
    q=q.common(rounded(653,-657.5,1000,870,1315,150,21))
    return verify(q,'skin')
def rail_arc(points,radii,y0,y1,r=10000):
    # Revolve a longitudinal cross section about the center of the transverse arc.
    c=V(0,0,zc-r)
    angle=lambda y:math.degrees(math.asin(y/r))
    f=Part.Face(outline([V(x,0,z) for x,z in points],radii))
    return spun(f,-X,angle(y0),c).revolve(c,-X,angle(y1)-angle(y0))
def beam(x):
    top=height(x,0)-2.5
    # Cored front and rear molded cross rails, with wider feet at the catches.
    def tube(i):
        p=[(x-24+3*i,top),(x-18+3*i,top-20+3*i),(x+15-3*i,top-20+3*i),(x+24-3*i,top)]
        return rail_arc(p,[0,5-2*i,5-2*i,0],-584+4*i,584-4*i)
    return tube(0).cut(tube(1))
def mounting(x):
    base=1049.5 if x<1000 else 1047.5
    # The flat land terminates the curved rail near the side seal.
    a=rounded(x-25,478,base,50,112,18,9)
    for y in (502,566):
        a=a.cut(cyl(x,y,base-1,3.1,22)).cut(cyl(x,y,base-1,6.2,4.3))
    return a
def pair(q):return (q,q.mirror(O,Y))
rail_x=[726,910,1094,1278]
strip_y=[0,177,354,531]
strip_x=[1349,1408,1467]
def retainers():
    return [(1501,s*y) for s in (-1,1) for y in strip_y if y]+[(1501,0)]+[
        (x,s*591) for s in (-1,1) for x in strip_x]
def rear_strip(sign):
    # Split between the two parts beside the center fixing.
    y0,y1=(-601,10) if sign<0 else (11,601)
    q=rail_arc([(1492,1067.55),(1492,1066.05),(1510,1066.05),(1510,1067.55)],0,y0,y1)
    s=rail_arc([(1336,1067.55),(1336,1066.05),(1495,1066.05),(1495,1067.55)],0,582,600)
    q=q.fuse(s if sign>0 else s.mirror(O,Y)).removeSplitter()
    for x,y in retainers():
        if y0<y<y1:q=q.cut(cyl(x,y,1030,1.95,60))
    return verify(q,'rear strip')
def shell():
    q=roof_skin()
    print('outer skin',q.Volume,flush=True)
    # Front ledge over the header and a trailing drip return above the bright trim.
    front=rail_arc([(664,1087.2),(664,1075.8),(680,1075.8),(693,1089.2)],[0,2.8,2.8,0],-601,601,10100)
    # The header has less camber than the top. Relieve the front ledge toward the corners.
    front=front.cut(rail_arc([(650,1040),(705,1040),(705,1075.55),(650,1075.55)],0,-620,620,15700))
    q=q.fuse(front)
    q=q.fuse(rail_arc([(1488,1076),(1490,1067.8),(1513,1067.8),(1513,1074.7)],
                     [0,1.8,1.8,0],-606,606))
    # Extend the rear seal bed forward along the sides behind the rear bow.
    for side in pair(rail_arc([(1332,1088),(1332,1067.8),(1494,1067.8),(1494,1076.4)],
                                [0,2,0,0],578,604)):
        q=q.fuse(side)
    for x,y in retainers():
        q=q.cut(cyl(x,y,transverse(y,33.7)-1,1.55,7))
    for x in [721,1294]:
        q=q.fuse(beam(x))
        for a in pair(mounting(x)):q=q.fuse(a)
        for k in (-1,1):
            for y in (502,566):
                q=q.cut(cyl(x,k*y,1043,3.1,27))
    print('rails',len(q.Solids),flush=True)
    # Center relief of the front rail and the locating wedge screw seats.
    q=q.fuse(rounded(701,-39,1060,41,78,14,7))
    for y in [-16,16]:q=q.cut(cyl(721,y,1058,2.05,15))
    # The underside stays flat at the window channel even as the top rises.
    land=Part.Face(outline([V(cx,y,z) for y,z in [(600,1036),(600,1081),(619,1078.6),
                         (637,1069.8),(637,1036)]],0))
    foot=swing(land,702,1302).common(rounded(704,599,1058,596,39,45,7))
    for a in pair(foot):q=q.fuse(a)
    for k in (-1,1):
        for x in rail_x:q=q.cut(cyl(x,k*624,1057,1.65,8))
    print('side lands',len(q.Solids),flush=True)
    return verify(q.removeSplitter(),'panel')
def liner():
    # The headlining is inset from the outer skin and the four broad catch seats.
    def arcpt(y,d):return V(cx,y,transverse(y,d))
    edges=[arc(arcpt(-595,5),arcpt(0,5),arcpt(595,5)),line(arcpt(595,5),arcpt(595,8.4)),
           arc(arcpt(595,8.4),arcpt(0,8.4),arcpt(-595,8.4)),line(arcpt(-595,8.4),arcpt(-595,5))]
    q=swing(Part.Face(Part.Wire(edges)),750,1265)
    q=q.common(rounded(751,-591,1050,513,1182,80,42))
    for k in (-1,1):
        for x in (744,1270):q=q.cut(slab(71,172,23,1040,85,x,k*559))
    return verify(q,'liner')
def rail():
    # Inverted retaining channel with short re-entrant feet and four screw seats.
    q=strip([V(707,y,z) for y,z in [(616,1050.8),(612,1050.8),(612,1057.3),
          (636,1057.3),(636,1050.8),(632,1050.8)]],590*X,1.2,1.45)
    for x in rail_x:
        q=q.cut(cyl(x,624,1055,1.9,5)).cut(Part.makeCone(3.4,1.9,1.2,V(x,624,1056.5)))
    return verify(q,'side channel')
def seal():
    # Two wiping edges and an internal air space. Free shape above the raised glass.
    p=[(613,1056.4),(635,1056.4),(635,1051.9),(631,1051.9),(631,1049),
       (640,1039.4),(642,1036.8),(640,1036.5),(633,1040.5),(627,1044),(619,1043),
       (613,1039.8),(611,1040.7),(616.9,1049),(616.9,1051.9),(613,1051.9)]
    q=profile([V(708,y,z) for y,z in p],.48,588*X)
    p=[(618.7,1054.5),(629.2,1054.5),(629.2,1049.2),(631.2,1045.6),(617,1045.6),(618.7,1049.2)]
    q=q.cut(profile([V(706,y,z) for y,z in p],.86,592*X))
    return verify(q,'side rubber')
def aft_gasket():
    # PET 811-00/14. Thin perforated fixing web, hollow leading bulb and
    # folded-back contact edge. The side legs follow the bar's transverse camber.
    p=[(1480,1065.3),(1483,1061.15),(1489,1061.15),(1491,1064.6),
       (1511,1064.6),(1511,1066),(1490,1066),(1488,1067.4),(1481,1067.4)]
    q=rail_arc(p,[.8,1.4,1.3,.7,.5,.5,.55,.5,.65],-602,602)
    hole=rail_arc([(1481.8,1065.8),(1484,1062.45),(1488.2,1062.45),(1489.4,1065.8)],
                  .65,-576,576)
    q=q.cut(hole)
    for a in pair(rail_arc([(1334,1066),(1334,1064.6),(1499,1064.6),(1499,1066)],0,580,602)):
        q=q.fuse(a)
    for a in pair(rail_arc([(1335,1064.7),(1338,1061.15),(1486,1061.15),(1486,1064.7)],
                           [0,1.2,.7,0],581,589)):
        q=q.fuse(a)
    # Relieve the bulb where each L-strip turns forward over the side leg.
    for a in pair(rail_arc([(1477,1066),(1477,1070),(1491,1070),(1491,1066)],0,580.5,604)):
        q=q.cut(a)
    for x,y in retainers():q=q.cut(cyl(x,y,1030,2.5,60))
    return verify(q.removeSplitter(),'rear gasket')
def put(key,q):
    verify(q,key);q.exportBrep(str(build/('top-'+key+'.brp')))
    print(key,len(q.Faces),round(q.Volume,2),q.optimalBoundingBox(False),flush=True)
if __name__=='__main__':
    for key,fn in [('E10',shell),('E11',liner),('E12R',rail),('E13R',seal),
                   ('E14L',lambda:rear_strip(-1)),('E14R',lambda:rear_strip(1)),('G39',aft_gasket)]:
        if len(sys.argv)==1 or key in sys.argv[1:]:put(key,fn())
