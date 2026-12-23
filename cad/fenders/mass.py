"""Independent mass-property audit with adaptive integration over B-spline spans."""
import io,json,sys
from pathlib import Path
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parents[1]/'build/outer-ocp'))
from OCP.BRepGProp import BRepGProp
from OCP.BRepTools import BRepTools
from OCP.BRep import BRep_Builder
from OCP.GProp import GProp_GProps
from OCP.TopoDS import TopoDS_Shape

def measure(q):
    g=GProp_GProps()
    err=BRepGProp.VolumePropertiesGK_s(q,g,1.e-9,True,True,True,False)
    assert err>=0 and g.Mass()>0,err
    return g.Mass(),g.CentreOfMass(),err
build=here.parents[1]/'build'
def volume(tag,suffix):
    q=TopoDS_Shape()
    BRepTools.Read_s(q,io.BytesIO((build/(tag+suffix+'.brp')).read_bytes()),BRep_Builder())
    return measure(q)

report={}
for side in 'LR':
    for label in ('Fender'+side,'FrontSet','Open914'):
        tag=label+'-E01'+side
        if len(sys.argv)>1 and label not in sys.argv[1:]:continue
        v,p,err=volume(tag,'-source')
        w,c,est=volume(tag,'-reopened')
        row=json.loads((build/(tag+'.json')).read_text())
        row.update(brep_mm3=v,step_mm3=w,volume_delta_mm3=abs(v-w),centroid_delta_mm=p.Distance(c),
                   original_estimated_error=err,step_estimated_error=est)
        print(tag,row,flush=True)
        assert row['volume_delta_mm3']<.1 and row['centroid_delta_mm']<.001
        report[tag]=row
if len(report)==6:(here/'curves.json').write_text(json.dumps(report,indent=2)+chr(10))
