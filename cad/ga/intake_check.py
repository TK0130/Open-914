"""Fit the complete injectors to the two runner pairs and test against the car."""
from induction import *
from front_bay_check import planar
from hanger_check import screen
from heater_flow import stock,obsolete
from fuel_rails import spacing
inlet=read_set(dest/'Induction.FCStd')
jets=read_set(dest/'Injection.FCStd')
poses={}
mounted={}
for s,h in [(-1,'L'),(1,'R')]:
    for dx,p in [(-1,'F'),(1,'A')]:
        rot=App.Rotation(Z,V(0,s*.8,.6))
        point=V(1558-20*s+40*dx,s*262,329)
        pose=App.Placement(point-rot.multVec(V(dx*spacing/2,s*49,-120)),rot)
        poses[h+p]=[round(v,11) for a in (X,Y,Z) for v in rot.multVec(a)]+list(pose.Base)
        for k,q in jets.items():
            if not (k.startswith('Jet') and k.endswith(h+p)):continue
            b=q.copy()
            b.Placement=pose.multiply(b.Placement)
            mounted[k]=b
assert len(mounted)==28
tests=check(mounted,inlet)
batch={**inlet,**mounted}
if 'trial' not in sys.argv:
    throttle=read_set(dest/'Throttle.FCStd')
    tests.update(check(throttle,batch))
    batch.update(throttle)
heads={k:unpack(stock,k) for k in ['GAHeadL','GAHeadR']}
contacts={}
for h in 'LR':
    gasket=inlet['InFlange'+h]
    contacts[h+' head']=planar(heads['GAHead'+h],gasket)
    contacts[h+' flange']=planar(inlet['InRunner'+h],gasket)
    for p in 'FA':
        contacts[h+p+' cushion']=planar(mounted['JetCushion'+h+p],inlet['InPlate'+p+h])
        contacts[h+p+' seal']=planar(mounted['JetSeat'+h+p],inlet['InRunner'+h])
print(contacts,flush=True)
if 'trial' not in sys.argv:
    contacts['base']=planar(batch['InPlenum'],batch['TBSeal'])
    contacts['housing']=planar(batch['TBSeal'],batch['TBHousing'])
external,refs=screen(batch,stock,obsolete)
external.update(check(batch,read_set(dest/'HeaterFlow.FCStd')))
print('External',len(external),'peak',max(external.values()),flush=True)
print('Internal',len(tests),'peak',max(tests.values()),flush=True)
assert min(contacts.values())>0 and max(tests.values())<.001
if 'trial' not in sys.argv:
    (dest/'intake-check.json').write_text(json.dumps(dict(poses=poses,contacts_mm2=contacts,common_mm3=tests,external_mm3=external),indent=2)+'\n')
    save('IntakeFit',{**batch,**heads},['induction','injection','throttle'],'ga-induction')
