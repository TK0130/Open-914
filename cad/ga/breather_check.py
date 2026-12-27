"""Check local changes to the breather and plenum in the GA car frame, mm."""
from front_comparison import *
from hanger_check import screen
from heater_flow import obsolete
from front_bay_check import planar
from breather_pad import land

def inspect():
    car=zipfile.ZipFile(dest/'InductionDrive.FCStd')
    p=read_set(dest/'BreatherPad.FCStd')
    i=read_set(dest/'BreatherIntake.FCStd')
    plug=read_set(dest/'PlugReview.FCStd')
    for k in ['VacPlenum','VacLine10']:del plug[k]
    small={k:q for k,q in p.items() if 'Case' not in k}
    removed={'GAHeadL','GAHeadR','GATinL','GATinR','GasReturn','TBHousing','RegCaseL','RegCaseR'}
    removed.update('AuxGA'+k for k in 'Distributor Cup Upper Slide Bend AirIn AirOut'.split())
    extra={'GAFlapRod','FlowReturn','FlowHousing','GAAirLid'}
    for file in ['airbox','aircontrols','throttle']:
        extra.update(data(dest/(file+'.json')))
    extra.update(k for k in data(dest/'induction.json') if k.startswith('InBoot'))
    more={k:unpack(car,k) for k in sorted(extra-removed-plug.keys())}
    model={**plug,**more,**p,**i}
    print('context',len(model),list(more),flush=True)
    old=data(dest/'filler-check.json')['conflicts_mm3']
    gaps={}
    for pair in old:
        a,b=pair.split()
        a='GABreathePCV' if a=='VentHose' else 'GAPad'+a[4:]
        b={'AuxGADistributor':'GABreatheBox','TBHousing':'VacNeck'}.get(b,b)
        gaps[a+' '+b]=round(model[a].distToShape(model[b])[0],5)
    q=i['GABreatheBox']
    seats={h:planar(p['GAPadCork'],p['GAPadCase'+h]) for h in 'LR'}
    for k in ['TBSeal','AuxGAValve']:seats[k]=planar(q,more[k])
    print('old conflicts',gaps,'faces',seats,flush=True)
    gauges={'pcv':cyl(1487,-5,452,5.18,54),'idle':axle(1430,40,438,5.1,62),
            'throttle':cyl(1558,0,440,22.45,60),'start':axle(1628,-12,425,8.5,35)}
    for x,y,r in [(1496,40,2.95),(1516,46,3.95),(1631,22,1.45)]:
        gauges[str(x)]=cyl(x,y,440,r,55)
    for s in [-1,1]:
        for t in [-1,1]:
            x=1558+s*(-20+40*t)
            gauges[str(x)]=Part.makeCylinder(17.9,68,V(x,s*41,425),s*Y)
    blocked={k:volume(q,g) for k,g in gauges.items()}
    print('obstructions',blocked,flush=True)
    cross=check(small,i)
    batch={**small,**i}
    # Only new stock on the two otherwise unchanged halves is at the
    # new tower and the filled opening of the earlier intake study.
    for h in 'LR':
        c=p['GAPadCase'+h]
        batch['Tower'+h]=c.common(box(1372,-72,290,91,144,67))
        batch['Fill'+h]=c.common(box(1546,-30,290,80,60,22))
    cross.update(check(batch,plug))
    # Swept envelope of the cap and liner for the first 40 mm of vertical lift.
    cap=p['GAPadCap'].optimalBoundingBox(False)
    lift=cyl(land.x,land.y-18,cap.ZMin,32.5,cap.ZLength+40)
    print('lift',cap,flush=True)
    access=check({'Lift':lift},{**i,**plug})
    service={k:round(lift.distToShape(model[k])[0],5)
             for k in ['BoxPan','BoxCover','GABreatheBypass','GABreathePCV','GASeatReturn','FireWire1','FireWire2']}
    for h in 'LR':
        service['shaft'+h]=round(batch['Tower'+h].distToShape(more['GAFlapRod'])[0],5)
    print('service',service,flush=True)
    tests,refs=screen({**batch,'Lift':lift},car,obsolete|set(data(dest/'loop-check.json')['removed'])|removed)
    for k in list(tests):
        if k.startswith('Lift '):access[k]=tests.pop(k)
    out={k:v for k,v in {**cross,**tests,**access}.items() if v>.001}
    print('clashes',len(tests),len(cross),out,flush=True)
    report=dict(replaced=sorted(removed),context=sorted(more),trial_mm3=cross,external_mm3=tests,
                conflicts_mm3=out,previous_gap_mm=gaps,seats_mm2=seats,obstruction_mm3=blocked,lift40_mm3=access,service_gap_mm=service)
    (dest/'breather-check.json').write_text(json.dumps(report,indent=2)+'\n')
    assert not out and not any(blocked.values()) and min(seats.values())>0 and min(service.values())>0
    save('BreatherFit',model,['breatherpad','breatherintake','ignition','plugleads','vacuumunits','vacuumlines',
         'plugseats','sparkplugs','cooling','fuelloop','induction','throttle','airbox','aircontrols','heaterflow'],
         'ga-breather-and-intake-fit')
if __name__=='__main__':inspect()
