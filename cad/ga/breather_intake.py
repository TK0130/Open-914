"""Fan-end breather trial. Retain the four inlet axes and 45 mm throttle seat."""
from front_comparison import *
from core import panel
from bench import save_study
from assembly import check_fit
from forms import unit
from induction import runner_r,bore_r,zport
from front_systems import run,path,length_fit
from air_box import clock
from breather_pad import land

air='GA plenum trial'
reg='GA forward idle air'
lines='GA linked breather'
lengths={}
def skin(t,z,h,revised=False):
    # Two diagonal shoulders between the offset runner pairs, traced in plan.
    corners=[(-94,-11),(-35,-71),(94,-71),(94,21),(42,71),(-94,71)]
    if revised:corners=[(-94,-71),(52,-71),(94,-41),(94,71),(-48,71),(-94,34)]
    v=[V(x,y,z) for x,y in corners]
    pts=[]
    for i,p in enumerate(v):
        u,w=unit(v[i-1]-p),unit(v[(i+1)%len(v)]-p)
        # Projection of the bisector sum onto either edge normal is sin(theta).
        pts.append(p+t*(u+w)/u.cross(w).Length)
    return profile(pts,19-t,h*Z)
def box_skin(t,revised=False):
    q=skin(t,380+t,90-2*t,revised)
    for z in (380+t,470-t):q=roll(q,15-t,2,z)
    return q

def distributor(bank_x=-20):
    revised=bank_x>0
    # The upper and lower swages share a rolled peripheral flange.
    wall=1.35
    seam=skin(-3.5,423,3,revised)
    for z in [423,426]:seam=roll(seam,.9,2,z)
    q=joined(box_skin(0,revised),[seam,slab(72,94,12,464,9)])
    tools=[box_skin(wall,revised),cyl(0,0,460,23,20)]
    for y in [-38,38]:tools.append(cyl(0,y,458,4.25,24))
    for s in [-1,1]:
        for t in [-1,1]:
            x=s*(bank_x+40*t)
            q=q.fuse(Part.makeCylinder(runner_r,51,V(x,s*52,zport),s*Y))
            tools.append(Part.makeCylinder(bore_r,60,V(x,s*48,zport),s*Y))
    # Pressed raised lands along the slanting shoulders. Repeat the
    # corresponding inner impression to retain shell thickness.
    ribs=[(-52,33,39),(55,-34,36)] if revised else [(-49,-33,-44),(54,32,-44)]
    for x,y,a in ribs:
        def rib(t):
            m=slab(49-2*t,9-2*t,4.4-t,464,9-t)
            return moved(spun(roll(m,3.4-t,2,473-t),Z,a),V(x,y,0))
        q=q.fuse(rib(0))
        tools.append(rib(wall))
    q=moved(trim(q,tools),1558*X)
    q=joined(q,[panel(1650,-12,425,59,29,11,7),axle(1446,40,438,6.5,40 if revised else 22),
        axle(1447,40,438,7,2),cyl(1487,-5,466,6.5,26),cyl(1487,-5,488,7,2)])
    tools=[axle(1646,-12,425,8.6,15),axle(1442,40,438,5.2,55 if revised else 32),cyl(1487,-5,462,5.25,34)]
    tools.extend(axle(1647,y,425,3.25,15) for y in [-33,9])
    for x,y,r in [(1496,40,4),(1516,46,5),(1631,22,2.5)]:
        q=q.fuse(cyl(x,y,467,r,23))
        tools.append(cyl(x,y,460,r-1,32))
    add('GABreatheBox','Staggered air distributor with PCV and bypass ports','P126-19',
        trim(q,tools),'#424748',-68*Z,air)

def fit(k,label,row,pts,r,inside,outside,bores,col,delta,group,target):
    length=path(pts,r).Length
    assert abs(length-target)<.0001
    lengths[k]=round(length,4)
    q=run(pts,r,inside,outside)
    for a,b,seat in [(pts[0],pts[1],bores[0]),(pts[-1],pts[-2],bores[1])]:
        if not seat:continue
        rad,depth=seat
        v=unit(b-a)
        q=q.cut(Part.makeCylinder(rad,depth+1,a-v,v))
    add('GABreathe'+k,label,row,q.removeSplitter(),col,delta,group)

def controls():
    old=read_set(dest/'AirControls.FCStd')
    meta=data(dest/'aircontrols.json')
    center=V(1381,-103,498)
    for suffix in ['Cup','Upper','Slide','Bend']:
        k='AuxGA'+suffix
        label,row,c,delta,_=meta[k]
        add('GABreathe'+suffix,label,row,moved(old[k],center-V(1402,-62,487)),c,V(*delta),reg)
    rot=App.Rotation(Z,clock)
    a=1558*X+rot.multVec(V(-63,-11,587))
    def supply(w):
        x=1338-w
        return [a,a+rot.multVec(-42*X),V(x,-34,584),V(x,-103,584),center-20*X+86*Z]
    def bypass(w):
        return [center+21*Y+61*Z,V(1381,w,559),V(1395,w,438),V(1418,40,438),V(1461,40,438)]
    def vent(z):
        p=land+31*Y
        return [p+49*Z,V(p.x,p.y,z),V(1487,-5,z),V(1487,-5,480)]
    def advance(w):
        return [V(1453,184,410),V(1474,184,410),V(1474,129,374),V(1457,87,374),V(1457,-w,374)]
    fit('Feed','7 Cleaner to auxiliary valve','P124-54',length_fit(supply,16,254,0,12),16,6,9.3,
        [(8.13,18),(7.13,17)],rubber,80*Z,reg,254)
    fit('Bypass','8 Auxiliary valve to manifold','P124-54',length_fit(bypass,19,304.8,43,51),19,6,9.3,
        [(7.13,17),(7.13,17)],rubber,54*Z,reg,304.8)
    fit('PCV','9 Metered breather to manifold','P099-63',length_fit(vent,20,254,526,560),20,6,9.3,
        [(7.12,15),(7.12,15)],'#994a37',109*Z,lines,254)
    fit('Vent','10 Open distributor advance vent','P127-21',length_fit(advance,14,203.2,-28,0),14,1.75,3.75,
        [(2.03,11),None],'#31373a',48*Y,lines,203.2)

if __name__=='__main__':
    distributor()
    controls()
    save_study('BreatherIntake',.044,check_fit)
    (dest/'breather-lengths.json').write_text(json.dumps(lengths,indent=2)+'\n')
