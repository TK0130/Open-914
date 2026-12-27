"""Recheck the drive interface at the existing flywheel phase and with the revised cable."""
from box_cable import *
from box_context import omissions
from xml.etree import ElementTree

def parked():
    car=zipfile.ZipFile(dest/'InductionDrive.FCStd')
    model,items=inputs()
    remove=omissions()|set(items)|{'GAStat'+k for k in ('Bolt','Wire','Wheel','Seal')}
    items.pop('GACam')
    for key,q in kit().items():
        old=earlier(key)
        items.pop(old)
        if old in model:model.pop(old)
        items[key]=q
        if 'Lever' in key:model[key]=q
    for k,q in model.items():items[k]=pose(earlier(k),q,180)
    cable=read_set(dest/'BoxCable.FCStd')
    return car,items,remove,cable

def inspect():
    car,items,remove,cable=parked()
    print('parked',len(items),flush=True)
    # Include changed moving parts at this parking phase. The rest of the
    # static outer geometry was already checked in box_context.
    keys=set(data(dest/'cycle-keys.json'))
    batch={k:q for k,q in items.items() if earlier(k) in keys or k in keys}
    cross,targets=screen({**batch,**cable},car,remove)
    runs=check(cable,items)
    tests={**cross,**runs}
    wire=cable['GAFormStatWire']
    gaps={k:round(wire.distToShape(items[k] if k in items else unpack(car,k))[0],6)
          for k in ['GAOffsetBarrelLF','GAFlapNut','GAFlapBolt','GAFlapRod']}
    gaps['GAFormStatWheel']=round(wire.distToShape(cable['GAFormStatWheel'])[0],6)
    print(len(tests),'gaps',gaps,flush=True)
    clashes={k:v for k,v in tests.items() if v>.001}
    report=dict(crank_deg=180,tail_mm=route()[1],gaps_mm=gaps,pairs_mm3=tests,conflicts_mm3=clashes)
    (dest/'box-drive-check.json').write_text(json.dumps(report,indent=2)+'\n')
    assert set(clashes)=={'GACycleCam GAPumpDrive'},clashes
if __name__=='__main__':inspect()
