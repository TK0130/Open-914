"""Matched cast barrels for the bank registration trial, dimensions in mm."""
from bank_core import *
def barrel():
    # Local axial coordinate along Z, then orient the bore outboard.
    # 100 / 105 seats. The turned lead-in and end land follow the kit photo.
    wall=[(47.4,81),(49.35,81),(50,81.65),(50,110),(55.5,110),(55.5,112.6),(52,113.1)]
    for i in range(18):
        a=114+4.48*i
        r=62.5 if i<10 else [64,66,68,69,70,71,72,72][i-10]
        wall.extend([(52,a),(r-.28,a+.42),(r,a+.69),(r,a+1.7),
                     (r-.28,a+1.97),(52,a+2.4)])
    wall.extend([(52,193.1),(56,193.45),(56,193.9),(52.5,193.9),
                 (52.5,202.7),(52.1,deck),(47.3,deck),(47,deck-.30),(47,81.4)])
    q=lathe(wall).common(box(-60,-69,80,120,124.5,125))
    # Paired skirt scallops and open channels on the short fins.
    relief=box(-24,-55,76,48,110,11)
    relief=relief.makeFillet(4,[e for e in relief.Edges if abs(e.tangentAt(0).y)>.99 and e.CenterOfMass.z>86])
    tools=[relief]+[cyl(x,z,108,6.9,88) for x in (-48,48) for z in (-39,39)]
    return along(trim(q,tools))
if __name__=='__main__':
    q=barrel()
    for x,s,k in pins:
        a=q if s>0 else spun(q,Z,180)
        add('GAOffsetBarrel'+k,'94 mm finned cylinder '+k,'P139-57',
            moved(a,datum+x*X),iron,V(x*.4,s*320,0),'GA bank cylinders')
    save_study('BankCylinders',.044,check_fit)
