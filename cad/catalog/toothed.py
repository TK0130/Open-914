"""Blanked tooth washers. Build the band and each twisted finger as one shell."""
from math import pi,sqrt,sin,cos
from body_tools import Part,v,Z

def geometry(s):
    a,b,t,n=(s[k] for k in ('bore','outside','thickness','teeth'))
    internal=s['form']=='J'
    band,tip=(b/2,a/2) if internal else (a/2,b/2)
    root=tip+(band-tip)*s['rFraction']
    step=2*pi/n
    half=step*s['fill']/2
    slope=1. if s['cone'] else 0.
    wall=t*sqrt(1+slope*slope)
    return band,root,tip,step,half,slope,wall

def teeth_shape(s):
    band,root,tip,step,half,slope,wall=geometry(s)
    n=s['teeth']
    faces=[]
    def pt(r,angle,layer,add=0):
        return v(r*cos(angle),r*sin(angle),(r-band)*slope+layer*wall+add)
    def arc(r,a,b,layer):
        return Part.Arc(pt(r,a,layer),pt(r,(a+b)/2,layer),pt(r,b,layer)).toShape()
    def connect(e,f):
        faces.append(Part.makeRuledSurface(e,f))
    for i in range(n):
        center=i*step
        for j,(a,b) in enumerate([(center-half,center+half),(center+half,center+step-half)]):
            # Band segments split at the roots of the radial cuts.
            outer=[arc(root,a,b,k) for k in (-.5,.5)]
            inner=[arc(band,a,b,k) for k in (-.5,.5)]
            for e,f in zip(inner,outer):connect(e,f)
            connect(*inner)
            if j:
                connect(*outer)
                continue
            ends=[]
            for idx,k in enumerate((-.5,.5)):
                # Projected arc on the tip circle. A helical cutting edge
                # gives equal opposite tooth lift about the radial center.
                curve=Part.BSplineCurve()
                def edge(u):return pt(tip,center+2*u*half,k,s['tipRise']*u)
                curve.interpolate([edge(j/24-.5) for j in range(25)])
                ends.append(curve.toShape())
                connect(outer[idx],ends[-1])
            connect(*ends)
            for side in (-.5,.5):
                theta=center+2*side*half
                lines=[Part.makeLine(pt(root,theta,k),pt(tip,theta,k,side*s['tipRise'])) for k in (-.5,.5)]
                connect(*lines)
    shell=Part.makeCompound(faces)
    shell.sewShape()
    assert len(shell.Shells)==1 and shell.Shells[0].isClosed(),len(shell.Shells)
    q=Part.makeSolid(shell.Shells[0])
    if q.Volume<0:q.reverse()
    assert q.isValid()
    q.check(True)
    return q,'Tooth washer {form} {bore:g} x {outside:g}, {teeth} teeth'.format(**s),'#979b98'

def check_teeth(q,s):
    bb=q.optimalBoundingBox(False)
    band,root,tip,step,half,slope,wall=geometry(s)
    z0=bb.ZMin+(wall+(0 if slope else s['tipRise']))/2
    center=v(bb.Center.x,bb.Center.y,z0)
    for i in range(s['teeth']):
        # Two radial levels on each side of every free end, and the
        # opening to the next tooth. Test axial shear and handedness.
        angle=i*step
        mid=(band+root)/2
        p=center+v(mid*cos(angle),mid*sin(angle),(mid-band)*slope)
        assert q.isInside(p,1e-6,False)
        for gain in (.45,.89):
            r=root+(tip-root)*gain
            base=(r-band)*slope
            for sign in (-1,1):
                a=angle+sign*.65*half
                level=base+gain*.325*sign*s['tipRise']
                p=center+v(r*cos(a),r*sin(a),level+sign*wall/2)
                assert q.isInside(p-sign*.01*Z,1e-6,False)
                assert not q.isInside(p+sign*.01*Z,1e-6,False)
            a=angle+.5*step
            assert not q.isInside(center+v(r*cos(a),r*sin(a),base),1e-6,False)
    return s['teeth']
