"""GA three-stud induction bench. World XYZ follow the two cast head faces."""
from ga_exhaust import sweep
from front_comparison import *
from core import panel
from carrier import nut
from timing import align
from bench import save_study
from assembly import check_fit

runner_r=19.85
bore_r=18
zport=425
flange_z=305
stud_offset=24
studs=[(-65,238),(0,264),(65,238)]
head_row='P122-29'
plenum_row='P126-19'
def flange(z,d,r):
    q=slab(149,40,13,z,d,0,245.5)
    q=joined(q,[cyl(0,263,z,11,d)]+[cyl(t*40,246,z,23.5,d) for t in [-1,1]])
    return trim(q,[cyl(x,y,z-1,4.35,d+2) for x,y in studs]+
                  [cyl(t*40,246,z-1,r,d+2) for t in (-1,1)])

def origin(t):return V(40*t,262,329)
axis=V(0,.8,.6)
def fitted(q,t):return align(q,origin(t),axis)
def side(q,s):
    return moved(q if s>0 else spun(q,Z,180),V(1558-s*20,0,0))
def manifold():
    q=flange(flange_z,9,bore_r)
    paths=[]
    for t in (-1,1):
        x=t*40
        spine=[V(x,246,308),V(x,246,zport),V(x,108,zport)]
        pipe=sweep(spine,runner_r,61)
        stub=lathe([(17.95,307),(22.5,307),(22.5,326),(20.8,338),(19.85,341),
                    (17.95,341)],[0,.8,1.9,1.4,.42,0])
        # The inclined injector pocket and the bridge to its M6 post share the casting.
        stud=-t*stud_offset
        root=joined(cyl(0,0,-9,11,27),[slab(33,14,4,-6,18,stud*.5),
                    cyl(stud,0,-5,7.6,48.8),cyl(stud,0,43,3,12)])
        q=joined(q,[pipe,moved(stub,x*X+246*Y),fitted(root,t)])
        paths.extend([sweep([V(x,246,303),spine[1],V(x,105,zport)],bore_r,61),
                      fitted(cyl(0,0,-21,4.4,26),t),fitted(cyl(0,0,3,6.9,17),t),
                      fitted(cyl(0,0,8.1,7.75,18),t)])
    return trim(q,paths)

def plate(t):
    x=-t*stud_offset
    # A curled circular flange with a pierced single mounting ear.
    base=lathe([(11.9,43.8),(17,43.8),(17,45.4),(13.3,45.4),
                (13.3,47.6),(11.9,47.6)],[.25,.4,.42,.58,.3,.24])
    ear=slab(18.4,15,6,43.8,1.6,x*.89)
    q=joined(base,[ear]).cut(cyl(x,0,43,3.3,4))
    return q.removeSplitter()

def plenum():
    # Rolled seam between the pressed halves. Each runner ends inside its boot.
    def shell(t):
        q=slab(188-2*t,142-2*t,37-t,380+t,90-2*t)
        for z in (380+t,470-t):q=roll(q,23-t,2,z)
        return q
    pocket=shell(1.35)
    q=joined(shell(0),[slab(195,149,39,423,3),slab(72,94,12,464,9)])
    tools=[pocket,cyl(0,0,460,23,20)]
    for y in [-38,38]:tools.append(cyl(0,y,458,4.25,24))
    for s in (-1,1):
        for t in (-1,1):
            x=s*(-20+40*t)
            q=q.fuse(Part.makeCylinder(runner_r,51,V(x,52*s,zport),s*Y))
            tools.append(Part.makeCylinder(bore_r,60,V(x,48*s,zport),s*Y))
    return moved(trim(q,tools),1558*X)

def make():
    q=manifold()
    for s,h in [(-1,'L'),(1,'R')]:
        def part(k,name,row,a,c,d):
            add('In'+k+h,name+' '+h,row,side(a,s),c,V(s*d.x,s*d.y,d.z),'GA inlet '+h)
        part('Runner','Paired intake runners',head_row,q,'#999b90',90*Z)
        part('Flange','Three-stud port gasket','P121-08',flange(300,5,17.8),'#825137',28*Z)
        for t in (-1,1):
            i='F' if s*t<0 else 'A'
            x=-t*stud_offset
            boot=lathe([(19.92,84),(23.65,84),(23.65,87),(23.2,88),(23.2,123),(23.65,124),
                        (23.65,127),(19.92,127)],.3)
            part('Boot'+i,'Runner sleeve '+i,'P122-31',moved(along(boot),V(40*t,0,zport)),rubber,-48*Y+84*Z)
            lock=ring(5.85,3.1,45.4,1.5).cut(box(2.8,-.47,45,5,.94,3))
            for key,title,row,b,col,length in [
                ('Plate','Injector retainer','P122-46',plate(t),turned,55),
                ('Lock','B6 split washer','P122-49',moved(lock,x*X),iron,78),
                ('Nut','M6 injector nut','P122-51',moved(nut(10,3.06,46.9,5),x*X),gold,100)]:
                part(key+i,title+' '+i,row,fitted(b,t),col,axis*length+90*Z)
    add('InPlenum','GA air distributor',plenum_row,plenum(),'#424748',90*Z,'GA air distributor')

if __name__=='__main__':
    make()
    save_study('Induction',.05,check_fit)
