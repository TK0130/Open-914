"""Check the revised supports in the axle-registered cabin and build the shared assembly."""
from front_comparison import *
from front_bay_check import planar
from assembly import check_fit

def inspect():
    trial=read_set(dest/'SupportDetails.FCStd')
    revised=data(dest/'supportdetails.json')
    assert trial.keys()==revised.keys()
    exclude={'RegBar'}|{k+h for k in ['RegRubber','HangShell','HangTube','HangRubber'] for h in 'LR'}
    engine=[k for k,v in data(dest/'datums.json').items() if v[4]=='Registered carrier' and k not in exclude]
    rear=[k for k in data(dest/'transmission.json') if k not in exclude]
    refs={k:shape(k) for k in engine+rear}
    # Screen candidate parts in the existing cabin registration. Compared
    # with the original model, the replacement solids have new names.
    boxes={k:q.optimalBoundingBox(False) for k,q in trial.items()}
    for k in sorted(set(allkeys)-exclude-set(refs)):
        a,b=limits(k)
        if any(B.XMax>=a[0] and B.XMin<=b[0] and B.YMax>=a[1] and B.YMin<=b[1]
               and B.ZMax>=a[2] and B.ZMin<=b[2] for B in boxes.values()):
            refs[k]=shape(k)
    tests=check(trial,refs)
    print('Registration comparisons',len(tests),flush=True)
    model={**refs,**trial}
    seats={}
    for h in 'LR':
        for a,b in [('SupportBar','SupportLower'+h),('SupportBar','RegBase'+h),
                    ('SupportLower'+h,'SupportCore'+h),('SupportCore'+h,'SupportUpper'+h),
                    ('SupportUpper'+h,'RegBracket'+h),('SupportHousing'+h,'HangSaddle'+h),
                    ('SupportSleeve'+h,'HangCup'+h),('SupportSleeve'+h,'HangBase'+h),
                    ('HangCup'+h,'ForkCover')]:
            seats[a+' '+b]=planar(model[a],model[b])
            print(a,b,seats[a+' '+b],flush=True)
    gaps={}
    for k in ['GAFilterCan','HangBoltL','HangBoltR']:
        a='SupportBar' if k=='GAFilterCan' else 'SupportSleeve'+k[-1]
        gaps[a+' '+k]=round(model[a].distToShape(shape(k))[0],5)
    assert max(tests.values())<.001 and min(seats.values())>0 and min(gaps.values())>0
    subset={k:model[k] for k in [*trial,*engine,*rear]}
    save('PowerSupports',subset,['datums','transmission','supportdetails'],'installed-engine-and-gearbox-supports')
    doc=App.openDocument(str(dest/'PowerSupports.FCStd'))
    export_checked(dest/'PowerSupports.step',doc.Objects,check_fit)
    App.closeDocument(doc.Name)
    report=dict(omitted=sorted(exclude),engine=engine,gearbox=rear,contacts_mm2=seats,
                gap_mm=gaps,tested_mm3=tests,assembly=list(subset))
    (dest/'supports-check.json').write_text(json.dumps(report,indent=2)+'\n')
if __name__=='__main__':inspect()
