"""Weak-perspective cross-check, independent of the bracket CAD."""
from pathlib import Path
import json
import numpy as np
here=Path(__file__).resolve().parent
# PP318IL 350 px square. Pixel centres from top left, remote boss first.
picked=np.array([[212,206],[121,160],[118,200]])
shoulder=[39,31]
features=json.loads((here/'shim-check.json').read_text())['features_xy_diameter']
xy=np.array([features[k][:2] for k in ('toe','top','large','small')])
def ratio(a,b):
    # Planar tilt compresses one axis. Three points always fit exactly.
    matrix=np.linalg.solve(a[1:]-a[0],b[1:]-b[0])
    s=np.linalg.svd(matrix,compute_uv=False)
    return s[1]/s[0]
trial={}
for label in ('ABC','ABD','ACD'):
    a=xy[['ABCD'.index(i) for i in label]]
    offsets=np.array(np.meshgrid(*[[-2,0,2]]*6)).reshape(6,-1).T.reshape(-1,3,2)
    values=[ratio(a,picked+delta) for delta in offsets]
    trial[label]=dict(axis_ratio=round(ratio(a,picked),4),
                      sensitivity_2px=[round(min(values),4),round(max(values),4)])
result=dict(PP318IL_centres_px=picked.tolist(),shoulder_px=shoulder,shoulder_ratio=round(31/39,4),
            triangle_hypotheses=trial)
(here/'mount-photo.json').write_text(json.dumps(result,indent=2)+'\n')
