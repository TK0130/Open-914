"""Relocate whole valve assemblies as rigid sets, including both split keepers."""
from inclined_axes import *

def gear():
    meta=data(dest/'parts.json')
    keys={k for k,row in meta.items() if row[4]=='GA valve gear' and not k.startswith('GAGuide')}
    source=read_set(dest/'BankService.FCStd',keys)
    source.update({k:q for k,q in read_set(dest/'PortHeads.FCStd').items() if 'Guide' in k})
    meta.update(data(dest/'portheads.json'))
    assert len(source)==56
    for k,q in source.items():
        title,row,color,d,_=meta[k]
        s=1 if k.endswith('R') else -1
        delta=App.Rotation(X,-s*inclination).multVec(V(*d))
        add(k.replace('GA','GASlope',1),title,row,incline(q,s),color,delta,'GA inclined valves')
if __name__=='__main__':
    gear()
    save_study('InclinedGear',.035,check_fit,{k:.20 for k in parts if 'Spring' in k})
