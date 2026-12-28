"""Loose sealed deep groove bearing studies with two pressed retainer halves."""
from math import pi,cos,sin
from body_tools import v,X,Z,Part
from build_parts import turn,check

def deep_groove(p):
    a,b,h=p['bore']/2,p['outside']/2,p['width']/2
    seal_in,seal_out=[d/2 for d in p['recesses']]
    t,R,n,rb=p['cageStock'],p['pitch']/2,p['count'],p['ball']/2
    rg=p['ball']*p['osculation']
    nose=p['corner']
    land=.59*rb
    # The shaft-side and housing-side raceways are each tangent to a
    # nominal ball at the radial poles. Do not infer a clearance class.
    def race(is_inner):
        base,step,sense=(a,seal_in,-1) if is_inner else (b,seal_out,1)
        end=R+sense*land
        side=[(h,base),(h,step),(h-.34,step),(h-.53,step+sense*.24),
              (h-.89,step+sense*.24),(h-1.11,step),(h-1.38,step),(h-1.55,end)]
        s=turn(side+[(-x,r) for x,r in reversed(side)],
               {0:nose,15:nose,1:.08,14:.08,6:.06,9:.06,7:.075,8:.075})
        torus=Part.makeTorus(R-sense*(rg-rb),rg)
        return check(s.cut(torus))
    inner,outer=race(True),race(False)
    def location(j):
        theta=2*pi*(j+.5)/n
        return v(R*cos(theta),R*sin(theta),0)
    balls=[Part.makeSphere(rb,location(j)) for j in range(n)]
    # Each shell has drawn pockets, a flat connecting web and punched
    # holes through the lands. The lower shell faces the upper one.
    def annulus(height):
        return Part.makeCylinder(R+.45*rb,height).cut(Part.makeCylinder(R-.45*rb,height))
    def spheres(radius):
        # Put singularities outside the strip by pointing the sphere's
        # poles radially through the two blanked edges at each station.
        cutters=[]
        for j in range(n):
            q=Part.makeSphere(radius,v(),X)
            q.rotate(v(),Z,360*(j+.5)/n)
            q.translate(location(j))
            cutters.append(q)
        return Part.makeCompound(cutters)
    r=rb+p['pocketGap']
    strip=annulus(t).fuse(annulus(r+t+.1).common(spheres(r+t))).cut(spheres(r))
    shank=t*1.36
    holes=Part.makeCompound([Part.makeCylinder(shank+.035,3*t,location(j-.5)-t*Z) for j in range(n)])
    top=check(strip.cut(holes).removeSplitter())
    bottom=top.copy()
    bottom.rotate(v(),X,180)
    rivet=turn([(-1.86*t,0),(-1.86*t,1.9*t),(-t,1.9*t),(-t,shank),
                (t,shank),(t,1.9*t),(1.86*t,1.9*t),(1.86*t,0)],
               {1:t*.48,2:t*.11,5:t*.11,6:t*.48})
    rivets=[]
    for j in range(n):
        q=rivet.copy()
        q.translate(location(j-.5))
        rivets.append(q)
    # Seated seal, with a relieved shaft lip and retained outside bead.
    i,o=seal_in,seal_out
    section=[(.28,i+.65),(.32,o-.36),(.42,o-.08),(.59,o+.24),(.83,o+.24),
             (1.03,o-.05),(1.17,o-.19),(1.04,o-.50),(.94,i+1.02),
             (1.25,i+.12),(1.25,i),(1.14,i),(.70,i+.48),(.46,i+.4)]
    seal=check(turn([(h-z,d) for z,d in section],{0:.10,1:.10,3:.08,4:.08,7:.08,8:.1,12:.08}))
    rear=check(seal.mirror(v(),Z))
    groups=[('Inner',[inner],'#abb7c0'),('Outer',[outer],'#8998a4'),
            ('Front',[seal],'#303c43'),('Back',[rear],'#303c43'),
            ('Upper',[top],'#b68a56'),('Lower',[bottom],'#b68a56'),
            ('Rivet',rivets,'#88939c'),('Ball',balls,'#dde4ea')]
    bodies=[(name+('%02d'%(j+1) if len(allq)>1 else ''),s,color,0)
            for name,allq,color in groups for j,s in enumerate(allq)]
    return bodies

def audit_deep(parts,p):
    inner,outer,front,back,top,bottom=[parts[t] for t in ('Inner','Outer','Front','Back','Upper','Lower')]
    n=p['count']
    balls=[parts['Ball%02d'%i] for i in range(1,n+1)]
    rivets=[parts['Rivet%02d'%i] for i in range(1,n+1)]
    def gap(a,b):
        return a.distToShape(b)[0]
    def clear(a,b):
        assert not a.common(b).Solids
    for s,d in [(inner,p['bore']),(outer,p['outside'])]:
        assert any(isinstance(f.Surface,Part.Cylinder) and abs(f.Surface.Radius-d/2)<1.e-5 for f in s.Faces)
        assert abs(s.optimalBoundingBox(False).ZLength-p['width'])<1.e-5
    b=inner.optimalBoundingBox(False).Center
    for q in balls:
        assert abs((q.CenterOfMass-b).Length-p['pitch']/2)<1.e-5
        assert abs(q.Volume-pi*p['ball']**3/6)<1.e-5
    race=max(gap(s,ball) for s in (inner,outer) for ball in balls)
    assert race<1.e-5
    for s in (inner,outer):
        clear(s,balls[0])
        for seal in (front,back):
            assert gap(s,seal)<1.e-5
            clear(s,seal)
    # Repeated pockets are at equal pitch. Probe the assembled spherical
    # relief at each ball and verify the two meeting web faces.
    pockets=[gap(top,q) for q in balls]
    assert max(abs(d-p['pocketGap']) for d in pockets)<1.e-5,pockets
    for s,cover in [(top,front),(bottom,back)]:
        assert gap(s,cover)>.01
        assert min(gap(s,q) for q in (inner,outer))>.01
        assert gap(s,rivets[0])<1.e-5
        clear(s,rivets[0])
    assert gap(top,bottom)<1.e-5
    clear(top,bottom)
    assert gap(rivets[0],balls[0])>.01
    return dict(balls=n,maxRaceGap=race,minPocket=min(pockets),maxPocket=max(pockets),
                cageToSeal=gap(top,front),cageToRings=[gap(top,s) for s in (inner,outer)],
                rivetToBall=gap(rivets[0],balls[0]),neighbor=gap(balls[0],balls[1]))
