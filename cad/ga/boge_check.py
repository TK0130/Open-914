"""Compare the loose damper with saved hardware. Do not infer suspension travel."""
from hardware_check import read_set,dest,Part,probe,dims,overlap,moved,V,X,Z,data,json
from boge import seat_z,shoulder
from strut import register

def inspect():
    dampers=read_set(dest/'Boge.FCStd')
    rods=Part.read(str(dest/'Boge.step')).Solids
    pins=read_set(dest/'RearHardware.FCStd')
    seats=read_set(dest/'Strut.FCStd',{'StrutCup','StrutStopDisc'})
    hardware=data(dest/'hardware-check.json')
    out={}
    for s,n in [('R',1),('L',-1)]:
        def local(key):return moved(dampers['Boge'+key+s],-78*n*X)
        q=local('Rod')
        exported=min(rods,key=lambda a:(a.CenterOfMass-dampers['BogeRod'+s].Solids[0].CenterOfMass).Length)
        print(s,'pitch',flush=True)
        thread=[probe(a,5.6,shoulder+4,shoulder+55) for a in [q,moved(exported,-78*n*X)]]
        assert len(thread[0])>30 and len(thread[0])==len(thread[1])
        assert max(abs(a-b) for a,b in zip(*thread))<.002
        sleeve=local('Sleeve')
        width=round(dims(sleeve).XLength,4)
        # Center the sleeve on the smooth shank, away from the head chamfer.
        pin=moved(pins['ShockPin'+s],V(-20,-42*n,0))
        cup=moved(seats['StrutCup'],(seat_z+18)*Z-register)
        stop=moved(seats['StrutStopDisc'],(shoulder-497.8)*Z-register)
        pairs={'pin_sleeve':(pin,sleeve),'cup_tube':(cup,local('Tube')),
               'cap_stop_disc':(local('Cap'),stop)}
        # Radial clearance at the middle of the journal. The other two
        # interfaces are axial seating planes.
        print(s,'interfaces',flush=True)
        ray=Part.makeLine(0*Z,16*Z)
        gaps=dict(pin_sleeve=round(dims(sleeve.common(ray)).ZMin-dims(pin.common(ray)).ZMax,4),
                  cup_tube=round(dims(cup).ZMin-dims(local('Tube').common(Part.makeLine(V(0,24,45),V(0,24,120)))).ZMax,4),
                  cap_stop_disc=round(dims(stop).ZMin-dims(local('Cap')).ZMax,4))
        common={k:overlap(a,b) for k,(a,b) in pairs.items()}
        assert max(common.values())<.001
        budget=hardware[s]['balance_before_eye_and_tip_mm']
        out[s]=dict(native_and_step_thread_z=thread,common_mm3=common,distances_mm=gaps,
                    eye_width_mm=width,pin_allowance_mm=budget,balance_mm=round(budget-width,3))
        print(s,width,gaps,common,budget-width,flush=True)
    (dest/'boge-check.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':inspect()
