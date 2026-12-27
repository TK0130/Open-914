"""Recover seal proportions and test how much the photo datum depends on projection."""
from pathlib import Path
import sys,json
import numpy as np
from PIL import Image

# AA 039101351E and AMC. Coordinates relative to pixel (115,300) on each original.
frames={
    'AA':[[[169,296],[378,233],[455,209],[633,156]],[[200,154],[275,134],[350,115],[425,95],[500,75]],
          [[300,377],[350,360],[400,343],[450,326],[500,309]]],
    'AMC':[[[133,275],[337,231],[416,214],[599,175]],[[200,129],[250,120],[300,110],[350,101],[400,92],[450,82],[500,73]],
           [[250,365],[300,354],[350,342],[400,330],[450,319],[500,307]]]}
def projection(picks):
    lines=[np.polyfit(*np.array(line).T,1) for line in picks]
    d=[]
    for u in range(325,426,25):
        row,top,bottom=[np.polyval(l,u) for l in lines]
        d.append(110*((row-top)/(bottom-top)-.5))
    return dict(picks_px=picks,offsets_mm=d,mean_mm=float(np.mean(d)))

def gasket(path):
    a=np.asarray(Image.open(path).convert('L'))
    assert a.shape==(1200,1600)
    y,x=np.where(a<190)
    scale=(x.max()-x.min()+1)/280
    widths=[]
    for i in range(360,1241,20):
        t=np.flatnonzero(a[:,i]<190)
        for q in (t[t<400],t[t>800]):
            widths.append(int(q[-1]-q[0]+1))
    corners=[]
    for h in [1,-1]:
        for v in ([1,-1] if h==1 else [-1,1]):
            # Support points of the convex outline every two degrees.
            pts=[]
            for angle in range(12,79,2):
                r=np.radians(angle)
                j=np.argmax(x*h*np.cos(r)+y*v*np.sin(r))
                pts.append([int(x[j]),int(y[j])])
            p=np.unique(pts,axis=0)
            u,w,c=np.linalg.lstsq(np.c_[2*p,np.ones(len(p))],(p**2).sum(axis=1),rcond=None)[0]
            corners.append(dict(quadrant=[h,v],points_px=p.tolist(),radius_mm=np.sqrt(c+u*u+w*w)/scale))
    return dict(px_per_mm=scale,height_mm=(y.max()-y.min()+1)/scale,widths_px=widths,
                band_mm=np.percentile(np.array(widths)/scale,[10,50,90]).tolist(),corners=corners)

if __name__=='__main__':
    result=dict(heads={k:projection(v) for k,v in frames.items()},gasket=gasket(sys.argv[1]))
    print(result['gasket']['band_mm'],[p['radius_mm'] for p in result['gasket']['corners']])
    Path(__file__).with_name('rail-trace.json').write_text(json.dumps(result,indent=2)+'\n')
