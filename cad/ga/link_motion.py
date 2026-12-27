"""Type 4 trial linkage. Dimensions in mm, crank input in degrees."""
from math import radians, degrees, atan2, cos, sin, sqrt
from pathlib import Path
import json
from cycle import spec,order,profiles,solve,law,crown

tilt=radians(12.5)
radius=12.0
pivot_y,pivot_z=318.,-64.
ball_z=-91.
# N along the outward valve axis. T points up in the rocker plane.
A=117-107.5*cos(tilt)-60*sin(tilt)
B=60*cos(tilt)-107.5*sin(tilt)
def rod(tag,a):
    dx=(-1 if tag[1]=='A' else 1)*(-4 if tag[0]=='I' else 16)+25
    span=260**2-dx**2
    initial=ball_z+98
    u=50+sqrt(span-initial**2)-pivot_y
    v=ball_z-pivot_z
    z=pivot_z+98+u*sin(a)+v*cos(a)
    reach=sqrt(span-z*z)
    return pivot_y+u*cos(a)-v*sin(a)-reach-50,atan2(z,reach)-atan2(initial,sqrt(span-initial**2))
def geometry(tag,a):
    # The crown center is on the valve centerline at rest. Until the
    # contact point leaves the flat stem tip, contact is sphere-to-plane.
    u=A+spec[tag[0]][2]+radius
    return A+radius-u*cos(a)+B*sin(a),u*sin(a)+B*(cos(a)-1)
def fitting(tag):
    # Aim the screw parallel to the stem at half of actual net lift.
    peak=solve(lambda a:rod(tag,a)[0],profiles[tag[0]][0],0,.4)
    half=solve(lambda a:geometry(tag,a)[0],geometry(tag,peak)[0]/2,0,peak)
    return peak,half
def lift(tag,angle):
    op,cl=spec[tag[0]][:2]
    h,w=profiles[tag[0]]
    phi=radians((angle-order[tag[1:]][1]-(op+cl)/2+360)%720-360)/2
    rise=h*law(phi/w)[0]
    a=solve(lambda t:rod(tag,t)[0],rise,0,.4) if rise else 0.
    return rise,a,rod(tag,a)[1],max(0.,geometry(tag,a)[0])
def calculate():
    table={};events={}
    for family in 'IE':
        for station in 'AB':
            tag=family+station+'L'
            phase=order[tag[1:]][1]
            peak,half=fitting(tag)
            rows=[lift(tag,phase+i/4) for i in range(2881)]
            table[tag[:2]]=[[round(q,10) for q in row] for row in rows[::4]]
            offsets=[geometry(tag,a)[1] for _,a,_,v in rows if v>0]
            op,cl=spec[family][:2]
            check=solve(lambda a:geometry(tag,a)[0]+spec[family][2]-1.,0.,0.,peak)
            h,w=profiles[family]
            width=degrees(w)*2*solve(lambda u:-law(u)[0],-rod(tag,check)[0]/h,0,1)
            events[tag[:2]]=dict(peak_deg=(op+cl)/2,opening_deg=(op+cl)/2-width,
                closing_deg=(op+cl)/2+width,rock_deg=degrees(peak),aim_deg=degrees(half),
                lift_mm=geometry(tag,peak)[0],cold_mm=-geometry(tag,0)[0],
                max_stem_offset_mm=max(map(abs,offsets)),max_crown_offset_mm=radius*sin(max(half,peak-half)),
                samples=len(rows))
            print(tag,events[tag[:2]])
    folder=Path(__file__).parent
    (folder/'link-events.json').write_text(json.dumps(events,indent=2)+'\n')
    (folder/'link-traces.json').write_text(json.dumps(table,separators=(',',':'))+'\n')
if __name__=='__main__':calculate()
