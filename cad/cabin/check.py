"""Check all cabin interfaces in the assembled, closed position."""
from core import *
def audit(car):
    checked={}
    def test(k,q,j,t):
        if not q.BoundBox.intersect(t.BoundBox):return
        v=sum(abs(s.Volume) for s in q.common(t).Solids)
        if v>.001:print('COLLISION',k,j,round(v,4),flush=True)
        checked[k+' '+j]=round(v,6)
        if len(checked)%80==0:print(len(checked),k,j,flush=True)
    for (k,(q,_)),(j,(t,_)) in itertools.combinations(parts.items(),2):test(k,q,j,t)
    for j,t in car:
        for k,(q,_) in parts.items():test(k,q,j,t)
    print('Tests',len(checked),'worst',max(checked.values()),flush=True)
    return checked
if __name__=='__main__':
    master=folder.parent/'master'
    meta=json.loads((master/'parts.json').read_text())
    doc=App.openDocument(str(folder/'Cabin.FCStd'))
    for o in doc.Objects:parts[o.Name]=(o.Shape.copy(),None)
    App.closeDocument(doc.Name)
    installed=App.openDocument(str(master/'Open914.FCStd'))
    tests=audit((r['key'],installed.getObject(r['native']).Shape) for r in meta if r['base'] and r['key'] not in parts)
    (folder/'interference.json').write_text(json.dumps(tests,indent=1)+'\n')
    App.closeDocument(installed.Name)
    assert max(tests.values())<.001
