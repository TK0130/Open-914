"""Recompute photo scale from four lug centres, assuming a square pattern.
Picks are in pixels of the resampled crops. No source images required.
"""
from pathlib import Path
import json
# Stripped arm photo 4, crop (1200,765,310,342) resized to 512 x 564.
# Plate photo 1, crop (500,216,755,682) resized to 604 x 546.
import numpy as np
def rectify(p):
    a=[];b=[]
    for (x,y),(u,v) in zip(p,[(-.5,-.5),(.5,-.5),(.5,.5),(-.5,.5)]):
        a.extend(([x,y,1,0,0,0,-u*x,-u*y],[0,0,0,x,y,1,-v*x,-v*y]))
        b.extend((u,v))
    h=np.append(np.linalg.solve(a,b),1).reshape(3,3)
    def project(p):
        q=np.c_[p,np.ones(len(p))]@h.T
        return q[:,:2]/q[:,2,None]
    return project
def circle(p):
    x,y,r=np.linalg.lstsq(np.c_[2*p,np.ones(len(p))],np.sum(p*p,1),rcond=None)[0]
    return np.array([x,y]),np.sqrt(r+x*x+y*y)
arm=rectify([(143,93),(411,168),(371,494),(90,429)])
plate=rectify([(125,120),(438,118),(483,431),(116,437)])
od=arm([(240,103),(315,117),(375,185),(416,292),(394,405),(342,466),(266,492),(191,475),(126,410),(94,300),(116,203),(171,139)])
pitch=37.5/circle(od)[1]
bore=plate([(292,117),(392,149),(451,260),(421,349),(294,413),(185,375),(132,260),(180,161)])
inside=arm([(242,179),(345,292),(263,399),(161,280)])
def measure(pts):
    p=pts*pitch
    center,r=circle(p)
    err=np.linalg.norm(p-center,axis=1)-r
    return dict(diameter=round(2*r,3),center=np.round(center,3).tolist(),
                radial_rms=round(float(np.sqrt(np.mean(err**2))),3))
size=np.linalg.norm(np.diff(plate([(104,120),(146,120)]),axis=0))*pitch
report=dict(assumption='Square pitch, outer ring 75 mm',pitch=round(pitch,3),
            race=measure(od),inner_check=measure(inside),aperture=measure(bore),
            top_left_hole=round(size,3))
Path(__file__).with_name('bearing-photo.json').write_text(json.dumps(report,indent=2)+'\n')
