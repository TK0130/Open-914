"""Cross-group static interference audit. Cache results against both native files and the transforms."""
from forms import *
from fit_center import read
import hashlib
groups=["Body","FenderR","QuarterR","DoorR","CoverR","FenderL","QuarterL","DoorL","CoverL","Hood","Deck","Roof","Bumper","BackBumper","Grille","Rain","Hatch","Windshield","RearGlass","BarFinish","Header","SideMeshR","SideMeshL","SideVentR","SideVentL","RegulatorR","RegulatorL","SideGlassR","SideGlassL","GuidesR","GuidesL","ScrapersR","ScrapersL","SailR","SailL","DoorSealR","DoorSealL","PodR","PodL","LiftR","LiftL","IndicatorR","IndicatorL","MarkerR","MarkerL","TailLampR","TailLampL","MirrorR","MirrorL"]
def installed(group,q):
    if group in ('PodR','PodL'):return spun(q,Y,-60,V(-991,0,457))
    return q
def part_map(group):
    return {k:installed(group,q) for k,q in read(group).items()}
def check(i,n):
    data={}
    seen=0
    files={g:hashlib.sha256((here/g/(g+'.FCStd')).read_bytes()).hexdigest() for g in groups}
    salt=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    cache=build/('intersections-%d-%d.json'%(i,n))
    results=json.loads(cache.read_text()) if cache.exists() else {}
    touched=set()
    for ii,g in enumerate(groups):
        if ii%n!=i or not ii:continue
        print('Checking',g,flush=True)
        if g not in data:data[g]=part_map(g)
        for h in groups[:ii]:
            name=g+' '+h
            touched.add(name)
            signature=salt+files[g]+files[h]
            if results.get(name,{}).get('signature')!=signature:
                if h not in data:data[h]=part_map(h)
                hits=[]
                for k,q in data[g].items():
                    for key,other in data[h].items():
                        bb=q.BoundBox;cc=other.BoundBox
                        if not bb.intersect(cc):continue
                        if any(min(getattr(bb,j+'Max'),getattr(cc,j+'Max'))-max(getattr(bb,j+'Min'),getattr(cc,j+'Min'))<1e-6 for j in 'XYZ'):continue
                        vol=q.common(other)
                        if abs(vol.Volume)>.01:
                            hits.append([k,key,round(vol.Volume,5),str(vol.BoundBox)])
                results[name]=dict(signature=signature,hits=hits)
            for hit in results[name]['hits']:print(hit,flush=True)
            seen+=len(results[name]['hits'])
        cache.write_text(json.dumps(results))
    assert set(results)==touched
    print('Shard',i,'overlaps',seen,flush=True)
if __name__=='__main__':
    check(int(sys.argv[1]),int(sys.argv[2]))
