"""Gen 1 rear bearing, double-row angular-contact trial. Local Z along hub."""
from math import pi,cos,sin,radians
from body_tools import Part,v,Z,X
from build_parts import turn,check

def package(d):
    a,b,h=d['bore']/2,d['outside']/2,d['width']/2
    R,r,z=d['pitch']/2,d['ball']/2,d['spacing']/2
    n,t=d['perRow'],radians(d['angle'])
    g=d['osculation']*2*r
    # Opposed contact normals, diverging towards the wider inner shoulders.
    def groove(sign,side):
        shift=sign*(g-r)
        return Part.makeTorus(R+shift*cos(t),g,(z-shift*sin(t))*side*Z)
    side=[(0,31.7),(z,31.7),(z,33.36),(h-3.4,33.36),(h-3.04,33.74),
          (h-2.6,34.42),(h-2.6,35.02),(h-2.21,35.34),(h-.96,35.34),
          (h-.67,35.02),(h-.4,35.02),(h,35.36),(h,b)]
    profile=side[1:]+[(-u,w) for u,w in reversed(side[1:])]
    outer=turn(profile,{11:1.05,12:1.05,5:.14,18:.14,7:.08,16:.08})
    for k in (-1,1):outer=outer.cut(groove(-1,k))
    outer=check(outer)
    inner=turn([(0,a+.45),(.45,a),(h,a),(h,26.2),(h-.4,26.6),(h-3.85,26.6),
                (h-4.22,26.95),(z,26.95),(z,25.15),(.3,25.15),(0,24.85)],
               {2:1.22,3:.14,4:.12,5:.09,6:.12,9:.13})
    inner=check(inner.cut(groove(1,1)))
    # Pressed reinforcement, retainer bead, oblique grease lip, outer excluder.
    case=check(turn([(h-.64,27.88),(h-.64,34.91),(h-2.34,34.91),
                     (h-2.34,34.62),(h-.93,34.62),(h-.93,27.88)],
                    {1:.5,4:.21}))
    lip=turn([(h-.32,27.34),(h-.32,34.9),(h-.67,35.02),(h-1.1,35.34),
              (h-2.02,35.34),(h-2.54,34.98),(h-2.54,34.48),(h-1.27,34.19),
              (h-1.27,28.6),(h-1.83,28.12),(h-2.32,28.36),(h-3.24,26.6),
              (h-2.86,26.6),(h-1.85,27.4),(h-1.06,26.6),(h-.88,26.6)],
             {0:.12,1:.09,6:.11,7:.15,8:.28,9:.15,10:.12,13:.14})
    lip=check(lip.cut(case))
    def point(j):
        theta=2*pi*j/n
        return v(R*cos(theta),R*sin(theta),z)
    # Open crown cage. Each pocket intersects the front edge but leaves
    # a continuous web behind the ball. Radial pole direction avoids seams.
    cage=turn([(z-2.15,R-1.38),(z-2.15,R+1.38),(z-1.98,R+1.55),
               (z+5.72,R+1.55),(z+5.72,R-1.55),(z-1.98,R-1.55)],{3:.22,4:.22})
    cage.rotate(v(),Z,180/n)
    pockets=[]
    for j in range(n):
        pocket=Part.makeSphere(r+d['pocketGap'],v(),X)
        pocket.rotate(v(),Z,360*j/n)
        pocket.translate(point(j))
        pockets.append(pocket)
    cage=check(cage.cut(Part.makeCompound(pockets)))
    parts=[('Outer',outer,'#94a4ae',None)]
    def pair(name,obj,color):
        other=obj.mirror(v(),Z)
        other.rotate(v(),Z,180/n)
        parts.extend([(name+'A',obj,color,None),(name+'B',check(other),color,None)])
    pair('Inner',inner,'#b6c1c8')
    pair('Seal',lip,'#35434b')
    pair('Shield',case,'#97a6b2')
    pair('Cage',cage,'#b98a55')
    for bank in 'AB':
        for j in range(n):
            center=point(j if bank=='A' else j+.5)
            if bank=='B':center.z*=-1
            parts.append(('Ball'+bank+'%02d'%(j+1),Part.makeSphere(r,center),'#d7dfe4',None))
    return parts,'Rear wheel bearing 42 x 75 x 37 / two rows'

def audit(parts,d):
    def no_overlap(a,b):
        assert not a.common(b).Solids
    def gap(a,b):return a.distToShape(b)[0]
    outer=parts['Outer']
    bb=outer.optimalBoundingBox(False)
    assert abs(bb.ZLength-d['width'])<1.e-5
    def has_size(q,D):
        assert any(isinstance(f.Surface,Part.Cylinder) and abs(2*f.Surface.Radius-D)<1.e-5
                   and abs(f.Surface.Axis.z)>.99999 for f in q.Faces)
    has_size(outer,d['outside'])
    a,b=[parts['Inner'+t] for t in 'AB']
    no_overlap(a,b)
    assert gap(a,b)<1.e-6
    checks={}
    for suffix in 'AB':
        inner,cage,lip,case=[parts[name+suffix] for name in ('Inner','Cage','Seal','Shield')]
        has_size(inner,d['bore'])
        balls=[parts['Ball'+suffix+'%02d'%(j+1)] for j in range(d['perRow'])]
        race=[]
        pockets=[]
        for j,q in enumerate(balls):
            c=q.CenterOfMass-bb.Center
            assert abs(abs(c.z)-d['spacing']/2)<1.e-6
            assert abs((c.x*c.x+c.y*c.y)**.5-d['pitch']/2)<1.e-6
            assert abs(q.Volume-pi*d['ball']**3/6)<1.e-5
            for s in (inner,outer):
                dist,pts,_=s.distToShape(q)
                assert dist<1.e-5
                normal=q.CenterOfMass-pts[0][1]
                assert abs(abs(normal.z)/normal.Length-sin(radians(d['angle'])))<.001
                race.append(dist)
            pockets.append(gap(cage,q))
        assert max(abs(t-d['pocketGap']) for t in pockets)<1.e-5
        seals=[]
        for s in (inner,outer,case):
            no_overlap(lip,s)
            seals.append(gap(lip,s))
        assert max(seals)<1.e-5
        for s in (inner,outer):no_overlap(balls[0],s)
        gaps=[gap(cage,s) for s in (inner,outer,lip,case)]
        gaps.extend([gap(inner,outer),gap(balls[0],balls[1]),gap(balls[0],lip)])
        assert min(gaps)>.01,gaps
        checks[suffix]=dict(count=len(balls),maxRaceGap=max(race),minimumPocket=min(pockets),
                            sealContacts=seals,clearances=gaps)
    return checks
