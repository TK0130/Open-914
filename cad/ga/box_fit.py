"""Check the new head/box mating faces and all static pairs affected at overlap TDC."""
from cycle_check import *
from itertools import combinations
import math
from pressed_box import rim

extra=['pressedbox','cuparms','rimheads']
def kit():
    parts={}
    for name in ('PressedBox','CupArms','RimHeads'):
        parts.update(read_set(dest/(name+'.FCStd')))
    return parts
def earlier(k):
    if 'FormLever' in k:return k.replace('Form','Path')
    if 'FormHead' in k:return k.replace('Form','Offset')
    return k.replace('Form','')
def install():
    refs=read_set(dest/'BankService.FCStd')
    refs.pop('GACam')
    refs.update(read_set(dest/'ValveCycle.FCStd'))
    new=kit()
    for k,q in new.items():
        old=earlier(k)
        refs.pop(old)
        refs[k]=pose(old,q,360)
    return refs,new
def inspect():
    refs,new=install()
    b={k:q.optimalBoundingBox(False) for k,q in refs.items()}
    tests={};contact={}
    for h in 'LR':
        gasket=refs['GAFormCork'+h]
        for key in ('Cover','Head'):
            q=refs['GAForm'+key+h]
            y=312 if key=='Cover' else 308
            face=max((f for f in gasket.Faces if abs(abs(f.CenterOfMass.y)-y)<.00001),key=lambda f:f.Area)
            contact[key+h]=round(face.common(q).Area,5)
            # Both seats must support the same complete 6 mm wide annulus.
            band=Part.Face(rim(y,1)).cut(Part.Face(rim(y,7)))
            band=moved(band,bank_x*X)
            band=moved(band if h=='R' else spun(band,Z,180),datum)
            contact[key+h+'_unsupported']=round(band.cut(q).Area,6)
        contact['land'+h]=round(gasket.Volume/4,5)
    print('contact',contact,flush=True)
    for k in new:
        for j in refs:
            if (j in new and j<=k) or not b[k].intersect(b[j]):continue
            v=volume(refs[k],refs[j]);tests[k+' '+j]=v
            if v>.001:print('conflict',k,j,v,flush=True)
        print(k,len(tests),flush=True)
    report=dict(contact_mm2=contact,pairs_mm3=tests)
    (dest/'box-fit.json').write_text(json.dumps(report,indent=2)+'\n')
    if max(tests.values())<.001 and max(v for k,v in contact.items() if k.endswith('unsupported'))<.001:
        save('BoxFit',refs,sources+extra+['cyclecam'],'ga-stamped-rocker-boxes')
if __name__=='__main__':inspect()
