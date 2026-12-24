"""PET 501-00. Bench positions only. All sections in mm."""
from assembly import check_fit
from bench import *

# Original 1500 square 914Rubber kit photo. Upper shim, pixels from top left.
# Correct the lower edge slope before converting the measured points.
px_per_mm=6.05
picks={'toe':(138,647),'top':(524,299),'large':(568,527),'small':(600,680),
       'slot_a':(305,645),'slot_b':(476,648)}
def local(u,v):
    x,y=u-600,v-680
    return V(x+.02*y,.02*x-y,0)/(px_per_mm*sqrt(1+.02**2))

def shim(t):
    # One cutting contour for all three stock gauges. The asymmetrical
    # returns on the two forks and the blend at the elbow follow the photo.
    p=[(52,546),(45,731),(710,745),(598,206),(421,241),(483,556)]
    q=profile([local(*uv) for uv in p],[.6,14.6,14.4,.5,.5,14.8],Z*t)
    def tool(name,r):return Part.makeCylinder(r,t+2,local(*picks[name])-Z)
    def slot(name,end,r):
        a=local(*picks[name])
        b=local(*end)
        normal=unit(Z.cross(b-a))*r
        web=profile([v-Z for v in (a+normal,b+normal,b-normal,a-normal)],0,(t+2)*Z)
        return tool(name,r).fuse(web).removeSplitter()
    q=q.cut(slot('toe',(102,460),5.55))
    q=q.cut(slot('top',(499,170),6.0))
    q=q.cut(slot('slot_a',picks['slot_b'],10.1).fuse(tool('slot_b',10.1)).removeSplitter())
    q=q.cut(tool('large',6.05)).cut(tool('small',5.55)).removeSplitter()
    return q

def bolt():
    # Z=0 under the bearing face. DIN 931 dimensional comparator.
    head=hexagon(17,-6.4,6.0).common(Part.makeCone(8.1,8.1+6*sqrt(3),6,V(0,0,-6.4)))
    shank=lathe([(0,-.4),(8,-.4),(7.8,0),(5,0),(5,58),(0,58)],
                [0,.08,.08,.45,0,0])
    # Single right-hand 1.5 mm lead. Female-tool section extends past
    # the crest, with a rounded valley and a tapered end on the blank.
    path=Part.Wire(Part.makeHelix(1.5,13.5,4.08))
    tooth=outline([V(x,0,z) for x,z in [(4.08,-.125),(5.10,-.7139),
                                            (5.10,.7139),(4.08,.125)]],[.13,0,0,.13])
    tool=path.makePipeShell([tooth],True,True)
    # Two nine-turn cuts prevent the kernel dropping a long helical trim.
    a=shank.cut(moved(tool,29.5*Z))
    b=shank.cut(moved(tool,41.5*Z))
    print('cut volumes',shank.Volume-a.Volume,shank.Volume-b.Volume,flush=True)
    assert min(shank.Volume-a.Volume,shank.Volume-b.Volume)>180
    # Overlap by one full turn. Join in the common portion of the lead.
    z=42.27
    a=a.common(box(-12,-12,-2,24,24,z+2))
    b=b.common(lathe([(0,z),(6,z),(6,53),(4,55),(0,55)]))
    return head.fuse(a).fuse(b,0.00005).removeSplitter()

def washer():
    # DIN 127 B comparator. Free split with a 2.2 rise across the cut.
    sections=[]
    for a in np.linspace(0,1,33):
        base=V(0,0,2.2*a)
        radial=V(cos(a*math.radians(354)),sin(a*math.radians(354)),0)
        sections.append(outline([base+radial*r+Z*z for r,z in
                          [(5.15,0),(8.65,0),(8.65,2.2),(5.15,2.2)]],.14))
    return Part.makeLoft(sections,True,False)

def stopper():
    # Pale blanking plug. Rear hollow, draft and retention lip are inferred.
    return lathe([(0,0),(7.15,0),(7.3,-.6),(7.3,-1.45),(5.65,-1.45),
                  (5.5,-4.4),(5.85,-4.6),(5.1,-6.2),(4.05,-6.2),(4.15,-1.6),(0,-1.6)],
                 [0,.45,.12,.28,.2,.12,.11,.25,.18,.45,0])

def populate():
    for t,row,col in [(2,'21','#b4bec1'),(3,'23','#a3b2b6'),(4,'25','#93a6ad')]:
        add('CamShim'+str(t),str(t)+' mm rear camber shim, alternative','P242-'+row,
            moved(shim(t),V(118*(t-3)+37,-34,0)),col,(t-3)*52*X,'Camber shims')
    screw,lock,plug=bolt(),washer(),stopper()
    for s,hand in [(1,'R'),(-1,'L')]:
        for i in range(3):
            tag=hand+str(i+1)
            origin=V(118*(i-1)-12,s*68,0)
            def put(key,title,row,q,col,offset):
                add('Cam'+key+tag,title+' '+tag,'P242-'+row,moved(q,origin),col,offset,'Trailing arm fasteners')
            def tilt(q):return spun(q,X,-90*s)
            put('Bolt','M10 x 55 outer mount bolt','08',tilt(screw),'#bea05e',-s*8*Y)
            put('Lock','M10 split lock washer, free','10',tilt(moved(lock,3*Z)),'#726654',s*58*Y)
            put('Plug','Trailing arm stopper','12',moved(plug,V(27,12*s,1.6)),'#e1ded0',s*22*Y+22*Z)

if __name__=='__main__':
    populate()
    save_study('ShimKit',.017,check_fit)
