"""Compare the GA induction at the throttle axis with the installed engine and lid."""
from fuel_loop import *
from hanger_check import screen
from air_box import clock
from front_bay_check import planar
boxset=read_set(dest/'AirBox.FCStd')
ctrl=read_set(dest/'AirControls.FCStd')
loop=read_set(dest/'LoopFit.FCStd')
del loop['InPlenum']
bench={**loop,**boxset,**ctrl}
tests=check(ctrl,{**loop,**boxset})
tests.update(check(boxset,loop))
print('Local',len(tests),max(tests.values()),flush=True)
external,refs=screen({**boxset,**ctrl},vehicle,replace)
print('External',len(external),max(external.values(),default=0),flush=True)
lid=shape('B19')
tray={}
for key in ['BoxCover','BoxClipAI','BoxClipAO','BoxPan']:
    q=boxset[key]
    base=spun(q,Z,-clock,1558*X)
    tray[key]=dict(straight_mm3=volume(base,lid),clearance_mm=round(q.distToShape(lid)[0],4))
print(tray,flush=True)
contacts={a+' '+b:planar(bench[a],bench[b]) for a,b in [('BoxSeal','BoxPan'),('BoxSeal','BoxCover'),('AuxGAValve','AuxGADistributor'),('AuxGAStand','TBHousing')]}
print(contacts,flush=True)
assert min(contacts.values())>0
assert max(tests.values())<.001 and max(external.values(),default=0)<.001
assert min(a['clearance_mm'] for a in tray.values())>0
(dest/'induction-fit-check.json').write_text(json.dumps(dict(clock_deg=clock,tray=tray,contact_mm2=contacts,local_mm3=tests,external_mm3=external),indent=2)+'\n')
save('BreathingFit',bench,['induction','throttle','injection','fuelloop','airbox','aircontrols'],'ga-air-cleaner-and-controls')
