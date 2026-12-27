"""Trial socket axes on the native rear housings. No installed placement."""
from build import App,Part,here,save,register,v,Z,pi

def run():
    housing=App.openDocument(str(here.parent/'lighting.FCStd'))
    tray=App.openDocument(str(here/'SignalLamps.FCStd'))
    catalog=register()
    trials={}
    for side in 'LR':
        body=housing.getObject('L19'+side).Shape
        lenses=[housing.getObject(k+side).Shape for k in ('L20','L21')]
        entries=[]
        for face in body.Faces:
            a=face.Surface
            if not isinstance(a,Part.Cylinder) or abs(a.Axis.x)<.99999:continue
            if not any(abs(a.Radius-r)<.0001 for r in (7,13)):continue
            assert abs(face.Area-6*pi*a.Radius)<.0001
            loc=face.BoundBox.Center
            y=round(abs(loc.y))
            key='PET'+{461:'90063112790',551:'90063110390',609:'90063112890',771:'90063112790'}[y]
            for key in ([key,'PET99963111590'] if y==609 else [key]):
                spec=catalog[key]['dimensions']
                lamp=tray.getObject(key).Shape.copy()
                bb=lamp.optimalBoundingBox(False)
                # First put the lamp's reference plane at the middle of the rear
                # wall, then test the widest glass section in that same plane.
                lamp.translate(-v(bb.Center.x,bb.YMin+spec['reference'],bb.Center.z))
                lamp.rotate(v(),Z,-90)
                lamp.translate(loc)
                clearance=lamp.distToShape(body)[0]
                lens=min(lamp.distToShape(q)[0] for q in lenses)
                assert not lamp.common(body).Solids and clearance>0 and lens>0
                lamp.translate(v(-spec['length']+spec['diameter']/2+spec['reference'],0,0))
                nominal=a.Radius-spec['diameter']/2
                volume=lamp.common(body).Volume
                assert (volume>.001)==(nominal<0)
                entries.append(dict(key=key,center=[round(x,4) for x in loc],aperture=round(a.Radius*2,4),
                                   caseGap=round(clearance,4),lensGap=round(lens,4),
                                   insertionRadial=round(nominal,4),insertionOverlap=round(volume,5)))
        assert len(entries)==5
        trials[side]=sorted(entries,key=lambda a:abs(a['center'][1]))
    save(here/'lamp-check.json',trials)
    for doc in (tray,housing):App.closeDocument(doc.Name)
if __name__=='__main__':run()
