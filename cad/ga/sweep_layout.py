"""Kinematic layout of the wipers. Measured coordinates are still needed."""
import numpy as np
from math import sin,cos,radians,atan2,degrees,hypot
from wipe_path import alpha,origin,positions
from functools import lru_cache

def axes(a):
    c,s=cos(radians(a)),sin(radians(a))
    return np.array([[c,0,-s],[0,1,0],[s,0,c]])
C=axes(alpha)
W=axes(34)
glass=np.array([-70.,0,637])
# Same quartic as windshield/shape914.py. Coordinates are in the glazing plane.
def crown(u,y):
    t=(u-8)/732
    r=(y/677)**2*(1+.235*t)
    return 4+(31-21*t+32*t*(1-t))*(1-r)*(1+.55*r)
def unit(q):return q/np.linalg.norm(q)
def cross(a,b):return unit(np.cross(a,b))
def pane(p):return W.T@(p-glass)
def unitframe(x,y,z):return np.column_stack([x,y,z])
# Driver-side park. u, transverse station, blade angle in the screen plane.
rest={'L':(154.,-459.,11.),'R':(178.,-147.,12.)}
ball=29.
def setup(hand):
    u,y,a=rest[hand]
    p=origin+C@[104.,-182 if hand=='L' else 182.,15.]
    target=glass+W@[u,y,crown(u,y)+ball]
    d=C.T@(target-p)
    return p,atan2(d[1],d[0]),np.linalg.norm(d-[33*d[0]/hypot(*d[:2]),33*d[1]/hypot(*d[:2]),3.])
@lru_cache(None)
def placement(hand,deg=0):
    p,a,length=setup(hand)
    sweep=positions(deg)['left'][0]
    a+=radians(sweep)
    radial=C@[cos(a),sin(a),0]
    side=C@[-sin(a),cos(a),0]
    head=unitframe(radial,side,C[:,2])
    hinge=p+head@[33,0,3]
    def tip(t):return hinge+length*(cos(t)*radial+sin(t)*C[:,2])
    lo,hi=-.6,1.1
    for _ in range(48):
        t=(lo+hi)/2
        u,y,z=pane(tip(t))
        if z<crown(u,y)+ball:lo=t
        else:hi=t
    joint=tip(t)
    assert abs(z-crown(u,y)-ball)<1e-6
    x=unit(joint-hinge)
    arm=unitframe(x,side,cross(x,side))
    # Constrain the wiping edge to the glazing graph. Pitch the bridge
    # through the two end heights, allowing the lip to take up the bow.
    b=radians(rest[hand][2]+sweep)
    du,dy=sin(b),-cos(b)
    s=(crown(u+175*du,y+175*dy)-crown(u-175*du,y-175*dy))/350
    blade=W@np.array([[du,-dy,0],[dy,du,0],[0,0,1.]])@axes(degrees(atan2(s,1)))
    return {'head':(head,p),'arm':(arm,hinge),'blade':(blade,joint),'slope':s,
            'contact':(u,y,du,dy),'pitch':degrees(t)}
def move(hand,part,deg):
    a,p=placement(hand)[part]
    b,q=placement(hand,deg)[part]
    r=b@a.T
    return r,q-r@p
