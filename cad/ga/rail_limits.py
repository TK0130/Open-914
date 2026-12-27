"""Bound the upper edge using the full uncanted coil and retainer envelope."""
from rail_fit import *
from valves import coil_radius,wire,spring_base,tip
from math import sin,radians
def inspect():
    walls=get('RailBox')
    radius=17.1
    assert radius>max(17,coil_radius+wire/2)
    out={}
    for h,s in [('R',1),('L',-1)]:
        axis=V(0,s*cos(kin.tilt),-sin(kin.tilt))
        for code,x,p,n in tracks(bank_x):
            foot=seat_axis(s)+s*(bank_x+x)*X
            # Start 0.1 mm beyond the ground seat to exclude intentional seating.
            env=Part.makeCylinder(radius,tip-spring_base-.1,foot+(spring_base-face_plane+.1)*axis,axis)
            row={}
            for stem in ['Head','Cork','Cover']:
                wall=walls['GARail'+stem+h]
                d=env.distToShape(wall)[0]
                row[stem]=[d,volume(env,wall) if d<.00001 else 0]
            out[code+h]=row
            print(code+h,row,flush=True)
    (dest/'rail-limits.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':inspect()
