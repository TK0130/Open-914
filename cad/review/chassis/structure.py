"""Provisional shell layout. Keep the installed groups independently regenerable."""
from fit_center import read
from forms import *
def structure():
    tail=80+math.sqrt(1760**2-1228**2)
    groups={}
    for g in ['Tub','SillsR','SillsL','Firewall','Nose']:
        data=read(g)
        out={}
        for k,s in data.items():
            if g.startswith('Sills'):
                hand=1 if g=='SillsR' else -1
                # Local assembly axes X aft, Y up and signed Z outboard.
                # The jack pressing is symmetric in X. Rotation preserves its trimmed fillet surfaces.
                oriented=spun(spun(s,Y,180) if k.startswith('C09') else s.mirror(O,Z),X,90)
                s=moved(oriented,V(tail-115,731.75*hand,76))
            if g=='Firewall':
                s=moved(spun(s,V(1,1,1),120),V(tail+1.2,0,0))
            out[k]=s
        groups[g]=out
    return groups
if __name__=='__main__':
    groups=structure()
    index['F02N']={'row':'S24','reference':'PP337H underside','name':'Captive hex nut'}
    objects=[]
    for g,parts in groups.items():
        colors={k:c for k,_,c,*rest in json.loads((build/(g+'-review.json')).read_text())}
        for key,q in parts.items():
            d=O
            if g.startswith('Sills'):
                d=(1 if g=='SillsR' else -1)*Y*{'C06':105,'C07':240,'C10':280,'C08':430,'C09':355,'B11':490,'B12':606}[key[:3]]
            if g=='Firewall':d=170*X
            if g=='Nose':d=-235*X+({'F01':0,'F02':120,'F08':-90,'F09':-90,'F10':-140}[key[:3]])*Z
            if g=='Tub':d={'C01':0,'C02':0,'C03':90,'C04':235,'C11':178,'C12':178,'C13':-100,'C14':45,'C15':119,'C16':181,'C17':119}[key[:3]]*Z
            objects.append((key,q,d,colors[key]))
    export('Structure',objects,{'joint_x_mm':-232,'rail_inner_span_mm':1228,'jack_center_height_mm':76,
            'firewall_station_mm':80+math.sqrt(1760**2-1228**2)+1.2,
            'scope':'Cabin, sills with covers and front luggage floor only. Nominal layout, no weld validation.'})
