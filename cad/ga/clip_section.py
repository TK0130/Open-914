"""Section the actual receiver bodies through the original right forward inlet tube axis."""
from clip_path import *
from math import atan2,degrees

def inspect():
    base=get('RailFit')
    # Keep the far half of each receiver. The fitted tube and rings remain intact.
    window=Part.makeBox(25,295,57,origin+V(-25,-15,-25))
    window=spun(window,Z,-degrees(atan2(n.x,n.y)),origin)
    for stem,row in [('Case','P077-08'),('Head','P089-46')]:
        source=('GASlope' if stem=='Case' else 'GARail')+stem+'R'
        section=base[source].common(window)
        print(stem,len(section.Solids),[round(s.Volume,3) for s in section.Solids],flush=True)
        assert len(section.Solids)==1
        add('GASection'+stem+'IAR','Section through '+stem.lower()+' tube register',row,
            section.Solids[0],alloy,V(0,0,0),'GA tube sections')
    save_study('TubeSection',.024,check_fit)
if __name__=='__main__':inspect()
