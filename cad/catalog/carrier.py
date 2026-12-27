"""Export service assemblies as named solids with one browser entry per service number."""
from records import here,root,save,json
from body_tools import v,App,Part,export_checked
import MeshPart,sys
import numpy as np
sys.path.insert(0,str(here.parent/'front-bearings'))
from build_parts import bearing
import ring_parts,plain
from deep import deep_groove,audit_deep

def export_bearings(title,items):
    doc=App.newDocument(title)
    result={}
    mapped={}
    for i,(key,item) in enumerate(items):
        p=item['dimensions']
        deep=title=='GeneratorBearings'
        radial=title=='RadialSeals'
        rings=title in ('OilControl','RingPack')
        mains=title=='MainSets'
        rear=title=='RearBearing'
        if rear:
            import wheel_bearing
            bodies,name=wheel_bearing.package(p)
            audit=dict(angularContact=True,sectionEstimated=True)
        elif mains:
            bodies,name=plain.kit(p)
            audit=dict(positions=4)
        elif rings:
            bodies,name=ring_parts.assembly(p)
            audit=dict(sectionEstimated=True)
        elif radial:
            from radial import make_seal,audit_seal
            bodies,audit=make_seal(p)
            name=p['application']+' seal %d x %d x %d'%(p['bore'],p['outside'],p['height'])
        elif deep:
            bodies=deep_groove(p)
            name='Generator bearing '+p['series']+' sealed reference'
            audit=dict(ballDiameter=p['ball'],pitchDiameter=p['pitch'],raceRadius=p['ball']*p['osculation'])
        else:
            bodies,audit,*_=bearing(key,dict(p,row=item['rows'][0],number=item['number']))
            name='Differential carrier bearing 32010X'
        shapes,vertices,faces=[],[],[]
        labels=[]
        for role,s,color,_ in bodies:
            label=key+'  '+role
            s.translate(v(0,-90*i,0) if mains or rear else v((i%3)*104,-(i//3)*104,0) if rings else v(i*94,0,0) if radial else v(i*48,0,0) if deep else v(i*90,0,-8.75))
            obj=doc.addObject('Part::Feature',key+role)
            obj.Label=label
            obj.Shape=s
            assert len(s.Solids)==1 and s.isValid()
            for k,val in dict(PartNumberPET=item['number'],Tracker=' '.join(item['rows']),
                              DisplayColor=color,CADCategory='image reference CAD',
                              EvidencePath='cad/catalog/README.md',DimensionsMM=json.dumps(p)).items():
                obj.addProperty('App::PropertyString',k,'Open914')
                setattr(obj,k,val)
            linear,angular=(.028,.26) if rings or mains or rear else (.035,.35) if radial else (.015,.16)
            m=MeshPart.meshFromShape(Shape=s,LinearDeflection=linear,AngularDeflection=angular,Relative=False)
            assert m.isSolid()
            vs,fs=m.Topology
            faces.append(np.asarray(fs,dtype=np.int32)+sum(map(len,vertices)))
            vertices.append(np.asarray(vs))
            labels.append(role)
            shapes.append(s)
            mapped[obj.Name]=(key,role)
        bb=Part.makeCompound(shapes).optimalBoundingBox(False)
        counts=list(map(len,faces))
        if rear:
            n=p['perRow']
            zones=counts[:9]+[sum(counts[9:9+n]),sum(counts[9+n:])]
        elif radial or rings or mains:zones=counts
        elif deep:
            n=p['count']
            zones=counts[:6]+[sum(counts[6:6+n]),sum(counts[6+n:])]
        else:zones=counts[:3]+[sum(counts[3:])]
        result[key]=dict(**item,name=name,color=bodies[0][2] if radial or rings else '#a7b5c1',volume=sum(s.Volume for s in shapes),
                         lo=[bb.XMin,bb.YMin,bb.ZMin],hi=[bb.XMax,bb.YMax,bb.ZMax],
                         components=labels,bearingFaces=zones,
                         audit=audit,exchange=[0,0])
        np.savez(root/'build/catalog'/(key+'.npz'),v=np.concatenate(vertices),f=np.concatenate(faces))
    doc.recompute()
    native=here/(title+'.FCStd')
    doc.saveAs(str(native))
    imported={key:{} for key in result}
    def compare(path,objname,a,b,dv,dc):
        key,role=mapped[objname]
        assert len(b.Solids)==1 and b.isValid()
        result[key]['exchange']=[max(i,j) for i,j in zip(result[key]['exchange'],(dv,dc))]
        imported[key][role]=b
    export_checked(here/(title+'.step'),doc.Objects,compare)
    App.closeDocument(doc.Name)
    doc=App.openDocument(str(native))
    assert len(doc.Objects)==len(mapped)
    for obj in doc.Objects:
        key,role=mapped[obj.Name]
        assert obj.Shape.isValid()
        if rear and role.startswith('Cage'):
            # Default OCC quadrature drifts at the spherical window trims.
            # Keep raw deltas and require empty two-way solid differences.
            a,b=obj.Shape.Solids[0],imported[key][role]
            differences=[len(x.cut(y).Solids) for x,y in [(a,b),(b,a)]]
            assert differences==[0,0] and abs(a.Volume-b.Volume)<.08
            assert (a.CenterOfMass-b.CenterOfMass).Length<.0002
            result[key].setdefault('difference',{})[role]=differences
        elif mains:
            result[key].setdefault('difference',{})[role]=plain.compare_shell(obj.Shape.Solids[0],imported[key][role])
        else:assert abs(obj.Shape.Volume-imported[key][role].Volume)<.001
    App.closeDocument(doc.Name)
    for key,parts in imported.items():
        assert set(parts)==set(result[key]['components'])
        if title=='RearBearing':
            result[key]['stepCheck']=wheel_bearing.audit(parts,result[key]['dimensions'])
            continue
        if title=='MainSets':
            result[key]['stepCheck']=plain.audit(parts,result[key]['dimensions'])
            continue
        if title in ('OilControl','RingPack'):
            result[key]['stepCheck']=ring_parts.audit(parts,result[key]['dimensions'])
            print(key,result[key]['stepCheck'],flush=True)
            continue
        if title=='RadialSeals':
            result[key]['stepCheck']=audit_seal(parts,result[key]['dimensions'])
            print(key,result[key]['stepCheck'],flush=True)
            continue
        if title=='GeneratorBearings':
            result[key]['stepCheck']=audit_deep(parts,result[key]['dimensions'])
            print(key,result[key]['stepCheck'],flush=True)
            continue
        cone,cup,cage=(parts[t] for t in ('Cone','Cup','Cage'))
        def bounds(s):
            return s.optimalBoundingBox(False)
        for body,r in [(cone,25),(cup,40)]:
            assert any(isinstance(f.Surface,Part.Cylinder) and abs(f.Surface.Radius-r)<1.e-6 for f in body.Faces)
        for ref,actual in [(20,bounds(cone).ZLength),(15.5,bounds(cup).ZLength),
                           (20,bounds(cone).ZMax-bounds(cup).ZMin),
                           (2.5,bounds(cone).ZMin-bounds(cage).ZMin),
                           (.5,bounds(cone).ZMax-bounds(cage).ZMax)]:
            assert abs(ref-actual)<1.e-5,(ref,actual)
        rollers=[s for k,s in parts.items() if k.startswith('Roller')]
        checks=[]
        for j,s in enumerate(rollers):
            # STEP contact on both generators. A deliberate cage clearance
            # keeps the through windows independent of roller end radii.
            checks.append([s.distToShape(q)[0] for q in (cone,cup,cage,rollers[j-1])])
            assert max(checks[-1][:2])<1.e-5 and min(checks[-1][2:])>.02,checks[-1]
        result[key]['stepCheck']=dict(rollers=len(checks),maxRaceGap=max(max(a[:2]) for a in checks),
            minPocket=min(a[2] for a in checks),minNeighbor=min(a[3] for a in checks),
            cageRingGaps=[cage.distToShape(q)[0] for q in (cone,cup)])
        print(key,result[key]['stepCheck'],flush=True)
    save(here/(title+'.json'),result)
