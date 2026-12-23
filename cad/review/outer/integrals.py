"""Independent mass-property audit with adaptive integration over B-spline spans."""
import io,json,sys,zipfile
from pathlib import Path
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parents[2]/'build/outer-ocp'))
from OCP.BRepGProp import BRepGProp
from OCP.BRepTools import BRepTools
from OCP.BRep import BRep_Builder
from OCP.GProp import GProp_GProps
from OCP.STEPControl import STEPControl_Reader
from OCP.IFSelect import IFSelect_RetDone
from OCP.TopAbs import TopAbs_SOLID
from OCP.TopExp import TopExp_Explorer
from OCP.TopoDS import TopoDS_Shape

def measure(q):
    g=GProp_GProps()
    err=BRepGProp.VolumePropertiesGK_s(q,g,1.e-9,True,True,True,False)
    assert err>=0 and g.Mass()>0,err
    return g.Mass(),g.CentreOfMass(),err
s=STEPControl_Reader()
assert s.ReadFile(str(here/'Outer.step'))==IFSelect_RetDone
s.TransferRoots()
exp=TopExp_Explorer(s.OneShape(),TopAbs_SOLID)
refs=[]
while exp.More():
    refs.append(measure(exp.Current()));exp.Next()
    print('STEP',len(refs),refs[-1][0],refs[-1][-1],flush=True)
report=[]
with zipfile.ZipFile(here/'Outer.FCStd') as z:
    for row in json.loads((here/'check.json').read_text())['parts']:
        key=row['key']
        q=TopoDS_Shape()
        BRepTools.Read_s(q,io.BytesIO(z.read(key+'.Shape.brp')),BRep_Builder())
        v,p,err=measure(q)
        w,c,est=refs.pop(min(range(len(refs)),key=lambda j:p.Distance(refs[j][1])))
        dv,dc=abs(v-w),p.Distance(c)
        print(key,v,dv,dc,err,est,flush=True)
        report.append(dict(key=key,native_mm3=v,step_mm3=w,volume_delta_mm3=dv,centroid_delta_mm=dc,
            native_estimated_error=err,step_estimated_error=est,passed=dv<=.1 and dc<=.001))
assert not refs and len(report)==16
(here/'integration.json').write_text(json.dumps(report,indent=2)+'\n')
assert all(r['passed'] for r in report)

