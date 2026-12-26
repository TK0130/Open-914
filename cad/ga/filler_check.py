"""The oil tower is registered to the case, not yet to the GA induction box."""
from front_comparison import *
from front_bay_check import planar
from heater_flow import obsolete
from hanger_check import screen
car=zipfile.ZipFile(dest/'InductionDrive.FCStd')
oil=read_set(dest/'OilFiller.FCStd')
keys=['RegCaseL','RegCaseR','AuxGADistributor','TBHousing','TBSeal']
refs={k:unpack(car,k) for k in keys}
lands={k:planar(oil['VentCork'],refs[k]) for k in keys[:2]}
print('support',lands,flush=True)
assert min(lands.values())>0 and max(check(oil,{k:refs[k] for k in keys[:2]}).values())<.001
tests,near=screen(oil,car,obsolete|set(data(dest/'loop-check.json')['removed']))
hits={k:v for k,v in tests.items() if v>.001}
print('contacts',hits,flush=True)
report=dict(support_mm2=lands,external_mm3=tests,conflicts_mm3=hits)
(dest/'filler-check.json').write_text(json.dumps(report,indent=2)+'\n')
save('FillerFit',{**refs,**oil},['datums','aircontrols','throttle','oilfiller'],'ga-oil-filler-and-breather')
