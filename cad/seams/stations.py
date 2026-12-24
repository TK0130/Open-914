"""Fixed body landmarks. Measure the distance to the prior and revised BReps."""
from assembly import *
original=read('Vehicle')
revised=read_doc(folder/'Seams.FCStd')
# The front axle and rocker replacements are the installed landing surfaces.
installed={**original,**read_doc(folder.parent/'rockers/Rockers.FCStd'),
           **read_doc(folder.parent/'axle/FrontAxle.FCStd')}
results=[]
def probe(label,key,mate,s,x,y,z,axis):
    point=V(x,y*s,z)
    axis=V(axis.x,axis.y*s,axis.z)
    q=installed[mate]
    guide=Part.makeLine(point-8*axis,point+8*axis)
    hits=q.section(guide).Vertexes
    assert hits,(label,key,mate,point)
    v=min(hits,key=lambda p:(p.Point-point).Length)
    a,b=[round(v.distToShape(doc[key])[0],4) for doc in (original,revised)]
    print(key,mate,label,a,b,flush=True)
    results.append(dict(feature=label,part=key,mate=mate,xyz_mm=[round(c,5) for c in v.Point],before_mm=a,after_mm=b))
for side,s in [('R',1),('L',-1)]:
    house='F05'+side
    angle=math.radians(12.55)
    for t in (75,258):
        probe('tank divider','F04',house,s,-533+.6*cos(angle)+t*sin(angle),446.4,158.3+t*cos(angle)-.6*sin(angle),Y)
    for x,y,z in [(-878,394,45.4),(-690,403,45.4),(-572,356,45.4),(-438,438,157.4)]:
        if x==-572:z=45.4+(x+650)*112/105
        probe('pan edge',house,'F01',s,x,y,z,Y)
    probe('apron return',house,'U05'+side,s,-77.8,655,272,X)
    for y in (428,531,588):
        probe('headlight pocket','F07'+side,'F03',s,-1201.7+(y-380)*81/325,y,161,X)
    for x,y in [(2204,679.5),(2310,679.5),(2480,697),(2588,711.6)]:
        probe('luggage side','R02','R13'+side,s,x,y,435.4 if x<2340 else 311.4,Y)
    for k,x,y in [('U05',12,625),('U11',1234,630)]:
        probe('inner foot',k+side,'C06'+side,s,x,y,133.25,Z)
    probe('outer foot','U05'+side,'C07'+side,s,42,726,134.75,Z)
    probe('inclined toe wall','U18',house,s,-231.27+156.67*(220-.257)/330.743,446.4,220,Y)
    probe('footwell curve','U18','C01',s,-232+193*sin(.63),614-193*cos(.63),-.01,X)
(folder/'stations.json').write_text(json.dumps(results,indent=1)+'\n')
