"""Crank angles from #1 firing TDC, mm and radians internally. No FreeCAD required."""
from math import sin, cos, pi, sqrt, radians, degrees, atan2
from pathlib import Path
import json

# suffix, piston, firing phase. A/B are mirrored head casting stations.
order={'AL':('LA',0,1),'AR':('RF',180,4),'BR':('RA',360,3),'BL':('LF',540,2)}
# Opening and closing at 1 mm checking lash, operating lash, proxy gross peak.
spec={'I':(348,582,.15,.393*25.4),'E':(137,364,.20,.368*25.4)}
base=14.65   # follower face in the assembled study
def solve(f,y,lo,hi):
    for _ in range(45):
        mid=(lo+hi)/2
        if f(mid)<y:lo=mid
        else:hi=mid
    return (lo+hi)/2

def arm(tag,a):
    # Upper socket rotates about the rocker shaft. The follower slides on Y.
    dx=(-1 if tag[1]=='A' else 1)*(-4 if tag[0]=='I' else 16)+25
    span2=260**2-dx**2
    dy0=sqrt(span2-41.5**2)
    u=50+dy0-318
    dz=69+u*sin(a)-27.5*cos(a)
    dy=sqrt(span2-dz*dz)
    rise=318+u*cos(a)+27.5*sin(a)-dy-50
    return rise,atan2(dz,dy)-atan2(41.5,dy0)

def travel(k,a,lash):
    # In the central section, the leading edge of the tilted adjuster
    # meets either the stem face or the 0.15 mm blend into its chamfer.
    c,s=cos(a),sin(a)
    y=9.5+lash
    edge=y*s+35.8*c-32
    rim=(3.6 if k=='I' else 4.1)-.15*(sqrt(2)-1)
    support=min(edge*s,rim*s+.15*(1-c))
    return 9.5+(32*s+support-y)/c

def law(x):
    if abs(x)>=1:return 0.,0.,0.
    u=x*x
    return (1-u)**3*(1+u),-4*x*(1-u)**2*(1+2*u),-4*(1-u)*(1+u-14*u*u)

def profile(k,letter):
    op,cl,lash,gross=spec[k]
    peak=solve(lambda a:travel(k,a,0),gross,0,.4)
    check=solve(lambda a:travel(k,a,1),0,0,.1)
    tag=k+letter
    h=arm(tag,peak)[0]
    x=solve(lambda x:-law(x)[0],-arm(tag,check)[0]/h,0,1)
    return h,radians((cl-op)/4)/x

# The opposite bank contacts the SAME lobe half a cam revolution later.
# Average the two small socket-offset differences once per valve family.
profiles={k:tuple((a+b)/2 for a,b in zip(profile(k,'A'),profile(k,'B'))) for k in spec}
def lift(tag,deg):
    k=tag[0]
    op,cl,lash,_=spec[k]
    h,w=profiles[k]
    phi=radians((deg-order[tag[1:]][1]-(op+cl)/2+360)%720-360)/2
    rise=h*law(phi/w)[0]
    a=solve(lambda x:arm(tag,x)[0],rise,0,.4) if rise else 0.
    return rise,a,arm(tag,a)[1],max(0.,travel(k,a,lash))

def crown(deg):
    t=radians(deg)
    return 35.5*cos(t)+sqrt(131**2-(35.5*sin(t))**2)+35.2

def reports():
    events={}
    curves={}
    for k,(op,cl,lash,gross) in spec.items():
        h,w=profiles[k]
        for letter in 'AB':
            tag=k+letter+'L'
            phase=order[tag[1:]][1]
            peak=(op+cl)/2
            def pose(t):return lift(tag,t+phase)
            def crossing(side,clearance):
                d=solve(lambda d:-travel(k,pose(peak+d)[1],clearance),0,0,180)
                return round(peak+side*d,5)
            def gap(t):return 210.5-crown(t)-pose(t)[3]
            rows=[pose(i/4) for i in range(2881)]
            # The annular crown reaches the underside of each flat valve.
            # Use the entire 720 degree sweep before refining the minimum.
            t=min(range(2881),key=lambda i:210.5-crown(i/4)-rows[i][3])/4
            lo,hi=t-.25,t+.25
            for _ in range(30):
                a=(2*lo+hi)/3;b=(lo+2*hi)/3
                if gap(a)<gap(b):hi=b
                else:lo=a
            t=(lo+hi)/2
            curves[k+letter]=[[round(v,9) for v in row] for row in rows[::4]]
            r,a,b,l=pose(peak)
            events[k+letter]=dict(check_deg=[crossing(s,1) for s in (-1,1)],
                cold_deg=[crossing(s,lash) for s in (-1,1)],peak_deg=peak,
                tappet_mm=round(r,6),rocker_deg=round(degrees(a),6),lift_mm=round(l,6),
                spring_height_mm=round(39.6-l,6),closest_deg=round(t,6),gap_mm=round(gap(t),6),
                max_contact_offset_mm=round(max(abs(h*law(i/2000)[1]/w) for i in range(2001)),5),
                min_curvature_radius_mm=round(min(base+h*(f+dd/w**2)
                    for f,df,dd in (law(i/2000) for i in range(2001))),5))
    dest=Path(__file__).parent
    (dest/'cycle-events.json').write_text(json.dumps(events,indent=2)+'\n')
    (dest/'cycle-traces.json').write_text(json.dumps(curves,separators=(',',':'))+'\n')
    for k,v in events.items():print(k,v)

if __name__=='__main__':reports()
