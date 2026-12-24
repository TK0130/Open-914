"""Make per-occurrence tessellations from the saved master. The original solids remain intact."""
import FreeCAD as App,MeshPart,Mesh,Part
from pathlib import Path
import numpy as np,json,sys
here=Path(__file__).resolve().parent
out=here.parents[1]/'build/master-mesh'
out.mkdir(exist_ok=True,parents=True)
doc=App.openDocument(str(here/'Open914.FCStd'))
parts=json.loads((here/'parts.json').read_text())
for i,row in enumerate(parts):
    if len(sys.argv)>1 and row['key'] not in sys.argv[1:]:continue
    obj=doc.getObject(row['native'])
    if row['scan']:m=obj.Mesh
    else:
        fine=row['evidence'] in ('cad/seams/README.md','cad/cabin/README.md','cad/controls/README.md','cad/drive/README.md','cad/ga/README.md') or row['key'].startswith(('PostRail','Sill','C07','C10','B11','B12','G01','G02','G03','G04','G05','G06','Letter','Spring','LidHook','B05','B07','B08','B10','B13','B14','B15','B16','B17','B18','B19','B20','B21','U01','U02','U04')) or row['group'] in ('Front suspension','Steering rack','Steering column','Front calipers and shields','Front brakes','Rear brakes','Front bearings','Seal38 option','Seal40 option','Rear height option','Stock roller')
        m=MeshPart.meshFromShape(Shape=obj.Shape,LinearDeflection=.003 if row["key"].endswith("Scale") else .025 if fine else .20,AngularDeflection=.045 if row['key']=='GAFilterSeal' else .115 if row["evidence"]=="cad/drive/README.md" and "Ball" in row["key"] else .065 if row["key"].endswith("Scale") else .145 if fine or row['key'].startswith(('E01','E10','E11','E12','E13','E14','G39','E02','E08','E09','B06','B01','B02','B03','B04','B09','SeatShell','SeatBase','SeatHead','SeatWing','SeatBack','Sport','Rubber','L15')) else .235,Relative=False)
    if row['evidence']=='cad/seams/README.md':
        # A valid thin solid can still lose a face during meshing.
        assert m.isSolid() and abs(m.Area/obj.Shape.Area-1)<.002,row['key']
        report=dict(closed=m.isSolid(),mesh_area_mm2=m.Area,solid_area_mm2=obj.Shape.Area)
        dest=out.parent/'seams'
        dest.mkdir(exist_ok=True)
        (dest/(row['key']+'-mesh.json')).write_text(json.dumps(report))
    if row['evidence'] in ('cad/cabin/README.md','cad/controls/README.md','cad/drive/README.md','cad/ga/README.md'):
        assert m.isSolid() and abs(m.Area/obj.Shape.Area-1)<.002,row['key']
    vertices,faces=m.Topology
    v=np.asarray(vertices,dtype='float64');f=np.array(faces,dtype=np.int32)
    assert len(f) and np.isfinite(v).all(),row
    np.savez(out/(row['key']+'.npz'),v=v,f=f)
    if i%20==0:print(i,row['key'],len(f),flush=True)
print('Meshed',len(parts))
