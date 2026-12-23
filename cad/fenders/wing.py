"""Front wing surfaces in the master body's coordinate frame. All lengths in mm."""
import sys
from pathlib import Path
import FreeCAD as App
prefs=App.ParamGet('User parameter:BaseApp/Preferences/Mod/Part/General')
old=prefs.GetInt('WriteSurfaceCurveMode',-1)
try:
    prefs.SetInt('WriteSurfaceCurveMode',1)
    import Part
finally:
    if old<0:prefs.RemInt('WriteSurfaceCurveMode')
    else:prefs.SetInt('WriteSurfaceCurveMode',old)
folder=Path(__file__).resolve().parent
sys.path.insert(0,str(folder.parent/'review/outer'))
from flank import arc_path,FRONT,tangent_end,smooth
from surf import *
from forms import arc,line
angle=53.
origin=V(-1147,755,477)
marker=V(-1012,824,461)
def on_ramp(q):
    return moved(spun(q,Y,-angle),origin)
def hood_z(x):
    return 638-3550+sqrt(3550**2-(x-100)**2)
def ramp(x):
    return origin.z+(x-origin.x)*math.tan(math.radians(angle))
# Crest elevation, lateral crest position and maximum flank breadth.
# Nominal lens plane gives way to a curved transition above the amber lens.
rails=tab([(x,ramp(x),755,w) for x,w in
    [(-1215,812),(-1195,816),(-1175,819),(-1150,821),(-1125,822),
     (-1100,823),(-1095,823.18),(-1092,823.3)]]+
    [(-1086,557.2,755,823.45),(-1077,565.1,755,823.62),(-1063,573.7,755,823.8),(-1035,585.3,755.3,824),
     (-965,598,756,824),(-830,612,758,824),(-660,624,760,823.5),(-510,630,762,823),
     (-315,635.5,765,823.5),(-140,638,769,825),(-15,638.3,772,825.8),(100,638,773,826)])
def section(x):
    h,c,w=rails(x)
    if x<=-1092:h=ramp(x);c=755.
    # Ease the recess into the cowl. Follow the actual hood at its outer edge.
    edge=684+55*smooth((x+140)/88)
    z=hood_z(x)
    return h,c,w,edge,z
def side(x,z):
    h,c,w,_,_=section(x)
    d=max(0,h-z)
    u=smooth((x+1140)/90)*smooth((-x-400)/480)
    w=w+(824-w)*u
    # Flat marker land between the curved shoulder and the rolled lower skirt.
    y=c+(w-c)*sqrt(max(0,1-math.exp(-d/29)))
    y+=u*(w-y)*smooth((d-40)/38)
    y-=17*smooth((350-z)/201)*smooth((50-x)/210)
    # Meet the 53 mm door corner radius at the trailing shut line.
    door=773+sqrt(max(0,53**2-max(0,53-d)**2))
    return y+(door-y)*smooth((x+155)/255)
def point(x,t,lo):
    h,c,w,e,z=section(x)
    # The pad follows the projected ellipse of the gasket. The outside cheek
    # rolls away continuously from its perimeter, including above both tips.
    a=(x-origin.x)/(92*cos(math.radians(angle)))
    land=33.2**2*(1-a*a)
    # Smooth the positive part near the ends. This lets the crest round off
    # longitudinally instead of carrying a rectangular flat into the shoulder.
    radius=sqrt(.5*(land+math.hypot(land,62)))
    ordinary=smooth((x+1093)/112)
    if t<0:
        f=-t
        y=c+(e-c)*f
        along=max(0.,(c-y-radius)/(c-e-radius))
        # Gentler roll at the crown. Curl back toward the shut line.
        fade=along**2*(2.35-1.35*along)
        fade=fade+(smooth(f)-fade)*ordinary
        return [x,y,h-(h-z)*fade]
    d=(h-lo)*t*t
    y=side(x,h-d)
    distance=max(0.,y-c-radius)
    # Solve for depth left after rounding the lens land into the flank.
    reach=max(1.,w-c-radius)
    rel=min(1.,distance/reach)
    roll=rel*rel*(2.45-1.45*rel)
    roll+=(1-roll)*smooth((d-28)/55)
    return [x,y,h-d*(ordinary+(1-ordinary)*roll)]
def reverse(a,v):
    q=np.gradient(a,v,axis=1,edge_order=2)
    n=np.stack([q[:,:,0]*0,-q[:,:,2],q[:,:,1]],axis=-1)
    return a-n/np.linalg.norm(n,axis=2,keepdims=True)

def skin():
    p=Panel('E01R')
    # Uniformly distributed stations down the exposed arch, with an inward rolled return.
    a,n=arc_path(FRONT,3)
    a[:,1]+=np.linspace(166-a[0,1],166-a[-1,1],len(a))*(abs(np.linspace(-1,1,len(a)))**6)
    s=np.linspace(0,1,len(a))
    roll=[(34,0),(33,0),(32,.01),(30,.08),(26,.6),(20,2.4),(14,6),(9,8.5),
          (5,9.25),(2.4,8.6),(.65,6.7),(0,4),(0,-1),(.2,-9),(.6,-15)]
    dist=np.r_[0,np.cumsum(np.linalg.norm(np.diff(roll,axis=0),axis=1))]
    rim=[]
    for pt,normal in zip(a,n):
        row=[]
        for r,b in roll:
            x,z=pt+normal*r
            row.append([x,side(x,z)+b,z])
        rim.append(row)
    rim=np.array(rim)
    # Inner gutter, crest, outer tumble and wheel opening share one transverse parameter.
    levels=np.r_[np.linspace(-1,0,21),np.linspace(.02,.40,20),np.linspace(.44,1,15)]
    assert np.min(np.diff(levels))>.001
    v=np.where(levels<0,levels*71,levels*187+levels**2*242)
    band=[]
    for i,u in enumerate(s):
        row=[]
        for t in levels:
            f=max(0,t)**3
            x=(1-f)*(-935+u*813)+f*rim[i,0,0]
            row.append(point(x,t,rim[i,0,2]))
        band.append(row)
    band=np.array(band);band[:,-1]=rim[:,0]
    field=surface(band,v=v)
    rim=tangent_end(rim.swapaxes(0,1),dist,s,False,lambda u:field.normal(u,1)).swapaxes(0,1)
    back=reverse(band,v)
    n=np.cross(np.gradient(rim,axis=0,edge_order=2),np.gradient(rim,dist,axis=1,edge_order=2))
    inner=rim-n/np.linalg.norm(n,axis=2,keepdims=True)
    inner[:,0]=back[:,-1]
    p.add(band,v=v,back=back,tag='arch field')
    p.add(rim,v=dist,back=inner,tag='rolled lip')
    for i in [0,-1]:
        us=(np.r_[np.arange(0,136,5),140,145,151,158,165,174,183,194,209,224,240,255,267,275,279,280]/280
            if i==0 else np.r_[0,.005,.02,.045,np.linspace(.08,1,22)])
        end=[]
        for u in us:
            row=[]
            for j,t in enumerate(levels):
                tip=-1215+96*max(0,(t-.25)/.75)**1.55
                x=(1-u)*tip+u*band[i,j,0] if i==0 else (1-u)*band[i,j,0]+100*u
                low=166+(rim[i,0,2]-166)*(u if i==0 else 1-u)
                row.append(point(x,t,low))
            end.append(row)
        end=np.array(end)
        end[-1 if i==0 else 0]=band[i]
        end=tangent_end(end,us,v,i==0,lambda t:field.normal(0 if i==0 else 1,t))
        p.add(end,u=us,v=v,back=reverse(end,v),tag='lamp ramp' if i==0 else 'door transition')
    return p

def pierce(q):
    # Punch the reflector aperture and two separate fixing holes on the lamp normal.
    ellipse=Part.Ellipse(V(0,0,-35),72.5,23.5)
    punch=Part.Face(Part.Wire(ellipse.toShape())).extrude(70*Z)
    q=check(q.cut(on_ramp(punch)),'reflector')
    for i in (-1,1):
        q=check(q.cut(on_ramp(Part.makeCylinder(4.95,36,V(81*i,0,-18)))),'stud')
    for dx,dz,r in [(0,0,17.8),(-25,0,3.4),(25,0,3.4),(0,-27,5)]:
        q=check(q.cut(Part.makeCylinder(r,40,marker+V(dx,-20,dz),Y)),'marker')
    return q
def build_wing():
    panel=skin()
    q=panel.make()
    print('shell',q.Volume,q.optimalBoundingBox(False),flush=True)
    q=pierce(q)
    print('punched',len(q.Faces),q.Volume,flush=True)
    q.exportBrep(str(build/'wing-new.brp'))
if __name__=='__main__':build_wing()
