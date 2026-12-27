"""Synchronize the keyed drive tang and both nine-tooth oil pump wheels with the parked cam."""
from box_interface import *

def rotate_pump(k,q):
    driver=k=='GAPumpDrive'
    return spun(q,X,-90 if driver else 90,datum-(98 if driver else 123)*Z)

def audit():
    report=data(dest/'box-drive-check.json')
    assert set(report['conflicts_mm3'])=={'GACycleCam GAPumpDrive'}
    car=zipfile.ZipFile(dest/'InductionDrive.FCStd')
    pair={k:rotate_pump(k,unpack(car,k)) for k in ('GAPumpDrive','GAPumpIdler')}
    fixed={k:unpack(car,k) for k in names(car) if k.startswith('GAPump') and k not in pair}
    cam=read_set(dest/'CycleCam.FCStd')['GACycleCam']
    fixed['GACycleCam']=pose('GACycleCam',cam,180)
    fixed.update(read_set(dest/'BankCore.FCStd'))
    checks=check(pair,fixed)
    a,b=pair.values()
    checks['GAPumpDrive GAPumpIdler']=volume(a,b)
    report['pairs_mm3'].update(checks)
    report['pairs_mm3']['GACycleCam GAPumpDrive']=checks['GAPumpDrive GACycleCam']
    report['unphased_mm3']=report.pop('conflicts_mm3')
    report['conflicts_mm3']={k:v for k,v in report['pairs_mm3'].items() if v>.001}
    report['pump_clearances_mm']={'drive_slot':round(a.distToShape(fixed['GACycleCam'])[0],6),
                                 'idler':round(a.distToShape(b)[0],6)}
    assert not report['conflicts_mm3'],report['conflicts_mm3']
    print(len(report['pairs_mm3']),report['pump_clearances_mm'],flush=True)
    (dest/'box-installed.json').write_text(json.dumps(report,indent=2)+'\n')
if __name__=='__main__':audit()
