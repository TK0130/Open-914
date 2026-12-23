"""Curved shut lines for the luggage lids, eyebrow pair, cowl and engine deck."""
from flank import *

def topnet(name,rows):
    grid=np.array(rows)
    p=Panel(name)
    # Both coordinates increase along +X and +Y, so the outward normal is +Z.
    p.add(grid,tag='outer')
    return p.make()

def bonnet(u,v):
    # Front edge bows forward 120 mm. Cowl edge has a smaller, independent sweep.
    side=-1098+1032*u
    w,z=edge(side)
    t=1-v*v
    shift=(120*(1-u)+84*u)*t
    x=side-shift
    crown=7+12*sin(pi*.92*u)
    return [x,(w-4)*v,z+crown*t]
def hood():
    raw=topnet('E05',[[bonnet(u,v) for v in np.linspace(-1,1,19)] for u in np.linspace(0,1,26)])
    q=raw
    for sign in [-1,1]:
        q=q.cut(box(-1250,415 if sign==1 else -745,300,341,330,280))
    store_panel('E05',q)
    # The fixed eyebrow follows the front edge and the curved leading edge of the cover.
    # Both are trimmed from the same double-curvature parent.
    def leading(y):
        t=(y-419)/254
        return -1218+120*(y/665)**2+12+49*(2*t-1)**2
    def tool(delta):
        pts=[V(leading(y)+delta,y,280) for y in np.linspace(398,693,26)]
        arc=Part.BSplineCurve();arc.interpolate(pts)
        last=V(-1270,693,280);first=V(-1270,398,280)
        return Part.Face(Part.Wire([arc.toShape(),Part.makeLine(pts[-1],last),Part.makeLine(last,first),Part.makeLine(first,pts[0])])).extrude(315*Z)
    cut=raw.common(box(-1270,419,280,357,290,315))
    store_panel('E07R',cut.cut(tool(2)))
    store_panel('BrowR',cut.common(tool(-2)))
def tail(u,v):
    side=1872+678*u
    w,z=edge(side)
    # The quarter crest falls into the rear lamp eyebrow. Keep a shallow transverse crown
    # until the aft edge, where the skirt turns down above the rear lamps.
    t=1-v*v
    return [side+115*u**2*t,v*(w-4),z+(17-15*u**5)*t]
def aft():
    store_panel('E08',topnet('E08',[[tail(u,v) for v in np.linspace(-1,1,17)] for u in
                                      np.r_[np.linspace(0,.8,15),.845,.883,.917,.946,.969,.987,1]]))
    # The center lattice and the small fixed side screens are separate from these skins.
    def hatch(x,y):
        w,z=edge(x)
        return [x,y,z+17*(1-(y/(w-4))**2)]
    store_panel('B13',topnet('B13',[[hatch(x,y) for y in np.linspace(-570,570,13)] for x in np.linspace(1370,1650,12)]))
    raw=topnet('B16R',[[hatch(x,y) for y in np.linspace(575,edge(x)[0]-4,8)] for x in np.linspace(1370,1868,23)])
    cut=slab(196,96,8,520,180,1757,636)
    store_panel('B16R',raw.cut(cut))
def scuttle():
    def point(u,v):
        x0,y0,z0=bonnet(1,v)
        w=lipwidth(-62+147*u)-5
        return [x0+4+u*(185-38*v*v),v*w,z0+u*(7-5*v*v)+1.3*sin(u*pi)]
    q=topnet('U01',[[point(u,v) for v in np.linspace(-1,1,25)] for u in np.linspace(0,1,9)])
    for i in range(16):
        y=(i-7.5)*19
        q=q.cut(slab(94,10.4,5.1,580,100,-57+y*y*.00013,y))
    for k in [-1,1]:
        q=q.cut(cyl(-38,k*182,580,11.6,100)).cut(cyl(-42,333*k,580,4.4,100))
    store_panel('U01',q)
if __name__=='__main__':
    hood();aft();scuttle()
