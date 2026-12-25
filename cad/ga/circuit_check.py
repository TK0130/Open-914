"""Registered front circuits, cowl, tunnel and selected clearance neighbors."""
from front_comparison import *
from front_bay_check import planar

def inspect():
    ref=read_set(dest/'CowlBay.FCStd')
    for k in ['TubC01','TubC02','TubC03','TubC04','TubThrottleTube','TubClutchTube',
              'SelectorRod','ColumnTube','CrossTube','C11','ShiftDoubler']:
        ref[k]=shape(k)
    ref.update(read_set(dest/'SpareFit.FCStd',{'StowRim','StowTire'}))
    pose=data(dest/'body-pose.json')
    for k in 'G02 G03L G03R G05L G05R G06 G38 G45L G45R PostRailL PostRailR'.split():
        ref[k]=moved(shape(k),pose[k]*X)
    new=read_set(dest/'FrontCircuits.FCStd')
    blades=read_set(dest/'WiperSweep.FCStd')
    model={**ref,**new,**blades}
    # The firewall is locally cut away only, compare its interfaces with
    # the fuel pipes in the study's internal check. Retain previous tub audit.
    tests=check({k:q for k,q in new.items() if k!='PortRear'},ref)
    tests.update(check(blades,{**ref,**new}))
    print('Body tests',len(tests),flush=True)
    original=check({k:new[k] for k in ['TunnelFeed','TunnelReturn']},{'TubC05':shape('TubC05')})
    assert min(original.values())>0
    contacts={}
    gaps={}
    for a,b in [('JetSupply','WashTank'),('JetAir','WashCap'),('JetSpare','JetAir'),
                ('RainCross','AirBox'),('RainShort','AirBox'),('RainTail','RainTee')]+[
                ('FlapDuct'+k,'AirScroll') for k in 'LR']+[
                ('FlapDuct'+k,'FlapCase'+k) for k in 'LR']+[
                ('Loop'+k,j) for k in ['Feed','Return'] for j in ['Pipe'+k+'Tube','Tunnel'+k]]:
        contacts[a+' '+b]=planar(model[a],model[b])
        print('seat',a,b,contacts[a+' '+b],flush=True)
    for a,b in [('JetSpare','HoodWeb'),('JetAir','HoodWeb'),('JetSpare','F06R'),('JetSupply','FuelCell'),
                ('JetSwitch','U18'),('RainTail','FuelCell'),('RainTail','U18'),('RainCross','FuelBand'),('RainTail','LowerShaft'),('RainTail','ColumnBoot'),
                ('SleeveFeed','TunnelFeed'),('SleeveReturn','TunnelReturn'),
                ('LoopFeed','TubC03'),('LoopReturn','StowPan'),('LoopFeed','StowPan'),
                ('FlapDuctR','FuelExpansion'),('FlapDuctL','FuelCell'),('FlapDuctL','WipeFrame'),
                ('FlapDuctR','WipeFrame'),('TunnelFeed','PortRear'),('TunnelReturn','PortRear'),
                ('TunnelReturn','TubC03'),('TunnelFeed','SelectorRod')]:
        gaps[a+' '+b]=round(model[a].distToShape(model[b])[0],5)
        print('gap',a,b,gaps[a+' '+b],flush=True)
    report=dict(references=list(ref),original_wall_mm3=original,tested_mm3=tests,
                contacts_mm2=contacts,gap_mm=gaps)
    (dest/'circuits-check.json').write_text(json.dumps(report,indent=2)+'\n')
    assert max(tests.values())<.001 and min(contacts.values())>0 and min(gaps.values())>0
    save('CircuitFit',model,['wipersweep','frontcircuits','tub','cowlservices','fueltank','sparefit',
          'frontbay','skins','gutter','hooddetail','release'],'wiper-sweep-and-front-circuits',
          set(ref)-set(data(dest/'cowlservices.json'))-{'FuelCell','FuelExpansion','FuelCap','FuelBand','TubC03'})
if __name__=='__main__':inspect()
