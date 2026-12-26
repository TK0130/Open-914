"""Check the closed release mock-up against the saved hood and selected body references."""
from tub_check import *
from gutter_check import volume

def inspect():
    parts=read_set(dest/'Release.FCStd')
    hood=read_set(dest/'HoodFit.FCStd')
    refs={**hood,**{k:shape(k) for k in ['F03','F05L','F05R','F06L','F06R','F07L','F07R']}}
    hits={}
    bounds={j:r.optimalBoundingBox(False) for j,r in refs.items()}
    for k,q in parts.items():
        b=q.optimalBoundingBox(False)
        for j,r in refs.items():
            if b.intersect(bounds[j]):
                v=volume(q,r)
                hits[k+' '+j]=v
                if v>.001:print(k,j,v,flush=True)
    gaps={}
    for k,j in [('ReleaseFork','HoodCrosspin'),('ReleaseCase','F03'),
                ('ReleaseTube','F05L'),('ReleaseTube','F06L'),('ReleaseTube','HingeArmL')]+[
            ('Assist'+kind+s,ref+s) for s in 'RL' for kind,ref in [('Seat','F06'),('Coil','HingeArm')]]:
        gaps[k+' '+j]=round(parts[k].distToShape(refs[j])[0],4)
    print(gaps,flush=True)
    (dest/'release-contact.json').write_text(json.dumps(dict(references=list(refs),tested_mm3=hits,gap_mm=gaps),indent=2)+'\n')
if __name__=='__main__':inspect()
