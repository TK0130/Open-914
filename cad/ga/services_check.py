"""Check rear services against the registered shell and late support set."""
from front_comparison import *

def inspect():
    trial=read_set(dest/'EngineServices.FCStd')
    supports=read_set(dest/'SupportDetails.FCStd')
    exclude=set(data(dest/'supports-check.json')['omitted'])|{'SelectorRod','R10R'}
    omitted=['SelectorRod','R10R','TubC03','TubC05']
    exclude.update(omitted)
    apertures={'HeatTunnel','HeatWall','PumpShelf'}
    refs={**supports,**read_set(dest/'FrontCircuits.FCStd',{'TunnelFeed','TunnelReturn','SleeveFeed','SleeveReturn'})}
    boxes={k:q.optimalBoundingBox(False) for k,q in trial.items() if k not in apertures}
    for k in sorted(set(allkeys)-exclude-set(refs)):
        a,b=limits(k)
        if any(B.XMax>=a[0] and B.XMin<=b[0] and B.YMax>=a[1] and B.YMin<=b[1]
               and B.ZMax>=a[2] and B.ZMin<=b[2] for B in boxes.values()):
            refs[k]=shape(k)
    tests=check({k:v for k,v in trial.items() if k not in apertures},refs)
    print('Checked pairs',len(tests),flush=True)
    gaps={}
    for a,b in [('LinkRod','SupportBar'),('LinkHead','ShiftConsole'),
                ('LinkCup','ShiftBall'),('LinkTube','LinkRing'),('PumpCan','TubR06R'),('HeatDuctL','TubR06L'),('HeatDuctR','TubR06R')]:
        gap=trial[a].distToShape((trial|refs).get(b) or shape(b))[0]
        gaps[a+' '+b]=round(gap,5)
        print(a,b,gap,flush=True)
    assert max(tests.values())<.001 and min(gaps.values())>0
    report=dict(omitted=omitted,apertures=sorted(apertures),tested_mm3=tests,gap_mm=gaps)
    (dest/'services-check.json').write_text(json.dumps(report,indent=2)+'\n')
if __name__=='__main__':inspect()
