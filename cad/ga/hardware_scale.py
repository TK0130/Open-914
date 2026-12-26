"""Usage: python hardware_scale.py path/to/PR98010P.jpg (original 800 by 533)."""
from pathlib import Path
import json,sys
import numpy as np
from PIL import Image

def estimate(file):
    image=Image.open(file)
    assert image.size==(800,533)
    px=np.asarray(image.convert('L'),float)
    periods=[]
    for i,j in [(85,151),(91,149),(88,152)]:
        gradient=np.diff(px[246:300,i:j],axis=1)
        p=np.linspace(5,8,601)
        power=np.sum(abs(np.exp(2j*np.pi*np.arange(j-i-1)/p[:,None])@gradient.T)**2,axis=1)
        periods.append(round(float(p[power.argmax()]),4))
    # Upper and lower silhouette of the plain journal. Use the thread
    # pitch for axial scale and the taper in apparent diameter for drift.
    def width(x):
        ys=np.where(px[:,x]<220)[0]
        return int(ys.max()-ys.min()+1)
    samples=[(x,width(x)) for x in (170,300,450,550)]
    m,b=np.polyfit(*zip(*samples),1)
    scale=1.5/np.median(periods)
    def along(x0,x1):
        grid=np.linspace(x0,x1,301)
        return round(float((x1-x0)*scale*np.mean((m*118+b)/(m*grid+b))),2)
    return dict(periods_px=periods,journal_samples_px=samples,constant_scale_mm=round(float(548*scale),2),
        under_head_mm=along(66,614),thread_end_mm=along(66,156),journal_start_mm=along(66,171),
        flange_to_ball_center_mm=along(614,701),
        radial_mm_assuming_18_journal={k:round(float(width(x)*18/(m*x+b)),2)
            for k,x in [('ball_diameter',700),('flange_diameter',623)]})
if __name__=='__main__':
    Path(__file__).with_name('hardware-scale.json').write_text(json.dumps(estimate(sys.argv[1]),indent=2)+'\n')
