"""Four-bar wiper drive in the inclined cowl plane."""
from math import *
origin=(-240.,0.,642.8)
alpha=degrees(atan(.132))

left=104-182j
right=104+182j
gear=201-33j
reach=65.
throw=36.
rod=155.
def solution(a):
    # Select one continuous intersection of the lever and drag-link circles.
    pin=gear+throw*complex(cos(radians(a)),sin(radians(a)))
    v=pin-left
    d=abs(v)
    u=(reach**2+d*d-rod**2)/(2*d)
    end=left+v/d*complex(u,-sqrt(reach**2-u*u))
    assert abs(abs(end-pin)-rod)<1e-7 and abs(abs(end-left)-reach)<1e-7
    return pin,end
def phase(q):return degrees(atan2(q.imag,q.real))

start=255
pin,end=solution(start)
def positions(a):
    p,e=solution(start+a)
    def move(q,r,delta):
        return [delta,q.real,q.imag,r.real-q.real,r.imag-q.imag]
    angle=phase(e-left)-phase(end-left)
    return dict(crank=move(gear,gear,a),link=move(pin,p,phase(e-p)-phase(end-pin)),
                tie=move(end,e,0),left=move(left,left,angle),right=move(right,right,angle))
