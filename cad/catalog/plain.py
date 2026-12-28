"""Bearing shells and bushes at nominal installed housing diameter."""
from body_tools import Part,v,X,Y,Z
from build_parts import turn
from math import pi,sqrt

def half(q,r):
    return q.common(Part.makeBox(2*r+4,r+2,50,v(-r-2,0,-25)))

def journal(d):
    a,b=d['bore']/2,d['housing']/2
    w,g=d['width']/2,d['grooveWidth']/2
    low=a+d['grooveDepth']
    profile=[(-w,a+.4),(-w+.4,a),(-g,a),(-g+.35,low),(g-.35,low),(g,a),(w-.4,a),(w,a+.4)]
    if 'flange' in d:
        r,m=d['flange']/2,d['thrust']/2
        profile.extend([(w,r-.35),(w-.35,r),(m,r),(m,b),(-m,b),(-m,r),(-w+.35,r),(-w,r-.35)])
    else:
        profile.extend([(w,b-.28),(w-.28,b),(-w+.28,b),(-w,b-.28)])
    fillets={2:.09,3:.15,4:.15,5:.09}
    if 'flange' in d:fillets.update({11:.17,12:.17})
    q=turn(profile,fillets)
    # Diametrically opposed feed ports intersect the circumferential oil gallery.
    for angle in (0,90,180,270):
        drill=Part.makeCylinder(d['feed']/2,2*b+8,-(b+4)*Y,Y,90)
        drill.rotate(v(),Y,angle)
        q=q.cut(drill)
    if d['split']:q=half(q,b)
    return q

def rod(d):
    a,b=d['bore']/2,d['housing']/2
    w=d['width']/2
    q=half(turn([(-w,a+.27),(-w+.27,a),(w-.27,a),(w,a+.27),
                 (w,b-.17),(w-.17,b),(-w+.17,b),(-w,b-.17)]),b)
    # Trial pressed locating tang near one parting edge. An inside recess
    # follows the displacement of the strip, preserving the thin bearing wall.
    z0=-w+1.75
    l,t,u=d['tabLength'],d['tabHeight'],d['tabWidth']
    def wedge(x,depth):
        pts=[v(r,y,z0) for r,y in [(x-depth,0),(x+t,0),(x-.28,l),(x-depth,l)]]
        return Part.Face(Part.makePolygon(pts+[pts[0]])).extrude(u*Z)
    q=q.fuse(wedge(b,.76)).removeSplitter()
    return q.cut(wedge(a,1)).removeSplitter()

def shell(d):
    if 'position' in d:
        q=journal(d)
        name='Main %d %s'%(d['position'],'half shell' if d['split'] else 'bearing')
    else:
        q=rod(d)
        name='Rod shell '+('2.0' if d['housing']<55 else '1.7 and 1.8')
    return q,name+' / %g journal'%d['journal'],'#a4adb2'

def compare_shell(a,b):
    # OCC default integration drifts at drilled cylinder intersections after STEP.
    # Independently require empty solid differences in both directions.
    errors=[sum(abs(s.Volume) for s in diff.Solids) for diff in (a.cut(b),b.cut(a))]
    assert max(errors)<1.e-6 and abs(a.Volume-b.Volume)<.03
    assert (a.CenterOfMass-b.CenterOfMass).Length<.000025
    return errors

def check_shell(q,d):
    bb=q.optimalBoundingBox(False)
    assert abs(bb.ZLength-d['width'])<1.e-5
    surfaces=[f.Surface for f in q.Faces if isinstance(f.Surface,Part.Cylinder)]
    for diameter in [d['housing'],d['bore']]:
        assert any(abs(s.Axis.z)>.99999 and abs(s.Radius*2-diameter)<1.e-5 for s in surfaces)
    if 'feed' in d:
        assert any(abs(s.Axis.y)>.99999 and abs(s.Radius*2-d['feed'])<1.e-5 for s in surfaces)
        assert any(abs(s.Radius*2-d['bore']-2*d['grooveDepth'])<1.e-5 for s in surfaces)
    if 'thrust' in d:
        faces=[f.CenterOfMass.z for f in q.Faces if isinstance(f.Surface,Part.Plane)
               and abs(f.Surface.Axis.z)>.999999 and abs(f.CenterOfMass.z-bb.Center.z)<d['width']/2-.5]
        assert len(faces)==2 and abs(max(faces)-min(faces)-d['thrust'])<1.e-5
    return dict(diametral=d['bore']-d['journal'],minimumWall=(d['housing']-d['bore'])/2-d.get('grooveDepth',0))

def kit(d):
    parts=[]
    for i,spec in enumerate(d['members']):
        q=journal(spec)
        q.translate((i*86-129)*X)
        parts.append(('Main'+str(i+1),q,'#a4adb2',None))
        if spec['split']:
            other=q.copy()
            other.rotate(-43*X,Z,180)
            parts.append(('Main2B',other,'#8e9aa6',None))
    return parts,'Main bearing set / '+('standard' if not d['undersize'] else f"{d['undersize']:.2f} undersize")

def audit(parts,d):
    for name,q in parts.items():check_shell(q,d['members'][int(name[4])-1])
    a,b=parts['Main2'],parts['Main2B']
    assert a.distToShape(b)[0]<1.e-5 and a.common(b).Volume<1.e-5
    return dict(splitOverlap=0.,shells=len(parts),grades=[s['journal'] for s in d['members']])
