"""Continuous cubic upholstery surfaces. Local X points aft, Z up, Y across."""
from common914 import *
import numpy as np
from save import prepare
data=json.loads((folder/'scan.json').read_text())
base=np.asarray(data['base_x_top_halfwidth'])
back=np.asarray(data['back_z_front_halfwidth'])
def interp(a,u,i=1):return float(np.interp(u,a[:,0],a[:,i]))
# Closed section around a padded panel. Denser control near the stitched edges.
section=[(0,1),(.66,1.02),(.89,1.04),(.98,1),(1,.87),(1,.48),(.997,.16),(.91,.02),(.72,0),(0,0)]
section+=[(-u,v) for u,v in section[-2:0:-1]]
def pad(rows):
    n=len(section);m=len(rows)
    surf=Part.BSplineSurface()
    surf.buildFromPolesMultsKnots([list(a) for a in zip(*rows)],[1]*(n+1),[4]+[1]*(m-4)+[4],
                                list(range(n+1)),list(range(m-2)),True,False,3,3)
    caps=[Part.Face(Part.Wire([surf.vIso(h).toShape()])) for h in (0,m-3)]
    q=Part.makeSolid(Part.makeShell([surf.toShape(),*caps]))
    if q.Volume<0:q.reverse()
    return verify(q,'upholstery')
def cushion():
    rows=[]
    w0=data['foam_middle_98pct'][1]/2
    def add(x,drop=0,taper=1):
        z=interp(base,x)-drop
        w=(w0-4-.081*x)*taper
        bottom=-32-.088*x
        rows.append([V(x,y*w,(z+bottom)/2+(f-.5)*(z-bottom)*taper) for y,f in section])
    add(2,10,.80);add(3,7,.95);add(12);add(52);add(94)
    for x in [124,175,225,275,325,375]:
        for d,r in [(-16,0),(-4,1),(0,8),(4,1),(16,0)]:add(x+d,r)
    add(424);add(439,2,.96);add(442,7,.84)
    return pad(rows)
def seatback():
    rows=[]
    def add(z,drop=0,taper=1):
        x=interp(back,z)+drop
        w=(146+.034*z)*taper
        rear=497+.305*z
        rows.append([V((x+rear)/2+(.5-f)*(rear-x)*taper,y*w,z) for y,f in section])
    add(-31,5,.84);add(-24,2,.99);add(0)
    for z in [40,100,160,220,280,340,400]:
        for d,r in [(-18,0),(-4,1),(0,9),(4,1),(18,0)]:add(z+d,r)
    add(461);add(484,3,.985);add(490,9,.84)
    return pad(rows)
def head():
    rows=[]
    for h,x,r,w in [(491,582,646,106),(493,560,654,136),(509,557,655,143),(544,564,655,136),
                    (600,571,655,123),(631,576,676,119),(672,586,675,113),(693,610,674,110),(696,628,657,101)]:
        rows.append([V(r-f*(r-x),y*w,h) for y,f in section])
    return pad(rows)
def bolster():
    rows=[]
    for x,lo,hi,inside,outside in [(12,-27,-16,199,221),(21,-34,12,192,231),(52,-38,22,189,236),
            (145,-52,6,179,234),(238,-68,5,174,233),(318,-76,12,165,234),(365,-79,23,161,234)]:
        rows.append([V(x,inside+(y+1)*(outside-inside)/2,lo+f*(hi-lo)) for y,f in section])
    for x,z,dx,dz in [(432,-75,-53,111),(482,-64,-86,118),(512,-33,-107,101)]:
        rows.append([V(x+dx*f,196+37*y,z+dz*f) for y,f in section])
    for h,front,rear,inside,outer in [(83,420,530,157,227),(145,439,555,157,224),(245,478,589,159,219),
           (345,520,622,162,210),(420,547,651,164,202),(467,562,659,165,195),
           (484,575,651,166,187),(489,605,633,170,181)]:
        rows.append([V(rear-f*(rear-front),inside+(y+1)*(outer-inside)/2,h) for y,f in section])
    return pad(rows)
def bucket():
    # Inferred return behind the scanned seat. Flexure and hardware omitted.
    p=[(20,-42),(282,-82),(450,-83),(497,-61),(536,25),(672,488),(672,491),
       (666,491),(666,489),(530,27),(492,-56),(449,-77),(283,-76),(20,-36)]
    q=profile([V(x,-147,z) for x,z in p],[0,55,58,55,130,0,0,0,0,125,51,51,49,0],294*Y)
    for x in (83,232,375):
        for y in (-116,116):q=q.cut(cyl(x,y,-115,9,125))
    for x in (61,390):
        for y in (-83,83):q=q.cut(cyl(x,y,-115,4.2,125))
    return q
def parts():
    a=bolster()
    return {'SeatBase':cushion(),'SeatBack':seatback(),'SeatHead':head(),'SeatWingA':a,'SeatWingB':a.mirror(O,Y),'SeatShell':bucket()}
if __name__=='__main__':
    q=parts()
    for k,s in q.items():put(k,s)
    names=['Pleated seat cushion','Pleated backrest insert','Headrest pad','Right side bolster','Left side bolster','Seat bucket']
    colors=['#635a50','#635a50','#403c39','#403c39','#403c39','#383736']
    offsets=[[0,0,150],[-163,0,20],[0,0,190],[0,140,0],[0,-140,0],[65,0,-68]]
    out={k:(s,n,'P352-47' if k=='SeatBase' else 'P350-23',c,d) for (k,s),n,c,d in zip(q.items(),names,colors,offsets)}
    prepare('Bucket',out)
