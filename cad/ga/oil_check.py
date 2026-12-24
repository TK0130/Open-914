"""Measure saved oil components and sample a tooth period. All dimensions in mm."""
from common import *
doc=App.openDocument(str(dest/'GA20.FCStd'))
shapes={o.Name:o.Shape for o in doc.Objects}
def part(name):return shapes['GA'+name]
def bounds(name):return part(name).optimalBoundingBox(False)
def gap(a,b):return round(part(a).distToShape(part(b))[0],6)
def diameters(k):
    return {round(f.Surface.Radius*2,6) for f in part(k).Faces if isinstance(f.Surface,Part.Cylinder)}
def shaft(k,d):
    assert d in diameters(k),(k,d,diameters(k))
    return next(f.Surface.Center for f in part(k).Faces if isinstance(f.Surface,Part.Cylinder) and abs(f.Surface.Radius*2-d)<1e-6)
d=shaft('PumpDrive',13.97)
p=shaft('PumpPin',13.97)
b=bounds('FilterCan')
piston=bounds('OilControlPiston')
data=dict(filter_od=b.XLength,filter_height=bounds('FilterSeal').ZMax-b.ZMin,
          filter_seal_id=min(diameters('FilterSeal')),gear_face=bounds('PumpIdler').XLength,
          center_distance=(d-p).cross(X).Length,idler_bore=next(round(f.Surface.Radius*2,6) for f in part('PumpIdler').Faces
              if isinstance(f.Surface,Part.Cylinder) and (f.Surface.Center-p).cross(X).Length<1e-5),
          idler_pin=max(diameters('PumpPin')),idler_radial_gap=gap('PumpPin','PumpIdler'),
          piston_od=piston.XLength,piston_height=piston.ZLength,screen_bore=min(diameters('SumpNeck')),
          terminal_to_guard=gap('TempTerminal','TempGuard'),drive_to_cam=gap('PumpDrive','Cam'))
data={k:round(v,6) for k,v in data.items()}
print(data,flush=True)
assert [data[k] for k in ('filter_od','filter_height','filter_seal_id')]==[93.2,96,62]
assert data['idler_bore']==14.0208
assert abs(data['idler_radial_gap']-.0254)<1e-5
assert [data[k] for k in ('gear_face','center_distance','piston_od','piston_height','screen_bore')]==[24,25,16,24,28.2]
assert min(data['terminal_to_guard'],data['drive_to_cam'])>0
cuts={}
for name in ['PumpBody','PumpDrive','PumpPin','PumpIdler']+['PumpTie'+str(i+1) for i in range(4)]+['PumpSleeve']:
    paths=[]
    for w in part(name).slice(X,datum.x-163):
        assert w.isClosed()
        paths.append([[round(a.y,5),round(a.z-datum.z+110.5,5)] for a in w.discretize(Deflection=.003)])
    assert paths,name
    cuts[name]=paths
(stage/'pump-cut.json').write_text(json.dumps(cuts))
results=[]
for deg in range(0,41,2):
    driver=spun(part('PumpDrive'),X,deg,d)
    idler=spun(part('PumpIdler'),X,-deg,p)
    vol=sum(abs(s.Volume) for s in driver.common(idler).Solids)
    results.append(dict(deg=deg,overlap_mm3=round(vol,7),separation=round(driver.distToShape(idler)[0],6)))
    print(results[-1],flush=True)
(dest/'oil-dimensions.json').write_text(json.dumps(dict(dimensions=data,gear_samples=results),indent=2)+'\n')
App.closeDocument(doc.Name)
