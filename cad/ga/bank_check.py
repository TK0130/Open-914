"""Reopen revised GA groups and register the unchanged parts by their mating axes."""
from bank_heads import *
from ga_exhaust import ports
from itertools import combinations

titles=['BankCore','BankHeads','BankIntake','BankExhaust','BankCylinders']
tables=[t.lower() for t in titles]+['parts','vacuumlines','sparkplugs','breatherpad','breatherintake','aircontrols',
    'throttle','gaexhaust','hungexhaust','heaterflow','induction','injection','fuelloop']
def assemble():
    model={}
    shifts={}
    for title in titles:model.update(read_set(dest/(title+'.FCStd')))
    car=zipfile.ZipFile(dest/'InductionDrive.FCStd')
    old=read_set(dest/'BreatherFit.FCStd')
    def place(k,dx=0):
        q=old[k] if k in old else unpack(car,k)
        model[k]=moved(q,dx*X) if dx else q
        shifts[k]=round(dx,8)
    for k,(_,_,_,_,group) in data(dest/'parts.json').items():
        if group=='GA piston group':
            s=1 if k[-2]=='R' else -1
            place(k,shift(s)+(half_pitch-62)*(1 if k[-1]=='A' else -1))
        elif group=='GA cylinder hardware':
            s=1 if k[-1]=='R' else -1
            aft=int(k[-2])>4
            place(k,shift(s)+s*(half_pitch-62)*(1 if aft else -1))
        elif k.startswith('GAMain'):place(k)
    for k in old:
        if k.startswith('GAPad') and 'Case' not in k:place(k)
        if k.startswith('Fire') and not k.startswith(('FireWire','FireSeal','FireEnd')):
            place(k,shift(-1 if int(k[-1])<3 else 1))
    for k in ('TBSeal','VacNeck','AuxGAValve','GABreathePCV'):place(k)
    for k in data(dest/'induction.json'):
        if k!='InPlenum':place(k,shift(1 if k[-1]=='R' else -1))
    for k in data(dest/'injection.json'):
        if k.startswith('Jet'):place(k,shift(1 if k[-2]=='R' else -1))
    for s,h in [(-1,'L'),(1,'R')]:
        place('GasRail'+h,shift(s))
        for e in 'FA':place('GasElbow'+h+e,shift(s))
        for base in ['HXLower','HXEnd','FlowPlate','HungHXRear','HungHXGasket','HungSilencerFlange']:place(base+h)
        for e,x,x0 in zip('AB',outlets(s),ports(s)):
            for prefix in ('HXSeal','HXEar'):place(prefix+e+h,x-x0)
    return model,shifts

def inspect():
    model,shifts=assemble()
    print('parts',len(model),flush=True)
    (dest/'bank-offsets.json').write_text(json.dumps(shifts,indent=2)+'\n')
    tests={}
    bounds={k:q.optimalBoundingBox(False) for k,q in model.items()}
    for a,b in combinations(model,2):
        if not bounds[a].intersect(bounds[b]):continue
        v=volume(model[a],model[b])
        tests[a+' '+b]=v
        if v>.001:print('overlap',a,b,v,flush=True)
        if len(tests)%100==0:print('tested',len(tests),flush=True)
    print('pairs',len(tests),flush=True)
    (dest/'bank-fit.json').write_text(json.dumps(tests,indent=2)+'\n')
    assert max(tests.values())<=.001
    save('BankFit',model,tables,'ga-cylinder-bank-registration')
if __name__=='__main__':inspect()
