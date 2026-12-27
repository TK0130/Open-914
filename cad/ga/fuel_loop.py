"""D-Jet fuel circuit trial. Vehicle frame. All hose lengths include socket lands."""
from ga_exhaust import sweep
from front_comparison import *
from bench import save_study
from assembly import check_fit
from front_systems import path,run,length_fit
from fuel_rails import end_form
from timing import align
from math import pi
amber='#c5ac75'
hose_row='P124-50'
delivery='D-Jet delivery'
bank='GA injector feeds'
returning='D-Jet return'
vehicle=zipfile.ZipFile(dest/'FlowDrive.FCStd')
fittings=zipfile.ZipFile(dest/'PumpHardware.FCStd')
near=read_set(dest/'IntakeFit.FCStd')
inject=read_set(dest/'Injection.FCStd')
replace={'RouteRail','RoutePressure','RouteRegulator','ClipRailBand','ClipRailPlate','ClipRailScrew'}
seat=64.4
reach=(76.2-20*pi/2)/2+20
def axes(s):
    return V(0,s*.8,.6),V(0,-s*.6,.8)
def center(s):
    a,b=axes(s)
    return V(1558-s*20,s*262,329)+(seat+reach)*a+(reach+7)*b
reg=V(1694,-182,492)
def regulator():
    r=App.Rotation(Y,90)
    pose=App.Placement(reg-r.multVec(V(152,0,-62)),r)
    result={}
    for k,q in inject.items():
        if k.startswith('DReg'):
            b=q.copy()
            b.Placement=pose.multiply(q.Placement)
            result[k]=b
    return result,[round(v,10) for a in (X,Y,Z) for v in r.multVec(a)]+list(pose.Base)
def rail(s):
    # Retain the 8 mm tube, rolled ends and 19 mm elbows from the rail study.
    c=center(s)
    a,b=axes(s)
    front=c-78*X-40*s*Y
    rear=c+78*X+36*Z
    pts=[front,c-78*X,c+78*X,rear]
    q=sweep(pts,4,19)
    tools=[sweep([front-s*Y,*pts[1:-1],rear+Z],3,19)]
    for p,d in [(front,-s*Y),(rear,Z)]:
        q=q.cut(Part.makeCylinder(5,2,p-1.85*d,d)).fuse(align(end_form(),p,d))
    for t in (-1,1):
        o=c+40*t*X
        q=q.fuse(Part.makeCylinder(4,19,o,-b)).fuse(align(end_form(),o-21*b,-b))
        tools.append(Part.makeCylinder(3,23,o,-b))
    if s<0:
        # The GA hose diagram uses this takeoff for the cold-start feed.
        q=q.fuse(Part.makeCylinder(4,23,c,Z)).fuse(align(end_form(),c+25*Z,Z))
        tools.append(Part.makeCylinder(2.65,27,c,Z))
    q=trim(q,tools)
    for t in tools:assert volume(q,t)<.001
    return q
lengths={}
def hose(k,label,pts,r,d,group,length=None,row=hose_row,bores=(4.53,4.53)):
    n=path(pts,r).Length
    if length is not None:assert abs(n-length)<.0001,(k,n)
    lengths[k]=round(n,4)
    q=run(pts,r,3.5,6)
    for j,(p,v) in enumerate([(pts[0],pts[1]),(pts[-1],pts[-2])]):
        e=(v-p).normalize()
        if bores[j]>3.5:
            q=q.cut(Part.makeCylinder(bores[j],15.1,p-e,e)).removeSplitter()
    add('Gas'+k,label,row,q,rubber,d,group)
def make():
    for s,h in [(-1,'L'),(1,'R')]:
        c=center(s)
        a,b=axes(s)
        add('GasRail'+h,'GA distributor with two drops '+h,'P122-62' if s<0 else 'P123-05',rail(s),amber,82*b,bank)
        for t,p in [(-1,'F'),(1,'A')]:
            start=V(c.x+40*t,s*262,329)+seat*a
            hose('Elbow'+h+p,'Injector elbow '+h+p,[start,start+reach*a,c+40*t*X-7*b],
                 20,48*a,bank,76.2)
    left,right=center(-1),center(1)
    def cross(x):
        u=left-78*X+26*Y
        v=right-78*X-26*Y
        return [u,u+56*Y,V(1500,-182,465),V(1500-x,-155,463),
                V(1500-x,164,463),V(1460,190,464),v-48*Y,v]
    hose('Bridge','34 inch distributor crossover',length_fit(cross,22,863.6,62,235),22,86*Z,delivery,863.6)
    # Keep the pump flange, shelf penetration and the entire lower formed pipe.
    x0=1550
    a=V(x0,382,387)
    pipe=[V(1356,456,254),V(1321,456,254),V(1292,432,254),V(1292,432,287),
          V(1391,456,287),V(1391,456,387),V(1391,418,387),V(x0,418,387),a-13*Y]
    add('GasPressure','RH supply pipe to engine','P153-19',run(pipe,14,2.6,3.5),iron,45*Y,delivery)
    info=data(dest/'pumphardware.json')
    for suffix in ['Band','Plate','Screw']:
        k='ClipRail'+suffix
        label,row,col,d,_=info[k]
        add('Gas'+suffix,label,row,moved(unpack(fittings,k),(x0-1391)*X+24*Y),col,V(*d),delivery)
    v=right+78*X+22*Z
    def feed(z):return [a,a-32*Y,V(x0+29,v.y,z),V(v.x,v.y,z),v]
    hose('Delivery','210 mm RH supply',length_fit(feed,16,210,481,560),16,56*Z,delivery,210,'P153-31',(3.5,4.53))
    start=left+78*X+22*Z
    end=reg-15.7*X-29*Y
    hose('ToReg','LH rail to regulator',[start,V(start.x,start.y,reg.z),end-48*Y,end],17,65*Z,returning)
    def tail(w):
        return [V(1391,358,422),V(1391,136,422),V(1391-w,18,455),
                V(1391-w,-182,492),reg-40*X]
    hose('Return','820 mm from pressure regulator',length_fit(tail,27,820,0,135),27,123*Z,returning,820,'P153-43',(3.5,4.53))
    print(lengths,center(1),flush=True)
if __name__=='__main__':
    make()
    if 'trial' in sys.argv:
        batch={k:q for k,(q,row) in parts.items()}
        refs={**near,**regulator()[0],**{k:unpack(vehicle,k) for k in ['AuxHose','RouteReturn','AuxBlower','FlowHousing','FlowReturn','GATinR'] if k in names(vehicle)}}
        check(batch,refs)
        for i,k in enumerate(batch):check({k:batch[k]},{j:batch[j] for j in list(batch)[:i]})
    else:
        save_study('FuelLoop',.035,check_fit)
        (dest/'fuel-lengths.json').write_text(json.dumps(lengths,indent=2)+'\n')
