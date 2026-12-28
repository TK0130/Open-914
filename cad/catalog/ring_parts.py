"""Bore-constrained piston ring studies. Positive Z points toward the crown."""
from body_tools import Part,v,X,Y,Z
from math import pi,sin,cos,tan,sqrt,asin
from build_parts import turn

def open_ends(q,d):
    g=d['gap']
    if d['location']=='Oil':
        # Radial joint faces intersect the toroidal seat in exact circles.
        r=d['outside']
        y=r*tan(asin(g/r))
        pts=[v(0,0,-1),v(r,-y,-1),v(r,y,-1)]
        return q.cut(Part.Face(Part.makePolygon(pts+[pts[0]])).extrude((d['height']+2)*Z))
    return q.cut(Part.makeBox(d['outside'],g,d['height']+2,v(0,-g/2,-1)))

def compression(d):
    r,h=d['outside']/2,d['height']
    a=r-d['wall']
    alpha=tan(d['taperMinutes']*pi/10800)
    # Lower edge is the nominal contact circle. Top inside bevel or rebate.
    f=d['form']
    section=[(0,a)]
    if f=='026':
        section.extend([(0,r-.54),(.46,r-.54),(.46,r)])
    else:section.append((0,r))
    section.append((h,r-alpha*(h-section[-1][0])))
    if f=='005 IF':section.extend([(h,a+.55),(h-.55,a)])
    elif f=='005 IW':section.extend([(h,a+.62),(h-.4,a+.62),(h-.4,a)])
    else:section.append((h,a))
    q=open_ends(turn(section),d)
    return q,"%s ring %g x %g %s"%(d['location'],2*r,h,f),'#67727a'

def radial_slot(d):
    # Fan-shaped oil drains. Radial ends keep the spring seat circular.
    # 8.6 mm arc at the middle of the web, .97 mm axial opening.
    z=d['height']/2
    r=d['outside']/2
    t=4.3/(r-1.25)
    pts=[v(0,0,z-.485),v(r+2,(r+2)*tan(t),z-.485),v(r+2,-(r+2)*tan(t),z-.485)]
    return Part.Face(Part.makePolygon(pts+[pts[0]])).extrude(.97*Z)

def spring_scraper(d):
    h,r=d['height'],d['outside']/2
    a=r-d['wall']
    z,w=h/2,d['springRadius']
    # Two rails, a machined drain band and a concave seat for the spring.
    if d['form']=='231':
        section=[(0,a+w-.29),(0,r-.47),(.47,r),(1.07,r),(1.07,r-.99),
                 (h-1.07,r-.99),(h-1.07,r),(h-.47,r),(h,r-.47),(h,a+w-.29)]
    else:
        section=[(0,a+w-.29),(0,r),(1.12,r),(1.68,r-.99),(h-1.68,r-.99),
                 (h-1.12,r),(h,r),(h,a+w-.29)]
    q=turn(section,{3 if d['form']=='236' else 4:.09,4 if d['form']=='236' else 5:.09})
    groove=Part.makeTorus(a+w,w,z*Z)
    q=open_ends(q.cut(groove),d)
    tools=[]
    for i in range(d['slots']):
        cut=radial_slot(d)
        cut.rotate(v(),Z,(i+.5)*360/d['slots'])
        tools.append(cut)
    q=q.cut(Part.makeCompound(tools))
    # Spring envelope, cut opposite the scraper joint.
    spring=open_ends(groove,d)
    spring.rotate(v(),Z,180)
    return [('Scraper',q,'#64727d',None),('Spring',spring,'#c8b699',None)]

def steel_rails(d):
    h,r=d['height'],d['outside']/2
    l,w=d['rail'],d['strip']
    a=r-d['wall']
    # Flat crowns and inclined webs approximate a formed VF spacer.
    # Cross-sections stay radial. The rail gaps are staggered from the butt.
    profiles=[]
    throat=.5*d['gap']/(a+.2)
    n=d['waves']
    def add(f,z):
        t=throat+(2*pi-2*throat)*f/n
        pts=[v(rad*cos(t),rad*sin(t),y) for rad,y in
             [(a+.17,z),(r-.64,z),(r-.64,z+w),(a+.17,z+w)]]
        profiles.append(Part.makePolygon(pts+[pts[0]]))
    for i in range(n):
        for k,z in [(0,l),(.22,l),(.39,h-l-w),(.72,h-l-w),(.89,l)]:
            add(i+k,z)
    add(n,l)
    spacer=Part.makeLoft(profiles,True,True)
    base=open_ends(turn([(0,a),(0,r),(l,r),(l,a)],{1:.06,2:.06}),d)
    rails=[]
    for label,t,z in [('LowerRail',120,0),('UpperRail',240,h-l)]:
        q=base.copy()
        q.rotate(v(),Z,t)
        q.translate(z*Z)
        rails.append((label,q,'#adb9c3',None))
    return [rails[0],('Spacer',spacer,'#ad9060',None),rails[1]]

def oil_ring(d):
    return steel_rails(d) if d['form']=='712' else spring_scraper(d)

def check_gap(q,d):
    box=q.optimalBoundingBox(False)
    a=d['outside']/2
    # The parallel joint is centered on +X. Measure planar faces on the STEP copy.
    faces=[f for f in q.Faces if isinstance(f.Surface,Part.Plane) and abs(f.Surface.Axis.y)>.999999]
    ys=sorted(f.CenterOfMass.y for f in faces)
    assert len(ys)==2 and abs(ys[1]-ys[0]-d['gap'])<1.e-5
    assert abs(box.YLength-2*a)<1.e-5 and abs(box.ZLength-d['height'])<1.e-5
    return round(ys[1]-ys[0],6)

def check_compression(q,d):
    cones=[f.Surface for f in q.Faces if isinstance(f.Surface,Part.Cone)]
    assert any(abs(abs(c.SemiAngle)-d['taperMinutes']*pi/10800)<1.e-5 for c in cones)
    return check_gap(q,d)

def assembly(d):
    if 'pieces' not in d:
        return oil_ring(d),'Oil control %g x %g type %s'%(d['outside'],d['height'],d['form'])
    assert d['count']==4
    originals=[]
    for i,profile in enumerate(d['pieces'][:2]):
        q,_,col=compression(profile)
        q.translate(d['levels'][i]*Z)
        originals.append((profile['location'],q,col,None))
    originals.extend(oil_ring(d['pieces'][2]))
    result=[]
    for i in range(d['count']):
        for role,s,col,_ in originals:
            q=s.copy()
            q.translate(d['standPitch']*v(i%2,i//2,0))
            result.append((role+str(i+1),q,col,None))
    return result,'93 mm ring set for four pistons'

def check_oil(shapes,d):
    h,r=d['height'],d['outside']/2
    bb=Part.makeCompound(list(shapes.values())).optimalBoundingBox(False)
    assert abs(bb.YLength-2*r)<1.e-5 and abs(bb.ZLength-h)<1.e-5
    if 'waves' in d:
        lo,exp,hi=[shapes[k] for k in ('LowerRail','Spacer','UpperRail')]
        eb=exp.optimalBoundingBox(False)
        # Only horizontal faces bridge the rails. Check matching contact
        # levels and no crossing anywhere in the entire axial ranges.
        levels=[eb.ZMin-lo.optimalBoundingBox(False).ZMax,hi.optimalBoundingBox(False).ZMin-eb.ZMax]
        assert all(abs(t)<1.e-5 for t in levels)
        return dict(waves=d['waves'],railContacts=levels)
    q,coil=shapes['Scraper'],shapes['Spring']
    ends=[f for f in q.Faces if isinstance(f.Surface,Part.Plane) and abs(f.Surface.Axis.y)>.9999
          and f.CenterOfMass.x>bb.XMin+1.8*r]
    assert len(ends)==2
    gap=2*r*abs(ends[0].Surface.Axis.x)
    assert abs(gap-d['gap'])<.00001
    # Mid-height alternate probes check both drains and bridges after exchange.
    base=v(bb.XMin+r,bb.Center.y,bb.Center.z)
    for i in range(1,2*d['slots']):
        t=i*pi/d['slots']
        assert q.isInside(base+(r-1.27)*v(cos(t),sin(t),0),1.e-6,False)==(i%2==0)
    overlap=q.common(coil).Volume
    seat=q.distToShape(coil)[0]
    assert abs(overlap)<1.e-5 and seat<1.e-5
    return dict(slots=d['slots'],gap=gap,coilOverlap=overlap,coilGap=seat)

def audit(parts,d):
    if 'pieces' not in d:return check_oil(parts,d)
    report=[]
    for i in range(d['count']):
        pack={k[:-1]:q for k,q in parts.items() if k.endswith(str(i+1))}
        group=check_oil({k:q for k,q in pack.items() if k not in ('Top','Second')},d['pieces'][2])
        for spec in d['pieces'][:2]:
            group[spec['location']]=check_compression(pack[spec['location']],spec)
        assert [round(pack[k].optimalBoundingBox(False).ZMin,4) for k in ('Top','Second','LowerRail')]==d['levels']
        report.append(group)
    return report
