"""Windshield to dash trim. Follow the lower return of the existing glass seat."""
from front_comparison import *
from bench import save_study
from assembly import check_fit
from forms import outline
sys.path.insert(0,str(dest.parent/'windshield'))
from shape914 import height,install

def section(y):
    # Arc through (41,0) and (86,+/-620), in the inclined glass frame.
    radius=(620**2+45**2)/90
    u=41+radius-sqrt(radius**2-y**2)
    n=height(u,y)
    # Two rounded gripper legs straddle the turned sheet edge. The wide
    # crowned face lies below the edge, clear of the compressed butyl.
    points=[(-9,-18.3),(-5,-19.8),(-2.9,-19.9),(-2.9,-14.25),
            (-1.53,-14.25),(-1.53,-18.12),(.26,-18.12),(.26,-13.6),
            (1.75,-13.6),(1.75,-19.5),(5,-18.8),(7.6,-16.8),
            (8.05,-17.75),(5.8,-20.65),(1,-22.2),(-4.3,-22.1),(-8.3,-20.3)]
    radii=[.36,5,.34,.65,.65,.34,.34,.7,.7,.6,4,.46,.46,5,12,7,2.3]
    return outline([V(u+du,y,n+dn) for du,dn in points],radii)

def strip_shape():
    wires=[install(section(y)) for y in range(-610,611,61)]
    return Part.makeLoft(wires,True,False,False,5)
if __name__=='__main__':
    q=strip_shape()
    add('DashStrip','Windshield to dash cosmetic strip','P358-52',q,'#27292c',-68*Z,'Lower windshield trim')
    save_study('DashSeal',.035,check_fit)
