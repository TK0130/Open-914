"""Reopen both service studies. Report installation discrepancies independently."""
from front_comparison import *
from front_bay_check import planar
from heat_guides import spacing_y,run_x

def dims(q):
    b=q.optimalBoundingBox(False)
    return [round(x,4) for x in [b.XLength,b.YLength,b.ZLength]]

def bench():
    items=read_set(dest/'Injection.FCStd')
    rails=read_set(dest/'FuelRails.FCStd')
    common=check(items,rails)
    assert max(common.values(),default=0)<.001
    gaps={}
    contacts={}
    for h in ('LF','LA','RF','RA'):
        for a,b in [('Can','Socket'),('Can','Seat'),('Socket','Inlet'),('Socket','Pin1'),('Socket','Pin2')]:
            contacts[a+b+h]=planar(items['Jet'+a+h],items['Jet'+b+h])
        assert dims(items['JetSeat'+h])==[13.6,13.6,5.1]
        assert dims(items['JetCushion'+h])==[32,32,8]
        rail=rails['DJetRail'+h[0]]
        inlet=items['JetInlet'+h]
        a=max(inlet.Faces,key=lambda f:f.CenterOfMass.z)
        b=min([f for f in rail.Faces if abs(f.CenterOfMass.z+21)<.001],
              key=lambda f:(f.CenterOfMass-a.CenterOfMass).Length)
        v=b.CenterOfMass-a.CenterOfMass
        assert abs(v.x)+abs(v.y)<.001 and v.z>0
        gaps[h]=round(v.z,4)
    assert min(contacts.values())>0
    save('InjectionFit',{**rails,**items},['injection','fuelrails'],'ga-injectors-and-regulator')
    return dict(open_inlet_gaps_mm=gaps,contacts_mm2=contacts,common_mm3=common)

def countersink(a,b):
    return round(sum(f.common(g).Area for f in a.Faces for g in b.Faces
                     if isinstance(f.Surface,Part.Cone) and isinstance(g.Surface,Part.Cone)),4)

def heater():
    parts=read_set(dest/'HeatGuides.FCStd')
    z=zipfile.ZipFile(dest/'HangerDrive.FCStd')
    keys=['GAAirInlet','GAAirOutlet','SupportBar']+[stem+h for h in 'LR' for stem in ('HXFront','HXElbow','AuxPipe')]
    hot={k:unpack(z,k) for k in keys}
    report={}
    stops=data(dest/'hanger-clearance.json')['heater']
    placed={}
    for s,h in [(-1,'L'),(1,'R')]:
        lid=parts['GuideLid'+h]
        duct=parts['GuideDuct'+h]
        seal=parts['GuideSeal'+h]
        size=dims(lid)
        print('Cover',h,size,flush=True)
        assert max(abs(a-b) for a,b in zip(size,[43,87,15]))<.001
        touch=[planar(lid,seal),planar(duct,seal)]+[countersink(duct,parts['GuideScrew'+i+h]) for i in '12']
        print('Seats',touch,flush=True)
        assert min(touch)>0
        # End plate has only a flapper opening. Register to the *solid*
        # inboard land and measure the offset to the fan and the J-pipe.
        end=hot['HXFront'+h].optimalBoundingBox(False)
        shift=V(end.XMin-run_x,s*(245-7-spacing_y),(end.ZMin+end.ZMax)/2)
        trial={k:moved(q,shift) for k,q in parts.items() if k.endswith(h)}
        placed.update(trial)
        face=trial['GuideDuct'+h]
        fan=V(0,s*spacing_y,22)+shift
        socket=V(69,s*(spacing_y+14),40)+shift
        delta=V(*stops[h]['open_end_mm'])-socket
        ray=Part.makeLine(fan,fan+350*Z)
        heights=[p.Point.z-fan.z for k in ('GAAirInlet','GAAirOutlet') for p in hot[k].section(ray).Vertexes]
        # Also probe slightly away from the split line of the two castings.
        if not heights:
            heights=[p.Point.z-fan.z for p in hot['GAAirOutlet'].section(moved(ray,X)).Vertexes]
        print('Fan offsets',heights,flush=True)
        assert heights and min(heights)>0
        area=planar(face,hot['HXFront'+h])
        assert area>0
        bore=box(end.XMin-.5,s*245-16,42,3,32,20)
        blocked=round(bore.common(hot['HXFront'+h]).Volume,4)
        assert blocked>0
        report[h]=dict(shift_mm=list(shift),lid_mm=size,seats_mm2=touch,fan_gap_mm=round(min(heights),4),
                       socket_to_pipe_mm=[round(v,3) for v in delta],end_contact_mm2=area,
                       solid_inside_probe_mm3=blocked,comparison_mm3=check(trial,hot))
    save('BranchFit',{**placed,**hot},['heatguides','cooling','gaexhaust','rearconnections','supportdetails'],'lower-heater-branches')
    return report

if __name__=='__main__':
    (dest/'injection-check.json').write_text(json.dumps(bench(),indent=2)+'\n')
    (dest/'branch-check.json').write_text(json.dumps(heater(),indent=2)+'\n')
