"""Locating dowels, spring sleeve and tubular accelerator stop rivet."""
from body_tools import v, Part, X, Z, box, cyl
from math import sqrt

def pin(d):
    r,l=d['diameter']/2,d['length']
    color='#b4bec2'
    if 'crown' in d:
        R=d['crown']
        h=sqrt(R**2-r**2)
        # DIN 7 shank length between the ends of the cylindrical land.
        cap=Part.makeSphere(R,-h*Z).common(box(-r-1,-r-1,0,2*r+2,2*r+2,R))
        end=cap.copy()
        end.rotate(v(),X,180)
        q=cyl(0,0,0,r,l)
        cap.translate(l*Z)
        return q.fuse(cap).fuse(end),'Intermediate plate dowel 10 m6 x 50',color
    if 'slot' in d:
        t,a,b=d['stock'],d['lead'],d['end']/2
        q=Part.makeCone(b,r,a).fuse(cyl(0,0,a,r,l-2*a)).fuse(Part.makeCone(r,b,a,(l-a)*Z))
        q=q.cut(cyl(0,0,-1,r-t,l+2))
        q=q.cut(box(0,-d['slot']/2,-1,r+1,d['slot'],l+2))
        return q,'Spring sleeve 4 x 28 / free diameter trial','#677782'
    if 'head' in d:
        # Roll the outer lip around the through bore. Shank begins at z=0.
        a=r-d['stock']
        h=d['rise']
        b=d['head']/2
        q=cyl(0,0,-h,b,h).fuse(cyl(0,0,0,r,l)).cut(cyl(0,0,-h-1,a,l+h+2))
        for rad,z,rounding in [(b,-h,.49),(b,0,.3),(a,-h,.82),(r,0,d['root'])]:
            edge,=[e for e in q.Edges if isinstance(e.Curve,Part.Circle)
                   and abs(e.Curve.Radius-rad)<1.e-6 and abs(e.Curve.Center.z-z)<1.e-6]
            q=q.makeFillet(rounding,[edge])
        return q,'Pedal stop tubular rivet B 5 x 0.75 x 10','#bca678'
    q=cyl(0,0,0,r,l)
    return q.makeChamfer(d['lead'],[e for e in q.Edges if isinstance(e.Curve,Part.Circle)]),'Crank bearing dowel 4.98 x 8',color

def measure(q,d):
    q.check(True)
    s=[f.Surface for f in q.Faces if isinstance(f.Surface,Part.Cylinder)]
    sizes=sorted(set(round(2*f.Radius,6) for f in s))
    assert d['diameter'] in sizes
    if 'stock' in d:assert abs(sizes[0]-d['diameter']+2*d['stock'])<1.e-6
    result=dict(diameters=sizes)
    if 'crown' in d:
        ends=[f.Surface for f in q.Faces if isinstance(f.Surface,Part.Sphere)]
        assert len(ends)==2 and all(abs(e.Radius-d['crown'])<1.e-6 for e in ends)
        result['land']=max(f.optimalBoundingBox(False).ZLength for f in q.Faces if isinstance(f.Surface,Part.Cylinder))
        assert abs(result['land']-d['length'])<1.e-6
    if 'slot' in d:
        sides=[f for f in q.Faces if isinstance(f.Surface,Part.Plane) and abs(f.Surface.Axis.y)>.99999]
        assert len(sides)==2
        result['gap']=sides[0].distToShape(sides[1])[0]
        assert abs(result['gap']-d['slot'])<1.e-6
        result['radialClosure']=round((sizes[-1]-d['hole'])/2,5)
    if 'head' in d:
        planes=[f for f in q.Faces if isinstance(f.Surface,Part.Plane)]
        assert len(planes)==3
        a,b,c=sorted(f.CenterOfMass.z for f in planes)
        assert abs(c-b-d['length'])<1.e-6 and abs(b-a-d['rise'])<1.e-6
        result['underhead']=c-b
    return result
