"""1974 914-4 front wheel bearing and grease seal studies. Run with FreeCAD Python."""
from pathlib import Path
import math,json,sys
import FreeCAD as App, Part, MeshPart
from math import atan, tan, sin, cos, pi, radians, degrees
here=Path(__file__).resolve().parent
root=here.parents[1]
build=root/'build'
build.mkdir(exist_ok=True)
sys.path.insert(0,str(here.parent))
from body_tools import export_checked, v, Z
O=v(0,0,0)
# All profiles are (axial z, radial r). The small cone end is z=0.
# d,D,B,C,T are inch catalog values. Remaining section values are inferred,
# scaled against the vector drawing, and rounded to sensible construction precision.
spec={
 'Inner':dict(row='P228-06',number='311 405 625 D',pair='L45449-L45410',
   inch=[1.1417,1.98,.580,.420,.560],count=21,axis_deg=12.442,
   small_zr=[2.069,18.758],small_radius=2.0633,ribs=[17.8135,19.697],
   corner=3.556,cage_front=-1.524,cage_back_radius=21.552,cage_stock=.567),
 'Outer':dict(row='P228-10',number='311 405 645',pair='LM11749-LM11710',
   inch=[.6875,1.570,.575,.420,.545],count=14,axis_deg=9.329,
   small_zr=[2.1118,13.5429],small_radius=2.1461,ribs=[12.5175,13.907],
   corner=1.270,cage_front=-1.270,cage_back_radius=15.595,cage_stock=.591)}
steel='#a7b5c1';bright='#d7dfe6';cage_color='#ad9060';rubber='#37424c'
def turn(profile,radii=None):
    pts=[v(r,0,z) for z,r in profile]
    # Fillets in the meridian generate exact toroidal blends.
    edges=[];nodes=[]
    for i,p in enumerate(pts):
        r=(radii or {}).get(i,0)
        if not r:nodes.append((p,p,None));continue
        a,b=pts[i-1]-p,pts[(i+1)%len(pts)]-p
        a=a/a.Length;b=b/b.Length
        h=a.getAngle(b)/2
        nodes.append((p+a*r/tan(h),p+b*r/tan(h),p+(a+b)/(a+b).Length*(r/sin(h)-r)))
    for i,(a,b,mid) in enumerate(nodes):
        edges.append(Part.makeLine(nodes[i-1][1],a))
        if mid is not None:edges.append(Part.Arc(a,mid,b).toShape())
    return Part.Face(Part.Wire(edges)).revolve(O,Z,360)
def polar(s,phi):
    q=s.copy();q.rotate(O,Z,phi);return q
def check(q):
    assert len(q.Solids)==1 and q.isValid() and q.Volume>0
    return q.Solids[0]
def bearing(name,p=None):
    if p is None:p=spec[name]
    n=p['count']
    d,D,B,C,T=p['metric'] if 'metric' in p else [25.4*i for i in p['inch']]
    start=B-T;end=start+C
    a=radians(p['axis_deg']);z,r=p['small_zr'];rs=p['small_radius'];length=p.get('roller_length',9.4911)
    # Two contact generators and roller centerline all pass through a single apex.
    apex=z-r/tan(a);s=r/sin(a);beta=atan(rs/s);rl=(s+length)*tan(beta)
    axis=v(sin(a),0,cos(a));origin=v(r,0,z)
    inner_slope=tan(a-beta);outer_slope=tan(a+beta)
    # Rollers touch both races, but have construction relief at the guide ribs.
    def corner(t,h):
        zr=z+t*cos(a);rr=r+t*sin(a)
        h_z=zr-(h-rr)*tan(a)
        contact_z=(zr+rr*tan(a)+apex*inner_slope*tan(a))/(1+inner_slope*tan(a))
        return [(h_z,h),(contact_z,(contact_z-apex)*inner_slope)]
    h0,h1=p['ribs']
    left=corner(-.045,h0);right=corner(length+.045,h1)
    cone=check(turn([(0,d/2),(0,h0),*left,*right[::-1],(B,h1),(B,d/2)],
                    {0:p.get('front_corner',.3175),1:.105,2:.10,5:.105,6:.115,7:p['corner']}))
    cup=check(turn([(start,(start-apex)*outer_slope),(start,D/2),(end,D/2),(end,(end-apex)*outer_slope)],
                   {0:.12,1:p.get("cup_corner",1.27),2:p.get("front_corner",.3175),3:.12}))
    roller=Part.makeCone(rs,rl,length,origin,axis)
    roller=check(roller.makeFillet(.105,[e for e in roller.Edges if isinstance(e.Curve,Part.Circle)]))
    cf=p['cage_front'];w=p['cage_stock'];rb=p['cage_back_radius']
    rear=B-p.get('cage_setback',0)
    ri=lambda t:rb+(t-rear)*tan(a)
    ro=lambda t:ri(t)+w/cos(a)
    rim=ri(cf)-p.get('lip',.31)
    if p.get('cage_setback'):
        # The small-end return and square back edge are visible in the
        # X32010X section. Keep a flat end at the catalog setback.
        cage=turn([(cf,rim),(cf,ro(cf)),(rear,ro(rear)),(rear,rb),
                   (cf+w*1.2,ri(cf+w*1.2)),(cf+w*1.2,rim)],{0:.075,1:.30,2:.06,3:.06,4:.12,5:.08})
    else:
        cage=turn([(cf,rim),(cf,ro(cf)),(rear-w*sin(a),ro(rear-w*sin(a))),
                   (rear,rb),(cf+w,ri(cf+w)),(cf+w,rim)],{0:.065,1:.225,2:.07,3:.07,4:.105,5:.055})
    # Conical punches leave a small clearance around each tapered roller.
    tool=Part.makeCone(rs+.13,rl+.13,length+.36,origin-axis*.18,axis)
    tool=tool.makeFillet(p.get('window_radius',.23),[e for e in tool.Edges if isinstance(e.Curve,Part.Circle)])
    tools=[polar(tool,(i+.5)*360/n) for i in range(n)]
    cage=check(cage.cut(Part.makeCompound(tools)))
    bodies=[('Cone',cone,steel,21),('Cup',cup,steel,-20),('Cage',cage,cage_color,0)]
    for i in range(n):
        bodies.append(('Roller%02d'%(i+1),polar(roller,(i+.5)*360/n),bright,0))
    # Rotationally equivalent tests cover each of the repeated pockets and pairs.
    g=bodies[3][1]
    gaps={}
    for k,q in [('cone',cone),('cup',cup),('cage',cage),('neighbor',bodies[4][1])]:
        gap=g.distToShape(q)[0]
        gaps[k]=gap
        if k in ('cone','cup'):assert gap<1e-5,(name,k,gap)
        else:assert gap>.02,(name,k,gap)
    assert min(cage.distToShape(b)[0] for b in (cup,cone))>.015
    for l,q in [('cone',cone),('cup',cup)]:
        assert abs(q.common(g).Volume)<1e-6,(name,l)
    dims=dict(bore=d,od=D,cone_width=B,cup_width=C,reference_width=T)
    audit=dict(dimensions_mm=dims,roller_count=n,roller_end_radii_mm=[rs,rl],roller_length_mm=length,
        apex_z_mm=apex,cone_angle_deg=degrees(a-beta),cup_angle_deg=degrees(a+beta),distances_mm=gaps)
    return bodies,audit,p['row'],p['number']+' / '+p['pair']
def seal(size):
    # Two catalog alternatives. Nominal installed contact, not a free lip or preload model.
    r=size/2
    rubber_profile=[(0,28.72),(.28,29),(1.43,29),(1.65,28.78),(1.65,26),
      (8.08,26),(8.5,25.58),(8.5,24.62),(7.95,24.42),(2.74,24.42),
      (2.74,r+2.72),(4.66,r+1.65),(6.82,r+1.65),(7.4,r+.97),(6.20,r),
      (6.06,r),(3.04,r+1.41),(1.85,r+1.35),(.44,r+.14),(.22,r+.22),
      (.22,r+.90),(.78,r+1.63),(.78,23.81),(0,24.35)]
    body=turn(rubber_profile,{2:.11,4:.24,7:.10,9:.36,10:.24,11:.17,12:.13,13:.13,16:.24,17:.13,20:.09,21:.18,22:.2})
    # Case is enclosed within the elastomer. The garter spring is shown by its envelope.
    case=turn([(1.23,23.10),(1.23,25.56),(7.78,25.56),(7.78,24.97),(1.82,24.97),(1.82,23.1)],{1:.72,4:.13})
    center=v(0,0,5.96)
    groove=Part.makeTorus(r+1.84,.59,center,Z)
    spring=Part.makeTorus(r+1.84,.56,center,Z)
    body=check(body.cut(case).cut(groove))
    assert abs(body.common(case).Volume)<1e-6 and body.distToShape(spring)[0]>.02
    return [('Body',body,rubber,0),('Case',case,steel,13),('SpringEnvelope',spring,bright,22)],dict(
        dimensions_mm=dict(nominal_contact=size,land=52,flange=58,width=8.5),alternative=True),'P228-13','311 405 641 B / '+str(size)+' mm study'
def mesh(key,shape,color,offset):
    m=MeshPart.meshFromShape(Shape=shape,LinearDeflection=.014,AngularDeflection=.105,Relative=False)
    vs,faces=m.Topology
    return [key,key,color,[[round(x,6) for x in p] for p in vs],faces,[0,0,offset]]

def verify_dimensions(name,solids,dims):
    def extent(q):
        b=q.optimalBoundingBox(False)
        return b.ZMin,b.ZMax,b.XLength
    def cylinder(q,r):
        assert any(isinstance(f.Surface,Part.Cylinder) and abs(f.Surface.Radius-r)<1e-5 for f in q.Faces),(name,r)
    if name in spec:
        cone,cup=solids[:2]
        l,h,_=extent(cone)
        u,w,D=extent(cup)
        cylinder(cone,dims['bore']/2);cylinder(cup,dims['od']/2)
        assert len(solids)==spec[name]['count']+3
        for actual,dim in [(h-l,'cone_width'),(w-u,'cup_width'),(h-u,'reference_width'),(D,'od')]:
            assert abs(actual-dims[dim])<1e-5,(actual,dim)
    else:
        for key in ('nominal_contact','land','flange'):cylinder(solids[0],dims[key]/2)
        l,h,D=extent(solids[0])
        assert len(solids)==3 and abs(h-l-8.5)<1e-5 and abs(D-58)<1e-5

def write_part(name,bodies,audit,row,ref):
    doc=App.newDocument('Wheel'+name)
    target=here/(name+'.step');native=here/(name+'.FCStd')
    items=[];display=[];cutaway=[];members=[]
    # Remove a quadrant for illustration only. No sectioning of the exported parts.
    mask=Part.makeBox(48,48,70,v(0,-48,-30))
    if name in spec:mask=polar(mask,180/spec[name]['count'])
    for key,q,col,dz in bodies:
        q=check(q)
        if key in ('Cone','Cup','Cage','Body','Roller01','Case','SpringEnvelope'):q.check(True)
        item=doc.addObject('Part::Feature',name+key)
        item.Shape=q;item.Label=name+' '+key
        for prop,val in [('CatalogRow',row),('Reference',ref),('Maturity','Unmeasured study'),('DisplayColor',col)]:
            item.addProperty('App::PropertyString',prop,'Open914');setattr(item,prop,val)
        items.append(item)
        members.append(dict(key=key,volume_mm3=round(q.Volume,6),size_mm=[round(x,5) for x in sizes(q)]))
        display.append(mesh(key,q,col,dz))
        t=q.cut(mask)
        if t.Solids:cutaway.append(mesh(key,t,col,0))
    doc.recompute()
    doc.saveAs(str(native))
    export_checked(target,items)
    App.closeDocument(doc.Name)
    doc=App.openDocument(str(native))
    actual=[check(doc.getObject(name+key).Shape) for key,*_ in bodies]
    for shape,(_,q,_,_) in zip(actual,bodies):assert abs(shape.Volume-q.Volume)<1e-4
    verify_dimensions(name,actual,audit['dimensions_mm'])
    remaining=list(Part.read(str(target)).Solids);imported=[]
    for q in actual:
        i=min(range(len(remaining)),key=lambda j:(remaining[j].CenterOfMass-q.CenterOfMass).Length+abs(remaining[j].Volume-q.Volume))
        imported.append(check(remaining.pop(i)))
    assert not remaining
    verify_dimensions(name,imported,audit['dimensions_mm'])
    App.closeDocument(doc.Name)
    for suffix,arr in [('',display),('-cut',cutaway)]:
        (build/('axle-'+name+suffix+'.json')).write_text(json.dumps(arr))
    audit.update(catalog_row=row,reference=ref,parts=members,step_and_native_checked=True)
    (here/(name+'.json')).write_text(json.dumps(audit,indent=2)+'\n')
    print(name,'verified',len(items),'solids',flush=True)

def sizes(q):
    b=q.optimalBoundingBox(False)
    return b.XLength,b.YLength,b.ZLength

if __name__=='__main__':
    for name in sys.argv[1:] or ['Inner','Outer','Seal38','Seal40']:
        print('Building',name,flush=True)
        items,audit,row,ref=bearing(name) if name in spec else seal(int(name[-2:]))
        write_part(name,items,audit,row,ref)

