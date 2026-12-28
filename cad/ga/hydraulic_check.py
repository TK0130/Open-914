"""Inspect reopened solids independently of the hydraulic generator."""
from mount_check import axes,bounds_of,volume
from tub_check import *

def audit():
    q=read_set(dest/'BrakeHydraulics.FCStd')
    assert len(q)==41
    # Repeat the native export check after reopening both files from disk.
    step=Part.read(str(dest/'BrakeHydraulics.step'))
    remaining=[(b,b.CenterOfMass,b.Volume) for b in step.Solids]
    assert len(remaining)==len(q)
    exchange={}
    for key,a in q.items():
        a=a.Solids[0]
        center_a,volume_a=a.CenterOfMass,a.Volume
        i=min(range(len(remaining)),key=lambda i:(remaining[i][1]-center_a).Length+
              abs(remaining[i][2]-volume_a)*.001)
        b,center_b,volume_b=remaining.pop(i)
        dv=abs(volume_b-volume_a)
        dc=(center_b-center_a).Length
        assert b.isValid() and dv<.1 and dc<.001,(key,dv,dc)
        exchange[key]=dict(volume_delta_mm3=dv,centroid_delta_mm=dc)
    (dest/'brakehydraulics-exchange.json').write_text(json.dumps(exchange,indent=2)+'\n')
    body=q['HMHousing']
    notes={}
    def get(k):return bounds_of(q[k])
    def measure(k,value,expected):
        assert abs(value-expected)<.001,(k,value,expected)
        notes[k]=round(value,6)
    def center(k,d,r,p):
        assert p in axes(q[k],d,r),(k,r,p,axes(q[k],d,r))
    b=get('HMHousing')
    assert any(isinstance(f.Surface,Part.Plane) and abs(f.CenterOfMass.x)<.0001
               and f.Area>500 for f in body.Faces)
    measure('L1',b.XMax,44)
    measure('L2',-b.XMin,136)
    center('HMHousing',X,8.73,(0,0,0))
    for x in (-118,-51):center('HMHousing',Y,5.04,(x,0,0))
    for y in (-30,30):center('HMHousing',X,4.43,(0,y,0))
    measure('pushrod_length',get('HMRod').XLength,95.2)
    measure('cap_height',get('HFCap').ZLength,14)
    center('HFCap',Z,25.5,(-190,-64,0))
    center('HMContact',Y,6.18,(-84,0,0))
    ring=next(f.Surface for f in q['HMORing'].Faces if isinstance(f.Surface,Part.Toroid))
    measure('seal_id',2*(ring.MajorRadius-ring.MinorRadius),12.42)
    measure('seal_section',2*ring.MinorRadius,1.78)
    # Check both ends of each pipe against the actual geometry of each seat.
    for i,x,top in [('1',-39,-187),('2',-15,-161)]:
        low=(x,0,0);high=(top,-64,0)
        for k,r in [('HMHousing',7.05),('HMSeat'+i,3.75),('HMSeat'+i,7),
                   ('HMPlug'+i,3.25),('HMPlug'+i,7),('HMPlug'+i,8.5),
                   ('HTInlet'+i,3.21),('HTInlet'+i,3.78),('HTSleeve'+i,3.76)]:
            center(k,Z,r,low)
        for r in [3.7,2.34]:
            center('HTTube'+i,Z,r,low)
            center('HTTube'+i,Z,r,high)
        center('HFBottle',Z,2.5,high)
        center('HFHose'+i,Z,3.75,high)
        measure('hose_length_'+i,get('HFHose'+i).ZLength,50)
        measure('top_insertion_'+i,get('HTTube'+i).ZMax-get('HFHose'+i).ZMin,18)
        measure('bottom_insertion_'+i,get('HTInlet'+i).ZMax-get('HTTube'+i).ZMin,8.6)
        for a,b in [('HFStrap','HFWasher'+i),('HFWasher'+i,'HFFix'+i),
                    ('HMSeat'+i,'HMPlug'+i),('HMSeat'+i,'HMHousing'),
                    ('HTInlet'+i,'HTTube'+i)]:
            measure(a+' '+b,q[a].distToShape(q[b])[0],0)
        # The bottle outlets and central spigot holes should be open to
        # the two wells. Test a centre line through each wall and into the bowl.
        ray=line(V(top,-64,437),V(top,-64,508))
        assert not ray.common(q['HFBottle']).Edges
        assert not line(V(x,0,0),V(x,0,40)).common(body).Edges
    measure('tube_spacing_clear',q['HTTube1'].distToShape(q['HTTube2'])[0],16.6)
    (dest/'brakehydraulics-dimensions.json').write_text(json.dumps(notes,indent=2)+'\n')
    print('Matched reference and interface dimensions',len(notes),flush=True)
if __name__=='__main__':audit()
