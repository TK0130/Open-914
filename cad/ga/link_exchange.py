"""Match the reimported STEP bodies to native instances by closest centroid."""
from link_fit import *

def inspect():
    original=get('LinkGear')
    shape=Part.read(str(dest/'LinkGear.step'))
    assert len(shape.Solids)==len(original)==36
    checks={}
    for solid in shape.Solids:
        key=min(original,key=lambda k:(original[k].CenterOfMass-solid.CenterOfMass).Length)
        ref=original.pop(key)
        checks[key]=dict(volume_delta_mm3=abs(ref.Volume-solid.Volume),
                         centroid_delta_mm=(ref.CenterOfMass-solid.CenterOfMass).Length,
                         valid=solid.isValid())
    (dest/'link-exchange.json').write_text(json.dumps(checks,indent=2)+'\n')
    print(len(checks),max(r['volume_delta_mm3'] for r in checks.values()))
    assert all(r['valid'] and r['volume_delta_mm3']<.1 and r['centroid_delta_mm']<.001 for r in checks.values())

if __name__=='__main__':inspect()
