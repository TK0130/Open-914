"""Reopen the candidate, compare every box candidate and replay the shift poses."""
from heater_flow import *
from hanger_check import screen
from front_bay_check import planar
from shift_motion import solve
from itertools import product
batch=read_set(dest/'HeaterFlow.FCStd')
bar=unpack(stock,'SupportBar')
rod=unpack(stock,'LinkRod')
results={}
for s,h in [(-1,'L'),(1,'R')]:
    branch=batch['FlowBranch'+h]
    end=batch['FlowPlate'+h]
    feed=batch['FlowHousing']
    neck=batch['FlowPipe'+h]
    # Independently test the three passages with solid probes inside each bore.
    probes=[box(1451,s*tip_y-16,42,4,32,20),
            box(fx-9,s*fy-15,103,18,30,(312 if s<0 else 185)-103),
            cyl(1383 if s<0 else 1356,s*jy,97,16,60)]
    values=[sum(volume(q,b) for b in pieces) for q,pieces in zip(probes,[(branch,end),(branch,feed),(branch,neck)])]
    distances={k:round(branch.distToShape(q)[0],5) for k,q in [('carrier',bar),('socket',neck),('elbow',unpack(stock,'HXElbow'+h))]}
    seat=planar(branch,feed)
    rim=planar(branch,end)
    print(h,'area',seat,rim,'obstruction',values,'gaps',distances,flush=True)
    results[h]=dict(port_contacts_mm2=[seat,rim],blocked_mm3=values,clearance_mm=distances)
travel=[]
for dy,dx in product([0,-4,4],[0,-5,5,-10,10]):
    pos=solve(dx,dy)['rear']
    a=rod.copy()
    a.Placement=pos.multiply(rod.Placement)
    vals={k:round(a.distToShape(q)[0],4) for k,q in batch.items() if k in ('FlowLidL','FlowScrew2L','FlowBranchL','FlowSealL')}
    print(dx,dy,min(vals.values()),flush=True)
    travel.append(dict(dx=dx,dy=dy,clearance_mm=vals))
tests,refs=screen(batch,stock,obsolete)
print('External',len(tests),'peak',max(tests.values()),flush=True)
assert max(tests.values())<.001
assert all(min(r['clearance_mm'].values())>0 for r in travel)
for row in results.values():
    assert min(row['port_contacts_mm2'])>0 and max(row['blocked_mm3'])<.001
    assert min(row['clearance_mm'].values())>0
    assert abs(row['clearance_mm']['socket']-.25)<.001
(dest/'heater-flow-check.json').write_text(json.dumps(dict(sides=results,travel=travel,common_mm3=tests),indent=2)+'\n')
refs={k:unpack(stock,k) for k in ['SupportBar','HXElbowL','HXElbowR','LinkRod','AuxCap','AuxHose']}
save('FlowFit',{**batch,**refs},['heaterflow','gaexhaust','supportdetails','engineservices','rearconnections'],'heater-air-path')
