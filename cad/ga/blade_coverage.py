"""Compare the projected glass area traversed by the actual modeled rubber.
Use archived geometry from the repository, including the previous adapter locations.
"""
from sweep_layout import *
from PIL import Image,ImageDraw
import base64,subprocess,json,zlib
from pathlib import Path
here=Path(__file__).resolve().parent
root=here.parents[1]
prior='33ad1a3462b2a5b28d2e912e2dcac0431d83dfca'
def point(u,y):return (round(1400-2*y),round(1550-2*u))
def blank():return Image.new('1',(2800,1600))
def glass_mask():
    m=np.load(root/'build/master-mesh/G01.npz')
    v=(m['v']+[-104,0,0]-glass)@W
    im=blank()
    pen=ImageDraw.Draw(im)
    for tri in v[m['f']]:pen.polygon([point(x,y) for x,y,z in tri],fill=1)
    return np.asarray(im).copy()

def measure(script,mask):
    rows,blobs=[json.loads(line.split('push(...')[1][:-2]) for line in script.splitlines()[:2]]
    poses=json.loads(script.split('const bladeMotion=')[1].split(';')[0])['poses']
    hand_data={}
    im=blank()
    draw=ImageDraw.Draw(im)
    for hand in 'LR':
        i=next(i for i,q in enumerate(rows) if q['key']=='SweepLip'+hand)
        row=rows[i]
        raw=zlib.decompress(base64.b64decode(blobs[i]))
        v=np.frombuffer(raw,dtype='<u2',count=row['count']*3).reshape(-1,3)/65535*row['span']+row['lo']
        old=(v-glass)@W
        rubber=np.unique(v[old[:,2]-crown(*old[:,:2].T)<.5],axis=0)
        # Consecutive longitudinal stations. Average the two edge corners.
        edge=rubber[np.argsort(rubber[:,1])].reshape(-1,2,3).mean(axis=1)
        lines=[]
        for state in poses:
            a=state['blade'+hand]
            lines.append((edge@np.array(a[:9]).reshape(3,3)+a[9:]-glass)@W)
        for a,b in zip(lines,lines[1:]):
            for p,q,r,s in zip(a,a[1:],b[1:],b):
                draw.polygon([point(*v[:2]) for v in (p,q,r,s)],fill=1)
        hand_data[hand]=dict(max_station_mm=round(float(np.max(np.array(lines)[:,:,0])),2),
                             park_midpoint_mm=np.round(np.mean(lines[0][:,:2],axis=0),2).tolist())
    wet=np.asarray(im)
    hand_data['glass_percent']=round(100*float((wet&mask).sum())/mask.sum(),2)
    hand_data['outside_pixels']=int((wet&~mask).sum())
    return hand_data
if __name__=='__main__':
    mask=glass_mask()
    before=subprocess.check_output(['git','show',prior+':viewer/wipersweep.js'],cwd=root).decode()
    trial=measure((root/'viewer/wipersweep.js').read_text(),mask)
    for h in 'LR':
        trial[h]['spindle_to_adapter_mm']=round(float(np.linalg.norm(placement(h)['blade'][1]-setup(h)[0])),2)
    result=dict(previous_revision=prior,previous=measure(before,mask),trial=trial)
    print(result)
    (here/'blade-coverage.json').write_text(json.dumps(result,indent=2)+'\n')
