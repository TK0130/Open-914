"""Side-shift mounting study. Solve from the differential forward.
The trial rail and firewall are alternatives to the cabin frame.
"""
from assembly import check_fit
from common import *
from bench import save_study
from rails import rail
from engine import wall
from carrier import bar_x
from pans import length

# 1970/71 Service Information pp. 75, 85 and 108. The drawing
# landmarks use the crops documented in the evidence guide.
wheelbase=2450.
front=-510.
scale=wheelbase/(907-251)
lower_x=round((front+(671-251)*scale)/10)*10
slope=(721-671)/(283-95)
gap=json.loads((dest/'carrier-space.json').read_text())['trial_shift_x']
seat_x=bar_x-gap
face=seat_x+22
def read_set(path,keys=None):
    doc=App.openDocument(str(path))
    shapes={a.Name:a.Shape.copy() for a in doc.Objects if keys is None or a.Name in keys}
    App.closeDocument(doc.Name)
    return shapes

def clearance_bar(q):
    # Retain the eyes, bosses at the mounts and the linkage window.
    # Rebuild the right span around the OC28 envelope. This plan sweep
    # is a packaging assumption. It needs a view normal to a real bar.
    x0=seat_x
    q=trim(q,[box(x0-35,80,-30,70,174,160)])
    def section(y,dx,lo,hi):
        # Flange heights from the existing end sections. The web and
        # flange thicknesses stay constant through the offset.
        return outline([V(x0+dx+x,y,z) for x,z in (
          (-14,lo), (14,lo), (14,lo+5),(3.3,lo+5),(3.3,hi-5),
          (14,hi-5),(14,hi),(-14,hi),(-14,hi-5),(-3.3,hi-5),
          (-3.3,lo+5),(-14,lo+5))], [1,1,1,2,2,1,1,1,1,2,2,1])
    rows=[(79,0,.5,34.5),(86,-1,.5,34.5),(99,-9,.8,35.5),
          (115,-18,2.5,37.3),(126,-20,3.9,38.5),(154,-20,7.3,41.4),
          (182,-20,9.8,42.9),(203,-15,10.1,43.4),(238,-2,10.8,44.1),
          (248,0,11,44.4),(255,0,11.2,44.5)]
    web=Part.makeLoft([section(*r) for r in rows],True,False)
    return joined(web,[q,axle(x0-28,155,26,11,16)]).cut(axle(x0-41,155,26,6.2,43))

def plate(q,s):
    # Round the leading toe and start the triangular brace further aft
    # to stay inside the arc of the fan casting.
    toe=slab(60,34,11,62,11,seat_x+20,60*s)
    high=box(seat_x-2,60*s-20,70,30,40,72)
    return q.common(toe.fuse(high)).removeSplitter()

def case_land(q,s):
    # The filter mounting pad continues into the right front land in the
    # earlier casting. Leave the filter, studs and oil passages in place.
    if s>0:q=q.cut(box(face-25,40,89,25,39,56))
    # Nominal thread envelopes, 15 mm engagement with a 2 mm bottom allowance.
    return trim(q,[axle(face-1,s*60,z,4.05,18) for z in (92,121)])

def revised():
    carrier=read_set(dest/'Carrier.FCStd')
    rows=json.loads((dest/'carrier.json').read_text())
    for k,q in carrier.items():
        name,row,c,d,group=rows[k]
        if k=='MountWall':q=moved(q,(lower_x-length-1.2)*X)
        else:q=moved(q,-gap*X)
        if k=='MountBar':q=clearance_bar(q)
        if k.startswith('MountBracket'):q=plate(q,1 if k.endswith('R') else -1)
        add('Reg'+k[5:],name,row,q,c,V(*d),'Registered carrier' if k!='MountWall' else 'Registered structure')
    crank=read_set(dest/'GA20.FCStd',{'GACaseL','GACaseR'})
    right=rail(lower_x-1.2)
    for s,side in [(-1,'L'),(1,'R')]:
        q=case_land(crank['GACase'+side],s)
        add('RegCase'+side,'Crankcase with support bores '+side,'P077-08',q,mag,190*s*Y,'Registered crankcase')
        add('RegRail'+side,'Revised forward rail transition '+side,'P294-03' if s<0 else 'P294-11',
            right if s>0 else right.mirror(O,Y),steel,130*s*Y,'Registered structure')
    # Register the foot at the top of the lower panel. Leave the
    # stamped detail in the original plane before rotating the part.
    upper=spun(wall(),Y,math.degrees(math.atan(slope)),V(1342,0,229))
    upper=moved(upper,(lower_x-1342)*X)
    add('RegUpper','Raked engine compartment wall','P297-45',upper,steel,-160*X,'Registered structure')

if __name__=='__main__':
    revised()
    save_study('Datums',.035,check_fit)
