"""Static inspection of the second ignition trial in the registered GA frame."""
from hanger_check import screen
from front_comparison import *
from heater_flow import obsolete
from plug_seats import axes
from front_bay_check import planar

def inspect():
    car=zipfile.ZipFile(dest/'InductionDrive.FCStd')
    seats=read_set(dest/'PlugSeats.FCStd')
    plug=read_set(dest/'SparkPlugs.FCStd')
    prior=read_set(dest/'SparkFit.FCStd')
    removed={'GAHeadL','GAHeadR','GATinL','GATinR','GasReturn'}
    old={k for k in prior if k.startswith(('HTPlug','HTCable','HTSeal')) and k[-1]!='0'}
    assert len(old)==12
    kept={k:q for k,q in prior.items() if k not in removed|old}
    # Original air guide, runners, fuel crossover and air cleaner stay in the car.
    context=set(data(dest/'spark-check.json')['context'])
    trial={k:q for k,q in kept.items() if k not in context}
    cross=check(plug,seats)
    cross.update(check({**plug,**seats},trial))
    print('trial',len(cross),flush=True)
    # Counterbores only remove stock. Recheck added material at the closed
    # vertical piercings, in addition to all new cables, plugs and the return.
    batch={**plug,'GASeatReturn':seats['GASeatReturn']}
    for i in range(1,5):
        s=-1 if i<3 else 1
        x=1558-20*s+(85 if i in (1,3) else -85)
        batch['Fill'+str(i)]=seats['GASeatTin'+('L' if s<0 else 'R')].common(cyl(x,204*s,276,14,100))
    tests,_=screen(batch,car,obsolete|set(data(dest/'loop-check.json')['removed'])|removed|{'TBHousing','AuxGADistributor'})
    out={k:v for k,v in {**tests,**cross}.items() if v>.001}
    print('clashes',len(tests),out,flush=True)
    model={**kept,**seats,**plug}
    gaps={}
    areas={}
    for i in range(1,5):
        h='L' if i<3 else 'R'
        def f(k):return plug['Fire'+k+str(i)]
        areas[i]=planar(f('Washer'),seats['GASeatHead'+h])
        gaps[i]=round(f('Ground').distToShape(f('Center'))[0],5)
    print('seats',areas,gaps,flush=True)
    gaps['guide']=round(model['FireEnd4'].distToShape(kept['GAFlapGuide'])[0],5)
    gaps['clip']=round(model['GASeatReturn'].distToShape(kept['DistClipF'])[0],5)
    gaps['stem']=round(model['GASeatTinR'].distToShape(kept['DistBody'])[0],5)
    print('gaps',gaps,flush=True)
    save('PlugReview',model,['ignition','plugleads','vacuumunits','vacuumlines','plugseats','sparkplugs','cooling','fuelloop','induction','airbox'],'ga-inclined-spark-plugs')
    report=dict(omitted=sorted(removed|old),trial_mm3=cross,external_mm3=tests,conflicts_mm3=out,
                gap_mm=gaps,seats_mm2=areas)
    (dest/'plug-check.json').write_text(json.dumps(report,indent=2)+'\n')
if __name__=='__main__':inspect()
