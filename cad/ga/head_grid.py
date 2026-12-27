"""1974 US 914 GA. Use the same local XZ grid on the case, cylinders and head."""
from bank_core import *
from shaft_bench import spacing

def grid(half=half_pitch):
    return [(x+(4 if x>0 else -4) if abs(x)>half and z<0 else x,z)
            for x,z in stud_grid(half)]

def counterface(z):return 241. if z>0 else 290.
def post_x():return [s*(half_pitch+m*spacing/2) for s in (-1,1) for m in (1,-1)]

def mounting():
    for index,(x,z) in enumerate(grid(),1):
        length=172.5 if z>0 else 221.5
        end=83+length
        y=counterface(z)
        stud=along(lathe([(0,83),(5.36,83),(6,83.64),(6,104.5),(5.75,105.2),(4.7,106.6),
            (4.7,end-24),(5,end-23.3),(5,end-.65),(4.35,end),(0,end)]))
        washer=along(lathe([(5.4,y),(10.35,y),(10.5,y+.15),(10.5,y+1.85),(10.35,y+2),
            (5.4,y+2),(5.25,y+1.85),(5.25,y+.15)],.04))
        # 021 101 457. Turn the face chamfers on the hex blank. No helical threads.
        h=y+2
        blank=lathe([(5.63,h),(7.25,h),(9.25,h+1.17),(9.25,h+8.89),
                     (7.25,h+10.06),(5.63,h+10.06),(5.1,h+9.53),(5.1,h+.53)])
        nut=along(blank.common(hexagon(15,h-.1,10.26)))
        def write(k,name,row,q,color,dy):
            bank('Grid'+k+str(index),name+' '+str(index),row,moved(q,V(x,0,z)),color,
                 V(x*.12,dy,z*.24),'GA head hardware',bank_x)
        write('Stud',('Upper 172.5' if z>0 else 'Lower 221.5')+' mm head stud',
              'P079-36' if z>0 else 'P079-47',stud,gun,60)
        write('Washer','A10.5 flat washer','P090-22',washer,bright,157)
        write('Nut','M10 cylinder head nut, 15 mm AF','P090-30',nut,turned,195)

if __name__=='__main__':
    mounting()
    save_study('HeadFix',.024,check_fit)
