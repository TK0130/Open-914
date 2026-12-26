"""Primary control piston and early second valve between pushrod tubes."""
from common import *
primary=V(-114,61,-154)
secondary=V(0,-99,-94)
def side(q):
    return moved(along(q),secondary)
def pressure_pad():
    return [moved(cyl(0,0,0,16,92),primary),side(cyl(0,0,0,13,55))],[
        moved(cyl(0,0,-1,11.15,13),primary),moved(cyl(0,0,10,8.08,74),primary),
        side(cyl(0,0,-1,8.16,11)),side(cyl(0,0,9,6.1,39))]
def spring(r,w,h,n):
    path=Part.makeHelix(h/n,h,r)
    w=Part.Wire([Part.makeCircle(w,V(r,0,0),path.Edges[0].tangentAt(0))])
    return path.makePipeShell([w],True,True)
def pressure():
    for main in [True,False]:
        key='Control' if main else 'Relief'
        def emit(k,label,row,q,c,d):
            put('Oil'+key+k,key+' valve '+label,row,moved(q,primary) if main else side(q),
                c,d*(-Z if main else -Y),'GA oil pressure')
        if main:
            plug=lathe([(0,-7),(13.85,-7),(14.4,-6.45),(14.4,-1.65),(11,-1.65),
                        (11,9),(10.25,9.75),(8.1,9.75),(8.1,5),(0,5)])
            plug=plug.cut(box(-18,-1.35,-8,36,2.7,4.3))
            emit('Plug','M22 x 1.5 slotted plug','P096-61',plug,turned,134)
            emit('Seal','C22 x 29 seal','P096-53',ring(14.5,11.1,-1.55,1.45),gold,110)
            emit('Spring','spring','P096-40',moved(spring(6.55,.95,48,12),6.1*Z),gun,78)
            piston=lathe([(0,55.2),(7.6,55.2),(8,55.6),(8,78.8),(7.6,79.2),(0,79.2)],[0,.15,.15,.15,.15,0])
            emit('Piston','16 x 24 piston','P096-30',piston,turned,35)
        else:
            plug=lathe([(0,-7),(10.6,-7),(11,-6.6),(11,-1.6),(8,-1.6),(8,8.1),(7.6,8.5),
                        (5.6,8.5),(5.6,5),(0,5)])
            socket=profile([point(i*15,5 if i%2==0 else 3.9)-8*Z for i in range(24)],0,8*Z)
            emit('Plug','M16 x 1.5 twelve-point plug','P096-63',plug.cut(socket),turned,136)
            emit('Seal','C16 x 22 seal','P096-55',ring(11,8.1,-1.5,1.4),gold,110)
            emit('Spring','spring','P096-46',moved(spring(4.4,.65,19,7),5.8*Z),gun,82)
            emit('Piston','piston','P096-33',lathe([(0,25.65),(5.55,25.65),(5.96,26.05),
                 (5.96,42),(5.6,42.36),(0,42.36)]),turned,43)
