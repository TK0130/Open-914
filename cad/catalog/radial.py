"""Service seal section studies. See README for the Dichta A/AS profile source."""
from body_tools import v,Part,Z
from build_parts import turn
from math import pi

def make_seal(d):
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
