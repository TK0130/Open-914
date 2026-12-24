"""Interfaces between the original body studies. Vehicle axes, millimetres."""
from pathlib import Path
import sys
folder=Path(__file__).resolve().parent
sys.path.insert(0,str(folder.parent/'review/chassis'))
from forms import *
from front_wall import divider
from fit_center import read

work=build/'seams'
work.mkdir(exist_ok=True)
def pair(q):
    return [q,q.mirror(O,Y)]

def tank():
    # PET 801-15/4 and the exposed divider on the Martin Mid Engine shell.
    # The last side field ends at 376.5. Carry the plain land and the turned
    # top edge to the inside of the wheelhouse, keeping the mounting holes.
    blank=divider()
    end=max(blank.Faces,key=lambda f:f.CenterOfMass.y)
    wing=end.extrude(Y*58.32)
    q=blank.multiFuse(pair(wing)).removeSplitter()
    # Short rearward return along the free side of the vertical web.
    foot=strip([V(x,0,n) for x,n in [(438,.6),(445.72,.6),(445.72,-15)]],294*Y,1.2,3.6)
    foot=moved(spun(spun(moved(foot,25*Y),V(1,1,1),120),Y,12.55),V(-533,0,158.3))
    return q.multiFuse(pair(foot)).removeSplitter()

def front_house(base):
    # Carry the existing lower wall onto the spare wheel floor. Use the
    # radiused break and shear line of F01, including the shelf for the rack.
    ledge=strip([V(x,346,z) for x,z in [(-942,45.4),(-650,45.4),(-545,157.4),(-316,157.4)]],
                101.6*Y,1.2,12)
    pts=[(-987,402),(-940,390),(-674,404),(-635,404),(-588,356),(-536,356),
         (-503,434),(-310,443),(-268,482),(-268,280),(-987,280)]
    die=profile([V(x,y+.08,4) for x,y in pts],[0,78,76,33,30,32,26,25,0,0,0],200*Z)
    ledge=ledge.cut(die)
    # The factory wheel housing continues rearward to the hinge pillar.
    # Follow the final section of the apron and turn onto the front of U05.
    heel=strip([V(x,y,178) for x,y in [(-100,639),(-78.7,639),(-78.7,676)]],
               383*Z,1.2,4)
    return base.multiFuse([ledge,heel]).removeSplitter()

def rear_floor(base):
    # Full-width upper and lower lands. Same neutral planes and tangent
    # radii as the R02 pressing. Only work outside the embossed fields.
    wing=strip([V(x,420,z) for x,z in [(1962,435.4),(2347,435.4),(2441,311.4),(2700,311.4)]],
               300*Y,1.2,15)
    # Match the two tangent breaks of the luggage side, just inside R13.
    theta=math.atan(.19)
    dy=2*100*(1-math.cos(theta))+151*.19
    x1=2375+100*math.tan(theta/2)
    x2=x1+dy/.19
    fence=profile([V(x,y,250) for x,y in [(1940,390),(1940,679.4),(x1,679.4),
                       (x2,679.4+dy),(2668,679.4+dy),(2668,390)]],[0,0,99.3,100.7,0,0],230*Z)
    wing=wing.common(fence)
    # Preserve an open shock pocket and the tire side of the original
    # wheelhouse. The tower is a separate pressing with a 213 x 190 foot.
    pocket=slab(194,171,49.5,390,80,2075,558)
    wing=wing.cut(pocket)
    relief=profile([V(x,y,405) for x,y in [(1945,608),(2078,608),(2111,638),(2123,700),(1945,700)]],
                   [0,16,26,0,0],60*Z)
    wing=wing.cut(relief)
    # Retain existing ribs. Crop each patch to the original curved trim
    # rather than covering a formed bead with a second layer of steel.
    edge=[(1962,438),(2137,438),(2184,495),(2212,567),(2335,610),(2452,630),(2689,705),(2764,705)]
    # Mirror the finished outside contour. The existing R02 die used
    # different trim radii on the reverse traversal of the inner boundary.
    def extension(radii):
        inside=profile([V(x,y,240) for x,y in [(1930,438)]+edge[1:]+[(2764,310),(1930,310)]],
                       radii+[0,0],240*Z)
        return wing.cut(inside)
    radii=[0,39,55,47,105,92,66,0]
    return base.multiFuse([extension(radii),extension(radii[::-1]).mirror(O,Y)]).removeSplitter()

def jamb(base,rear):
    # Continue the lower perimeter to the sill step. Turn the inner and
    # outer feet onto the longitudinal, relieved at the jack support.
    bottom=[f for f in base.Faces if f.BoundBox.ZMax<153.001]
    assert len(bottom)==1
    lower=bottom[0].extrude(-9.25*Z)
    start,stop,y=(1152,1274,619) if rear else (-48,74,615)
    inside=strip([V(start,b,z) for b,z in [(y,145),(y,134.15),(y+18,134.15)]],
                 (stop-start)*X,1.6,3.8)
    start,stop,y=(1152,1296,760.2) if rear else (-15,74,747)
    outside=strip([V(start,b,z) for b,z in [(y,145),(y,135.65),(724,135.65)]],
                  (stop-start)*X,1.6,3.8)
    if rear:
        outside=outside.cut(profile([V(x,b,130) for x,b in
            [(1164,710),(1289,710),(1289,743),(1164,743)]],6,12*Z))
    return base.multiFuse([lower,inside,outside]).removeSplitter()

def lamp(base):
    # Follow the swept front panel on the angled land beyond the centre.
    slope=81/325
    d=unit(V(slope,1,0))
    n=unit(V(1,-slope,0))
    origin=V(-1201.7,380,0)
    lip=strip([origin+x*n+z*Z for x,z in [(.72,155),(.72,171.6),(40,171.6)]],
              286*d,1.2,3.4)
    lip=lip.common(box(-1220,393,145,165,236,40))
    # 801-15 shows the outer cheek continuing up from the pocket floor.
    # Step inboard of the wing and below the operating pivot bracket.
    cheek=profile([V(x,631.4,z) for x,z in [(-1100,187),(-1100,191),(-1128,195),
        (-1128,306),(-1062,333),(-1020,333),(-1011,323),(-965,323),
        (-956,354),(-941.9,354),(-941.9,191),(-953,191),(-953,187)]],
        [0,1.8,4,13,22,5,5,5,4,2,3,1.8,0],1.2*Y)
    edge=strip([V(x,y,198) for x,y in [(-954,632),(-941.9,632),(-941.9,638.3)]],
               155*Z,1.2,2.8)
    return base.multiFuse([lip,cheek,edge]).removeSplitter()

def foot_radius():
    # The 193 radius is the existing C01 cut line. Blend it into the two
    # perpendicular inner walls at the lower edge of the wheelhouse.
    def section(up,j):
        edges=[]
        for d in (0,1):
            if not up:
                def pt(a):
                    return V(-231.27+(193.65-1.2*d)*sin(a),614-(193.65-1.2*d)*cos(a),.31)
                knots=[0,.42,.51,pi/2]
                path=[arc(pt(i),pt((i+j)/2),pt(j)) for i,j in zip(knots,knots[1:])]
            else:
                r=4.6-1.2*d
                a=V(-202,445.1+1.2*d,62)
                p=V(-93.15,449.7-r,62)
                e=V(-93.15+r,449.7,62)
                path=[line(a,p),arc(p,V(-93.15+r/sqrt(2),449.7-r/sqrt(2),62),e),
                      line(e,V(e.x,613.85,62))]
            path=[path[j]]
            if d==0:
                edges=path
                start=path[0].Vertexes[0].Point
                end=path[-1].Vertexes[-1].Point
            else:
                edges.append(line(end,path[-1].Vertexes[-1].Point))
                edge=path[0]
                a,b=edge.Vertexes
                edges.append(arc(b.Point,edge.valueAt(sum(edge.ParameterRange)/2),a.Point)
                             if isinstance(edge.Curve,Part.Circle) else line(b.Point,a.Point))
                edges.append(line(a.Point,start))
        return Part.Wire(edges)
    parts=[Part.makeLoft([section(0,j),section(1,j)],True,True) for j in range(3)]
    q=parts[0].multiFuse(parts[1:])
    # Take the floor's two pressed steps off the bottom of the loft.
    crop=profile([V(-260,y,z) for y,z in [(400,-2),(400,.15),(490,.15),
            (503,6.15),(584,6.15),(606,21.15),(620,21.15),(620,-2)]],
            [0,0,4,4,4,4,0,0],270*X)
    q=q.cut(crop)
    return q

def toe(base):
    # U18 meets the inboard face of F05. Close the trailing edge of the
    # wheelhouse, preserving the service fields in the bulkhead.
    land=strip([V(x,426,z) for x,z in [(-231.27,.257),(-74.6,331),(-74.6,341)]],
               20.3*Y,1.2,7)
    side=strip([V(x,446.3,z) for x,z in [(-89.15,62),(-89.15,245),(-74.6,331),(-74.6,342)]],
               167.7*Y,1.2,12)
    seam=strip([V(x,y,63) for x,y in [(-89.15,459),(-89.15,445.5),(-103,445.5)]],178*Z,1.2,2.1)
    # Reverse the edge onto the hinge-pillar wall at Y=614.2.
    post=strip([V(x,y,154) for x,y in [(-89.15,602),(-89.15,613.5),(-63,613.5)]],
               88*Z,1.2,3.1)
    q=base.multiFuse(pair(land)+pair(side)+pair(seam)+pair(post))
    for p in pair(foot_radius()):
        q=q.fuse(p)
    return q.removeSplitter()

if __name__=='__main__':
    car=read('Vehicle')
    recipes={'F04':tank,'F05R':lambda:front_house(car['F05R']),
             'R02':lambda:rear_floor(car['R02']),'U18':lambda:toe(car['U18']),
             'U05R':lambda:jamb(car['U05R'],False),'U11R':lambda:jamb(car['U11R'],True),
             'F07R':lambda:lamp(car['F07R'])}
    for k,fn in recipes.items():
        if len(sys.argv)>1 and k not in sys.argv[1:]:continue
        print('BUILD',k,flush=True)
        q=fn()
        print('result',k,q.isValid(),len(q.Solids),q.Volume-car[k].Volume,flush=True)
        for key,t in ([(k,q),(k[:-1]+'L',q.mirror(O,Y))] if k.endswith('R') else [(k,q)]):
            verify(t,key).exportBrep(str(work/(key+'.brp')))
