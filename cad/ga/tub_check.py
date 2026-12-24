"""Compare the new cabin to the complete registered vehicle in one frame."""
from tub import *
from functools import lru_cache
from io import BytesIO
baseline=data(dest/'datums-space.json')
body=zipfile.ZipFile(master/'Open914.FCStd')
power=zipfile.ZipFile(dest/'MountedDrive.FCStd')
new=zipfile.ZipFile(BytesIO((dest/'Tub.FCStd').read_bytes()))
panel=data(dest/'tub.json')
def names(z):return [k.split('.')[0] for k in z.namelist() if k.endswith('.Shape.brp')]
drive=set(names(power))-{'RegRailL','RegRailR','RegWall'}
retained=set(rows)-drive-set(baseline['replaced'])-{k[3:] for k in panel}
allkeys=sorted(retained|drive|set(panel))
assert set(transfers)<=retained
@lru_cache(None)
def shape(k):
    if k in panel:return unpack(new,k)
    if k in drive:return unpack(power,k)
    return original(body,k)
@lru_cache(None)
def bounds(k):return shape(k).optimalBoundingBox(False)
def limits(k):
    if k in panel or k in transfers or k in drive-set(rows):
        b=bounds(k)
        return [[b.XMin,b.YMin,b.ZMin],[b.XMax,b.YMax,b.ZMax]]
    with np.load(build/'master-mesh'/(k+'.npz')) as m:
        v=m['v']
        return [v.min(0)-1,v.max(0)+1]

def evaluate():
    # Padded mesh screen for unmodified master objects only. Recheck
    # candidates with exact BRep bounds before computing common solids.
    ext=np.array([limits(k) for k in allkeys])
    checks={}
    changes=list(panel)+list(transfers)
    seen=set()
    for k in changes:
        a=bounds(k)
        lo,hi=ext[allkeys.index(k)]
        for i in np.where(np.all((ext[:,1]>=lo)&(ext[:,0]<=hi),axis=1))[0]:
            j=allkeys[i]
            if j==k or j in seen:continue
            if j in panel:continue # saved Tub.FCStd internal audit
            if k in seating and j in seating:continue # identical rigid placement
            if not a.intersect(bounds(j)):continue
            v=sum(abs(s.Volume) for s in shape(k).common(shape(j)).Solids)
            checks[k+' '+j]=round(v,6)
            if v>.001:print('OVERLAP',k,j,v,flush=True)
        seen.add(k)
        print(k,len(checks),flush=True)
    return checks
def gaps():
    pairs=[('TubC02','TubC05'),('TubC03','TubC05'),('C12','TubC03'),
           ('TubC03','ShiftHousing'),('TubC05','SelectorRod'),('TubC05','RegUpper'),
           ('TubC05','TubClutchTube'),('TubC05','TubThrottleTube'),
           ('GAAirInlet','C12'),('GAAirInlet','TubC03'),('GAAirOutlet','TubC03')]
    for s in 'LR':
        pairs.extend([('TubC06'+s,'TubR06'+s),('TubR06'+s,'RegSeat'+s),
          ('SeatShell'+s,'RegUpper'),('SeatShell'+s,'TubC05'),
          ('SeatShell'+s,'InnerSlider'+s),('TubC04','OuterLower'+s),
          ('C14'+s+'I','TubC02'),('C15'+s+'O','C14'+s+'O'),
          ('C16'+s+'I','InnerLower'+s),('TubR06'+s,'R08'+s)])
    d={}
    for a,b in pairs:
        d[a+' '+b]=round(shape(a).distToShape(shape(b))[0],5)
        print(a,b,d[a+' '+b],flush=True)
    return d
def wheel_envelopes():
    result={}
    for s in 'LR':
        # Bound the whole web overlapping the wheel in X. No allowance
        # for runout, suspension movement, side load or carcass growth.
        web=shape('TubR06'+s).common(box(1500,-800,-100,900,1600,700))
        ext=web.optimalBoundingBox(False)
        for k in ('RubberR'+s,'SportR'+s):
            b=bounds(k)
            assert b.XMin>1500 and b.XMax<2400
            result[k]=round(b.YMin-ext.YMax if s=='R' else ext.YMin-b.YMax,4)
    return result
if __name__=='__main__':
    results=evaluate()
    (stage/'tub-progress.json').write_text(json.dumps(results,indent=2))
    result=dict(occurrences=len(allkeys),changed=len(panel),translated=len(transfers),
                gaps_mm=gaps(),wheel_lateral_bound_mm=wheel_envelopes(),volume_mm3=results)
    (dest/'tub-space.json').write_text(json.dumps(result,indent=2)+'\n')
    assert max(results.values())<=.001
