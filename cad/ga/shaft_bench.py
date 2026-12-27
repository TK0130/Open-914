"""Rocker support spacing from a collinear row of four stud roots on a three-stud head."""
from bank_core import *
from timing import shaft_y,shaft_z
from math import hypot
from itertools import product

# 870 px version of the AA 039101351E_1 photograph. Use the centers at
# the machined pads, not the projecting ends. A cross ratio cancels
# perspective on the row when both rocker pairs have the same spacing.
picks=((284,596),(493,533),(570,509),(748,456))
def pitch_estimate(pts):
    def length(a,b):return hypot(pts[a][0]-pts[b][0],pts[a][1]-pts[b][1])
    return 2*half_pitch*sqrt(length(0,1)*length(2,3)/(length(0,2)*length(1,3)))
spacing=round(pitch_estimate(picks))
def fixing():
    # Nominal M10 and M7 envelopes with short reliefs and turned leads.
    return along(lathe([(0,287.5),(4.22,287.5),(5,288.28),(5,302.8),
        (4.55,303.25),(4.55,304.55),(3.5,305.6),(3.5,325.5),(3.22,326),
        (3.22,326.8),(3.5,327.15),(3.5,339.95),(2.95,340.5),(0,340.5)],.10))

def make():
    def emit(key,title,row,q,c,d):
        bank('Bench'+key,title,row,q,c,d,'GA shaft fixture',bank_x)
    for s,st in [(-1,'A'),(1,'B')]:
        center=s*half_pitch
        edge=spacing/2+8.5
        shaft=turn([(3.3,-edge),(9.38,-edge),(9.98,-edge+.6),(9.98,-14.1),(9.5,-13.3),
                    (9.5,13.3),(9.98,14.1),(9.98,edge-.6),(9.38,edge),(3.3,edge)],.15)
        holes=[]
        for j,m in enumerate((-1,1),1):
            u=s*m*spacing/2
            holes.append(bore(u,-12,0,3.62,24))
            holes.append(cyl(s*((40 if j==1 else 84)-half_pitch),0,-12,1.25,24))
            x=center+u
            label=st+str(j)
            spread=V(m*s*62,70,0)
            block=card(305.9,x,shaft_z,15.2,25,3,24.7)
            block=trim(block,[axle(x-9,shaft_y,shaft_z,10.05,18),bore(x,304,shaft_z,3.63,29),
                Part.makeCone(4.22,3.63,.59,V(x,305.9,shaft_z),Y)])
            emit('Block'+label,'Drilled rocker bearing '+label,'P093-16',block,alloy,spread)
            emit('Stud'+label,'53 mm stepped M10 / M7 rocker stud '+label,'P090-15',
                moved(fixing(),V(x,0,shaft_z)),gun,V(0,-94,0))
            washer=ring(6.2,3.6,330.7,1.7).cut(box(3,-.45,330,5,.9,4))
            nut=hexagon(11,332.5,5.5).cut(cyl(0,0,332,3.56,7))
            for part,name,row,q,dy in [('Ring','B7 lock washer','P090-18',washer,86),('Nut','M7 rocker nut','P090-20',nut,116)]:
                emit(part+label,name+' '+label,row,moved(along(q),V(x,0,shaft_z)),turned,V(0,dy,0))
        emit('Shaft'+st,'Cross-drilled rocker shaft '+st,'P093-12',
            moved(trim(shaft,holes),V(center,shaft_y,shaft_z)),turned,V(100*s,6,0))
    save_study('ShaftBench',.022,check_fit)
if __name__=='__main__':make()
