"""Extract horizontal sections and verify dimensions on the reopened GA document."""
from valves import *
doc=App.openDocument(str(dest/'GA20.FCStd'))
shapes={o.Name:o.Shape for o in doc.Objects}
rows={};sections={}
cut_plane=datum.z+3
def cut(k):
    result=[]
    for w in shapes[k].slice(Z,cut_plane):
        assert w.isClosed(),k
        result.append([[round(p.y,5),round(p.x,5)] for p in w.discretize(Deflection=.006)])
    assert result,k
    return result
sections['GAHeadR']=cut('GAHeadR')
for side in 'RL':
    for letter in 'AB':
        for kind,(x,r,stem,od,length,seat,throat) in types.items():
            tag=kind+letter+side
            keys=['GA'+p+tag for p in ['Valve','Insert','Guide','Retainer','Lock1','Lock2','Spring']]
            if tag.endswith('BR'):
                for k in keys:sections[k]=cut(k)
            valve,insert,guide,cup,a,b,spring_part=[shapes[k] for k in keys]
            vb,ib,gb,cb,sb=[p.optimalBoundingBox(False) for p in (valve,insert,guide,cup,spring_part)]
            assert max(abs(box.Center.x-vb.Center.x) for box in (ib,gb,cb,sb))<.01
            assert abs(vb.Center.z-cut_plane)<1e-5
            def cylinder(shape):
                return max((f for f in shape.Faces if isinstance(f.Surface,Part.Cylinder)),key=lambda f:f.BoundBox.YLength)
            stem_d=2*cylinder(valve).Surface.Radius
            bore_d=2*cylinder(guide).Surface.Radius
            metrics=[vb.XLength,stem_d,vb.YLength,bore_d,gb.YLength,ib.XLength,sb.XLength,sb.YLength]
            target=[r*2,stem*2,117,stem*2+.09,length,seat,34.06,39.6]
            assert max(abs(a-b) for a,b in zip(metrics,target))<.01,(tag,metrics)
            data=dict(zip(('head','stem','length','guide_bore','guide_length','insert_od','spring_od','spring_height'),map(lambda v:round(v,4),metrics)))
            for i,(part,other) in enumerate([(valve,insert),(guide,valve),(a,b),(a,cup),(a,valve),(cup,valve)]):
                d=part.distToShape(other)[0]
                assert (2<d<3 if i==5 else 0<d<.25),(tag,i,d)
                data[['cone_gap','guide_gap','split_gap','keeper_taper_gap','groove_gap','retainer_gap'][i]]=round(d,6)
            data['axis_x']=round(vb.Center.x,4)
            rows[tag]=data
            print(tag,data,flush=True)
(stage/'valve-cuts.json').write_text(json.dumps(sections))
(dest/'valve-dimensions.json').write_text(json.dumps(rows,indent=2)+'\n')
App.closeDocument(doc.Name)
