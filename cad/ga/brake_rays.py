"""Probe axial station differences on the right corner at documented CAD radii."""
from tub_check import *

def run():
    from brake_corner import pieces as corner
    pieces=corner()
    rim=pieces['BWCenterR']
    rows=[]
    # Include the valve opening orientation as well as four spoke phases.
    # The pierced wheel is not a surface of revolution.
    for angle in range(0,360,15):
        wheel=spun(rim,Y,angle,V(1940,0,150))
        for name,radius in [('RCBodyOutR',129.7),('RCPistonOutR',135),('BCCapR',119.7)]:
            ray=line(V(1940-radius,680,150),V(1940-radius,760,150))
            def spans(q):
                return sorted((e.BoundBox.YMin,e.BoundBox.YMax) for e in ray.common(q).Edges)
            inner=spans(wheel)[0][0]
            outer=spans(pieces[name])[-1][1]
            rows.append(dict(degrees=angle,key=name,radius_mm=radius,
                 wheel_inside_y_mm=round(inner,5),part_outside_y_mm=round(outer,5),
                 axial_gap_mm=round(inner-outer,5)))
        print(angle,[r['axial_gap_mm'] for r in rows[-3:]],flush=True)
    (dest/'brakecorner-rays.json').write_text(json.dumps(rows,indent=2)+'\n')
    # One tooth pitch of the offset adjuster, both gears in their saved pose.
    from mount_check import volume
    overlaps=[]
    for i in range(13):
        angle=i*1.5
        driver=spun(pieces['BCPinionR'],Y,-angle*20/12,V(1809.3,0,150))
        wheel=spun(pieces['BCScrollR'],Y,angle,V(1820.3,0,150))
        overlaps.append(round(volume(wheel.common(driver)),7))
        print(angle,overlaps[-1],flush=True)
    (dest/'brakecorner-gears.json').write_text(json.dumps(overlaps,indent=2)+'\n')
    assert min(r['axial_gap_mm'] for r in rows)>0 and max(overlaps)<.001

if __name__=='__main__':run()
