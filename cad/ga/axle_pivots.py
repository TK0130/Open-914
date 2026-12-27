"""PET 501-00, static comparison in the Mounts frame. Units mm."""
from tub_check import *
from arms import origin, ends
from rear_hardware import flat

pitch_mm=1.5
projection=26.0
start=1.65

def pin():
    # Preserve the welded spigot, journal shoulder and relief of the arm.
    # +Z points away from the centre of the shaft. Both ends are identical.
    blank=lathe([(0,-20.6),(9.9,-20.6),(10.45,-20),(10.45,-8),(13.3,-8),
                 (14,-7.3),(14,-.8),(13.2,0),(6.55,0),(6.55,1.8),(7,2.3),
                 (7,30),(0,30)],
                [0,0,.12,.04,0,.08,.18,.22,.26,.12,.09,0,0])
    # RH groove opposite the crest of the nut tap (rear_hardware.tap).
    # Extend the tool through the tip chamfer, blending the root.
    path=Part.Wire(Part.makeHelix(pitch_mm,15,6.02))
    tooth=outline([V(r,0,z) for r,z in [(6.02,-.09),(7.10,-.71354),
                                          (7.10,.71354),(6.02,.09)]],[.12,0,0,.12])
    cutter=moved(path.makePipeShell([tooth],True,True),start*Z)
    # Overlap the two cuts by two pitches. Join on the shared profile.
    a=blank.cut(cutter)
    b=blank.cut(moved(cutter,8*pitch_mm*Z))
    split=15.19
    print('cuts',blank.Volume-a.Volume,blank.Volume-b.Volume,flush=True)
    q=a.common(box(-16,-16,-23,32,32,23+split)).fuse(
          b.common(box(-16,-16,split,32,32,16)),.00005).removeSplitter()
    assert 410<blank.Volume-q.Volume<630 and q.isValid(),(blank.Volume-q.Volume,q.isValid())
    return q.common(lathe([(0,-22),(15,-22),(15,projection-1),(7,projection-1),(6,projection),(0,projection)]))

def stack():
    # Use the saved DIN comparator, with the insert in a displaced-bore
    # approximation. The bench version retains its 13.36 free bore.
    bench=read_set(dest/'RearHardware.FCStd')
    nut,free=[moved(bench['Pivot'+k+'1R'],V(40,-15,0)) for k in ('Nut','Ring')]
    ring=free.cut(cyl(0,0,9,7.02,6))
    return pin(),nut,ring

def timed(q,seat):
    # A positive rotation delays the groove in azimuth, bringing its
    # crossing of the +X ray back by pitch*angle/360 along +Z.
    angle=(seat-1.2+pitch_mm/2-start)*360/pitch_mm
    return moved(spun(q,Z,angle),seat*Z)

def populate():
    stud,nut,ring=stack()
    washer=flat(7.5,14,2.5)
    for side,n,row in [('R',1,'05'),('L',-1,'02')]:
        for name,sign,shoulder,seat in [('In',-n,ends[0],6.5),('Out',n,ends[1],9)]:
            def put(key,title,ref,q,col,dy):
                # Rotate instead of mirroring either thread.
                body=moved(spun(q,X,-90*sign),origin+shoulder*n*Y)
                add('AP'+key+name+side,title+' '+name+' '+side,'P242-'+ref,body,col,
                    dy*sign*Y,'Rear pivot fit')
            put('End','Threaded pivot end, trial',row,stud,'#a3afb5',32)
            put('Nut','M14 x 1.5 locknut','17',timed(nut,seat),'#be9757',98)
            put('Ring','Locking insert, displaced bore','17',timed(ring,seat),'#437f9e',118)
            if name=='In':put('Flat','A15 washer','19',moved(washer,4*Z),'#879aa5',68)

if __name__=='__main__':
    populate()
    save_study('AxlePivots',.024,check_fit,{k:.23 for k in parts})
