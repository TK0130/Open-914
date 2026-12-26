"""Check native pivots, closed and raised reference geometry in the revised bay."""
from front_comparison import *
from front_bay_check import planar
def inspect():
    p=read_set(dest/'LampMount.FCStd')
    q=read_set(dest/'FrontBayFit.FCStd')
    motion=data(dest/'lamp-motion.json')
    drive=['L%02d'%i+s for s in 'RL' for i in range(6,10)]
    ref={k:v for k,v in q.items() if k in motion['fixed'] or k in motion['moving'] or k.startswith(('NoseCap','BayBrace','BayDrain','NoseSeat'))}
    pose=data(dest/'body-pose.json')
    ref.update(read_set(dest/'HoodFit.FCStd',{'FitE01L','FitE01R','FitE05'}))
    for k in ['B01','B02']:ref[k]=moved(shape(k),pose[k]*X)
    pads={}
    for s in 'RL':
        for tag in ('Inner','Outer'):
            stem='Lift'+tag
            b=p[stem+'Pin'+s]
            # Pins share one transverse axis and fit the two sleeve bores.
            f=next(f for f in b.Faces if isinstance(f.Surface,Part.Cylinder)
                   and abs(f.Surface.Radius-3.95)<1e-5 and abs(f.Surface.Axis.y)>.99999)
            c=f.Surface.Center
            assert (V(c.x,0,c.z)-V(*motion['axis'])).Length<1e-5
            for name in ['Pin','Plate']:
                k=stem+name+s
                pads[k]=planar(p[k],p['LiftWell'+s])
    print('Mount seats',pads,flush=True)
    closed=check(p,ref)
    print('closed',len(closed),flush=True)
    allparts={**p,**ref}
    raised={}
    for k,g in motion['moving'].items():
        angle,x,z=motion['poses'][-1][g]
        raised[k]=moved(spun(allparts[k],Y,angle),V(x,0,z))
    fixed={k:s for k,s in allparts.items() if k not in raised}
    opened=check(raised,fixed)
    print('open',len(opened),flush=True)
    (dest/'lamp-contact.json').write_text(json.dumps(dict(contacts_mm2=pads,
        references=list(ref),closed_mm3=closed,raised_mm3=opened),indent=2)+'\n')
    keys=[k for k in ref if not k.startswith(('Fit','B0','NoseCap','NoseSeat','BayBrace','BayTube','BayWire'))]
    save('LampFit',{**p,**{k:ref[k] for k in keys}},
         ['lampmount','gutter','frontbay'],'headlamp-mounts-and-travel')
if __name__=='__main__':inspect()
