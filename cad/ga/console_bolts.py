"""PET 501-00 outer mount installation trial. All dimensions in mm."""
from rear_jig import centres,inner as inner_console
from arms import mount, origin
from tub_check import *

head_z=107.8
lead=1.5
first=2.5

def screw():
    # Full thread DIN 933 comparator. Same M10 x 55 envelope and 17 AF
    # bearing head as the earlier partially threaded DIN 931 bench part.
    head=hexagon(17,-6.4,6).common(Part.makeCone(8.1,8.1+6*sqrt(3),6,V(0,0,-6.4)))
    shank=lathe([(0,-.4),(8,-.4),(7.8,0),(5,0),(5,64),(0,64)],
                [0,.08,.08,.45,0,0])
    path=Part.Wire(Part.makeHelix(lead,13.5,4.08))
    tooth=outline([V(x,0,z) for x,z in [(4.08,-.125),(5.10,-.7139),
                                        (5.10,.7139),(4.08,.125)]],[.13,0,0,.13])
    tool=path.makePipeShell([tooth],True,True)
    # Trim successive eight-turn bands from the shared helical profile.
    bands=[]
    for i in range(5):
        a=shank.cut(moved(tool,(first+12*i)*Z))
        assert shank.Volume-a.Volume>180
        z=-1 if not i else first+12*i+.77
        block=box(-10,-10,z,20,20,first+12*(i+1)+.77-z) if i<4 else lathe(
                   [(0,z),(6,z),(6,53),(4,55),(0,55)])
        bands.append(a.common(block))
    q=head.fuse(tuple(bands),.00005).removeSplitter()
    print('screw',q.isValid(),len(q.Solids),q.Volume,flush=True)
    return q

def lock():
    # Split washer at nominal material thickness. The inner entry is
    # relieved for the head-to-shank blend. Keep the split open.
    edge=outline([V(r,0,z) for r,z in [(5.52,0),(8.65,0),(8.65,2.2),(5.15,2.2),
                                      (5.15,.37)]],[.08,.14,.14,.14,.08])
    return Part.Face(edge).revolve(O,Z,354)

def tap():
    # Groove in each existing Ø8.5 pilot. Reference the underside of the
    # console, preserving lead and phase on both sides of the vehicle.
    dz=(head_z+first+lead/2-centres[0].z)%lead-2*lead
    wire=outline([V(x,0,z) for x,z in [(5.085,-.085),(5.085,.085),
                            (4.0,.71144),(4.0,-.71144)]],0)
    path=Part.Wire(Part.makeHelix(lead,21,5.085))
    return moved(path.makePipeShell([wire],True,True),dz*Z)

def populate():
    mounts=read_set(dest/'Mounts.FCStd')
    meta={**data(dest/'mounts.json'),**data(dest/'arms.json')}
    carrier=moved(mount(24)[0],origin)
    # Offset both helical seams from the pilot's parametric seam.
    stud,ring,tool=spun(screw(),Z,15),lock(),spun(tap(),Z,15)
    # Make the helix and core as one cutter before the entry chamfer.
    # A helical cut on the already trimmed pilot lost flanks in STEP.
    full=cyl(0,0,-4,4.25,25).fuse(tool)
    core=cyl(0,0,0,9,16.2).cut(full).cut(Part.makeCone(5.25,4.25,1))
    for s,n in [('R',1),('L',-1)]:
        def put(key,name,row,q,c,d):
            add('OC'+key+s,name+' '+s,row,q,c,d,'Outer mount fit')
        bracket=carrier if n==1 else carrier.mirror(O,Y)
        put('Carrier','Outer pivot carrier, revised rib',meta['TALink'+s][1],bracket,'#52636b',110*n*Y)
        tray=mounts['JigR08'+s]
        for i,v in enumerate(centres,1):
            a=V(v.x,n*v.y,v.z)
            start=a+(head_z-v.z)*Z
            old=tray.Volume
            tray=tray.cut(Part.makeCylinder(9,19,a-Z)).fuse(moved(core,a)).removeSplitter()
            assert 155<old-tray.Volume<170 and tray.isValid(),(s,i,old-tray.Volume)
            # The left taps and bolts are translated, never reflected.
            put('Bolt'+str(i),'M10 x 55 full thread trial '+str(i),'P242-08',
                moved(stud,start),'#c7a564',-125*Z)
            put('Lock'+str(i),'Split washer, seated '+str(i),'P242-10',
                moved(ring,start),'#8997a5',-55*Z)
        if s=='R':
            cheek=moved(spun(inner_console(True,True),X,90),V(origin.x,419.2,origin.z))
            put('Inner','Inner bracket, pump clearance trial',meta['JigR07R'][1],cheek,'#849399',-80*Y)
        put('Pad','Three tapped outer seats',meta['JigR08'+s][1],tray,'#859497',85*Z)

if __name__=='__main__':
    populate()
    save_study('OuterMounts',.033,check_fit,{k:.28 if 'Bolt' in k else .19 for k in parts})
