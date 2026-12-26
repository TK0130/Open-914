"""Rear outer body in the closed vehicle frame. X aft, Y right, Z up, millimeters."""
import sys
from pathlib import Path
out=Path(__file__).resolve().parent
sys.path.insert(0,str(out.parent/'fenders'))
from wing import reverse,arc_path,tangent_end,smooth
from surf import *
from traces import REAR
from forms import outline,profile
from lids import x0
# Shared quarter / deck guide. The center crown dies into the rolled trailing edge.
#             X, half width, seam height, extra rise at center
deck=tab([(x0,701,643,10),(1980,705,646,12),(2120,715,648,16),
          (2300,729,646,19),(2440,741,640,20),(2560,750,632,19),
          (2630,754,627,17),(2668,756,623,15),(2710,758,616,12),
          (2735,759,608,8),(2748,759.4,601,6),(2754,759.5,595,4)])
# Transition from the door into the sail, then the free shoulder above the near-flat arch.
#            X, crest Z, crest Y, maximum flank Y
belt=tab([(1139,638,773,826),(1220,638,774,825),(1390,638,775,822),
          (1630,638,775,821),(1750,638,775,821),(1814,638,775,821),
          (1860,641,774,821),(x0,645,773,821),(2060,649,773,821),
          (2210,649,775,821),(2400,644,780,820),(2550,635,786,821),
          (2640,628,789,825),(2690,621,789,829),(2735,608.5,786,829),
          (2748,601.5,782,829),(2754,595.5,780,829)])
def section(x):
    h,c,w=belt(x)
    if x<x0:
        u=smooth((x-1808)/(x0-1808))
        return h,c,w,766-61*u,h-2*u
    edge,z,_=deck(x)
    return h,c,w,edge+4,z
def flank(x,z):
    h,c,w,_,_=section(x)
    d=max(0,h-z)
    # Blend from the existing door radius to a round shoulder and a slightly tucked skirt.
    y=c+(w-c)*sqrt(max(0,1-math.exp(-d/24)))
    door=773+sqrt(max(0,53**2-max(0,53-d)**2))
    y+=(door-y)*(1-smooth((x-1139)/220))
    y-=smooth((x-1139)/320)*smooth((388-z)/235)*(12+22*smooth((x-2320)/320))
    # Ease the flank inward around the lamp end in plan.
    y-=55*(max(0,x-2670)/84)**2.55*smooth(d/48)
    return y
def point(x,t,low):
    h,c,w,e,z=section(x)
    if t<0:return [x,c+(c-e)*t,h+(z-h)*t*t]
    a=h-(h-low)*t*t
    return [x,flank(x,a),a]
def quarter(remap=None,tail_dx=0):
    p=Panel('E02R')
    a,n=arc_path(REAR,3)
    # Seat the two ends on the sill and the raised rear skirt, preserving the photo trace.
    s=np.linspace(0,1,len(a))
    a[:,1]+=(166-a[0,1])*(1-s)**8+(183-a[-1,1])*s**8
    roll=[(37,0),(35,0),(32,.1),(26,.8),(19,2.8),(13,5.6),(8,7.6),
          (4,8.1),(1.6,7.2),(.35,5.6),(0,3.4),(0,0),(.15,-4),(.45,-8)]
    dist=np.r_[0,np.cumsum(np.linalg.norm(np.diff(roll,axis=0),axis=1))]
    rim=[]
    for pt,normal in zip(a,n):
        row=[]
        for r,b in roll:
            x,z=pt+normal*r
            row.append([x,flank(x,z)+b,z])
        rim.append(row)
    rim=np.array(rim)
    levels=np.r_[np.linspace(-1,0,10),np.linspace(.02,.40,20),np.linspace(.44,1,20)]
    v=np.where(levels<0,levels*47,levels*173+levels**2*293)
    band=[]
    for i,u in enumerate(s):
        row=[]
        for t in levels:
            f=max(0,t)**3
            x=(1-f)*(1460+u*940)+f*rim[i,0,0]
            row.append(point(x,t,rim[i,0,2]))
        band.append(row)
    band=np.array(band);band[:,-1]=rim[:,0]
    field=surface(band,v=v)
    rim=tangent_end(rim.swapaxes(0,1),dist,s,False,lambda u:field.normal(u,1)).swapaxes(0,1)
    back=reverse(band,v)
    norm=np.cross(np.gradient(rim,axis=0,edge_order=2),np.gradient(rim,dist,axis=1,edge_order=2))
    inner=rim-norm/np.linalg.norm(norm,axis=2,keepdims=True)
    inner[:,0]=back[:,-1]
    p.add(band,v=v,back=back,tag='arch field')
    p.add(rim,v=dist,back=inner,tag='rolled wheel lip')
    for i in (0,-1):
        us=(np.r_[np.arange(0,121,8),141,165,195,240,285,309,318,321]/321 if i==0 else
            np.r_[0,3,11,29,57,94,130,167,198,223,241,253,265,276,286,296,306,316,325,332,338,343,347,350,352,354]/354)
        end=[]
        for u in us:
            row=[]
            for j,t in enumerate(levels):
                x=1139+u*(band[i,j,0]-1139) if i==0 else (1-u)*band[i,j,0]+2754*u
                low=166+(rim[i,0,2]-166)*u if i==0 else rim[i,0,2]+20*u
                row.append(point(x,t,low))
            end.append(row)
        end=np.array(end)
        if i==0:
            # Finger relief continues out of the forward cut, just behind the door handle.
            x,y,z=end.transpose(2,0,1)
            d=(np.maximum(0,x-1175)/54)**4+((z-554)/38)**4
            end[:,:,1]-=16*smooth((1.2-np.sqrt(d))/.98)
        end[-1 if i==0 else 0]=band[i]
        end=tangent_end(end,us,v,i==0,lambda t:field.normal(0 if i==0 else 1,t))
        p.add(end,u=us,v=v,back=reverse(end,v),tag='door relief' if i==0 else 'tail')
    if remap:remap(p)
    q=p.make()
    print('quarter skin',q.Volume,flush=True)
    # Rounded wraparound lamp opening and the oblique cut below the bumper corner.
    aperture=profile([V(x+tail_dx,694,z) for x,z in [(2670,477),(2790,477),(2790,592),(2670,592)]],
                     [9,0,0,9],190*Y)
    q=check(q.cut(aperture),'tail lamp')
    trim=profile([V(x+tail_dx,680,z) for x,z in [(2598,120),(2754,461),(2810,461),(2810,120)]],
                 [0,12,0,0],220*Y)
    return check(q.cut(trim),'bumper end')

# A common tensor product surface defines the lid and the inner pressing.
def lidblank(xs,lo,hi,inset=0,remap=None):
    grid=[]
    for x in xs:
        w,z,crown=deck(x)
        span=701-inset+18-18*(1-smooth((x-1935)/360)) if inset else w
        grid.append([[x,y,z+crown*(1-(y/w)**2)-lo] for y in np.linspace(-span,span,13)])
    a=np.array(grid)
    p=Panel('lid')
    depth=np.full(len(xs),hi-lo)
    if inset:
        depth-=8.6*smooth((xs-2540)/165)
    back=a.copy()
    back[:,:,2]-=depth[:,None]
    p.add(a,u=xs,back=back)
    if remap:remap(p)
    return p.make()
def lid(remap=None):
    xs=np.array([x0,1950,2010,2110,2220,2320,2440,2560,2630,2668,2710,2735,2748,2754])
    skin=lidblank(xs,0,1,remap=remap)
    return skin
def frame():
    # Open hat-section perimeter and diagonals. The punch clears the grip and hinge lands.
    def pressing(i):
        xs=np.array([1935+i,1980,2100,2240,2370,2480,2570,2630,2668,2696,2711-i])
        sheet=lidblank(xs,1.7-2*i,13.7-i,18+i)
        def punch(points,r):
            return profile([V(x,y,550) for x,y in points],r,150*Z)
        sheet=sheet.cut(punch([(1988-i,-566-i),(1988-i,566+i),(2650+i,209+i),(2650+i,-209-i)],44+i))
        for k in [-1,1]:
            sheet=sheet.cut(punch([(2052-i,k*(633+i)),(2661+i,k*(662+i)),(2661+i,k*(266-i))],31+i))
        return check(sheet,'inner grid')
    q=check(pressing(0).cut(pressing(1)),'inner channels')
    print('frame',q.Volume,flush=True)
    for k in [-1,1]:
        for x in (2016,2062):q=q.cut(slab(15,9,4.4,580,100,x,k*650))
        for y in (166,496):q=q.cut(Part.makeCylinder(5.7,100,V(2683,k*y,580)))
        q=q.cut(Part.makeCylinder(3.4,100,V(2683,k*31,580)))
    return check(q.cut(slab(24,31,8,580,100,2683)),'latch')
def rubber():
    # The top slopes toward the chrome and turns into two short side returns.
    # Keep the swept corner tangent to the straight land at both ends.
    from forms import spun,moved
    def section(pts,r):
        return Part.Face(outline([V(x,725,z) for x,z in pts],r))
    pivot=V(2740,725,0)
    f=section([(2847,391),(2865,391),(2865,427),(2860,438),(2852,441),
               (2837,475),(2756,475),(2756,464),(2823,456),(2847,418)],
              [1,2,9,6,4,6,3,2,5,5])
    mid=f.extrude(-1450*Y)
    arc=f.revolve(pivot,Z,90)
    end=spun(f,Z,90,pivot).extrude(-133*X)
    side=arc.fuse(end)
    # Clear the bottom of the wraparound lens and its pressed mounting relief.
    side=side.cut(box(2500,690,375,257,142,130))
    # Follow the angled cut in the quarter below the light.
    side=side.cut(profile([V(x,690,z) for x,z in [(2500,380),(2601,380),(2667,483),(2500,483)]],0,200*Y))
    q=mid.fuse(side).fuse(side.mirror(O,Y)).removeSplitter()
    for y in (-645,-330,330,645):
        q=q.fuse(Part.makeCylinder(11,72,V(2836,y,391)))
        q=q.cut(Part.makeCylinder(3,48,V(2836,y,390))).cut(Part.makeCylinder(5.1,5,V(2836,y,390)))
    return check(q.removeSplitter(),'rear pad')
def save_brep(key,q):
    q=check(q,key)
    print(key,len(q.Faces),q.Volume,q.optimalBoundingBox(False),flush=True)
    q.exportBrep(str(build/('trunk-'+key+'.brp')))
if __name__=='__main__':
    if 'wing' in sys.argv:save_brep('E02R',quarter())
    if 'lid' in sys.argv:save_brep('E08',lid())
    if 'frame' in sys.argv:save_brep('E09',frame())
    if 'pad' in sys.argv:save_brep('B06',rubber())
