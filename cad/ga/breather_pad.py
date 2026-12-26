"""GA crankcase and fan-end breather installation, in registered car coordinates."""
from front_comparison import *
from assembly import check_fit
from bench import save_study
from case import crankcase
from datums import case_land
from ga_exhaust import sweep
from oil_filler import pad as previous

# Position relative to the crank datum. Positive X is toward the gearbox.
position=V(-141,-14,140)
land=datum+position
angle=90
rotation=App.Rotation(Z,angle)
group='GA forward breather'
block='GA fan-end crankcase'
def socket():
    # Local coordinates around the gasket face. Two blind pivot holes for
    # the formed wire. Keep the cross shaft below the overhanging face.
    frame=slab(86,110,10,-9,9)
    wall=slab(55,98,9,-65,58,1.5,0)
    rim=slab(62,103,10,-17,9,2,0)
    cast=joined(frame,[wall,rim])
    cast=trim(cast,[axle(-45,8,-4.5,2.24,10),axle(35,8,-4.5,2.24,10)])
    opening=slab(41,82,6,-68,72,1,0)
    return [moved(cast,position)],[moved(opening,position)]

def pose(q):
    return moved(spun(moved(q,-previous),Z,angle),land)

def generate():
    crankcase(socket)
    for s,h in [(1,'R'),(-1,'L')]:
        old,_=parts.pop('GACase'+h)
        add('GAPadCase'+h,'Crankcase with fan-end tower '+h,'P077-08',case_land(old,s),mag,190*s*Y,block)
    old=read_set(dest/'OilFiller.FCStd')
    table=data(dest/'oilfiller.json')
    for k,q in old.items():
        if k=='VentHose':continue
        n,r,c,d,g=table[k]
        if k=='VentBail':
            q=moved(sweep([V(8,y,z) for y,z in [(-37,-4.5),(-50,-4.5),(-50,26.1),
                     (50,26.1),(50,-4.5),(37,-4.5)]],2.1,6),previous)
        add('GAPad'+k[4:],n,r,pose(q),c,rotation.multVec(V(*d)),group)
if __name__=='__main__':
    generate()
    save_study('BreatherPad',.04,check_fit)
