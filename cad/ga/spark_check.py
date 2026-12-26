"""Check GA spark and D-Jet hose studies against the last registered car."""
from hanger_check import screen
from front_comparison import *
from heater_flow import obsolete

def inspect():
    vehicle=zipfile.ZipFile(dest/'InductionDrive.FCStd')
    tables=['Ignition','PlugLeads','VacuumUnits','VacuumLines']
    batch={}
    cross={}
    for title in tables:
        new=read_set(dest/(title+'.FCStd'))
        cross.update(check(new,batch))
        batch.update(new)
    remove={'TBHousing','AuxGADistributor'}
    tests,_=screen(batch,vehicle,obsolete|set(data(dest/'loop-check.json')['removed'])|remove)
    clashes={k:v for k,v in tests.items() if v>.001}
    print('external',len(tests),clashes,flush=True)
    print('internal',{k:v for k,v in cross.items() if v>.001},flush=True)
    context='GAHeadL GAHeadR GATinL GATinR GAFlapGuide GasBridge GasReturn InRunnerL InRunnerR BoxPan BoxCover'.split()
    fit={**batch,**{k:unpack(vehicle,k) for k in context}}
    save('SparkFit',fit,[t.lower() for t in tables]+['cooling','fuelloop','induction','airbox'],'ga-ignition-and-vacuum')
    report=dict(replaced=sorted(remove),context=context,cross_mm3=cross,vehicle_mm3=tests,conflicts_mm3=clashes)
    (dest/'spark-check.json').write_text(json.dumps(report,indent=2)+'\n')
    assert max(cross.values())<.001
if __name__=='__main__':inspect()
