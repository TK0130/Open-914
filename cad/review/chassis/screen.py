"""Windshield frame and glass return, in the inclined glass coordinate system."""
from forms import *
lo,hi,wide,narrow,tip=41,730,655,585.5,781
def rim(a,z,h):
    return screen_blank(lo,hi,narrow,wide,a,z,h)
def ring(a,b,z,h):
    return rim(a,z,h).cut(rim(b,z-1,h+2))
def envelope(a,z,h):
    w=narrow+51-a;b=wide+54-a
    return arc_panel([(a,-b,z),(a,b,z),(108,b,z),(tip-64-a,w,z),((tip-31-a,w-13,z),(tip-21-a,w-42,z)),
        ((tip-a,0,z),(tip-21-a,-w+42,z)),((tip-31-a,-w+13,z),(tip-64-a,-w,z)),(108,-b,z)],Z*h)
def frame():
    q=envelope(0,-26,26).cut(rim(17,-27,28))
    q=q.cut(envelope(1.2,-24.8,23.6).cut(rim(18.2,-26,26)))
    # Stepped channel and the raised flange supporting the upper weatherstrip.
    cap=ring(23,17,0,1.8).cut(ring(21.8,18.2,-1,1.6))
    q=q.fuse(cap)
    for k in [-1,1]:
        # Header cap screws and oval access below the two latch seats.
        for y in [340,476]:
            x=tip-18-21*((y/595)**2)
            b=moved(lathe([(3.5,-26),(6,-26),(6,-2),(8,-1),(8,0),(3.5,0)],
                           [0,.35,.8,.6,0,0]),V(x,k*y,0))
            q=q.fuse(b).cut(cyl(x,k*y,-29,3.5,32))
            q=q.cut(Part.makeCone(5.1,3.5,1.6,V(x,k*y,0),-Z))
        q=q.cut(slab(13,48,6,-28,6,tip-30,k*405))
        for y in [100,199,289,543]:
            q=q.cut(cyl(tip-17-21*(y/595)**2,y*k,-29,2.25,6))
        # Inner trim screws and elongated lower access at the A-pillar foot.
        for x in [155,312,465,622]:
            y=(685-(x-108)*.118)*k
            q=q.cut(cyl(x,y,-27,2,4))
        slot=spun(slab(49,14,6.9,-28,5),Z,-k*6)
        q=q.cut(moved(slot,V(146,685*k,0)))
    return q.removeSplitter()
def reveal():
    a=ring(17,0,-9,1.2).fuse(ring(1.2,0,-13.7,5.9)).fuse(ring(17,15.8,-9,6.6))
    for k in [-1,1]:
        for y in (53,211,369,527):
            x=lo-7+45*(y/(wide-35))**2
            a=a.cut(cyl(x,k*y,-12,2.2,9)).cut(Part.makeCone(2.8,2.2,.6,V(x,k*y,-7.8),-Z))
        for x in (184,316,448,580):
            y=wide+7-(wide-narrow)*(x-lo-84)/(hi-60-lo-84)
            a=a.cut(cyl(x,k*y,-12,2.2,9))
        for y in [112,276,438]:
            a=a.cut(cyl(hi+7-20*(y/548.5)**2,k*y,-12,2.2,9))
    return a.removeSplitter()
if __name__=='__main__':
    def incline(q):return moved(spun(q,Y,-34),V(34,0,637))
    export('Screen',[('U03',incline(frame()),O,steel),('U04',incline(reveal()),118*Z-74*X,zinc)],
           {'center_span_mm':689,'header_width_reference_mm':1171,'reveal_piercings':22,
            'screen_rake_from_horizontal_deg':34,'frame_depth_mm':26})

