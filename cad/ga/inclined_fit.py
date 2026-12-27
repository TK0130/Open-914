"""Reopen and register the section trial. Start at closed valves, without rockers."""
from inclined_axes import *
from grid_fit import contact
from front_comparison import read_set,save,check,data,volume

groups=['InclinedCase','GridBarrels','HeadFix','ShaftBench','InclinedTubes','InclinedGear','PressedBox','InclinedHeads']
def get(title):
    row=read_set(dest/(title+'.FCStd'))
    if title=='ShaftBench':return {k:moved(q,Z*(pivot_z-shaft_z)) for k,q in row.items()}
    if title=='PressedBox':return {k:moved(q,Z*rail_shift) for k,q in row.items() if 'Bail' not in k}
    return row

def examine():
    items={};tests={};bearing={}
    for title in groups:
        g=get(title)
        tests.update(check(g,items))
        items.update(g)
        print(title,len(items),len(tests),flush=True)
        (stage/'inclined-partial.json').write_text(json.dumps(tests,indent=2))
    for h in 'LR':
        head=items['GASlopeHead'+h]
        for i,(x,z) in enumerate(grid(),1):
            key='GAGridWasher'+str(i)+h
            bearing[key]=contact(items[key],head,counterface(z))
        for key,q in items.items():
            if key.endswith(h) and 'BenchBlock' in key:bearing[key]=contact(q,head,pad_y)
        bearing['GAFormCork'+h]=contact(items['GAFormCork'+h],head,308)
    report=dict(parts=len(items),pivot_z_mm=pivot_z,rail_shift_mm=rail_shift,
        shaft_shift_mm=pivot_z-shaft_z,ball_z_mm=ball_z,angle_deg=inclination,face_z_mm=face_z,
        pairs_mm3=tests,bearing=bearing)
    (dest/'inclined-fit.json').write_text(json.dumps(report,indent=2)+'\n')
    print('max',max(tests.values()),flush=True)
    assert len(items)==184 and max(tests.values())<.001
    save('InclinedFit',items,[k.lower() for k in groups],'ga-inclined-valves')
if __name__=='__main__':examine()
