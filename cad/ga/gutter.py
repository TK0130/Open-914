"""Front luggage seal bed in BodyFit coordinates. PET 803-00 items 6 and 7."""
from assembly import check_fit
from bench import *
from stations_fit import dx_f,dx_d,blend

# Signed section coordinate increases towards the weather side.
# Turn the channel down at the inner edge to represent a welding land.
channel=[(-10,-10),(-10,10),(-8.8,10),(-8.8,0),(8.8,0),(8.8,13),
         (14,13),(14,11.8),(10,11.8),(10,-1.2),(-8.8,-1.2),(-8.8,-10)]
bend={1:.48,2:.48,3:2.5,4:2.5,5:2.1,8:.9,9:3.7,10:1.1}
# PET inset and replacement kit. Foot, shoulder and deflectable blade.
lip=[(-7,.35),(7,.35),(7,5.5),(6.3,8),(5,10),(2.6,11.6),
     (-4.4,17),(-5.2,16),(-.5,10.1),(1,7.8),(-7,7.8)]
edge={0:1.1,1:1.1,2:1.8,3:3,4:3,5:3,6:.55,7:.55,8:3,9:.85,10:.8}
def wire(points,r,fn,scale=1):
    return outline([fn(d,h) for d,h in points],[scale*r.get(i,0) for i in range(len(points))])
def skin(x,y):
    # Invert the longitudinal skin remap without flattening the double crown.
    a,b=-1240.,-120.
    for i in range(32):
        u=(a+b)/2
        if u+dx_f+(dx_d-dx_f)*blend(u,-962,-140)<x:a=u
        else:b=u
    return 638-3550+math.sqrt((3550+13*(1-(y/680)**2))**2-(u-100)**2)
def form(ws):
    return Part.makeLoft(ws,True,False,False,3)
def run(index,metal):
    # Tangents and bisectors in plan. Adjacent pieces meet on a mitre.
    # The 0.08 mm end relief keeps coincident faces out of the STEP model.
    x=-1215+dx_f+13
    b=-962+dx_f+13
    path=[(x,-375,-1,-1),(x,375,-1,1),(b,375,-1,1),(b,667,-1,1),(-255,667,0,1)]
    # Return alongside the bucket points away from the centreline. At
    # the inside elbow its weather side is forward of the transverse run.
    a,b=path[index:index+2]
    length=math.hypot(b[0]-a[0],b[1]-a[1])
    def station(t):
        m,n,u,v=[p+(q-p)*t for p,q in zip(a,b)]
        if index==0:m-=9*(1-(n/375)**2)
        def point(d,h):
            xx,yy=m+d*u,n+d*v
            return V(xx,yy,skin(xx,yy)-20+h)
        return wire(channel,bend,point) if metal else wire(lip,edge,point)
    return form([station(t) for t in np.linspace(.08/length,1-.08/length,[9,6,6,18][index])])

def rear_strip():
    # Existing scuttle pressing dictates the aft cross-section (scuttle914.wing).
    table=[(0,0),(120,0),(249,0),(278,-.1),(348,-1.25),(425,-3.35),
           (510,-6.4),(575,-9),(620,-11.1),(649,-12.2),(674,-13.1)]
    a=math.atan(.132)
    def section(y,z):
        def point(d,h):
            u,w=-6.65+d*.80,-16.25+h*.83+z
            return V(-136+dx_d+u*cos(a)-w*sin(a),y,642.8+u*sin(a)+w*cos(a))
        return wire(lip,edge,point,.78)
    return form([section(-y,z) for y,z in table[:0:-1]]+[section(y,z) for y,z in table])

def divider():
    # Curved pinch-weld grip and flexible fin. Survey both tower wraps.
    p=[(-4,-10),(-4,2),(-1,6),(3,13),(4.4,12.4),(2,5),(4,2),
       (4,-10),(1.3,-10),(1.3,-6),(2,-4),(1.3,-2),(1.3,0),
       (-1.3,0),(-1.3,-2),(-2,-4),(-1.3,-6),(-1.3,-10)]
    r={0:.6,1:2,2:3,3:.65,4:.65,5:1.7,6:2,7:.6,8:.4,12:.5,13:.5,17:.4}
    trace=[(0,-480,549),(160,-480,549),(310,-480,549),(385,-480,549),(415,-480,549),(436,-480,549),
           (449,-480,549),(461,-484,547),(482,-500,542),(514,-519,536),(548,-526,534),
           (581,-520,534),(610,-502,538),(633,-476,544),(650,-444,552),(656,-427,556)]
    # Use the guide as a cubic control polygon. An interpolating loft
    # through these unevenly spaced stations can fold back at the towers.
    poles=[V(x,y,z) for y,x,z in [(-y,x,z) for y,x,z in trace[:0:-1]]+trace]
    knots=[0]
    for a,b in zip(poles,poles[1:]):knots.append(knots[-1]+(b-a).Length)
    def section(base):
        return wire(p,r,lambda d,h:base+V(d+.206*min(h,0),0,h))
    faces=[Part.Face(section(pt)) for pt in (poles[0],poles[-1])]
    # Extrude each rational arc unchanged along the same non-rational
    # spine. End closure and all shared control points are exact.
    for e in section(O).Edges:
        curve=e.toNurbs().Edges[0].Curve
        surf=Part.BSplineSurface()
        grid=[[a+b for b in poles] for a in curve.getPoles()]
        weights=[[w]*len(poles) for w in curve.getWeights()]
        surf.buildFromPolesMultsKnots(grid,curve.getMultiplicities(),
            [4]+[1]*(len(poles)-4)+[4],curve.getKnots(),[0]+knots[2:-2]+knots[-1:],
            False,False,curve.Degree,3,weights)
        faces.append(surf.toShape())
    q=Part.makeSolid(Part.makeShell(faces))
    if q.Volume<0:q.reverse()
    return q
def populate():
    ids=[('Nose','Front apron','P297-07'),('Bucket','Headlamp recess','P297-27'),
         ('Step','Headlamp rear ledge','P297-27'),('Side','Wheelhouse','P297-06')]
    for i,(key,title,row) in enumerate(ids):
        for metal in [True,False]:
            q=run(i,metal)
            for s in ([''] if not i else ['R','L']):
                n=row if s!='L' else {'P297-27':'P297-24','P297-06':'P297-05'}[row]
                a=q if s!='L' else q.mirror(O,Y)
                if metal:
                    add('Trough'+key+s,(title+' channel '+s).strip(),n,a,'#bc4634',-45*Z,'Front rain gutter')
                else:
                    add('Seal'+key+s,(title+' seal run '+s).strip(),'P314-10',a,'#292d32',75*Z,'Front lid seal')
    add('SealCowl','Scuttle run of front sealing frame','P314-10',rear_strip(),'#292d32',75*Z,'Front lid seal')
    add('TankDivider','Front luggage compartment bulkhead seal','P314-14',divider(),'#404448',50*Z,'Front bulkhead seal')
if __name__=='__main__':
    populate()
    save_study('Gutter',.06,check_fit)
