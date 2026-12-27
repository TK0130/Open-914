"""Fit both valve traces on the 444 x 639 Type 4 section (image 1308284).
Run with a local copy of the linked scan. The repository stores measured picks only.
"""
from pathlib import Path
import json,sys
from math import degrees,atan
import numpy as np
from PIL import Image

def pick(a,s,xx):
    points=[]
    for x in xx:
        # Follow the same printed line in a three-pixel search strip.
        guide=148.5+(s*(x-217.8)-110)*.219
        iy=np.arange(round(guide)-1,round(guide)+2)
        w=np.maximum(195-a[iy,x].astype(float),0)
        if w.sum()>=35:points.append([x,float(round(np.average(iy,weights=w),2))])
    return points

def run(path):
    a=np.asarray(Image.open(path).convert('L'))
    result={}
    for h,s,xx in [('left',-1,range(64,104)),('right',1,range(332,372))]:
        points=pick(a,s,xx)
        x,y=np.array(points).T
        m,b=np.polyfit(x,y,1)
        result[h]=dict(trace_px=points,down_deg=degrees(atan(s*m)),
                       rms_px=float(np.std(y-m*x)),face_trace_y_px=m*(217.8+s*109)+b)
    dest=Path(__file__).with_name('inclined-trace.json')
    dest.write_text(json.dumps(result,indent=2)+'\n')
if __name__=='__main__':run(sys.argv[1])
