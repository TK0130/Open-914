"""Check the mounted fuel loop against the intake and the current service car."""
from fuel_loop import *
from hanger_check import screen
gas=read_set(dest/'FuelLoop.FCStd')
regset,pose=regulator()
batch={**gas,**regset}
tests=check(gas,regset)
tests.update(check(batch,near))
print('Local',len(tests),max(tests.values()),flush=True)
external,refs=screen(batch,vehicle,replace)
print('Exterior',len(external),max(external.values()),flush=True)
original=data(dest/'intake-check.json')['external_mm3']
assert all(v<.001 or k.split()[-1] in replace for k,v in original.items())
# Inspect the three replacements that run through the old intake space.
assert max(tests.values())<.001 and max(external.values())<.001
clearance={k:round(q.distToShape(gas['GasReturn'])[0],4) for k,q in near.items() if k in ['InRunnerL','InPlenum','InBootAL']}
assert min(clearance.values())>0
print(clearance,flush=True)
(dest/'loop-check.json').write_text(json.dumps(dict(regulator=pose,removed=sorted(replace),clearance_mm=clearance,local_mm3=tests,external_mm3=external),indent=2)+'\n')
save('LoopFit',{**near,**batch},['induction','injection','throttle','fuelloop'],'ga-fuel-loop')
