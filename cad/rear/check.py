"""Check installed surfaces against the surrounding closed CAD and export review meshes."""
from rear import *
from fit import original
from mesh import mesh
focus='E02L E02R E08 E09 R04 L19L L19R L20L L20R L21L L21R B05 B06 B07L B07R B08 B10 B13 B14 B15 B16L B16R B17L B17R B18L B18R'.split()
def changed():
    parts={k:Part.read(str(build/('trunk-'+k+'.brp'))) for k in ('E02R','E08','E09','B06')}
    parts['E02L']=parts['E02R'].mirror(O,Y)
    return parts
def audit(base,new):
    assembly={**base,**new}
    bounds={k:q.optimalBoundingBox(False) for k,q in assembly.items()}
    tests={};hits=[]
    for k,q in new.items():
        for key,other in assembly.items():
            if k==key or key+' '+k in tests or not bounds[k].intersect(bounds[key]):continue
            print('checking',k,key,flush=True)
            common=q.common(other)
            vol=abs(common.Volume)
            print(k,key,round(vol,5),common.optimalBoundingBox(False) if vol>.01 else '',flush=True)
            tests[k+' '+key]=round(vol,7)
            if vol>.01:hits.append((k,key,vol))
    print('pairs',len(tests),'hits',len(hits),flush=True)
    assert not hits,hits
    (out/'interference.json').write_text(json.dumps(tests,indent=2)+'\n')
def preview(base,name):
    colors=json.loads((out.parent/'master/body-display.json').read_text())
    data=[mesh(k,base[k],color=('#c43420' if k in ('E02R','E02L','E08','R04','B13','B16L','B16R') else colors[k][0])) for k in focus]
    (build/(name+'.json')).write_text(json.dumps(data))
if __name__=='__main__':
    base=original()
    if 'before' in sys.argv:preview(base,'rear-before')
    if 'preview' in sys.argv:preview({**base,**changed()},'rear-after')
    if 'audit' in sys.argv:audit(base,changed())
