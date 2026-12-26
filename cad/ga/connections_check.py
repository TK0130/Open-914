"""Compare added parts in registered vehicle coordinates and keep trial interferences explicit."""
from front_comparison import *
from front_bay_check import planar

def inspect():
    trial=read_set(dest/'RearConnections.FCStd')
    installed=zipfile.ZipFile(dest/'ExhaustDrive.FCStd')
    obsolete={'PumpShelf','TunnelReturn','LinkCup','JointNutL3','JointWasherL3','JointNutR1','JointWasherR1'}
    exclude=set(data(dest/'supports-check.json')['omitted'])|set(data(dest/'services-check.json')['omitted'])
    refs={}
    boxes=[q.optimalBoundingBox(False) for k,q in trial.items() if k!='RouteShelf']
    # Compare every new part except the cut-only shelf with the registered
    # car. Use the stored triangulations solely to shortlist candidates.
    keys=set(names(installed))
    for k in sorted((keys|set(allkeys))-exclude-obsolete):
        file=stage/(k+'.npz')
        if k in allkeys:a,b=limits(k)
        else:
            with np.load(file) as m:
                a,b=m['v'].min(0)-1,m['v'].max(0)+1
        if any(B.XMax>=a[0] and B.XMin<=b[0] and B.YMax>=a[1] and B.YMin<=b[1]
               and B.ZMax>=a[2] and B.ZMin<=b[2] for B in boxes):
            refs[k]=unpack(installed,k) if k in keys else shape(k)
    tests=check({k:q for k,q in trial.items() if k!='RouteShelf'},refs)
    print('Checked',len(tests),flush=True)
    model={**trial,**refs}
    seats={k:planar(model['BraceTrial'],model[k]) for k in ['HXRearL','HXRearR','BraceWasherL3','BraceWasherR1']}
    seats['AuxPad R10L']=planar(model['AuxPad'],model['R10L'])
    conflicts={k:v for k,v in tests.items() if v>.001}
    print('Contacts',seats,'conflicts',conflicts,flush=True)
    assert set(conflicts)=={'BraceTrial ForkCover'} and min(seats.values())>0
    report=dict(contacts_mm2=seats,tested_mm3=tests,comparison_only=conflicts,
                replaced=['TunnelReturn','PumpShelf','LinkCup'])
    (dest/'connections-check.json').write_text(json.dumps(report,indent=2)+'\n')
if __name__=='__main__':inspect()
