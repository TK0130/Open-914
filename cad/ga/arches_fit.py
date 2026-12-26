"""Re-register the folded crown and aperture on the saved rear wheel axis."""
from tub_check import *
from arches import sector,cheek
def make():
    for k,q in [('U14',sector(372,150)),('U15',cheek(150))]:
        for s in 'RL':
            r=rows[k+s]
            add('Fit'+k+s,r['name'],r['row'],q if s=='R' else q.mirror(O,Y),r['color'],
                V(*r['offset']),'Rear wheelhouse trial')
if __name__=='__main__':
    make()
    save_study('Arches',.035,check_fit)
