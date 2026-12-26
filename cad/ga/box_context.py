"""Check revised parts against the registered car before enabling a vehicle comparison."""
from box_fit import *
from hanger_check import screen
def omissions():
    result=set('AuxGAAirIn AuxGAAirOut AuxGABend AuxGACup AuxGADistributor AuxGASlide AuxGAUpper FlowBranchL FlowPipeL GACrank GasBridge GasDelivery GasReturn GasStart GasToReg TBHousing'.split())
    for side in 'LR':
        result.update(k+side for k in ('GAHead','GATin','RegCase','HXUpper'))
        for a in 'AB':
            result.update(k+a+side for k in ('HungHXPipe','GABarrel'))
            for valve in 'IE':
                result.update('GA'+k+valve+a+side for k in ('Lever','Push','SealInner','SealOuter','Tube'))
    return result
if __name__=='__main__':
    refs,new=install()
    car=zipfile.ZipFile(dest/'InductionDrive.FCStd')
    old=omissions()
    prior=set(names(car))
    assert len(old)==72 and old<=prior,old-prior
    base=data(dest/'bank-service-offsets.json')
    former=set(data(dest/'bank-offsets.json'))|set(base)
    for t in ['bankcore','bankcylinders','bankheads','bankintake','bankexhaust','bankrods','bankleads','bankfuel','bankcooling']:
        former.update(data(dest/(t+'.json')))
    assert len(former)==582
    # Screen against installed car geometry, excluding the prior engine and
    # alternate legacy masters that are absent from the installed assembly.
    test={k:q for k,q in refs.items() if k in new or k.startswith(('GAOffset','GAPathTin','GAPathPipe',
        'GAPathBranch','GAPathGas','GAPathSignal','GAPathWire','Fire','GABreathe','GAPad','InRunner','GasRail'))}
    omitted=old|former
    excluded=set(data(dest/'supports-check.json')['omitted'])|set(data(dest/'services-check.json')['omitted'])
    active=(prior|set(allkeys))-omitted-excluded
    print('context',len(active),len(test),flush=True)
    checks,targets=screen(test,car,omitted)
    conflicts={k:v for k,v in checks.items() if v>.001}
    print('pairs',len(checks),len(conflicts),flush=True)
    report=dict(replaced=sorted(old),candidates=sorted(test),references=sorted(targets),
                pairs_mm3=checks,conflicts_mm3=conflicts)
    (dest/'box-context.json').write_text(json.dumps(report,indent=2)+'\n')
