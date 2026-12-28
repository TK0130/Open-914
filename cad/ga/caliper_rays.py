"""Probe axial station differences on the right corner at documented CAD radii."""
from tub_check import *

def run():
    pieces=read_set(dest/'RearCalipers.FCStd')
    rim=shape('SportRR')
    rows=[]
    # Include the valve opening orientation as well as four spoke phases.
    # The pierced wheel is not a surface of revolution.
    for angle in range(0,360,15):
        wheel=spun(rim,Y,angle,V(1940,0,150))
        for name,radius in [('RCBodyOutR',129.7),('RCPistonOutR',135)]:
            ray=line(V(1940-radius,680,150),V(1940-radius,760,150))
            def spans(q):
                return sorted((e.BoundBox.YMin,e.BoundBox.YMax) for e in ray.common(q).Edges)
            inner=spans(wheel)[0][0]
            outer=spans(pieces[name])[-1][1]
            rows.append(dict(degrees=angle,key=name,radius_mm=radius,
                 wheel_inside_y_mm=round(inner,5),part_outside_y_mm=round(outer,5),
                 axial_gap_mm=round(inner-outer,5)))
        print(angle,[r['axial_gap_mm'] for r in rows[-2:]],flush=True)
    (dest/'rearcalipers-rays.json').write_text(json.dumps(rows,indent=2)+'\n')
if __name__=='__main__':run()
