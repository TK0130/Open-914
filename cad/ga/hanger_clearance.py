"""Revisit the two left primaries over the sampled travel and record the open heater interfaces."""
from shift_motion import solve
from tub_check import *

def inspect():
    z=zipfile.ZipFile(dest/'HangerDrive.FCStd')
    report={}
    for h in 'LR':
        pipe=unpack(z,'AuxPipe'+h)
        level=pipe.optimalBoundingBox(False).ZMin
        end=max((f for f in pipe.Faces if f.BoundBox.ZMax<level+.001),key=lambda f:f.Area)
        gaps={}
        for k in ['GAAirInlet','GAAirOutlet','HXElbow'+h,'HXUpper'+h]:
            q=unpack(z,k)
            gap=end.distToShape(q)[0]
            assert gap>0
            gaps[k]=round(gap,4)
        report[h]=dict(open_end_mm=[round(n,3) for n in end.CenterOfMass],end_gaps_mm=gaps)
    moving={k:unpack(z,k) for k in ['LinkRod','LinkHead']}
    pipes={k:unpack(z,k) for k in ['HungHXPipeAL','HungHXPipeBL']}
    samples=[]
    for sample in data(dest/'shift-motion.json')['samples']:
        x,y=sample['dx'],sample['dy']
        placement=solve(x,y)['rear']
        gaps={}
        for k,s in moving.items():
            q=s.copy()
            q.Placement=placement.multiply(s.Placement)
            for j,p in pipes.items():
                gaps[k+' '+j]=round(q.distToShape(p)[0],4)
        assert min(gaps.values())>0
        samples.append(dict(dx=x,dy=y,gaps_mm=gaps))
    print(report,flush=True)
    print('Minimum',min(min(row['gaps_mm'].values()) for row in samples),flush=True)
    (dest/'hanger-clearance.json').write_text(json.dumps(dict(heater=report,travel=samples),indent=2)+'\n')

if __name__=='__main__':inspect()
