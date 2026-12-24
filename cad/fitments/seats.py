"""Moulded seat shell and matching trim. X aft, Z up, Y across, in mm."""
from common914 import *
from save import prepare
from math import sin,cos,radians
import numpy as np

# Successive transverse sections from the front roll through the lumbar bend to
# the head. Each section is (x,z,normal angle,width/2,seam y,centre pad depth,
# centre edge rise,bolster depth,shell lip rise). Rear and side returns are
# inferred from aligned scan slices. The driver scan is incomplete at the base.
stations=[]
scan=json.loads((folder/'scan.json').read_text())
X0,H,W=np.array(scan['base_x_top_halfwidth']).T
def bottom(x,tuft=0):
    t=x/435
    z=-41-43*t+10*t*t
    h=np.interp(x,X0,H)-z
    w=np.interp(x,X0,W)
    stations.append((x,z,0,w,scan['foam_middle_98pct'][1]/2-36*t,h,3+6*t,
                     31+48*t*t+10*t,16+40*t*t,tuft))
stations.extend([(3,-30,0,211,181,22,1,15,6,0),(5,-39,0,222,185,55,2,27,12,0)])
bottom(21);bottom(45);bottom(72)
for x in (111,163,215,267,319,371):
    for dx,groove in [(-16,0),(-4,0),(0,7),(4,0),(16,0)]:bottom(x+dx,groove)
bottom(411)
# Continuous turn at the hips. A normal in the XZ plane rotates from +Z to -X.
hip=len(stations)
stations.extend([(438,-75,6,235,152,53,6,96,62,6),
                 (466,-72,19,235,151,54,7,97,63,15),
                 (490,-56,40,234,151,50,8,103,67,6),
                 (503,-27,63,234,151,41,10,112,72,0),
                 (511,6,84,233,151,39,17,120,74,0)])
# The scan has a pronounced transverse hollow below the shoulder line.
Z0,F,W0=np.array(scan['back_z_front_halfwidth']).T
def back(z,tuft=0):
    xp=np.interp(z,[0,55,175,290,410,450,480],[510,521,561,603,649,662,658])
    dish=np.interp(z,[0,65,170,300,380,440],[15,22,27,17,4,-4])
    peak=np.interp(z,[0,55,160,290,370,450,480],[117,131,117,103,78,79,78])
    w=np.interp(z,Z0,W0) if z<375 else np.interp(z,[375,450,480],[207,199,181])
    front=np.interp(z,Z0,F)+dish*.63
    stations.append((xp,z,90,w,151+min(z/54,6),xp-front,dish,peak,peak*.57,tuft))
for z in [46,108,170,232,294,356,418]:
    for dz,groove in [(-16,0),(-4,0),(0,7),(4,0),(16,0)]:back(z+dz,groove)
back(452);back(468)
neck=len(stations)
stations.extend([(658,482,90,181,146,99,-5,74,42,3),
                 (657,490,90,164,134,98,-5,72,40,4),
                 (656,499,90,154,126,97,-3,80,40,0),
                 (654,524,90,144,116,91,0,85,38,0),
                 (652,568,90,129,103,82,1,77,35,0),
                 (650,599,90,124,99,76,0,72,32,0),
                 (654,612,90,121,96,77,0,73,32,0),
                 (675,621,90,118,94,96,0,90,39,0),
                 (675,663,90,113,89,91,0,86,38,0),
                 (672,680,90,110,85,77,0,68,29,0),
                 (670,692,90,106,83,58,-1,43,21,0),
                 (658,696,90,100,79,25,-1,20,9,0)])

def section(i,layer):
    x,z,deg,w,s,h,d,b,l,t=stations[i]
    n=V(-sin(radians(deg)),0,cos(radians(deg)))
    # Keep the tip of each flank moving forward through the bend. These
    # intermediate control points are independent of the centre insert.
    # Guide the raised rim around a tighter arc than the base of the tub.
    crest=[(334,3),(344,4),(354,6),(359,7),(363,8),(368,10),
           (374,12),(379,15),(383,18),(386,22),(388,26),(391,33)]
    rim=[(335,-30),(350,-29),(360,-28),(368,-27),(379,-25),(393,-23),
         (410,-19),(424,-13),(433,-6),(439,4),(442,16),(445,30)]
    fall=min(1,max(0,(neck+3-i)/4))
    # Tuple of transverse position, amount of rise and blend into sidewall.
    # Three close poles at the piping line make a narrow upholstered valley.
    xs=[0,s*.42,s*.74,s-12,s-4,s,s+3,s+(w-s)*.28,s+(w-s)*.61,w-3,w]
    trim=[h-t,h-t,h+.68*d-t,h+d-.68*t,h+d-1-.35*t,
          h+d-13*fall,h+d-4*fall,.48*(h+d)+.52*b,b+1,b-3,l+12]
    mould=[0,.02*l,.05*l,.08*l,.11*l,.145*l,.21*l,.32*l,.50*l,.72*l,l]
    # Centre dip from the aligned scan. Leave seam heights and the lateral
    # support unchanged. Taper to zero at the rolled nose and hip transition.
    if i<=hip:
        dip=np.interp(x,[3,30,82,145,280,330,390,429],[0,2,2.5,6.8,6.1,7.1,4.6,0])
    else:
        dip=np.interp(z,[25,90,175,235,310,375,440,485,535,600,633,667,696],
                      [0,0,1,4.5,3.8,2.4,1,0,3.2,3,0,3.5,0])
    trim[0]-=dip
    trim[1]-=.65*dip
    trim[2]-=.18*dip
    out=[]
    for j,(y,f,g) in enumerate(zip(xs,trim,mould)):
        r=j/10
        glass=V(x,y*(1-.008*r),z)+n*g
        outer=V(x,y,z)+n*f
        if 30<=i<42:
            u,v=crest[i-30]; xx,zz=rim[i-30]
            guide=V(xx,0,zz)-V(x,0,z)-n*l
            glass+=guide*(g/l)
            if j==10:
                outer=V(xx,w,zz)+12*(V(u,0,v)-V(xx,0,zz)).normalize()
            else:
                outer+=(V(u,0,v)-V(x,0,z)-n*b)*[0,0,0,0,0,0,.08,.56,.98,1][j]
        if layer=='outside':p=glass+Y*(3.2*r**4)-n*(4-3*r**4)
        elif layer=='inside':p=glass
        elif layer=='foam':p=outer+(glass-outer)*(1.35/(glass-outer).Length)
        else:p=outer
        out.append(p)
    return [V(p.x,-p.y,p.z) for p in out[:0:-1]]+out

def surface(layer):
    surf=Part.BSplineSurface()
    net=[section(i,layer) for i in range(len(stations))]
    def knots(n):return [4]+[1]*(n-4)+[4],list(range(n-2))
    u,ku=knots(len(net[0]));v,kv=knots(len(net))
    surf.buildFromPolesMultsKnots([list(col) for col in zip(*net)],u,v,ku,kv,False,False,3,3)
    return surf

def panel(a,b,bounds):
    a=a.copy();b=b.copy()
    a.segment(*bounds);b.segment(*bounds)
    sides=[a.toShape(),b.toShape()]
    for curve,limits in [('uIso',bounds[:2]),('vIso',bounds[2:])]:
        for t in limits:
            edges=[getattr(p,curve)(t).toShape() for p in (a,b)]
            sides.append(Part.makeRuledSurface(*edges))
    q=Part.makeSolid(Part.makeShell(sides))
    if q.Volume<0:q.reverse()
    return q

def cover(inner,foam,skin,rect):
    # Continue the cover around all four exposed foam edges. The inner and
    # outer faces of each return follow the same trim lines as the neighbouring
    # panel. No overlapping solids or boolean subtraction at the seams.
    a,b,c,d=rect
    u=lambda x: .05 if x in (0,18) else .21
    v=lambda x: .065 if x in (0,skin.bounds()[-1]) else .105
    i,j,k,l=a+u(a),b-u(b),c+v(c),d-v(d)
    inset=(i,j,k,l)
    pad=panel(inner,foam,inset)
    outside=panel(inner,skin,rect)
    # Remove each seating face and close the narrow return with four strips.
    # Identify that face by the known inner corner of the tensor patch.
    def top(q,r):
        def on_back(f):
            return sum(any((v.Point-inner.value(x,y)).Length<1e-5 for v in f.Vertexes)
                       for x in r[:2] for y in r[2:])==4
        picked=[f for f in q.Faces if not on_back(f)]
        assert len(picked)==5
        return picked
    faces=top(outside,rect)+top(pad,inset)
    for limits in [(a,i,c,d),(j,b,c,d),(i,j,c,k),(i,j,l,d)]:
        patch=inner.copy();patch.segment(*limits)
        faces.append(patch.toShape())
    shell=Part.makeCompound(faces)
    shell.sewShape()
    assert len(shell.Shells)==1 and shell.Shells[0].isClosed()
    q=Part.makeSolid(shell.Shells[0])
    if q.Volume<0:q.reverse()
    return pad,q

def parts():
    out={}
    outer,inner,foam,skin=map(surface,['outside','inside','foam','cover'])
    full=outer.bounds()
    shell=panel(outer,inner,full)
    for x in [61,390]:
        for y in [-83,83]:shell=shell.cut(cyl(x,y,-120,4.2,110))
    out['SeatShell']=(shell,'One-piece fiberglass seat shell','P350-23','#8a7861',[134,0,-100])
    # At cubic interior knot i-1 the cross section is centred on pole i.
    turn=hip;shoulder=neck
    for key,name,rect,offset in [
        ('Base','removable cushion',(4,14,0,turn),[0,0,160]),
        ('Back','back insert',(4,14,turn,shoulder),[-181,0,40]),
        ('WingA','right bolster',(14,18,0,shoulder),[0,163,0]),
        ('WingB','left bolster',(0,4,0,shoulder),[0,-163,0]),
        ('Head','headrest',(0,18,shoulder,full[3]),[0,0,155])]:
        row='P352-47' if key=='Base' else 'P350-23'
        pad,trim=cover(inner,foam,skin,rect)
        out['Seat'+key+'Foam']=(pad,'Foam for '+name,row,'#d2a76d',[a*.65 for a in offset])
        out['Seat'+key]=(trim,'Upholstery for '+name,row,
                         '#514a44' if key in ('Base','Back') else '#312e2c',[a*1.55 for a in offset])
    return out
if __name__=='__main__':
    out=parts()
    for k,(q,*_) in out.items():put(k,q)
    prepare('Bucket',out)
