"""Read the two original STL archives. Fullseat axes aligned by the base and symmetry plane."""
from pathlib import Path
import numpy as np,json,zipfile
here=Path(__file__).resolve().parent
def vertices(key):
    with zipfile.ZipFile(next((here.parents[1]/'Stock parts').rglob(key+'.zip'))) as z:
        data=z.read(key+'.stl')
    n=int.from_bytes(data[80:84],'little')
    assert len(data)==84+n*50
    return np.unique(np.ndarray((n,3,3),'<f',data,96,(50,12,4)).reshape(-1,3),axis=0).astype(float)
def align():
    x,y,z=vertices('Fullseat').T
    a=np.deg2rad(19)
    return np.c_[(z-118)*np.cos(a)+(x+390)*np.sin(a),y+47,(x+390)*np.cos(a)-(z-118)*np.sin(a)]
if __name__=='__main__':
    v=align()
    x,y,z=v.T
    seat=[];back=[]
    for u in range(30,421,30):
        mask=(abs(x-u)<7)&(z<85)
        seat.append([u,np.percentile(z[mask&(abs(y)<125)],95),np.percentile(abs(y[mask]),98)])
    for h in range(35,666,35):
        mask=(abs(z-h)<7)&(x>300)
        back.append([h,np.percentile(x[mask&(abs(y)<95)],3),np.percentile(abs(y[mask]),98)])
    f=vertices('SeatFoam')
    f=(f-f.mean(0))@np.linalg.eigh(np.cov(f.T))[1][:,::-1]
    report=dict(full_bounds=np.round([v.min(0),v.max(0)],2).tolist(),foam_middle_98pct=np.round(np.diff(np.percentile(f,[1,99],axis=0),axis=0)[0],2).tolist(),
                base_x_top_halfwidth=np.round(seat,2).tolist(),back_z_front_halfwidth=np.round(back,2).tolist())
    (here/'scan.json').write_text(json.dumps(report,indent=1)+'\n')
    print(report)
