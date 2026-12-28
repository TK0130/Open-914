"""Align the two G6 fork choices with the same folding pin in imported STEP."""
from records import *
import FreeCAD as App,Part
V=App.Vector

def check():
    records=read(here/'ClevisForks.json')
    parts={}
    for q in Part.read(str(here/'ClevisForks.step')).Solids:
        b=q.optimalBoundingBox(False)
        k,=[key for key,t in records.items() if abs(t['lo'][0]-b.XMin)<.0001 and abs(t['lo'][1]-b.YMin)<.0001]
        assert q.isValid() and min(f.Area for f in q.Faces)>.0001
        q.translate(V(-b.Center.x,-b.Center.y,-b.ZMin))
        parts[k]=q
    pin=parts.pop('PET99916600102')
    # Set pin axis to Z36, spring tab underside 0.15 clear of outer ear.
    pin.translate(V(0,.15,1))
    result={}
    for key,fork in parts.items():
        volumes=[]
        for x in (0,.10,-.10):
            q=pin.copy()
            q.translate(V(x,0,0))
            volumes.append(fork.common(q).Volume)
        # Test rigid pull-out without flexing the folded tab.
        q=pin.copy()
        q.translate(V(0,1,0))
        pull=fork.common(q).Volume
        assert volumes[0]<1.e-5 and min(volumes[1:])>.1 and pull>.01,(volumes,pull)
        result[key]=dict(nominal=volumes[0],offset=volumes[1:],rigidPull=pull)
    save(here/'fork-check.json',result)

if __name__=='__main__':check()
