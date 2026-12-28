"""US PET 604-00 bench installation. No registration to the vehicle."""
from assembly import check_fit
from bench import *
from front_systems import path,run
import master_cylinder as master
import brake_reservoir as tank

origin=V(-190,-64,545)

def sleeve():
    # 45 degree pass-through in an assumed sloping sheet. Drill on the
    # tube axis after inclining the lips and the panel groove.
    flange=lathe([(0,-4.7),(8.9,-4.7),(10,-3.7),(10,-.65),(7.9,-.65),
             (7.9,.65),(11.1,.65),(11.1,3.4),(8.8,4.7),(0,4.7)],
             [0,.55,.7,.35,.19,.19,.36,.72,.56,0])
    lip=lathe([(0,-7),(5.55,-7),(6.4,-6.1),(6.4,6),(5.6,10.5),(0,10.5)],
              [0,.25,.52,1.8,.47,0])
    q=spun(flange,X,45).fuse(lip)
    return q.cut(cyl(0,0,-16,3.76,32)).removeSplitter()

def lines():
    # PET positions 11 and 12. Keep the two metal inlet ends individually
    # selectable and register the hose and grommet seats at both ends.
    bushing=sleeve()
    for i,(x,a,row) in enumerate(zip(master.feeds,tank.ports,['29','31'])):
        n=2*i-1
        def put(k,label,q,col,delta,ref=row):
            add('HT'+k+str(i+1),label+' '+str(i+1),'P261-'+ref,q,col,delta,'Reservoir connecting lines')
        end=origin+V(a,0,tank.nipple_z(a)-14-32)
        # Rolled retention bead fits the internal groove in the rubber plug.
        endpiece=lathe([(2.32,15.4),(3.04,15.4),(3.21,15.9),(3.21,22.09),
             (3.56,22.58),(3.56,24.31),(3.21,24.83),(3.21,64),(4.6,65.6),
             (4.6,75),(4.25,75.6),(3.78,75.6),(3.78,67),(2.32,67)],[.11]*12+[.04,.01])
        put('Inlet','Beaded lower inlet end',moved(endpiece,x*X),gold,n*22*X+38*Z)
        z=201+i*30
        pts=[V(x,0,67),V(x,0,z),V(end.x-14,-64,z),V(end.x-14,-64,321),
             V(end.x,-64,367),end]
        q=run(pts,26,2.34,3.7)
        print('Developed centerline',i+1,path(pts,26).Length,flush=True)
        put('Tube','Bent reservoir supply tube',q,'#c8b68e',n*45*X+28*Y)
        put('Sleeve','45 degree line sleeve',moved(bushing,V(x,0,130)),rubber,n*52*X-39*Y,'36')

def populate():
    master.populate()
    tank.populate(origin)
    lines()

if __name__=='__main__':
    populate()
    save_study('BrakeHydraulics',.022,check_fit,{k:.17 for k in parts})
