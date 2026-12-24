"""Cabin alternative on the axle-registered GA. Coordinates in millimetres."""
from datums import *
import zipfile
from pans import floor
from cabin import beam
from sills import inner as sill_inner
import numpy as np

def data(path):return json.loads(path.read_text(encoding='utf8'))
master=dest.parent/'master'
rows={r['key']:r for r in data(master/'parts.json') if r['base']}
# Single packaging pose. Preserve the lower frame bolt pattern and room
# for the fixed shifter. See README, Cabin registration, for the evidence.
shift=-135.
end=lower_x-1.2
join=1100.
seating=[k for k,r in rows.items() if r['group'] in ('Seats','Seat runners')
          or k[:3] in ('C13','C14','C15','C16','C17')]
transfers={k:[shift,0,0] for k in seating}
transfers.update(C12=[end-length,0,0],TubeSupport3=[end-length,0,0])
def unpack(z,k):
    # These standalone Part features store world coordinates in the BRep.
    q=Part.Shape()
    q.importBrepFromString(z.read(k+'.Shape.brp').decode('ascii'))
    return q
def original(z,k):
    q=unpack(z,rows[k]['native'])
    return moved(q,V(*transfers[k])) if k in transfers else q

def skin():
    z=zipfile.ZipFile(master/'Open914.FCStd')
    def put(k,name,q,group):
        r=rows[k]
        add('Tub'+k,name,r['row'],q,r['color'],V(*r['offset']),'Cabin fit '+group)
    put('C01','Front pan to seat beam',floor(True,shift,end),'pan')
    wall=read_set(dest/'Datums.FCStd',{'RegWall'})['RegWall']
    # The return is 11 mm behind the main sheet at the crown and
    # 21 mm behind it at the pan. Terminate both at the inside face.
    def seat_against_wall(q,extra):
        cut=q.fuse(extra).removeSplitter().cut(wall)
        front=max(cut.Solids,key=lambda s:s.Volume)
        assert front.BoundBox.XMax<end+21.01
        return front.removeSplitter()
    pan=seat_against_wall(floor(False,shift,end),box(end,-114,-1,25,228,1))
    put('C02','Rear pan to firewall foot',pan,'pan')
    put('C04','Seat crossmember with offset saddle',moved(beam(31),shift*X),'pan')
    # Retain the installed three-point shifter holes. Splice through two
    # constant sections clear of the service tongue and shift doubler.
    a=original(z,'C03')
    front=a.common(box(-300,-140,-10,980,280,120))
    rear=moved(a,(end-length)*X).common(box(680,-140,-10,460,280,120))
    tunnel=front.fuse(rear).removeSplitter()
    lip=max(tunnel.Faces,key=lambda f:f.CenterOfMass.x)
    assert abs(lip.CenterOfMass.x-end)<1e-5 and lip.Area>300
    tunnel=seat_against_wall(tunnel,lip.extrude(25*X))
    put('C03','Short tunnel with rear inspection opening',tunnel,'tunnel')
    for k,y,h,r in [('ClutchTube',-65,41,7.4),('ThrottleTube',-51,27,5.6),('SelectorRod',-18,42,13)]:
        wall=wall.cut(axle(end-5,y,h,r,37))
        if k!='SelectorRod':
            put(k,rows[k]['name'],original(z,k).common(box(0,-100,0,lower_x+28,120,100)),'tunnel')
    put('C05','Stepped firewall with conduit and selector ports',wall,'bulkhead')
    right=rail(join,True)
    for s,side in [(-1,'L'),(1,'R')]:
        inner=original(z,'C06'+side)
        if s>0:
            # Keep the complete oval collar ahead of the front beam foot.
            inner=moved(spun(sill_inner(False,-995).mirror(O,Z),X,90),V(length-115,731.75,76))
        inner=inner.common(box(-100,-800,-5,join+100,1600,150))
        put('C06'+side,'Inner longitudinal to return web '+side,inner,'side')
        put('R06'+side,'Rear longitudinal with recessed wheel ribs '+side,
            right if s>0 else right.mirror(O,Y),'side')
    z.close()

if __name__=='__main__':
    skin()
    (dest/'tub-placement.json').write_text(json.dumps(transfers,indent=2)+'\n')
    save_study('Tub',.035,check_fit)
