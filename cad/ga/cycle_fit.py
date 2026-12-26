"""Inspect the #1 overlap assembly and the moving parts at peak lift."""
from cycle_check import *
from itertools import combinations

def audit():
    snap=read_set(dest/'ValveCycle.FCStd')
    model,items=inputs()
    report={}
    def check(label,parts,focus):
        boxes={k:q.optimalBoundingBox(False) for k,q in parts.items()}
        pairs={}
        for i,j in combinations(parts,2):
            if i not in focus and j not in focus:continue
            if not boxes[i].intersect(boxes[j]):continue
            v=round(volume(parts[i],parts[j]),6)
            pairs[i+' '+j]=v
            if v>.001:print(label,i,j,v,flush=True)
        report[label]=pairs
        print(label,len(pairs),flush=True)
    check('overlap',snap,set(snap))
    for tag in ('IAL','EAL','IBL','EBL'):
        t=cy.order[tag[1:]][1]+sum(cy.spec[tag[0]][:2])/2
        focus={k for k in model if k.endswith(tag) and not k.startswith(('GAGuide','GAInsert'))}
        fixed={k:q for k,q in items.items() if k in ('GAOffsetHeadL','GAOffsetCaseL','GACoverL','GAPathTube'+tag)}
        subset={k:pose(k,q,t) for k,q in model.items() if k.endswith('L') or k=='GACycleCam'}
        check(tag,{**subset,**fixed},focus)
    (dest/'cycle-fit.json').write_text(json.dumps(report,indent=2)+'\n')

if __name__=='__main__':audit()
