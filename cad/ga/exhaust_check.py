"""Static clearance screen against the registered car, including late service revisions."""
from front_comparison import *
from front_bay_check import planar

def inspect():
    batch=read_set(dest/'GAExhaust.FCStd')
    supports=read_set(dest/'SupportDetails.FCStd')
    services=read_set(dest/'EngineServices.FCStd')
    exclude=set(data(dest/'supports-check.json')['omitted'])|set(data(dest/'services-check.json')['omitted'])
    refs={**supports,**services,**read_set(dest/'FrontCircuits.FCStd',{'TunnelFeed','TunnelReturn','SleeveFeed','SleeveReturn'})}
    tunnel={k:refs.pop(k) for k in ['TunnelFeed','TunnelReturn','SleeveFeed','SleeveReturn']}
    boxes=[q.optimalBoundingBox(False) for q in (batch|tunnel).values()]
    for k in sorted(set(allkeys)-exclude-set(refs)):
        a,b=limits(k)
        if any(B.XMax>=a[0] and B.XMin<=b[0] and B.YMax>=a[1] and B.YMin<=b[1]
               and B.ZMax>=a[2] and B.ZMin<=b[2] for B in boxes):
            refs[k]=shape(k)
    tests=check(batch,refs|tunnel)
    tests.update(check(tunnel,refs))
    print('Tested pairs',len(tests),flush=True)
    models={**refs,**batch}
    contacts={}
    for h in 'LR':
        pairs=[('HXRear'+h,'HXGasket'+h),('HXGasket'+h,'SilencerFlange'+h),
               ('HXElbow'+h,'HeatBox'+h),('HXElbow'+h,'HXFront'+h)]
        for letter in 'AB':
            pairs.extend([('HXSeal'+letter+h,'GAHead'+h),('HXEar'+letter+h,'GAHead'+h),
                          ('HXPipe'+letter+h,'HXSeal'+letter+h)])
        for a,b in pairs:
            contacts[a+' '+b]=planar(models[a],models[b])
            if contacts[a+' '+b]<=0:print('No contact',a,b,flush=True)
    gaps={}
    for a,b in [('HXElbowL','SupportBar'),('HXElbowR','SupportBar'),('HXElbowR','GACoverR'),
                ('SilencerTip','B10'),('SilencerCan','R05'),('FuelRearCrimp','GAAirInlet'),
                ('HXUpperL','LinkRod'),('HXLowerL','LinkRod')]:
        gap=models[a].distToShape(models[b] if b in models else shape(b))[0]
        gaps[a+' '+b]=round(gap,5)
        print(a,b,gap,flush=True)
    assert max(tests.values())<.001 and min(gaps.values())>0 and min(contacts.values())>0
    report=dict(tested_mm3=tests,gap_mm=gaps,contacts_mm2=contacts)
    (dest/'exhaust-check.json').write_text(json.dumps(report,indent=2)+'\n')
if __name__=='__main__':inspect()
