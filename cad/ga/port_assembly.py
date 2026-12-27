"""Install accepted head and guide variants after the static and moving checks."""
from port_motion import *

def make():
    fit=data(dest/'port-fit.json')
    assert max(fit['pairs_mm3'].values())<.001
    assert all(v['gap_mm']>.13 for v in fit['gauges'].values())
    tests=data(dest/'port-motion.json')
    assert len(tests)==8 and min(r['lower_mm'] for r in tests.values())>.001
    witness=data(dest/'port-witness.json')
    assert all(v['Head']['gap_mm']>.5 for v in witness.values())
    assembly=read_set(dest/'BoxFit.FCStd')
    for k,q in hardware().items():
        assembly.pop(original(k))
        assembly[k]=q
    assert len(assembly)==582
    save('PortFit',assembly,sources+extra+['cyclecam','portheads'],'ga-head-passages')
if __name__=='__main__':make()
