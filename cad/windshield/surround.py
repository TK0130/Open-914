"""Inclined windshield surround. U runs up the windshield, N points out.
Sections are in the glazing plane of shape914. Dimensions in millimetres.
"""
from shape914 import *
from math import hypot
def mirror(p):return V(p.x,-p.y,p.z)
def clamp(t,a,b):return max(a,min(b,t))
def linearly(samples,w):return float(np.interp(w,*zip(*samples)))
def rail_y(u):return 761.45-.1645*u
def rail_z(u):return -33.5+.0165*u
def paint(u):return 4.7-4.1*math.exp(-((u-104)/75)**2)-2.7*max(0,(u-470)/210)**2
def half_stations():
    # Pairs of transverse guides. The inboard guide follows the existing
    # 689 mm aperture and formed pinch weld. The outer one fairs the wing
    # root into the inclined side channel and the crowned header.
    a=[]
    def add(u,y,x,w,n,deck,lip=0):
        a.append((u,y,x,w,n,deck,lip))
    for y in [0,105,210,310,400,475,540,587,615,632]:
        add(21.9+45*(y/637)**2,y,0,y*1.09,-2.8,-25,0)
    for row in [(66.8,643,0,704,-2.6,-25,0),(70,654,0,720,-2.5,-25,0),
                (76,663,2,731,-2.2,-25,0),(84,669,13,735,-1.9,-26,0),
                (94,673,34,736,-1.2,-29,0),(106,674.6,58,742,-.25,-31,0),
                (118,673.6,85,751,.4,-32,.35),(133,671.5,112,752.43,1.1,-31.65,.8)]:
        add(*row)
    for u in [146,169,200,260,335,410,485,555,605,639,659,676,687]:
        add(u,674.3-(u-108)*69.5/579,u,rail_y(u)+10,paint(u),rail_z(u),1)
    for row in [(697,603,700,656,1.6,-22,.95),(706,600,717,652,1.2,-22,.83),
                (714,595,731,644,.6,-22,.66),(721,587,742,631,.6,-22,.44),
                (726,577,749,616,.9,-22,.17),(729.5,565.5,753,596,1.3,-22,0)]:
        add(*row)
    for y in (544,509,460,399,330,252,168,84,0):
        add(749.15-20*(y/565.5)**2,y,764-11*(y/580)**2,y,8.4-7.2*(y/580)**2,-23,0)
    return a
def localrow(row):
    u,y,x,w,n,deck,lip=row
    width=hypot(x-u,w-y)
    across=V((x-u)/width,(w-y)/width,0)
    return V(u,y,0),across,width,n,deck,lip

def tube(rows,degree=3):
    # Periodic cubic control polygon around each section, clamped along
    # its length. A common parameterization keeps the crowns fair.
    surf=Part.BSplineSurface()
    n,m=len(rows[0]),len(rows)
    surf.buildFromPolesMultsKnots([list(col) for col in zip(*rows)],
        [1]*(n+1),[degree+1]+[1]*(m-degree-1)+[degree+1],list(range(n+1)),
        list(range(m-degree+1)),True,False,3,degree)
    return surf

def sweep(outer,inner=None):
    surfaces=[tube(outer)]
    if inner:surfaces.append(tube(inner))
    sides=[s.toShape() for s in surfaces]
    for i in (0,len(outer)-3):
        loops=[Part.Wire([s.vIso(i).toShape()]) for s in surfaces]
        sides.append(Part.makeFace(loops,'Part::FaceMakerBullseye'))
    q=Part.makeSolid(Part.makeShell(sides))
    if q.Volume<0:q.reverse()
    return q

def section(row,wall):
    a,v,b,n,z,r=localrow(row)
    # Inner support lip underneath the U04 web, rounded face, shallow
    # shoulder, outer folded return and a flat seat for the side channel.
    # Wall is a local offset of the control cage, not a laminate specification.
    h=wall
    shoulder=b*(.47+.03*r)
    def point(y,t):return a+v*y+Z*t
    pts=[(-5.9+h,-14.06-h),(-1,-14.06-h),(.72+h,-14.06-h),(.72+h,-11),
         (.72+h,n-4),(1.3+h,n-1-h),(3+h,n-h),
         (.31*b,n+.65*r-h),(shoulder,n+1.25*r-h),
         (.68*b,n+.5*r-h),(.80*b,n-2*r-h),
         (b-1.7-h,n-5.5*r-h),(b-h,n-10*r-2),
         (b-h,z+4),(b-h,z+1+h),(b-2-h,z+h),
         (b-(4+3*r),z+h),(b-(5+11*r),z+h),(b-(6+15*r),z+h),
         (b-(7+16*r),z+1+h),(.32*b,z+1.1+h),(1,z+.8+h),
         (-3,z+2+h),(-5.9+h,z+4+h),(-5.9+h,-17)]
    return [point(y,t) for y,t in pts]
def frame():
    rows=half_stations()
    # Join mirrored sections at the vehicle centre plane.
    # Work on one side so mirrored detail stays exact.
    q=sweep([section(r,0) for r in rows],[section(r,1.05) for r in rows])
    print('Half',q.Volume,q.isValid(),len(q.Solids),flush=True)
    # Pierce the inboard wall only. Access ports for the latch seats are
    # distinct from the paired trim screw holes at the back.
    holes=[]
    for y in (321,480):
        u=756.5-15*(y/580)**2
        for off in (-13,13):
            holes.append(cyl(u,y+off,-32,2.7,17))
        holes.append(slab(8,16,3.6,-32,17,u,y))
    for y in (101,199,262,405,540):
        holes.append(cyl(755-15*(y/580)**2,y,-32,2.1,16))
    for u in (179,321,467,612):
        holes.append(cyl(u,rail_y(u)-1,rail_z(u)-5,2,11))
    for u in (196,365,545):
        holes.append(cyl(u,rail_y(u)-26,rail_z(u)-5,2,13))
    holes.append(slab(38,12,5.7,-42,22,130,702))
    q=q.cut(Part.makeCompound(holes))
    print('Pierced',len(q.Faces),q.isValid(),flush=True)
    q=q.fuse(q.mirror(O,Y))
    return q

def store_part(k,q):
    s=verify(install(q),k)
    print(k,len(s.Faces),round(s.Volume,2),s.optimalBoundingBox(False),flush=True)
    s.exportBrep(str(build/('glass-'+k+'.brp')))
if __name__=='__main__':store_part('U03',frame())
