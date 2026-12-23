"""Audit adjoining cabin groups in their nominal common coordinates before combining them."""
from forms import *
def read(group):
    doc=App.openDocument(str(here/group/(group+'.FCStd')))
    result={o.Name:o.Shape.copy() for o in doc.Objects if hasattr(o,'Shape')}
    App.closeDocument(doc.Name)
    return result
def cabin():
    seat=read('Seat');allparts={**read('Pans'),**read('Cabin')}
    for side,k in [('L',-1),('R',1)]:
        for loc,y in [('I',220),('O',455)]:
            for key,q in seat.items():
                allparts[key[:3]+side+loc]=moved(q,V(995,k*y,0))
    return allparts
if __name__=='__main__':
    a=cabin()
    colors={'C01':steel,'C02':alloy,'C03':dark,'C04':steel,'C11':zinc,'C12':zinc,'C13':dark,
            'C14':steel,'C15':alloy,'C16':zinc,'C17':dark}
    offsets={'C01':-60,'C02':-60,'C03':60,'C04':220,'C11':190,'C12':190,'C13':-190,'C14':50,
             'C15':115,'C16':186,'C17':115}
    export('Tub',[(k,q,offsets[k[:3]]*Z,colors[k[:3]]) for k,q in a.items()],
           {'axes':'X aft, Y right, Z up','pivot_station_mm':995,'pivot_lanes_mm':[220,455],
            'crossmember_station_mm':567,'pan_brace_quantity':'R09 count retained pending inspection',
            'pairwise_overlap_limit_mm3':0.01})

