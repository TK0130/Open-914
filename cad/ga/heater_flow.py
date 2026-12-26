"""Trial paths for the two lower heater takeoffs. Keep the registered bar fixed."""
from front_comparison import *
from heat_guides import pitch,steel
from core import panel
from bench import save_study
from assembly import check_fit
from front_systems import run
stock=zipfile.ZipFile(dest/'HangerDrive.FCStd')
guide=zipfile.ZipFile(dest/'HeatGuides.FCStd')
old=data(dest/'heatguides.json')
fx,fy,fz=1301,170,114
tip_y=241
jx,jy=1383,232
mouth=144
def manifold(s,left_x=1383):
    # Cross sections normal to X. Rise over the carrier, keep the oil can
    # clear, and return to the inboard side of the exchanger end plate.
    sections=[(-23,170,92,89),(-20,170,92,91),(23,170,92,91),
       (35,192,92,100),(51,212,92,93),(63,222,91,82),
       (79,231,86,75),(90,234,84,72),(106,237,72,68),
       (126,240,55,57),(139,241,52,52),(151.5,241,52,52)]
    def form(t):
        rings=[spun(rect(w-2*t,42-2*t,9-t,fx+x,s*y,z),V(1,1,1),120)
               for x,y,z,w in sections]
        return Part.makeLoft(rings,True,True)
    cavity=form(1.1)
    skin=form(0)
    # Paired lap lands on the pressed halves.
    seams=[]
    for e in [-1,1]:
        wires=[]
        for x,y,z,w in sections:
            a=s*y+e*(w/2-.3)
            wires.append(Part.makePolygon([V(fx+x,a+e*u,z+d) for u,d in
                       [(0,-1),(3.1,-1),(3.1,1),(0,1),(0,-1)]]))
        seams.append(Part.makeLoft(wires,True,True))
    p=V(fx,s*fy,92)
    pad=slab(48,93,6,20,2)
    foot=slab(45,88,6,-22.2,2)
    stock=[panel(fx-24.1,s*fy,92,89,42,9,1.1),moved(pad,p),moved(foot,p)]
    tools=[cavity,moved(slab(30,57,3,-28,56),p)]
    for y in (-pitch/2,pitch/2):
        stock.append(moved(cyl(0,y,-21,6.3,3),p))
        tools.extend([moved(cyl(0,y,-26,3.35,52),p),
                      Part.makeCone(3,5.6,1.4,p+V(0,y,-19.4))])
    jx=left_x if s<0 else 1356
    neck=lathe([(27.65,79),(28.9,79),(28.9,mouth-7),(30,mouth-6),(30,mouth-4),
                (28.9,mouth-3),(28.9,mouth),(27.65,mouth)],.34)
    if s>0 or left_x<1360:
        # Short splayed foot closes the outboard edge on the rising seam.
        stock.append(cyl(jx,s*jy,89,29,28))
    stock.append(moved(neck,V(jx,s*jy,0)))
    tools.append(cyl(jx,s*jy,77,27.65,76))
    return trim(joined(skin,stock+seams),tools)

def casting():
    # Leave the fan's swept circle intact. Two hollow lower passages enter
    # the scroll at the inboard part of its arc.
    q=unpack(stock,'GAAirInlet')
    for s in (-1,1):
        p=V(fx,s*fy,fz)
        upper=305 if s<0 else 181
        port=slab(38,65,5,fz,upper-fz,fx,s*fy)
        port=port.cut(axle(1270,0,216,150,70))
        base=moved(slab(41,93,6,0,8),p)
        q=joined(q,[port,base])
        tools=[slab(30,57,3,fz-2,upper-fz+4,fx,s*fy)]
        tools.extend(cyl(fx,s*fy+i,fz-1,3.2,10) for i in (-35.5,35.5))
        q=trim(q,tools)
    return q

def jpoints(s):
    jx=1383 if s<0 else 1356
    a=V(1334,-341,346) if s<0 else V(1340,326,346)
    pts=[a,V(a.x,a.y,272),V(jx,s*jy,190),V(jx,s*jy,mouth-13)]
    if s>0:pts[1:2]=[V(1340,326,275),V(1356,326,232)]
    return pts
def jpipe(s):
    return run(jpoints(s),33,25.5,27.4)
def relief():
    from ga_exhaust import sweep
    q=unpack(stock,'GAAirOutlet')
    # Local scallop leaves a wall behind the RH J-pipe.
    outer=sweep(jpoints(1),32.6,33)
    inner=sweep(jpoints(1),29.4,33)
    bed=yz(1322,[(0,325),(282,328),(295,163),(221,162),(185,130),
                  (120,128),(0,173)],[7,21,19,24,18,12,8],41)
    bed=roll(bed,7,0,1363)
    return q.fuse(outer.common(bed)).cut(inner).removeSplitter()

def make():
    add('FlowReturn','Fan outlet with RH pipe relief','P104-47',relief(),mag,76*X,'Heater supply')
    add('FlowHousing','Fan inlet casting with lower passages','P104-47',casting(),mag,-96*X,'Heater supply')
    for s,h in [(-1,'L'),(1,'R')]:
        def item(k,label,row,q,c,d):
            add('Flow'+k+h,label+' '+h,row,q,c,d,'Air path '+h)
        q=manifold(s)
        item('Branch','S branch over engine carrier','P169-14' if s<0 else 'P169-15',q,steel,-55*Z)
        for key in ('Lid','Seal','Screw1','Screw2'):
            k='Guide'+key+h
            name,row,color,ofs,_=old[k]
            item(key,name[:-2],row,moved(unpack(guide,k),V(fx,s*(fy-83),92)),
                 color,V(0,0,ofs[2]-65))
        entry=unpack(stock,'HXFront'+h).cut(panel(1451,s*tip_y,52,49.8,39.8,7.9,5))
        item('Plate','Exchanger end plate with supply window','P167-20' if s<0 else 'P167-30',entry,iron,68*X)
        item('Pipe','Lowered J-pipe with socket engagement','P168-54' if s<0 else 'P168-63',
             jpipe(s),gun,105*Z)

obsolete={'GAAirInlet','GAAirOutlet'}|{k+h for k in ['HXFront','AuxPipe'] for h in 'LR'}
if __name__=='__main__':
    make()
    save_study('HeaterFlow',.07,check_fit)
