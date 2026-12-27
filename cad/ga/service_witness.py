"""Confirm obstruction with actual tube and seal solids at selected path points."""
from service_paths import *
def inspect():
    base=get('ClipFit')
    fresh=get('PivotBox')
    ext=context()
    summary={}
    for h,s in [('R',1),('L',-1)]:
        for code,x,p,n in tracks(bank_x):
            tag=code+h
            samples=trial(tag,{},{},poses_only=True)
            pivot=datum+V(s*(bank_x+p.x),s*p.y,p.z)
            parts={k:q for k,q in base.items() if k.startswith(('GASlopeTube','GASlopeSeal')) and k.endswith(tag)}
            # Both flange identifiers are ordered fore to aft, unlike the LH rocker codes.
            ears={k:q for k,q in ext.items() if k.endswith(h) and k.startswith(('HXEar','HXElbow'))}
            head='GAPivotHead'+h
            bounds={k:q.optimalBoundingBox(False) for k,q in ears.items()}
            rows=[]
            for i in [0,8,16,24,32,40,48,56,64,68,72]:
                pt=samples[i]
                overlaps={}
                for k,q in parts.items():
                    candidate=moved(spun(q,X,pt['deg'],pivot),V(*pt['shift']))
                    box=candidate.optimalBoundingBox(False)
                    for key,other in ears.items():
                        if box.intersect(bounds[key]):overlaps[k+' '+key]=volume(candidate,other)
                    overlaps[k+' '+head]=volume(candidate,fresh[head])
                hits={k:v for k,v in overlaps.items() if v>.001}
                if hits:print(tag,i,hits,flush=True)
                rows.append(dict(sample=i,checks_mm3=overlaps))
            summary[tag]=rows
            (stage/'witness.json').write_text(json.dumps(summary,indent=2))
    (dest/'access-witness.json').write_text(json.dumps(summary,indent=2)+'\n')
if __name__=='__main__':inspect()
