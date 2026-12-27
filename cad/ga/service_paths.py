"""Recheck the eight inclined tube axes in vehicle coordinates with GA service parts."""
from clip_path import *
from bank_service import sources

def context():
    return {k:q for k,q in get('BankService').items() if k.startswith(
        ('GAPathTin','GAOffsetHX','HX','FlowPlate','GAPathPipe','FlowPipe','GAPathBranch','FlowBranch','HungHX'))}

def trial(tag,base,external,poses_only=False):
    code,h=tag[:2],tag[-1]
    hand=1 if h=='R' else -1
    _,_,p,n=next(row for row in tracks(bank_x) if row[0]==code)
    origin=datum+V(hand*(bank_x+p.x),hand*p.y,p.z)
    n=V(hand*n.x,hand*n.y,n.z)
    fixed={k:q for k,q in base.items() if k.startswith('GAGridBarrel'+h) or
           (k.endswith(h) and k.startswith(('GAPivotHead','GAThermHead','GASlope','GAGrid'))
            and not k.startswith('GASlopePush') and not k.endswith(('Tube'+tag,'SealOuter'+tag,'SealInner'+tag)))}
    assert poses_only or len(fixed)==65
    fixed.update({k:q for k,q in external.items() if k.endswith(h)})
    route=[(d,hand*a,t,hand*x) for d,a,t,x in stations]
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

    samples=[sample(a,b,u/8) for a,b in zip(route,route[1:]) for u in range(8)]+[sample(*route[-2:],1.)]
    if poses_only:return samples
    tools=[Part.makeCylinder(r,hi-lo,origin+n*lo,n) for lo,hi,r in bands]
    outside={}
    for stem in ('Tube','SealOuter','SealInner'):
        body=base['GASlope'+stem+tag]
        rest=body.cut(tuple(tools)) if stem=='Tube' else body.cut(tools[1 if stem=='SealInner' else 6])
        outside[stem]=sum(abs(s.Volume) for s in rest.Solids)
        if rest.Solids:print(stem,rest.BoundBox,flush=True)
    print('enclosure',outside,flush=True)
    assert max(outside.values())<.00001
    result=[]
    for index,(start,end) in enumerate(zip(route,route[1:])):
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
                        if bound<=0:print('blocked',tag,index,j,k,l,h,d,flush=True)
                    else:
                        check_interval(l,u,envelope((l+u)/2))
                        check_interval(u,h,envelope((u+h)/2))
                check_interval(0.,1.,center)
        step['lower_mm']=min(row[-1] for row in step['checks'])
        print(index,len(step['checks']),step['lower_mm'],flush=True)
        result.append(step)
    return dict(tube=tag,outside_mm3=outside,obstacles=list(fixed),stages=result,
        samples=samples)

if __name__=='__main__':
    base=get('PivotFit')
    external=context()
    for tag in (sys.argv[1:] or [k+h for h in 'RL' for k,_,_,_ in tracks(bank_x)]):
        print(tag,flush=True)
        report=trial(tag,base,external)
        (dest/('access-'+tag+'.json')).write_text(json.dumps(report,separators=(',',':'))+'\n')
