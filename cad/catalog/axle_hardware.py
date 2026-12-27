"""Axle hardware alternatives. Basic metric threads, trial head profiles."""
from math import sqrt,pi,cos,sin
from body_tools import Part,X,Y,Z,v,prism,cyl,box
from machine import metric_thread,check_profile

def xzn(d,depth,start):
    # Three equal squares rotated by 30 degrees. Size across opposite tips.
    a=d/2
    b=a/(cos(pi/12)+sin(pi/12))
    pts=[v(r*cos(i*pi/12),r*sin(i*pi/12),start)
         for i in range(24) for r in [b if i%2 else a]]
    return prism(pts,depth*Z)

def joint_screw(s):
    l,h,D,t=s['length'],s['height'],s['head'],s['grip']
    head=cyl(0,0,l,D/2,h).fuse(cyl(0,0,l-t,s['diameter']/2,t))
    neck=[e for e in head.Edges if abs(e.Length-8*pi)<1.e-5 and abs(e.CenterOfMass.z-l)<1.e-5]
    head=head.makeFillet(s['fillet'],neck)
    rim=[e for e in head.Edges if e.BoundBox.ZMin>l+h-.00001]
    head=head.makeChamfer(.64,rim)
    head=head.cut(xzn(s['drive'],s['depth']+1,l+h-s['depth']))
    head=head.cut(Part.makeCone(3.15,4.22,.96,(l+h-.96)*Z))
    shank=metric_thread(dict(s,length=l-t))
    q=head.fuse(shank)
    q.rotate(v(),X,90)
    q.check(True)
    return q,'CV screw M8 x 45 / 8 mm twelve point','#59636a'

def castellated(s,tool):
    D,p,f,h=s['diameter'],s['pitch'],s['flats'],s['height']
    m,r=s['floor'],s['crown']/2
    rho=s['slot']/2
    pts=[v(f*cos(i*pi/3)/sqrt(3),f*sin(i*pi/3)/sqrt(3),0) for i in range(6)]
    q=prism(pts,m*Z)
    for z,axis in [(0,Z),(m,-Z)]:
        q=q.common(Part.makeCone(r,r+m*sqrt(3),m,z*Z,axis))
    q=q.fuse(cyl(0,0,m,r,h-m)).removeSplitter()
    q=q.makeChamfer(.5,[e for e in q.Edges if e.BoundBox.ZMin>h-.00001])
    q=q.cut(tool(D,p,s['minor']/2,h))
    for z0,axis in [(0,Z),(h,-Z)]:q=q.cut(Part.makeCone(.54*D,0,.54*D,z0*Z,axis))
    slot=box(-18,-rho,m+rho,36,2*rho,h-m).fuse(cyl(-18,0,m+rho,rho,36,X)).removeSplitter()
    for i in range(s['slots']//2):
        cut=slot.copy()
        cut.rotate(v(),Z,i*360/s['slots'])
        q=q.cut(cut)
    return q,'Axle nut M20 x 1.5 / DIN 935 trial','#bfa175'

def audit(q,s,check_thread):
    bb=q.optimalBoundingBox(False)
    c=bb.Center
    if 'drive' in s:
        top=c-Y*(bb.YLength/2)
        samples=check_profile(q,dict(s,length=s['length']-s['grip']))
        for i in range(24):
            u=i*pi/12
            r=s['drive']/2/(cos(pi/12)+sin(pi/12) if i%2 else 1)
            pt=top+2*Y
            n=X*cos(u)+Z*sin(u)
            assert not q.isInside(pt+n*(r-.02),1.e-6,False)
            assert q.isInside(pt+n*(r+.02),1.e-6,False)
        tip=top+Y*s['depth']
        assert not q.isInside(tip-.01*Y,1.e-6,False) and q.isInside(tip+.01*Y,1.e-6,False)
        return dict(points=12,profileSamples=samples)
    # Probe only the uninterrupted turns below the milled crown.
    h=s['floor']-1
    origin=c-Z*(s['height']/2)
    k=check_thread(q,s['diameter'],s['pitch'],h,s['minor'],origin+Z*(h/2))
    for i in range(s['slots']):
        a=i*pi/3
        U,V=X*cos(a)+Y*sin(a),Y*cos(a)-X*sin(a)
        root=origin+U*12+Z*s['floor']
        assert q.isInside(root-.01*Z,1.e-6,False) and not q.isInside(root+.01*Z,1.e-6,False)
        for sign in (-1,1):
            p=root+4*Z+sign*s['slot']/2*V
            assert q.isInside(p+sign*.01*V,1.e-6,False) and not q.isInside(p-sign*.01*V,1.e-6,False)
    return dict(slots=s['slots'],leadSamples=k)
