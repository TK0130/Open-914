"""Service seal section studies. See README for the Dichta A/AS profile source."""
from body_tools import v,Part,Z
from build_parts import turn
from math import pi

def low_section(d):
    # Scale the INA figure 2 section over the 3 x 3 envelope. The open side
    # faces positive Z. Four relieved grooves leave five continuous OD lands.
    assert (d['bore'],d['outside'],d['height'])==(12,18,3)
    insert=turn([(.53,7.09),(.53,8.56),(2.84,8.56),(2.84,8.23),(.86,8.23),(.86,7.09)],
                {1:.50,4:.17})
    outline=[(0,6.69),(0,8.78),(.35,9)]
    radii={0:.15,1:.04,2:.03}
    for i in range(4):
        z=.69+.49*i
        j=len(outline)
        outline.extend([(z-.19,9),(z-.075,8.86),(z+.075,8.86),(z+.19,9)])
        radii.update({j:.055,j+1:.105,j+2:.105,j+3:.055})
    j=len(outline)
    outline.extend([(2.4,9),(3,8.68),(3,8.27),(2.86,8.13),(1.36,8.02),
                    (1.36,7.28),(2.63,6.29),(2.32,6),(.98,6.69)])
    radii.update({j:.045,j+1:.04,j+2:.04,j+4:.30,j+5:.2,j+6:.02,j+8:.21})
    rubber=turn(outline,radii).cut(insert)
    return [('Lip',rubber,'#376357',None),('Insert',insert,'#a7b5c1',None)],dict(
        insertStock=.33,grooves=4,lipStation=2.32)

def low_check(parts,d):
    assert set(parts)=={'Lip','Insert'}
    lip,insert=parts['Lip'],parts['Insert']
    bb=lip.optimalBoundingBox(False)
    origin=v(bb.Center.x,bb.Center.y,bb.ZMin)
    mandrel=Part.makeCylinder(d['bore']/2,5,origin-Z)
    housing=Part.makeCylinder(d['outside']/2,5,origin-Z)
    assert abs(bb.ZLength-3)<1.e-5 and abs(bb.XLength-18)<1.e-5
    lands=[f for f in lip.Faces if isinstance(f.Surface,Part.Cylinder) and abs(f.Surface.Radius-9)<1.e-6]
    assert len(lands)==5
    tests=[]
    for x,y in [(lip,insert),(lip,mandrel),(insert,mandrel)]:
        tests.append([x.distToShape(y)[0],sum(abs(s.Volume) for s in x.common(y).Solids)])
    assert max(q[1] for q in tests)<1.e-6 and max(v[0] for v in tests[:2])<1.e-5
    assert abs(tests[2][0]-1.09)<1.e-5 and not lip.cut(housing).Solids
    return dict(lands=len(lands),pairs=tests)

def make_seal(d):
    if d['profile']=='G':return low_section(d)
    a=d['bore']/2
    w=d['outside']/2-a
    h=d['height']
    unit=min(w,h)
    # Air face z=0, oil face z=h. Projected ratios from the A and AS
    # section figures. Scale the two axes independently to the PET envelope.
    def lathe(points,rs):
        return turn([(h*z,a+w*r) for z,r in points],{i:unit*f for i,f in rs.items()})
    case=lathe([(.085,.27),(.085,.92),(.87,.92),(.87,.824),(.179,.824),(.179,.27)],
               {1:.153,4:.053,0:.008,2:.008,3:.008,5:.008})
    outline=[(0,.898),(.125,1),(.875,1),(1,.898),(1,.797),
             (.231,.776),(.231,.405),(.294,.398),(.294,.251),
             (.78,.251),(.80,.309),(.878,.309),(.878,.097),(.76,0)]
    blends={5:.037,6:.019,7:.031,8:.038,10:.02,11:.037,12:.014}
    if d['profile']=='AS':
        outline.extend([(.333,.14),(.275,.14),(.073,.014),(0,.074),(.145,.186),(0,.186)])
        blends.update({15:.044,18:.023})
    else:
        outline.extend([(.475,.123),(0,.143)])
        blends.update({14:.014,15:.036})
    rubber=lathe(outline,blends).cut(case)
    # A round envelope represents the outside of the coiled garter spring.
    # Model a matching seat with a shared contact surface, no running gap.
    sr=.094*unit
    spring=Part.makeTorus(a+.251*w,sr,.665*h*Z,Z)
    rubber=rubber.cut(spring)
    color='#914838' if d['application'].startswith('Crank') else '#3e494f'
    return [('Lip',rubber,color,None),('Insert',case,'#a7b5c1',None),
            ('Spring',spring,'#d7dfe6',None)],dict(springOD=2*sr,springPitchDiameter=2*(a+.251*w),
                insertRadialStock=.096*w,insertFaceStock=.094*h)

def audit_seal(parts,d):
    if d['profile']=='G':return low_check(parts,d)
    lip,insert,spring=[parts[k] for k in ('Lip','Insert','Spring')]
    bb=lip.optimalBoundingBox(False)
    center=v(bb.Center.x,bb.Center.y,bb.ZMin)
    a=d['bore']/2
    w=d['outside']/2-a
    h=d['height']
    for i,j in [(bb.XLength,d['outside']),(bb.YLength,d['outside']),(bb.ZLength,h)]:
        assert abs(i-j)<1.e-5
    mandrel=Part.makeCylinder(a,h+2,center-Z)
    values=[]
    for x,y in [(lip,insert),(lip,spring),(lip,mandrel),(insert,mandrel),(spring,mandrel),(insert,spring)]:
        values.append([x.distToShape(y)[0],x.common(y).Volume])
    assert max(abs(q[1]) for q in values)<1.e-5,values
    assert max(q[0] for q in values[:3])<1.e-5 and min(q[0] for q in values[3:])>.1
    assert abs(spring.Volume-2*pi**2*(a+.251*w)*(.094*min(w,h))**2)<.0001
    dust=lip.isInside(center+v(a+.05*w,0,.07*h),1.e-6,False)
    assert dust==(d['profile']=='AS')
    return dict(pairs=values,dust=dust)
