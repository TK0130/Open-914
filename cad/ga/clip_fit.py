"""Register seated retainers in the revised rocker housing with no old bearing blocks."""
from clip_set import *

def inspect():
    before=get('RailFit')
    fixed={k:q for k,q in before.items() if not k.startswith('GABenchBlock')}
    new=get('ClipSet')
    assert len(fixed)==212 and len(new)==12
    tests=check(new,fixed)
    print('pairs',len(tests),max(tests.values()),flush=True)
    out={}
    for h in 'RL':
        bail=new['GAClipBail'+h]
        spring=new['GAClipSpring'+h]
        gaps={k:spring.distToShape(q)[0] for k,q in {**new,**fixed}.items()
              if k.endswith(h) and k.startswith(('GAClipBlock','GASlopeTube'))}
        out[h]=dict(spring_mm=gaps,pin_radial_mm=bail.distToShape(fixed['GARailHead'+h])[0],
                    bail_mm=bail.distToShape(fixed['GARailCover'+h])[0])
        print(h,out[h],flush=True)
    (dest/'clip-fit.json').write_text(json.dumps(dict(pairs_mm3=tests,contact=out),indent=2)+'\n')
    assert max(tests.values())<.001
    save('ClipFit',{**fixed,**new},[k.lower() for k in groups]+
         ['linkgear','railbox','railarms','clipset'],'ga-retaining-wires')
if __name__=='__main__':inspect()
