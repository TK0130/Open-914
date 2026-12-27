"""Conservative solid envelopes for a bench withdrawal of the IAR tube."""
from clip_set import *
from math import radians,cos,sin,hypot

code,x,p,n=next(iter(tracks(bank_x)))
assert code=='IA'
origin=datum+bank_x*X+p
# A tuple gives pull along the unrotated tube, pitch in degrees, rotation station and X offset.
stations=[(0,0,44,0),(12,0,44,0),(12,.65,44,0),(21.5,.65,44,0),
          (21.5,.65,44,-1.2),(24,.65,44,-1.2),(24,4.45,185,-2.55),(104,4.45,185,-2.55),
          (104,2.45,184,-.5),(245,2.45,184,-.5)]
# Axial limits and maximum radii of stepped portions including the loose toroidal seals.
# Stations are relative to the follower, not the inner end of the tube.
bands=[(23.995,31.2,12.04),(25.445,28.355,13.615),(30,181,10.50),(180.8,215,11.35),
       (214.8,223,12.62),(222.75,232.04,14.14),(224.795,227.705,15.515)]

def position(row):
    d,a,t,dx=row
    pivot=origin+t*n
    def at(v):return App.Rotation(X,a).multVec(v-pivot)+pivot
    return at(origin+n*d)+dx*X,a

def pose(start,end,u):
    q,a=position(start);v,b=position(end)
    return q+(v-q)*u,a+(b-a)*u

def sample(start,end,u):
    q,a=pose(start,end,u)
    c=cos(radians(a));s=sin(radians(a))
    y=origin.y;z=origin.z-datum.z
    return dict(mm=start[0]+(end[0]-start[0])*u,deg=a,dx=start[3]+(end[3]-start[3])*u,
        shift=list(q-origin),joint=[c,s,y*(1-c)+z*s,z*(1-c)-y*s])

def inspect():
    base=get('RailFit')
    fixed={k:q for k,q in base.items() if k.startswith('GAGridBarrelR') or
           (k.endswith('R') and k.startswith(('GARailHead','GASlope','GAGrid'))
            and not k.startswith('GASlopePush') and not k.endswith(('TubeIAR','SealOuterIAR','SealInnerIAR')))}
    tools=[Part.makeCylinder(r,hi-lo,origin+n*lo,n) for lo,hi,r in bands]
    outside={}
    for stem in ('Tube','SealOuter','SealInner'):
        body=base['GASlope'+stem+'IAR']
        rest=body.cut(tuple(tools))
        outside[stem]=sum(abs(s.Volume) for s in rest.Solids)
        if rest.Solids:print(stem,rest.BoundBox,flush=True)
    print('enclosure',outside,flush=True)
    assert max(outside.values())<.00001
    result=[]
    for index,(start,end) in enumerate(zip(stations,stations[1:])):
        pure=start[1:]==end[1:]
        step={'start':start,'end':end,'axial':pure,'checks':[]}
        for j,(lo,hi,r) in enumerate(bands):
            # Center interpolation plus rotation. Parameterize each band at its own midpoint
            # using a conservative angular speed bound relative to the tube origin.
            def envelope(u):
                q,a=pose(start,end,u)
                axis=App.Rotation(X,a).multVec(n)
                span=end[0]-start[0] if pure else 0
                return Part.makeCylinder(r,hi-lo+span,q+lo*axis,axis)
            q0,a=position(start);q1,b=position(end)
            angle=radians(b-a)
            mid=(hi+lo)/2
            # Bound the velocity of the band center, including the effect of the lever arm.
            omega=angle*App.Rotation(X,(a+b)/2).multVec(X.cross(n))*mid
            speed=0 if pure else ((q1-q0)+omega).Length+abs(angle)*hypot((hi-lo)/2,r)+mid*angle**2/2
            center=envelope(0 if pure else .5)
            box=center.optimalBoundingBox(False)
            box.enlarge(speed/2+.001)
            for k,wall in fixed.items():
                if not box.intersect(wall.BoundBox):continue
                def check_interval(l,h,shape):
                    u=(l+h)/2
                    d=shape.distToShape(wall)[0]
                    bound=d-speed*(h-l)/2
                    if d<1.e-5 or bound>.0001 or h-l<.0001:
                        step['checks'].append([j,k,l,h,speed,d,bound])
                        if bound<=0:print('blocked',index,j,k,l,h,d,flush=True)
                    else:
                        check_interval(l,u,envelope((l+u)/2))
                        check_interval(u,h,envelope((u+h)/2))
                check_interval(0.,1.,center)
        step['lower_mm']=min(row[-1] for row in step['checks'])
        print(index,len(step['checks']),step['lower_mm'],flush=True)
        result.append(step)
        (stage/'clip-path.json').write_text(json.dumps(result,indent=2))
    report=dict(tube='IAR',outside_mm3=outside,bands=bands,obstacles=list(fixed),stages=result,
        samples=[sample(a,b,u/8) for a,b in zip(stations,stations[1:]) for u in range(8)]+[sample(*stations[-2:],1.)])
    assert all(row['lower_mm']>0 for row in result)
    (dest/'clip-path.json').write_text(json.dumps(report,indent=2)+'\n')
if __name__=='__main__':inspect()
