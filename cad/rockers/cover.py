"""Removable rocker and mating holes in global coordinates. X aft, Z up, mm."""
from pathlib import Path
import sys
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'fitments'))
from common914 import *
from forms import strip,lathe,clear,prism
import sills
jack_x=80+math.sqrt(1760**2-1228**2)-115
upper=[(x,738) for x in (135,326,517,708,899,1090)]
lower=[(x,720) for x in (61,609,1122)]
ends=[(-111,786),(1511,786)]
def registered(q):
    return moved(spun(q.mirror(O,Z),X,90),V(jack_x,731.75,76))

def mates():
    # Retain the structural pressings. Only the service hole pattern changes.
    q=registered(sills.closure())
    for x,y in lower:q=q.cut(cyl(x,y,-4,3.3,10))
    yield 'C07',q
    # Preserve the original five holes in the historical shell document only.
    s=sills.threshold()
    for x in [-1010,-774,-538,-302,-103]:
        s=s.fuse(cyl(x,63.375,2,3.65,1.25,Y))
    s=registered(s.removeSplitter())
    for x,y in upper:s=s.cut(cyl(x,y,136,2.65,8))
    yield 'C10',s.removeSplitter()

def recess(sheet):
    # Raised die and punch recess the plate behind the cap. The two matched
    # tapers retain a thin wall through the four rounded corners.
    def die(delta):
        wires=[]
        for y,w,h,r in [(792.85,62,61,9),(798.5,78,77,17),(802,78,77,17)]:
            wires.append(outline([V(jack_x+dx*w/2,y+delta,76+dz*h/2)
                for dx,dz in [(-1,-1),(1,-1),(1,1),(-1,1)]],r))
        return Part.makeLoft(wires,True,True)
    sheet=sheet.fuse(die(-1).common(box(jack_x-50,790,25,100,8.25,100))).cut(die(0))
    aperture=profile([V(jack_x+x,788,76+z) for x,z in [(-19,-19),(19,-19),(19,19),(-19,19)]],4,17*Y)
    return sheet.cut(aperture)

def skin():
    # Raised end ledges, a dropped rivet shelf and a rolled lower turn-in.
    path=[(727,141.125),(757,141.125),(768,157.5),(798,157.5),
          (804,153),(804,139),(798.5,119),(798.5,30),(795,15),
          (786,4),(775,-1.25),(706,-1.25)]
    q=strip([V(-155,y,z) for y,z in path],1725*X,1.,3.6)
    # The return narrows at both wheel mouths. Fade the ends into the arch.
    q=q.cut(profile([V(x,688,z) for x,z in [(-190,-22),(-118,-22),(-155,154),(-190,154)]],0,140*Y))
    q=q.cut(profile([V(x,688,z) for x,z in [(1538,-22),(1600,-22),(1600,170),(1574,170)]],0,140*Y))
    q=q.cut(box(-185,690,130,289,82,40)).cut(box(1138,690,130,475,82,40))
    # Blank relief behind the front wing and beyond the jack reinforcement.
    for a in [[(-193,690),(3,690),(3,704),(-21,747),(-193,747)],
              [(1145,690),(1600,690),(1600,753),(1178,753),(1146,712)]]:
        q=q.cut(profile([V(x,y,-16) for x,y in a],[0,0,0,13,10],30*Z))
    # Five shallow scallops and interrupted turned-down stiffening lips.
    for x in (206,413,615,831,1014):
        q=q.cut(slab(48,26,11,-8,12,x,700))
    for a,b in [(12,178),(234,385),(441,587),(643,803),(859,986),(1042,1141)]:
        lip=strip([V(a,y,z) for y,z in [(713,-1.25),(706,-1.25),(704,-4.35)]],(b-a)*X,1,1.75)
        q=q.fuse(lip)
    for a,b,y in [(-114,-30,747),(1200,1537,753)]:
        q=q.fuse(strip([V(a,v,z) for v,z in [(y+6,-1.25),(y,-1.25),(y,2.8)]],(b-a)*X,1,1.6))
    q=recess(q)
    for x,y in upper:q=q.cut(cyl(x,y,135,2.65,14))
    for x,y in lower:q=q.cut(cyl(x,y,-8,3.6,12))
    for x,y in ends:q=q.cut(cyl(x,y,153,2.55,9))
    return q.removeSplitter()

def write(k,s):
    q=verify(s,k)
    print(k,len(q.Faces),round(q.Volume,3),q.optimalBoundingBox(False),flush=True)
    q.exportBrep(str(build/('sill-'+k+'.brp')))
def getpart(k):return Part.read(str(build/('sill-'+k+'.brp')))
if __name__=='__main__':
    write('B11',skin())
    for key,q in mates():write(key,q)
