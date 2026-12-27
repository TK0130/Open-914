"""Check full-stroke poppet envelopes and lifted retainer-to-guide positions."""
from link_fit import *
from valves import types
from timing import tunnel

def examine():
    gear=get('InclinedGear')
    heads=get('InclinedHeads')
    barrels=get('GridBarrels')
    cycles=data(dest/'inclined-cycle.json')
    out={}
    for tag,r in cycles.items():
        r['peak_mm']=kin.geometry(tag,kin.fitting(tag)[0])[0]
        s=1 if tag[-1]=='R' else -1
        h=tag[-1]
        x,rad,stem,*_=types[tag[0]]
        foot=seat_axis(s)+s*(bank_x+x*(-1 if tag[1]=='A' else 1))*X
        axis=V(*r['unit'])
        head=heads['GASlopeHead'+h]
        valve=gear['GASlopeValve'+tag]
        cap=gear['GASlopeRetainer'+tag]
        guide=gear['GASlopePortGuide'+tag]
        seat=gear['GASlopeInsert'+tag]
        # Bound the full-diameter disc down to the 45 degree bevel and
        # include some extra travel above the largest sampled lift.
        disc=tunnel(foot,axis,-10.25,12.1,rad)
        barrel=barrels['GAGridBarrel'+h+('F' if (tag[1]=='A')==(s>0) else 'A')]
        row=dict(disc_head_mm3=volume(disc,head),disc_barrel_mm3=volume(disc,barrel))
        for name,lift in [('half',r['peak_mm']/2),('peak',r['peak_mm'])]:
            moved_valve=moved(valve,-lift*axis)
            g=moved(cap,-lift*axis).distToShape(guide)[0]
            row[name]=dict(retainer_guide_mm=g,head_mm3=volume(moved_valve,head),
                           seat_mm3=volume(moved_valve,seat),guide_mm3=volume(moved_valve,guide))
        print(tag,row,flush=True)
        out[tag]=row
    (dest/'link-stroke.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':examine()
