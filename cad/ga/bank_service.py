"""Service assembly based on BankFit. Old tin, LH branch, J-pipe and pressure line are excluded."""
from bank_check import *
from front_bay_check import planar
studies=['BankCooling','BankRods','BankLeads','BankFuel']
sources=tables+[t.lower() for t in studies]+['cooling','ignition','plugleads','vacuumunits',
    'plugseats','airbox','engineservices','supportdetails','rearconnections']
def build_set():
    bank=read_set(dest/'BankFit.FCStd')
    old=read_set(dest/'BreatherFit.FCStd')
    car=zipfile.ZipFile(dest/'InductionDrive.FCStd')
    additions={}
    for title in studies:additions.update(read_set(dest/(title+'.FCStd')))
    fixed={}
    offsets={}
    def keep(k,q,dx=0):
        assert k not in bank and k not in additions and k not in fixed
        fixed[k]=moved(q,dx*X) if dx else q
        offsets[k]=dx
    for k,q in old.items():
        if k in bank or k in ('GABreatheBox','VacLine12'):continue
        if k.startswith(('FireEnd','FireSeal')):
            keep(k,q,shift(-1 if int(k[-1])<3 else 1))
        elif k.startswith(('Dist','Box','GAFlap','GABreathe','GAAirLid','HT','Spark','VacLine','AuxGA',
                           'TB','GASeatReturn','Map','Over')):
            keep(k,q)
    for k in ['FlowHousing','FlowReturn','GAFilterHead','GAFilterGasket','FlowBranchR','FlowPipeR',
              'SupportBar','LinkRod','AuxCap','AuxHose','GasPressure','HXElbowL','HXElbowR']:
        keep(k,unpack(car,k))
    for k in sorted(names(car)):
        if k.startswith(('FlowScrew','FlowSeal','FlowLid','GasBand','GasPlate','GasScrew','DReg')):
            keep(k,unpack(car,k))
    for k,(_,_,_,_,g) in data(dest/'parts.json').items():
        if k.startswith('GATappet') or g=='GA camshaft':keep(k,unpack(car,k))
        if ((g in ('GA rockers','GA valve gear') and not k.startswith('GALever'))
                or k.startswith(('GACork','GACover','GABail'))):
            keep(k,unpack(car,k),shift(1 if k.endswith('R') else -1))
    return bank,additions,fixed,offsets
def audit():
    bank,new,fixed,dx=build_set()
    model={**bank,**new,**fixed}
    print('assembly',len(model),len(new),len(fixed),flush=True)
    meta=set().union(*(data(dest/(k+'.json')) for k in sources))
    print('missing',set(model)-meta-rows.keys(),flush=True)
    (dest/'bank-service-offsets.json').write_text(json.dumps(dx,indent=2)+'\n')
    # BankFit already has its own full comparison. Test each pair that adds
    # a service part. No mesh shortcuts or inferred clearance from distances.
    tests={}
    b={k:q.optimalBoundingBox(False) for k,q in model.items()}
    priority=['GAPathSignal','GAPathTinL','GAPathTinR','GAPathBranchL','GAPathPipeL']
    items=priority+[k for k in new if k not in priority]+list(fixed)+list(bank)
    for a,c in combinations(items,2):
        if a in bank:break
        if not b[a].intersect(b[c]):continue
        v=volume(model[a],model[c])
        tests[a+' '+c]=v
        if v>.001:print('overlap',a,c,v,flush=True)
        if len(tests)%100==0:print('tested',len(tests),flush=True)
    clashes={k:v for k,v in tests.items() if v>.001}
    print('pairs',len(tests),'conflicts',len(clashes),flush=True)
    (dest/'bank-service-fit.json').write_text(json.dumps(dict(pairs_mm3=tests,conflicts_mm3=clashes),indent=2)+'\n')
    assert not clashes
    save('BankService',model,sources,'ga-bank-cooling-and-services')
if __name__=='__main__':audit()
