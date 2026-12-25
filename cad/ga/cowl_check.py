"""Reopen the cowl study and compare with the same fixed car as FuelBay."""
from front_comparison import *
from front_bay_check import planar
from lamp_spare_sections import cut
from wipe_path import *
def inspect():
    service=read_set(dest/'CowlServices.FCStd')
    ref=read_set(dest/'FuelBay.FCStd')
    old=ref.pop('U02')
    pose=data(dest/'body-pose.json')
    for k in ['U03','U04','G01','G04','DashShelf','DashCarrier','GloveBin','CrashPad','KneeRoll','RubberFR']:
        ref[k]=moved(shape(k),pose.get(k,0)*X)
    ref.update(read_set(dest/'Release.FCStd',{'AssistCoilR','AssistSeatR'}))
    ref.update(read_set(dest/'HoodFit.FCStd',{'HingeArmR','HingeBaseR'}))
    model={**ref,**service}
    tests=check(service,ref)
    print('Body pairs',len(tests),flush=True)
    # Check the rigid joints where one assembly meets another. These
    # are planar lands only, not contact pressures or weld specifications.
    contacts={}
    for a,b in [('AirSeal','U01'),('AirSeal','AirScreen'),('AirScreen','AirBox'),
                ('AirBox','AirRing'),('AirRing','AirScroll'),('AirMotor','AirScroll'),
                ('WipeMotor','WipeFrame'),('WipeMotor','WipeCrank'),('WashTank','WashCap'),
                ('PipeFeedSeal','FuelCell'),('PipeReturnSeal','FuelCell'),
                ('PipeFeedTube','PipeFeedUnion'),('PipeReturnTube','PipeReturnUnion')]+[
                ('Wipe'+k+s,'U01') for k in ['Seat','Grommet'] for s in 'LR']:
        contacts[a+' '+b]=planar(model[a],model[b])
        print('seat',a,b,contacts[a+' '+b],flush=True)
    gaps={}
    for a,b in [('AirBox','FuelExpansion'),('AirScroll','FuelExpansion'),('AirMotor','FuelBand'),
                ('AirScroll','FuelBand'),('AirBox','FuelCell'),('AirScroll','FuelCell'),
                ('WipeMotor','U18'),('WashTank','F05R'),('WashTank','F06R'),('WashCap','HoodWeb'),
                ('WashTank','HoodWeb'),('WashTank','FuelExpansion'),('WashTank','AssistCoilR'),
                ('PipeFeedTube','StowPan'),('PipeReturnTube','StowPan'),('PipeFeedTube','U18'),
                ('PipeReturnTube','U18'),('AirBox','WipeFrame')]:
        gaps[a+' '+b]=round(model[a].distToShape(model[b])[0],5)
        print('gap',a,b,gaps[a+' '+b],flush=True)
    report=dict(references=list(ref),previous_gap_mm=round(old.distToShape(ref['FuelExpansion'])[0],5),
                tested_mm3=tests,contacts_mm2=contacts,gap_mm=gaps)
    (dest/'cowl-contact.json').write_text(json.dumps(report,indent=2)+'\n')
    sections={str(y):{k:cut(q,y) for k,q in model.items() if q.BoundBox.YMin<=y<=q.BoundBox.YMax}
              for y in [0,182,526,54]}
    (build/'ga/cowl-sections.json').write_text(json.dumps(sections))
    save('CowlBay',model,['cowlservices','fueltank','sparefit','frontbay','skins','gutter','hooddetail','release'],
         'front-compartment-services',set(ref)-{'FuelCell','FuelBand','FuelExpansion','FuelCap','U18','StowDivider'})
    assert min(contacts.values())>0 and min(gaps.values())>0 and max(tests.values())<.001
if __name__=='__main__':inspect()
