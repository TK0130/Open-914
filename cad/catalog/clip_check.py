"""Measure current bilateral headlamp pin axes against the size 8 E clip."""
from build import App,Part,here,save,register,Z,v

def seat(obj,diameter):
    # Require one unbroken cylindrical bearing face from each component.
    cylinders=[f for f in obj.Shape.Faces if isinstance(f.Surface,Part.Cylinder)
               and abs(f.Surface.Axis.y)>.99999 and abs(2*f.Surface.Radius-diameter)<1.e-5]
    assert len(cylinders)==1,obj.Name
    f=cylinders[0]
    s=f.Surface
    ys=sorted([abs(f.BoundBox.YMin),abs(f.BoundBox.YMax)])
    return s.Center.x,s.Center.z,2*s.Radius,ys

def check():
    data=register()
    numbers=[k for k,r in data.items() if r['group']=='Retainers' and r['dimensions']['groove']==8]
    d=data[numbers[0]]['dimensions']
    assert len(numbers)==3 and all(data[n]['dimensions']==d for n in numbers)
    lamp=App.openDocument(str(here.parent/'lighting.FCStd'))
    trials={}
    for side in 'LR':
        for key,bush,end in [('L05','L09',0),('L06','L08',1)]:
            pin=key+side
            x,z,od,ends=seat(lamp.getObject(pin),7.90)
            bx,bz,bore,limits=seat(lamp.getObject(bush+side),8.00)
            assert abs(x-bx)+abs(z-bz)<1.e-6 and ends[0]<limits[0]<limits[1]<ends[1]
            free=abs(ends[end]-limits[end])
            trials[pin]=dict(bush=bush+side,axisXZ=[round(x,5),round(z,5)],
                pinOD=round(od,4),bushBore=round(bore,4),overhang=round(free,4),
                shaftShortfall=round(d['shaftMin']-od,4),
                landShortfallBeforeWasher=round(d['grooveWidth']+d['endLand']-free,4))
    App.closeDocument(lamp.Name)
    # Run a rigid groove test against the exported B-reps in the tray.
    tray=App.openDocument(str(here/'Retainers.FCStd'))
    study={}
    for o in tray.Objects:
        if o.TypeId!='Part::Feature':continue
        s=data[o.Name]['dimensions']
        q=o.Shape
        bb=q.optimalBoundingBox(False)
        # Clip opening faces -Y, thus the center Y is at the unbroken back minus R.
        center=v(bb.Center.x,bb.YMax-s['outside']/2,bb.Center.z)
        half=s['grooveWidth']/2
        low=center-half*Z
        high=center+half*Z
        core=Part.makeCylinder(s['groove']/2,2*half,low,Z)
        for radius in (s['shaftMin']/2,s['shaftMax']/2):
            shaft=core.fuse(Part.makeCylinder(radius,s['endLand'],low,-Z))
            shaft=shaft.fuse(Part.makeCylinder(radius,s['endLand'],high,Z))
            assert not q.common(shaft).Solids
            assert q.distToShape(shaft)[0]<.00001
            # Axially displaced past the edge of the groove the clip must foul
            # the shoulder, even at the minimum shaft diameter.
            shifted=q.copy()
            shifted.translate((half-s['thickness']/2+.05)*Z)
            assert shifted.common(shaft).Volume>.001
        study[o.Name]=dict(axialPlay=round(2*half-s['thickness'],4),
            entryInterference=round(s['groove']-s['throat'],4),
            massGrams=round(q.Volume*.00785,6))
    App.closeDocument(tray.Name)
    save(here/'clip-check.json',dict(headlampAlternatives=numbers,headlamp=trials,grooves=study))

if __name__=='__main__':check()
