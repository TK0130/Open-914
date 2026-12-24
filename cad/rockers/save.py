"""Build both service sets, including the two mating flanges."""
from cover import *
from body_tools import export_checked

def cap():
    # Retain the socket and the three webs. Add a shallow mould witness around
    # the socket on the show face, interrupted on each side of the square.
    face=sills.jack.cap()
    groove=slab(25,25,5,71.51,2).cut(slab(20.8,20.8,3,71,4))
    groove=groove.cut(box(-16,-2,70,32,4,5))
    groove=Part.makeCompound([edge_round(s,.32,lambda e:e.BoundBox.ZMax<71.52) for s in groove.Solids])
    return registered(face.cut(groove))

def service():
    meta={r['key']:r for r in json.loads((here.parent/'master/parts.json').read_text())}
    mounts=json.loads((build/'sill-fasten.json').read_text())
    right={k:getpart(k) for k in ['C07','C10','B11',*mounts]}
    right['B12']=cap()
    for hand,sign in [('L',-1),('R',1)]:
        for code,src in right.items():
            shape=src if sign==1 else src.mirror(O,Y)
            key=('Sill'+code if code in mounts else code)+hand
            if code in mounts:
                label,row,col,z=mounts[code]
                yield key,shape,[label+' '+hand,row,col,[0,sign*200,z]]
            else:
                m=meta[key]
                col={'B11':'#303337','B12':'#1c2024'}.get(code,m['color'])
                offset={'B11':[0,sign*200,0],'B12':[0,sign*308,0]}.get(code,m['offset'])
                yield key,shape,[m['name'],m['row'],col,offset]

def save():
    doc=App.newDocument('Rockers')
    data={}
    for key,q,row in service():
        ob=doc.addObject('Part::Feature',key)
        ob.Label=key+'  '+row[0]
        ob.Shape=verify(q,key)
        for k,value in [('Tracker',row[1]),('DisplayColor',row[2]),('Evidence','Unmeasured. See cad/rockers/README.md')]:
            ob.addProperty('App::PropertyString',k,'Open914')
            setattr(ob,k,value)
        data[key]=row
    doc.recompute()
    path=here/'Rockers.FCStd'
    import shutil
    tmp=build/'RockerSet.FCStd'
    doc.saveAs(str(tmp))
    shutil.copyfile(tmp,path)
    (here/'parts.json').write_text(json.dumps(data,indent=1)+'\n')
    print('Saved',len(data),'parts',flush=True)
    export_checked(here/'Rockers.step',doc.Objects)
    App.closeDocument(doc.Name)
    check=read_doc(path)
    assert set(data)==set(check)
    for key,q in check.items():verify(q,key)
    print('Reopened',len(check),'solids',flush=True)
if __name__=='__main__':save()
