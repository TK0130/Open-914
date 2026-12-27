"""Audit the registered grid stack and distinguish static support from valve motion."""
from grid_heads import *
from front_comparison import read_set,save,check,data,volume

def contact(q,head,y):
    face=max((f for f in q.Faces if abs(abs(f.CenterOfMass.y)-y)<.00001),key=lambda f:f.Area)
    return dict(face_mm2=face.Area,bearing_mm2=face.common(head).Area)
def examine():
    groups=['GridCase','GridBarrels','GridHeads','HeadFix','ShaftBench','PortHeads','BankRods']
    items={};tests={};bearing={}
    for title in groups:
        g=read_set(dest/(title+'.FCStd'))
        if title=='ShaftBench':
            g={k:moved(q,Z*(post_z-shaft_z)) for k,q in g.items()}
            bench=g
        if title=='PortHeads':g={k:q for k,q in g.items() if 'Guide' in k}
        if title=='BankRods':g={k:q for k,q in g.items() if k.startswith(('GAPathTube','GAPathSeal'))}
        tests.update(check(g,items))
        items.update(g)
        print(title,len(items),len(tests),flush=True)
    for h in 'LR':
        head=items['GAGridHead'+h]
        for i,(x,z) in enumerate(grid(),1):
            suffix=str(i)+h
            a='GAGridWasher'+suffix;b='GAGridNut'+suffix
            bearing[a]=contact(items[a],head,counterface(z))
            bearing[b]=contact(items[b],items[a],counterface(z)+2)
        for key,q in bench.items():
            if key.endswith(h) and 'Block' in key:bearing[key]=contact(q,head,pad_y)
    print('smallest bearing fraction',min(v['bearing_mm2']/v['face_mm2'] for v in bearing.values()),flush=True)
    valves=read_set(dest/'PortFit.FCStd',{k for k in data(dest/'parts.json')
        if k.startswith(('GAValve','GASpring','GARetainer','GALock1','GALock2'))})
    print('valve comparison',len(valves),flush=True)
    extra=check(valves,{k:q for k,q in items.items() if k.startswith(('GABench','GAGridHead','GAGridNut','GAGridWasher','GAGridStud'))})
    report=dict(shift_mm=post_z-shaft_z,parts=len(items),pairs_mm3=tests,bearing=bearing,valve_pairs_mm3=extra)
    (dest/'grid-fit.json').write_text(json.dumps(report,indent=2)+'\n')
    print('max',max(tests.values()),max(extra.values()),flush=True)
    assert len(items)==124 and max(tests.values())<.001
    save('GridFit',items,[k.lower() for k in groups],'ga-head-stud-grid')
if __name__=='__main__':examine()
