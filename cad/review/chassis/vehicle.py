"""Recompose all review groups in one closed pose, preserving keys, assembly groups and STEP names."""
from audit import *
import audit
def validate_audit():
    files={g:hashlib.sha256((here/g/(g+'.FCStd')).read_bytes()).hexdigest() for g in groups}
    salt=hashlib.sha256(Path(audit.__file__).read_bytes()).hexdigest()
    caches=[json.loads((build/('intersections-%d-4.json'%i)).read_text()) for i in range(4)]
    for i,g in enumerate(groups):
        for h in groups[:i]:
            a=caches[i%4][g+' '+h]
            assert a['signature']==salt+files[g]+files[h],(g,h,'repeat audit')
            assert a['hits']==[],(g,h,a['hits'])
def spread(group,key,dr):
    d=V(*dr)
    k=-1 if key.endswith('L') else 1
    if group=='Body':return d*.48
    if group in ('Hood','Deck','Roof','Grille','Hatch','Rain','Header','BarFinish','Windshield','RearGlass'):
        return d+Z*dict(Hood=530,Deck=530,Roof=1070,Grille=875,Hatch=645,Rain=390,Header=610,
                        BarFinish=720,Windshield=585,RearGlass=555)[group]
    if group in ('Bumper','BackBumper'):return d+X*(740 if group=='BackBumper' else -740)
    if group.startswith(('Pod','Cover','Lift')):return d+V(-250,k*230,615 if group.startswith('Cover') else 340)
    if group.startswith('TailLamp'):return d+V(540,k*320,200)
    offset=next((val for name,val in [('Fender',635),('Quarter',640),('DoorSeal',320),('Door',900),
        ('Mirror',1290),('Indicator',810),('Marker',810),('Regulator',430),('Guides',525),('Scrapers',750),
        ('SideGlass',700),('SideVent',275),('SideMesh',420),('Sail',660)] if group.startswith(name)),0)
    return d+V(0,k*offset,270 if group.startswith(('SideMesh','SideVent','SideGlass','Sail','Indicator')) else 0)
def assemble(preview=False):
    doc=App.newDocument('ReviewVehicle')
    items=[];rows=[];mesh=[]
    target=here/'Vehicle'
    for g in groups:
        shapes=part_map(g)
        check=json.loads((here/g/'check.json').read_text())
        group=doc.addObject('App::DocumentObjectGroup','Parts'+g)
        group.Label=g
        original={r['key']:r for r in check['parts']}
        for key,name,col,pts,fs,offset in json.loads((build/(g+'-review.json')).read_text()):
            q=shapes[key];r=original[key]
            if g.startswith('Pod'):
                a=math.radians(-60)
                pts=[[round(-991+(x+991)*cos(a)+(z-457)*sin(a),5),y,
                      round(457-(x+991)*sin(a)+(z-457)*cos(a),5)] for x,y,z in pts]
                b=q.optimalBoundingBox(False)
                r['size_mm']=[round(v,3) for v in (b.XLength,b.YLength,b.ZLength)]
            if key.startswith('E') and key[:3] in ('E01','E02','E03','E05','E07','E08') or key in ['B13','B16L','B16R']:col='#bc5f36'
            if key.startswith(('L15','L18')):col='#e7871f'
            mesh.append([key,name,col,pts,fs,list(spread(g,key,offset))])
            rows.append(dict(r,group='Vehicle',source_group=g))
            ob=doc.addObject('Part::Feature',key);ob.Label=key+'  '+name;ob.Shape=q
            for field,val in dict(Tracker=r['row'],Status='Unmeasured review only',ReviewGroup=g).items():
                ob.addProperty('App::PropertyString',field,'Open914');setattr(ob,field,val)
            group.addObject(ob);items.append(ob)
    keys={r['key'] for r in rows}
    assert len(items)==len(keys)==297 and keys==set(index)|{'F02N','R17NR','R17NL'}
    (build/'Vehicle-review.json').write_text(json.dumps(mesh))
    del mesh
    if preview:return
    validate_audit()
    doc.recompute()
    target.mkdir(exist_ok=True)
    doc.saveAs(str(target/'Vehicle.FCStd'))
    print('Vehicle native saved',flush=True)
    export_checked(target/'Vehicle.step',items)
    App.closeDocument(doc.Name)
    verify_native(target,rows,keys)
def verify_native(target,rows,keys):
    doc=App.openDocument(str(target/'Vehicle.FCStd'))
    folders=[o for o in doc.Objects if o.TypeId=='App::DocumentObjectGroup']
    assert len(folders)==len(groups)
    shapes={o.Name:o.Shape.copy() for o in doc.Objects if o.TypeId=='Part::Feature'}
    assert set(shapes)==keys and len(shapes)==297
    assert sorted(q.Name for folder in folders for q in folder.Group)==sorted(keys)
    App.closeDocument(doc.Name)
    for r in rows:
        q=verify(shapes[r['key']],r['key'])
        assert abs(q.Volume-r['volume_mm3'])<.002,r['key']
    (target/'check.json').write_text(json.dumps(dict(parts=rows,checks={
        'occurrences':294,'extra_hardware':['F02N','R17NR','R17NL'],'subgroups':groups,'closed_pose':True,
        'overlaps_above_0_01_mm3':0,'limits':'Static study only. No weld, fit, strength, movement or optical validation.'}),indent=2)+'\n')
if __name__=='__main__':assemble('--preview' in sys.argv)
