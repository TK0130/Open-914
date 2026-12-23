"""Independent surface and mass checks for each STEP round trip."""
from pathlib import Path
import sys,json
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'rear'))
keys=['E10','E11','E14L','E14R','G39']
def gauss(q):
    from OCP.BRepGProp import BRepGProp
    from OCP.GProp import GProp_GProps
    g=GProp_GProps()
    err=BRepGProp.VolumeProperties_s(q,g,1e-10,True,False)
    assert g.Mass()>0 and err>=0
    return g.Mass(),g.CentreOfMass(),err
def run(mode,names):
    if mode=='surfaces':from surfaces import compare
    else:
        assert mode=='mass'
        from mass import volume,build
    report={}
    for name in names:
        for k in keys:
            tag=name+'-'+k
            if mode=='surfaces':row=compare(tag)
            else:
                v,p,err=volume(tag,'-source',gauss)
                w,c,est=volume(tag,'-reopened',gauss)
                row=json.loads((build/(tag+'.json')).read_text())
                row.update(brep_mm3=v,step_mm3=w,volume_delta_mm3=abs(v-w),centroid_delta_mm=p.Distance(c),
                           original_estimated_error=err,step_estimated_error=est)
                row['mass_check_passed']=abs(v-w)<.1 and p.Distance(c)<.001
            report[tag]=row
            print(tag,row,flush=True)
    if len(report)==2*len(keys):(here/(mode+'.json')).write_text(json.dumps(report,indent=2)+'\n')
if __name__=='__main__':run(sys.argv[1],sys.argv[2:] or ['Targa','Open914'])
