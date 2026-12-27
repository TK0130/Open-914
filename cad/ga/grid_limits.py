"""Bound a vertical-only correction using actual solid sections at #3 firing TDC."""
from grid_heads import *
from front_comparison import read_set
from math import sqrt

def intervals(q,a,b,axis):
    edges=Part.makeLine(datum+V(*a),datum+V(*b)).common(q).Edges
    return sorted(sorted((v.Point-datum)[axis] for v in e.Vertexes) for e in edges)
def examine():
    bench=read_set(dest/'ShaftBench.FCStd')
    hardware=read_set(dest/'HeadFix.FCStd')
    gear=read_set(dest/'PortFit.FCStd',{'GARetainerIBR'})
    # Mid-plane of a full-thickness lower washer. Both diameters must
    # be present here for the circular contact bound to apply.
    x0=bank_x+14.25
    x1=bank_x+half_pitch-spacing/2
    def radial(q,x,z):
        return intervals(q,(x,291,z),(x+14,291,z),0)[-1][-1]-x
    rw=radial(hardware['GAGridWasher5R'],x0,-39)
    rs=radial(bench['GABenchStudB1R'],x1,shaft_z)
    lower=-39+sqrt((rw+rs)**2-(x1-x0)**2)
    # Take a vertical line just outside the oil drilling, inside the
    # retainer rim and through the full diameter of the shaft journal.
    x=bank_x+40+1.30
    a=(x,317.35,-46);b=(x,317.35,24)
    shaft=intervals(bench['GABenchShaftBR'],a,b,2)
    cap=intervals(gear['GARetainerIBR'],a,b,2)
    upper=shaft_z+cap[0][0]-shaft[-1][-1]
    result=dict(washer_radius_mm=rw,stud_radius_mm=rs,center_offset_mm=x1-x0,
        line_xy_mm=list(a[:2]),shaft_z_mm=shaft,retainer_z_mm=cap,
        min_z_from_washer_mm=lower,max_z_from_retainer_mm=upper,interval_mm=upper-lower)
    print(result,flush=True)
    (dest/'grid-limits.json').write_text(json.dumps(result,indent=2)+'\n')
if __name__=='__main__':examine()
