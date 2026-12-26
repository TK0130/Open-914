"""Screen the retained body and registered rear rails with actual saved B-reps."""
from tub_check import *

def extents():
    def center(k):return [round(v,4) for v in bounds(k).Center]
    wheels={end+side:center('Sport'+end+side) for end in 'FR' for side in 'LR'}
    for side in 'LR':
        assert wheels['F'+side][0]==-510 and wheels['R'+side][0]==1940
    # Instrumented center section of the case, in the saved study axes.
    return dict(wheel_centers=wheels,
                overhang_with_guards=[round(-510-bounds('B03L').XMin,3),round(bounds('B07R').XMax-1940,3)],
                bumper_faces=[round(-510-bounds('B01').XMin,3),round(bounds('B05').XMax-1940,3)],
                roof_z=round(bounds('E10').ZMax,3),
                rear_quarter_width=round(bounds('E02R').YMax-bounds('E02L').YMin,3),
                mount_xy=[2075,558])
def run():
    result=extents()
    print(result,flush=True)
    blocks={}
    for angle in (0,-30):
        checks={}
        for side,sign in [('R',1),('L',-1)]:
            for part in ('Sport','Rubber'):
                k=part+'R'+side
                pivot=V(1940,sign*691.5,150)
                q=spun(shape(k),X,-sign*angle/60,pivot)
                box_q=q.optimalBoundingBox(False)
                for j in ['R02','R15','R16']+[p+side for p in ('TubR06','R07','R08','R10','R11','R12','R13','R14','U14','U15','U16','E02','B11')]:
                    if j not in allkeys:raise KeyError(j)
                    if not box_q.intersect(bounds(j)):continue
                    u=q.common(shape(j))
                    vol=sum(abs(s.Volume) for s in u.Solids)
                    row={'volume':round(vol,4)}
                    if vol>.001:
                        b=u.optimalBoundingBox(False)
                        row['region']=[round(v,2) for v in (b.XMin,b.XMax,b.YMin,b.YMax,b.ZMin,b.ZMax)]
                    checks[k+' '+j]=row
                    print(angle,k,j,row,flush=True)
        blocks[str(angle)]=checks
        (stage/'wheel-progress.json').write_text(json.dumps(blocks,indent=2))
    result['camber_minutes']=blocks
    (dest/'wheel-audit.json').write_text(json.dumps(result,indent=2)+'\n')
if __name__=='__main__':run()
