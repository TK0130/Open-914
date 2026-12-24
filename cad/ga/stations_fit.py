"""Rebuild the outer skin nets with fixed wheel openings and rigid lamp lands."""
from tub_check import *
sys.path.insert(0,str(dest.parent/'rear'))
import rear,wing
from surf import Panel
survey=data(dest/'body-stations.json')
traces=[survey[k]['x'] for k in ('manual','brochure')]
difference=np.mean([(-510-a[0])-(a[-1]-1940) for a in traces])
total=survey['factory_mm']['length']-2450
nose=round((total+difference)/2)
tail=total-nose
dx_f=-510-nose-bounds('B03R').XMin
dx_r=1940+tail-bounds('B07R').XMax
# Preserve the 1031 mm pressing. Snap the leading foot to the nearest
# 20 mm station, commensurate with the scatter in the two tracings.
door_x=20*round(np.mean([v for a in traces for v in (a[2],a[3]-1031)])/20)
dx_d=door_x-104

def blend(v,a,b):
    t=np.clip((v-a)/(b-a),0,1)
    return t*t*(3-2*t)

def front_shift(x,z):
    # The lamp, marker holes and cowl corners follow their own fittings.
    lower=dx_f*(1-blend(x,-1084,-886))+dx_d*blend(x,-101,100)
    upper=dx_f+(dx_d-dx_f)*blend(x,-962,-140)
    return lower+(upper-lower)*blend(z,350,415)

def back_shift(x,z):
    lower=dx_d*(1-blend(x,1250,1530))+dx_r*blend(x,2335,2666)
    upper=dx_d+(dx_r-dx_d)*blend(x,rear.x0,2666)
    return lower+(upper-lower)*blend(z,468,585)

def remap(p,fn=back_shift):
    for a,b,u,v,tag in p.patches:
        # Match the two sheets at every common edge. Keep the rolled lips
        # in the original wheel frame, including their individual returns.
        dx=fn(a[:,:,0],a[:,:,2])
        a[:,:,0]+=dx
        b[:,:,0]+=dx

def wing_skin():
    p=wing.skin()
    remap(p,front_shift)
    return moved(wing.pierce(moved(p.make(),-dx_f*X)),dx_f*X)

def bonnet():
    # Re-loft the crowned skin behind the headlamp buckets. The mechanical
    # grid is deliberately excluded until the lid bed is registered.
    xx=np.linspace(-1215,-140,55)
    yy=np.linspace(-680,680,19)
    net=np.array([[[x+dx_f+(dx_d-dx_f)*blend(x,-962,-140),y,
                   638-3550+math.sqrt((3550+13*(1-(y/680)**2))**2-(x-100)**2)]
                   for y in yy] for x in xx])
    p=Panel('Hood')
    p.add(net,back=net-[0,0,1])
    q=p.make()
    for y in [-688,388]:
        q=q.cut(box(-1220+dx_f,y,300,258,300,470))
    return q

def jamb_fit():
    # Draw a switch land to match the 8.4 mm depth of the existing lock
    # recess. Re-open the 20 mm bore. Both are probed after re-import.
    q=shape('U05R')
    ring=lathe([(10,6.8),(16,6.8),(21,0),(24,-1.6),(24,0),(22,1.6),(17,8.4),(10,8.4)],
               [0,1,1,0,0,.6,1,0])
    q=q.cut(cyl(96,723,386,23,7,X))
    return moved(q.fuse(moved(spun(ring,Y,90),V(100,723,386))).removeSplitter(),dx_d*X)

def build_skins():
    for key,fn,hand in [('U05',jamb_fit,True),('E05',bonnet,False),('E08',lambda:rear.lid(remap),False),
                        ('E01',wing_skin,True),('E02',lambda:rear.quarter(remap,dx_r),True)]:
        path=stage/('fit-'+key+'.brp')
        if len(sys.argv)>1 and key not in sys.argv:
            q=Part.read(str(path))
        else:
            q=fn()
            print(key,q.optimalBoundingBox(False),q.isValid(),len(q.Solids),flush=True)
            q.exportBrep(str(path))
        for s in ('RL' if hand else ['']):
            r=rows[key+s]
            add('Fit'+key+s,r['name'] if hand else r['name']+' surface study',r['row'],
                q if s!='L' else q.mirror(O,Y),r['color'],V(*r['offset']),'Body station trial')

if __name__=='__main__':
    print(nose,tail,dx_f,dx_r,dx_d,flush=True)
    build_skins()
    save_study('Skins',.20,check_fit)
