"""GA exhaust receivers and paired stud sleeves. All lengths are millimetres."""
# Load Part with the same STEP surface-curve settings as the inclined head build.
import inclined_heads
from service_paths import *
from ga_exhaust import run,sweep,tube_color,collar,sheet,iron,paint
from hung_exhaust import flange_y,dx
from timing import on_y
from bench import save_study
from assembly import check_fit

# The milling tool and both mating parts must use the *inclined* tube axes.
def centers(s):
    return sorted(datum.x+s*(bank_x+sum(on_y(p,n,242).x for _,x,p,n in tracks(bank_x)
                  if x*t>0)/2) for t in (-1,1))

def ellipse(x,y,z,rx,ry):
    curve=Part.Ellipse(V(x,y+ry,z),V(x-rx,y,z),V(x,y,z))
    return Part.Wire([curve.toShape()])
def oval(x,y,z,rx,ry,length):
    return Part.Face(ellipse(x,y,z,rx,ry)).extrude(length*Z)
def seal(x,y):
    return oval(x,y,118,18.5,21.5,2).cut(oval(x,y,117,15,18,4))

def receiver(q,x,s):
    y=242*s
    # The outside of the socket blends into the existing boss. Keep the
    # two drilled pads separate above the cast sleeves on the primary.
    stock=[oval(x,y,99,19.6,23.5,16)]
    tools=[oval(x,y,94,18.72,21.72,26)]
    for d in [-27,27]:
        t=y+s*d
        stock.append(cyl(x,t,96.5,9.25,19 if d<0 else 8))
        tools.append(cyl(x,t,94,4.15,23))
    # Keep the coincident bore seams. Simplifying the split faces here makes
    # the reopened casting unorientable in OCCT.
    for b in stock:q=q.fuse(b)
    for t in tools:q=q.cut(t)
    return q

def pipe_points(x,s,i):
    c=305-i*63
    target=flange_y+23-46*i
    # Original muffler station and the straight header section through the rear plate.
    pts=[V(x,242*s,87),V(x,242*s,52)]
    if not i:pts.append(V(x+79,c*s,52))
    y0=c+35
    exit_y=y0+(357-i*46-y0)*.8
    pts.extend([V(1715,c*s,52),V(1880,(c+57)*s,52),V(1960,(c+57)*s,52),
                V(2090,s*y0,52),V(2210,s*exit_y,52),V(2304,s*target,52),V(2320+dx,s*target,52)])
    return pts

def primary(x,s,i):
    y=242*s
    q=run(pipe_points(x,s,i),30,14.9,16.8)
    def neck(a,b,c):
        # Align the seams of both profiles on the major axis.
        wire=Part.Wire([Part.makeCircle(a,V(x,y,87),Z,90,450)])
        return Part.makeLoft([wire,ellipse(x,y,105,b,c)],True,True).fuse(oval(x,y,105,b,c,13))
    outside=neck(16.8,17.95,20.95)
    inside=neck(14.9,15.65,18.65)
    return q.fuse(outside.cut(inside)).removeSplitter()

def flange(x,s,i):
    y=242*s
    # Cast collar and round stud eyes. A swept relief follows the pipe bend.
    q=oval(x,y,77,18.55,21.2,16)
    for d in (-27,27):
        t=y+d
        eye=cyl(x,t,74,8.65,19)
        gusset=slab(15,15,4,77,16,x,y+d*.78)
        q=joined(q,[eye,gusset]).cut(cyl(x,t,72,4.35,25))
    clearance=sweep(pipe_points(x,s,i)[:3],16.89,30)
    top=Part.makeLoft([Part.Wire([Part.makeCircle(16.89,V(x,y,87),Z,90,450)]),
                       ellipse(x,y,105,18.04,21.04)],True,True)
    return q.cut(clearance.fuse(top)).removeSplitter()

def emit(tag,name,h,q,col,d,row=None):
    add('GATherm'+tag+h,name+' '+h,row or ('P167-20' if h=='L' else 'P167-30'),
        q,col,d,'GA heat exchanger trial')
def generate():
    base=get('PivotBox')
    for s,h in [(1,'R'),(-1,'L')]:
        head=base['GAPivotHead'+h]
        for i,(t,x) in enumerate(zip('AB',centers(s))):
            print(h,t,x,flush=True)
            head=receiver(head,x,s)
            emit('Seal'+t,'Oval copper ring '+t,h,seal(x,242*s),collar,-42*Z,'P168-08')
            emit('Pipe'+t,'Oval to round primary '+t,h,primary(x,s,i),tube_color,(100-205*i)*s*Y)
            emit('Ear'+t,'Twin sleeve flange '+t,h,flange(x,s,i),iron,-81*Z)
        emit('Head','Three-stud head with oval exhaust sockets',h,head,alloy,192*Z,'P089-46')
    save_study('PortJoints',.04,check_fit)
if __name__=='__main__':generate()
