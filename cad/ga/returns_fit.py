"""Static trial. Preserve the damper land and the registered front splice."""
from tub_check import *
from rear_shell import tower,side,closing
from consoles import outer,inner

# Highest 10 mm station with at least 8 mm nominal clearance
# to the tire leading tangent and a 62 mm rearward flange.
pivot_x=10*math.floor((1940-323-62-8)/10)

def returns():
    for key,make in [('R06',lambda:rail(join,True,598)),
                     ('R07',lambda:moved(spun(inner(),X,90),V(pivot_x,407,74))),
                     ('R08',lambda:moved(spun(outer(),Y,180),V(pivot_x,643.1,113.1))),
                     ('R12',lambda:tower(True)),('R13',lambda:side(True)),('R14',lambda:closing(True))]:
        right=make()
        if key in ('R06','R13'):
            # Carry the estimated change of rear guard station into both
            # open tail splices. Preserve everything through the axle.
            end=(2660 if key=='R06' else 2668)-197
            right=right.common(box(1000,300,-50,end-1000,520,800))
        print(key,right.optimalBoundingBox(False),len(right.Solids),right.isValid(),flush=True)
        for s in 'RL':
            r=rows[key+s]
            q=right if s=='R' else right.mirror(O,Y)
            add('Fit'+key+s,r['name'],r['row'],q,r['color'],V(*r['offset']),'Rear body trial')
if __name__=='__main__':
    returns()
    save_study('Returns',.035,check_fit)
