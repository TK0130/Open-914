"""Forged rocker variant. Keep the measured shaft size and registered ball centers."""
from pressed_box import *
from timing import tunnel

def forging(x,end,n):
    sy=shaft_y;sz=shaft_z
    hub=roll(roll(axle(x-7.6,sy,sz,12.95,15.2),.75,0,x-7.6),.75,0,x+7.6)
    # The cast relief follows the curved forging, ending short of the tappet eye.
    web=yz(x-5.55,[(313,-28),(318,-20),(329,-4),(331,4),(341,4),
         (342,-9),(337,-23),(329,-33),(321,-38)], [3,5,7,2,2,7,9,9,4],11.1)
    eye=along(lathe([(0,329.2),(7.6,329.2),(8.55,330.1),(8.55,341.4),(7.75,342.2),(0,342.2)],.24))
    arm=Part.makeLoft([rect(w,h,r,z,x+u*(end.x-x),y) for w,h,r,z,u,y in [
        (11.1,16,4.6,-29,0,319),(11.1,15,4.8,-38,.09,318),
        (10.7,13.8,4.8,-44,.33,315),(11,12.5,4.4,-50,.69,(314+end.y)/2+1),
        (10.6,10.6,4.5,-56,1,end.y+1.8)]],True,True)
    # Short forged barrel, flat lip, shoulder, tapered back, oil drilling.
    outside=lathe([(0,-2.4),(6.15,-2.4),(6.8,-1.75),(7.15,1.85),
                   (6.88,4.8),(5.15,6.95),(2.8,7.7),(0,7.7)],
                  [0,.23,.45,.65,.69,.85,.54,0])
    cup=align(outside,end,n)
    q=joined(hub,[web,moved(eye,V(x,0,3)),arm,cup])
    axis=unit(V(x,sy,sz)-end)
    socket=Part.makeSphere(5.13,end,n)
    cuts=[axle(x-10,sy,sz,10.035,20),bore(x,325,3,5.07,22),socket,
          tunnel(end,n,-14,13.5,5.82),tunnel(end,axis,0,32,1.02)]
    for u in (x-6.1,x+4.1):
        cuts.append(yz(u,[(327,-17),(333,-7),(338,-8),(334,-20),(331,-24)],2,2))
    return trim(q,cuts)

if __name__=='__main__':
    for code,x,p,n in ways(bank_x):
        inlet=code[0]=='I'
        bank('FormLever'+code,('Inlet' if inlet else 'Exhaust')+' rocker with drilled cup '+code,
             'P093-22' if inlet else 'P093-29',forging(x,p+260*n,n),cast,
             V(37 if x>0 else -37,110,0),'GA forged rockers',bank_x)
    save_study('CupArms',.027,check_fit)
