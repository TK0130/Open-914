"""Compare two candidate grids on each deck, allowing perspective and scale.
Pixels from the unscaled linked photographs, origin top left. No camera calibration.
"""
import json
from pathlib import Path
import numpy as np
photos=[np.array([[63.5,361.6],[205,282],[242,261],[371.5,190],[139.5,459.7],[269.3,382.4],[306.1,360.4],[425.5,290]]),
        np.array([[580,139.5],[715.6,182.8],[755,196.4],[901,244.2],[547.1,247.2],[674.4,290.7],[712.7,303.6],[848.7,351.8]])]
p=np.array([[-110.25,-39],[-14.25,-39],[14.25,-39],[110.25,-39],[-110.25,39],[-14.25,39],[14.25,39],[110.25,39]])
def fit(xy,uv):
    a=np.c_[xy,np.ones(len(xy))]
    m=np.vstack([np.c_[a,a*0,-xy*uv[:,0,None]],np.c_[a*0,a,-xy*uv[:,1,None]]])
    return np.r_[np.linalg.lstsq(m,uv.T.ravel(),rcond=None)[0],1].reshape(3,3)
def project(xy,H):
    u=np.c_[xy,np.ones(len(xy))]@H.T
    return u[:,:2]/u[:,2,None]

photos.append(np.array([[122,390],[337,431],[401,443],[638,487],[181,230],[385,262],[447,272],[671,309]]))
q=p.copy()
q[[0,3],0]+=[-4,4]
def residual(xy,img):
    err=project(xy,fit(xy,img))-img
    return float(np.sqrt(np.mean(np.sum(err**2,axis=1))))
if __name__=='__main__':
    out={key:dict(centers_px=img.tolist(),rectangular_rms_px=residual(p,img),
                  offset_rms_px=residual(q,img)) for key,img in zip(('original_left','original_right','replacement'),photos)}
    Path(__file__).with_name('grid-photo.json').write_text(json.dumps(out,indent=2)+'\n')
