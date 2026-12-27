"""GA air filter. The listed replacement element sets scale for the lid plan."""
from front_comparison import *
from core import panel
from bench import save_study
from assembly import check_fit
from timing import align

body='P115-44'
filter_row='P115-60'
case='#373b3d'
tray='#44494c'
group='GA air cleaner'
origin=1558*X
clock=-10 # trial about the throttle axis, see induction_fit.py
def item(k,n,q,c,d,row=body):
    add('Box'+k,n,row,moved(spun(q,Z,clock),origin),c,App.Rotation(Z,clock).multVec(d),group)
def footprint(t,z,d):
    # Trace of the stamped lid, looking down with the throttle at the right.
    half=[(114-t,-320+t),(114-t,-106-t/2),(83-t,-77),(42-t,22-t),(20-t,38-t)]
    radii=[14-t,34-t,75+t,45-t,26-t]
    return profile([V(x,y,z) for x,y in half+[(-x,y) for x,y in half[::-1]]],radii+radii[::-1],d*Z)
def cover():
    outer=roll(footprint(0,570,33),8,2,603)
    inside=roll(footprint(1.3,571.3,30.4),6.7,2,601.7)
    # Broad rolled seat over the urethane rim, closed sheet under the neck.
    skin=outer.fuse(slab(233,233,14,570,3,0,-206))
    skin=skin.fuse(cyl(0,0,551,29.25,22))
    skin=skin.fuse(ring(30.35,25.5,553,2))
    cuts=[inside,cyl(0,0,545,26.6,34),slab(197,196,8,566,12,0,-206)]
    # The two forward nipples and one outboard nipple are visible in side views.
    for x,y,z,l in [(-78,-11,587,49),(-87,-62,587,40),(-132,-272,587,32)]:
        skin=skin.fuse(axle(x,y,z,7.45,l)).fuse(axle(x+2,y,z,8.05,2))
        cuts.append(axle(x-1,y,z,6.4,l+3))
    neck=trim(skin,cuts)
    # Rolled channels. Recessed underside leaves a thin wall at each bead.
    ribs=[]
    for i,w in enumerate([198,205,205,205,205,205,205,204,196,173,134,107,91]):
        y=-289+i*22
        a=roll(slab(w,10,4.9,602.6,3.9,0,y),3.6,2,606.5)
        b=roll(slab(w-2.6,7.4,3.6,599,6.2,0,y),2.4,2,605.2)
        ribs.append((a,b))
    return trim(joined(neck,[a for a,b in ribs]),[b for a,b in ribs])
def element():
    # 215 x 216 x 46 C 2290 replacement. Embossing and fold count estimated.
    seal=roll(slab(216,215,10,563,7,0,-206),1.1,2,570)
    seal=seal.fuse(slab(206,205,7,524,40,0,-206))
    seal=trim(seal,[slab(196,195,3,520,55,0,-206)])
    item('Seal','Cartridge surround',seal,'#bf6537',51*Z,filter_row)
    points=[V(-96,-302+i*192/88,526 if i%2==0 else 566) for i in range(89)]
    # Folded sheet as a single continuous solid, with a tiny land at each crest.
    section=[]
    for i,p in enumerate(points):
        if i in (0,88):section.append(p)
        else:section.extend([p-.11*Y,p+.11*Y])
    paper=prism([list(p) for p in section]+[list(p+1.1*Z) for p in section[::-1]],192*X)
    item('Paper','Pleated cartridge medium',paper,'#ddc38a',76*Z,filter_row)
def lower():
    def bowl(t):
        return loft([(190-2*t,192-2*t,20-t,498+t,0,-206),(214-2*t,213-2*t,12-t,523,0,-206),
                     (214-2*t,213-2*t,12-t,563+t,0,-206)])
    q=joined(bowl(0),[slab(232,231,13,560,3,0,-206)])
    # Aperture in the outer wall below the filter. No air-flow meter on D-Jet.
    q=q.fuse(bore(0,-362,524,22.5,72)).fuse(bore(0,-362,524,24,4))
    q=trim(q,[bowl(1.25),bore(0,-364,524,21,76)])
    return q
def make():
    item('Cover','Beaded upper air cleaner',cover(),case,132*Z)
    element()
    item('Pan','Lower filter tray and inlet',lower(),tray,-58*Z)
    hose=lathe([(29.55,528),(33.8,528),(34,530),(34,565),(33.8,568),(29.55,568)],.17)
    # The wider internal land clears the beaded upper tube.
    hose=hose.cut(cyl(0,0,552.8,30.5,2.4))
    item('Boot','40 mm throttle coupling',hose,rubber,-29*Z,'P116-43')
    for i,z in enumerate([535,561],1):
        band=ring(34.55,34,z-4,8).fuse(slab(17,5,2,z-3.8,7.6,0,35.2))
        band=band.cut(cyl(0,0,z-5,34,10))
        band=band.fuse(axle(-10,37,z,2.4,21)).fuse(axle(-13.4,37,z,3.5,3.6))
        band=band.cut(box(-14,36.46,z-5,2,1.08,10)).removeSplitter()
        item('Band'+str(i),'Coupling clamp '+str(i),band,turned,(28 if i==1 else 50)*Y)
    for s,h in [(-1,'F'),(1,'A')]:
        for y,n in [(-145,'I'),(-267,'O')]:
            q=strip([V(s*x,y-7,z) for x,z in [(107.55,540),(118,549),(123,568),(121,575),(115,577)]],14*Y,1.4,3.8)
            item('Clip'+h+n,'Lid spring '+h+n,q,turned,s*47*X)
if __name__=='__main__':
    make()
    save_study('AirBox',.07,check_fit)
