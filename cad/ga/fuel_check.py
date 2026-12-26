"""Check both faces of the new divider and the surrounding closed front bay."""
from front_comparison import *
from front_bay_check import planar
from fuel_tank import pressing,fill,sender
from lamp_spare_sections import cut

def inspect():
    tank=read_set(dest/'FuelTank.FCStd')
    ref=read_set(dest/'SpareFit.FCStd',{'StowTire','StowRim','StowPan','StowDivider'})
    ref.update(read_set(dest/'HoodFit.FCStd',{'FitE05','HoodWeb','U01','TankDivider','SealCowl'}))
    ref.update(read_set(dest/'FrontBay.FCStd',{'BayTube','BayWire'}))
    pose=data(dest/'body-pose.json')
    for k in ['F05R','F05L','F06R','F06L','U02','U18','LowerShaft','ColumnBoot','ColumnBearing',
              'CardanLowerIn','CardanLowerOut','CardanLowerSpider','Intermediate','Coupling','Rack']:
        ref[k]=moved(shape(k),pose.get(k,0)*X)
    model={**tank,**ref}
    tested=check(tank,ref)
    divider={k:volume(ref[k],ref['StowDivider']) for k in ['StowRim','StowTire']}
    print('Checked',len(tested),'potential overlaps',divider,flush=True)
    contact={}
    for k,j in [('FuelBand','StowDivider'),('FuelBand','U18'),('FuelBand','FuelBridge'),
                ('FuelBridge','FuelCell'),('FuelBand','FuelCell'),
                ('FuelFlangeSeal','FuelCell'),('FuelFlangeSeal','FuelExpansion'),
                ('FuelCapSeal','FuelCap'),('FuelCapSeal','FuelExpansion'),
                ('FuelSenderSeal','FuelCell'),('FuelSenderSeal','FuelSender')]+[
                     ('FuelBuffer'+s,j) for s in 'RL' for j in ('FuelCell','F05'+s)]:
        contact[k+' '+j]=planar(tank[k],model[j])
        print('seat',k,j,contact[k+' '+j],flush=True)
    gaps={}
    for a,b in [('FuelCell','StowDivider'),('StowTire','StowDivider'),('FuelCell','LowerShaft'),
                ('FuelCell','ColumnBoot'),('FuelCell','ColumnBearing'),('FuelCell','CardanLowerIn'),
                ('FuelCell','StowPan'),('FuelCell','U18'),('FuelCell','U02'),('FuelExpansion','U02'),
                ('FuelExpansion','U01'),('FuelExpansion','HoodWeb'),('FuelCap','HoodWeb'),
                ('FuelCap','FitE05'),('FuelExpansion','TankDivider'),('FuelExpansion','FuelSender')]:
        d,p,_=model[a].distToShape(model[b])
        gaps[a+' '+b]=round(d,5)
        print('gap',a,b,d,flush=True)
    cavity=pressing(1)
    displaced={k:volume(cavity,model[k]) for k in ('FuelCell','FuelSender')}
    report=dict(gross_litres=cavity.Volume/1e6,inside_mm3=displaced,
                filler=list(fill),sender=list(sender),references=list(ref),tested_mm3=tested,
                spare_mm3=divider,contacts_mm2=contact,gap_mm=gaps)
    (dest/'fuel-contact.json').write_text(json.dumps(report,indent=2)+'\n')
    sections={str(y):{k:cut(q,y) for k,q in model.items()} for y in [0,fill.y,sender.y,-225]}
    (build/'ga/fuel-sections.json').write_text(json.dumps(sections))
    save('FuelBay',model,['fueltank','sparefit','frontbay','skins','gutter','hooddetail'],
         'fuel-tank-and-filler',{'FitE05','HoodWeb','U01','StowTire','StowRim'})
    assert min(contact.values())>0 and min(gaps.values())>0
    assert max([*tested.values(),*divider.values()])<.001
if __name__=='__main__':inspect()
