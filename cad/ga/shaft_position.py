"""Compare the photographed shaft spacing against the lower head hardware."""
from shaft_bench import *
from port_motion import *
from front_comparison import check

def assess():
    photos=[pitch_estimate([(x+dx,y+dy) for (x,y),dx,dy in zip(picks,delta[:4],delta[4:])])
            for delta in product([-2,2],repeat=8)]
    bench=read_set(dest/'ShaftBench.FCStd')
    keys=set(data(dest/'parts.json'))
    fixed={k for k in keys if k.startswith(('GAStud','GAWasher','GANut','GAAdjust','GALocknut',
            'GASideWasher','GASpread','GAValve','GARetainer','GALock1','GALock2','GASpring'))}
    fixed.update(data(dest/'cuparms.json'))
    fixed.update(data(dest/'pressedbox.json'))
    refs=read_set(dest/'BoxFit.FCStd',fixed)
    crosses=check(bench,refs)
    conflicts={k:v for k,v in crosses.items() if v>.001}
    print('reference',pitch_estimate(picks),min(photos),max(photos),spacing,flush=True)
    print('fixed',len(refs),'pairs',len(crosses),'conflicts',len(conflicts),flush=True)
    report=dict(roots_px=picks,estimated_pitch_mm=pitch_estimate(picks),
        two_px_range_mm=[min(photos),max(photos)],trial_pitch_mm=spacing,
        pairs_mm3=crosses,conflicts_mm3=conflicts)
    (dest/'shaft-position.json').write_text(json.dumps(report,indent=2)+'\n')
if __name__=='__main__':assess()
