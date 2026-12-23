"""Keep the individual service models and assembly occurrence data together."""
from tailparts import *
from exchange import check_fit
from body_tools import export_checked

def prepare(name):
    data=json.loads((here.parent/'master/parts.json').read_text())
    meta={r['key']:[r['name'],r['row'],r['color'],r['offset']] for r in data}
    for i,ch in enumerate('PORSCHE'):
        meta['Letter'+ch]=['Engine grille letter '+ch,'P365-18','#d6d8d8',[0,0,1010]]
    for k,row in [('L','P317-62'),('R','P318-02')]:
        meta['Spring'+k]=['Engine lid torsion bar '+k,row,'#716a5e',[0,0,535 if k=='L' else 565]]
    meta['LidHook']=['Engine cover latch hook','P317-45','#bda675',[0,0,480]]
    keys=json.loads((here/'groups.json').read_text())[name]
    doc=App.newDocument(name);parts={}
    for k in keys:
        q=getpart(k)
        label,row,c,off=meta[k]
        if k.startswith(('B14','B17')):c='#22292c'
        if k=='B05':off=[745,0,0]
        if k=='B06':off=[745,0,140]
        if k.startswith('B07'):off=[914,0,0]
        if k=='B08':off=[864,0,0]
        if k=='B10':off=[745,0,-150]
        if k.startswith('B18'):off=[0,off[1],550]
        if k.startswith('B21'):off=[0,off[1],500]
        ob=doc.addObject('Part::Feature',k)
        ob.Shape=verify(q,k);ob.Label=k+'  '+label
        for prop,text in [('Tracker',row),('DisplayColor',c),('Evidence','Photo study. Fit unverified.')]:
            ob.addProperty('App::PropertyString',prop,'Open914');setattr(ob,prop,text)
        parts[k]=[label,row,c,off]
    doc.recompute()
    path=here/(name+'.FCStd')
    doc.saveAs(str(path))
    (here/(name+'.json')).write_text(json.dumps(parts,indent=1)+'\n')
    export_checked(here/(name+'.step'),doc.Objects,check_fit)
    App.closeDocument(doc.Name)
    opened=read_doc(path)
    assert set(opened)==set(keys)
    for k,q in opened.items():verify(q,k)
    print(name,len(opened),'valid native solids')
if __name__=='__main__':prepare(sys.argv[1])
