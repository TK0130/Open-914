"""Wing, door and quarter master nets. The door cuts share one pair of curved trajectories."""
from surf import *
from traces import FRONT,REAR,rectify
# longitudinal station, crest height, crest Y, maximum side control, lower tuck
sections=[
 (-1170,304,706,752,19),(-1100,388,724,788,26),(-1075,417,737,796,32),(-1040,470,742,802,36),
 (-982,540,743,810,41),(-944,561,744,813,43),(-890,571,744,814,45),(-810,580,745,815,46),(-740,589,745,816,49),
 (-510,607,749,818.2,50),(-300,617,753,815,50),(-140,625,758,814,49),
 (35,628,761,814,48),(160,624,762,814,48),(440,622,761,815,49),(780,622,761,815,49),
 (1000,622,762,815,49),(1150,623,763,815,49),(1400,637,764,815,49),
 (1610,652,764,817,49),(1830,650,763,820,48),(2050,639,761,820,47),
 (2240,621,759,817,46),(2380,603,758,814,45),(2480,583,757,810,43),
 (2515,568,755,805,40),(2540,546,752,795,35),(2556,523,749,780,30),(2600,509,742,760,29)]
station=tab(sections)
def arc_path(a,sub=3):
    xz=rectify(a)
    l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(xz,axis=0),axis=1))]
    f=tab(np.c_[l,xz])
    s=np.linspace(0,l[-1],sub*(len(l)-1)+1)
    curve=f(s)
    tangent=np.gradient(curve,axis=0,edge_order=2)
    norm=np.c_[-tangent[:,1],tangent[:,0]]/np.linalg.norm(tangent,axis=1)[:,None]
    norm[0]=[-1,0];norm[-1]=[1,0]
    return curve,norm
def smooth(t):
    t=np.clip(t,0.,1.)
    return t*t*(3-2*t)
# The hood falls away between the two shoulders at the turn signals.
edge=tab([(-1120,670,382),(-1098,669,390),(-1010,666,423),(-900,663,461),(-720,659,516),
          (-510,657,568),(-300,660,600),(-140,667,618),(-50,682,624),(32,726,626),
          (80,744,626),(150,744,623),(420,744,621),(1000,744,621),(1150,744,622),
          (1320,734,629),(1500,716,642),(1700,705,650),(1890,704,645),(2120,709,631),
          (2350,718,605),(2470,723,582),(2520,725,561),(2550,726,529),(2580,727,487)])
def lipwidth(x):
    if 89<=x<=1155:return 744
    return edge(x)[0]
def innerdrop(x):
    if 89<=x<=1155:return 1.2
    return max(1.,station(x)[0]-edge(x)[1])
def belt_y(x,z):
    h,c,w,t=station(x)
    p=max(0.,(h-z)/(h-160))
    return c+(w-c)*sqrt(max(0.,1-math.exp(-12*p)))-t*p**2.15+6*p
def base(x,z):
    return np.array([x,belt_y(x,z),z])
def outerpoint(x,f,low):
    h,c,w,t=station(x)
    if f<0:
        return np.array([x,c+(c-lipwidth(x))*f,h-innerdrop(x)*f*f*(1.95+.95*f)])
    return base(x,h-(h-low)*f*f)
def door_edge(f,rear):
    if rear:return float(np.interp(f,baselevels,trail))
    return float(np.interp(f,baselevels,lead))
baselevels=np.array([-1.,-.74,-.45,-.22,0.,.07,.135,.21,.29,.38,.47,.56,.65,.74,.83,.91,1.])
lead=[91,82,69,60,51,42,30,16,2,-10,-18,-21,-20,-16,-10,-5,2]
trail=[1143,1145,1147,1149,1151,1153,1155,1157,1158,1157,1153,1144,1130,1111,1087,1059,1026]
# Blend from a shallow transverse crown into the upper shoulder. Use an approximate arc-length parameter.
vaxis=np.array([-58,-43,-26,-13,0,10,20,33,51,79,115,159,211,270,336,403,479],float)
levels=np.sort(np.r_[baselevels,.24,.265,.31,.33,.35,.40,.42,.44,.46,.50,.53,.60,.70,.785,.87,.94,.97,.985])
vaxis=np.interp(levels,baselevels,vaxis)
def seam(f,rear,door):
    x=door_edge(f,rear)+(2 if rear!=door else -2)
    return outerpoint(x,f,160)
def body_back(a):
    # The back of each patch is constructed on the local transverse normal.
    q=np.gradient(a,vaxis,axis=1,edge_order=2)
    n=np.stack([q[:,:,0]*0,-q[:,:,2],q[:,:,1]],axis=-1)
    return a-n/np.linalg.norm(n,axis=2,keepdims=True)
def doornet():
    grid=[]
    for u in np.linspace(0,1,17):
        row=[]
        for v in levels:
            x=(1-u)*(door_edge(v,False)+2)+u*(door_edge(v,True)-2)
            row.append(outerpoint(x,v,160))
        grid.append(row)
    grid=np.array(grid)
    p=Panel('E03R');p.add(grid,v=vaxis,back=body_back(grid),tag='skin')
    return p
def tip(f,rear):
    if rear:
        x=2540-95*max(0.,(f-.61)/.39)+10*smooth((-f))
        return outerpoint(x,f,184)
    x=-1081+94*max(0.,(f-.26)/.74)**1.4-17*smooth(-f)
    # The front lamp sits on a steep ramp. The corner sweeps in on plan.
    if f<=0:return outerpoint(x,f,183)
    return base(x,station(-1081)[0]*(1-f*f)+183*f*f)
def archdata(rear):
    trace=REAR if rear else FRONT
    a,n=arc_path(trace,3)
    s=np.linspace(0,1,len(a))
    # Roll the edge back into the arch. First row shares the outside field boundary.
    roll=[(34,0),(33,0),(32,.01),(30,.08),(26,.6),(20,2.4),(14,6.0),(9,8.5),(5,9.25),(2.4,8.6),(.65,6.7),(0,4),(0,-1),(.2,-9),(.6,-15)]
    rad=np.array([r for r,d in roll]);bump=np.array([d for r,d in roll])
    dist=np.r_[0,np.cumsum(np.hypot(np.diff(rad),np.diff(bump)))]
    rim=[]
    for j in range(len(a)):
        row=[]
        for r,d in roll:
            x,z=a[j]+n[j]*r
            row.append(base(x,z)+[0,d,0])
        rim.append(row)
    rim=np.array(rim)
    return s,rim,dist
def tangent_end(a,axis,params,at_end,normal):
    # For a clamped B-spline the end tangent is along the first or last pole pair.
    # Project it into the arch field tangent plane at each shared data station.
    # Moving only the adjacent sample leaves the interpolated edge unchanged.
    a=a.copy()
    inv=matrix(len(a),axis)[0]
    i,j=(-1,-2) if at_end else (0,1)
    weights=inv[j]-inv[i]
    for k,t in enumerate((params-params[0])/(params[-1]-params[0])):
        n=np.array(list(normal(float(t))))
        tangent=weights@a[:,k]
        a[j,k]-=n*(n@tangent)/weights[j]
    return a
def wingnet(rear):
    key='E02R' if rear else 'E01R'
    p=Panel(key)
    s,rim,dist=archdata(rear)
    left,right=rim[0,0,0],rim[-1,0,0]
    front=left-(86 if rear else 59);aft=right+(67 if rear else 56)
    # Keep all of the shoulder independent of the lip. Reparameterize toward the opening.
    band=[]
    for i,u in enumerate(s):
        row=[]
        for f in levels:
            w=max(f,0)**3
            x=(1-w)*(front+u*(aft-front))+w*rim[i,0,0]
            row.append(outerpoint(x,f,rim[i,0,2]))
        band.append(row)
    band=np.array(band);band[:,-1]=rim[:,0]
    # Each end patch joins the variable-width arch band at identical knots.
    patches=[]
    for i in (0,-1):
        end=[]
        us=np.linspace(0,1,12 if (rear and i==0) or (not rear and i==-1) else 16)
        if rear and i==0:us=np.sort(np.r_[us,.04,.13,.21,.24,.30,.33,.39,.425,.49,.55])
        us=np.sort(np.r_[us,[.974,.993] if i==0 else [.007,.026]])
        for u in us:
            row=[]
            for j,f in enumerate(levels):
                outside=tip(f,rear) if (rear==(i==-1)) else seam(f,rear,False)
                lo,hi=(outside,band[i,j]) if i==0 else (band[i,j],outside)
                x=lo[0]+u*(hi[0]-lo[0])
                if f<=0:point=outerpoint(x,f,160)
                else:
                    h=station(x)[0]
                    b0=(lo[2]-(1-f*f)*station(lo[0])[0])/(f*f)
                    b1=(hi[2]-(1-f*f)*station(hi[0])[0])/(f*f)
                    point=outerpoint(x,f,b0+u*(b1-b0))
                row.append(point)
            end.append(row)
        end=np.array(end)
        if rear and i==0:
            # Finger pocket also affects the back. Allow the draw to run out into the door gap.
            x,y,z=end.transpose(2,0,1)
            d=(np.maximum(0,x-1181)/46)**4+((z-555)/40)**4
            end[:,:,1]-=19*smooth((1.18-d**.5)/.99)
        patches.append((end,us))
    field=surface(band,v=vaxis)
    rim=tangent_end(rim.swapaxes(0,1),dist,s,False,lambda u:field.normal(u,1)).swapaxes(0,1)
    # Use a shared normal field on the rolled edge, including the downturned hem.
    tangent=np.gradient(rim,dist,axis=1,edge_order=2)
    n=np.cross(np.gradient(rim,axis=0,edge_order=2),tangent)
    n=n/np.linalg.norm(n,axis=2,keepdims=True)
    back=body_back(band)
    inner=rim-n
    inner[:,0]=back[:,-1]
    for i,(t,us) in [(0,patches[0]),(-1,patches[1])]:
        t[-1 if i==0 else 0]=band[i]
        t=tangent_end(t,us,vaxis,i==0,lambda v:field.normal(0 if i==0 else 1,v))
        p.add(t,u=us,v=vaxis,back=body_back(t),tag='end')
    p.add(band,v=vaxis,back=back,tag='arch field')
    p.add(rim,v=dist,back=inner,tag='rolled lip')
    return p
def finish(k,q):
    if k=='E01R':
        for dx,dz,r in [(0,0,17.8),(25,0,3.4),(-25,0,3.4),(0,-27,5)]:
            q=q.cut(Part.makeCylinder(r,95,V(-940+dx,755,454+dz),Y))
        lamp=spun(slab(138,48,23.95,-72,144),Y,-51)
        q=q.cut(moved(lamp,V(-1019,741,493)))
    if k=='E02R':
        q=q.cut(moved(spun(slab(173,100,11,0,158),X,90),V(2568,857,464)))
    if k=='E03R':
        q=q.cut(moved(spun(slab(134,59,29.45,0,118),X,90),V(1137,864,555)))
    return q
if __name__=='__main__':
    for p in (doornet(),wingnet(False),wingnet(True)):
        print('Building',p.key,flush=True)
        store_panel(p.key,finish(p.key,p.make()))

