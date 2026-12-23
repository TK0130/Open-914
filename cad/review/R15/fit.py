import numpy as np
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation as R
import json
from pathlib import Path
root=Path(__file__).resolve().parents[3]
(root/'build').mkdir(exist_ok=True)
# photographed landmarks normalized to 1000px square. ABCD web, EF GH flanks, P tray bore, O side opening, JK lower toe.
obs=np.array([
[[304,111],[905,335],[231,740],[703,640],[76,257],[113,794],[858,490],[695,687],[619,191],[184,413],[233,793],[681,733]],
[[317,251],[832,353],[330,612],[730,534],[145,601],[221,791],[841,655],[750,711],[574,260],[249,535],[340,632],[722,584]],
[[576,126],[95,472],[801,664],[346,697],[818,201],[922,735],[80,684],[316,813],[328,270],[763,375],[817,708],[402,777]],
[[457,510],[65,480],[394,121],[124,269],[543,344],[443,62],[74,347],[119,219],[262,522],[471,295],[383,88],[121,205]],
[[704,351],[143,423],[612,366],[246,412],[855,685],[666,468],[131,691],[231,560],[428,352],[727,480],[0,0],[0,0]]
],float)
obs[3]*=1000/600
# unit direction along wing from top to bottom and out from the web
W=180
def points(a):
 c,h,d,k,ex,ey,ez,fy,fz,gx,gy,gz,hy,hz,px,py,pz,ou,ov,jx,jy,jz,kx,ky,kz,rad,pr=a
 A=np.zeros(3); B=np.array([W,0,0]);C=np.array([c,0,-h]);D=np.array([d,0,-k])
 E=np.array([ex,ey,ez]);F=np.array([ex*fy/ey+(ez*fy/ey-fz)*c/h,fy,fz])
 G=np.array([gx,gy,gz])+B;H=np.array([gx*hy/gy+(gz*hy/gy-hz)*(d-W)/k,hy,hz])+B
 n=np.cross(C,E);n=n/np.linalg.norm(n)
 return np.array([A,B,C,D,E,F,G,H,[px,py,pz],C*ou+E*ov-3*n,C+[jx,jy,jz],D+[kx,ky,kz]])
a=np.array([22,142,139,92,-18,105,18,60,-120,15,95,20,66,-66,90,-14,4,.39,.47,1,-4,-17,-1,-4,-20,30,6.3])
def camera(q,xy):
 M=np.linalg.lstsq(np.c_[q[:10],np.ones(10)],xy[:10],rcond=None)[0].T
 u,s,v=np.linalg.svd(M[:,:3],full_matrices=False);t=u@v
 return np.r_[R.from_matrix(np.vstack([t,np.cross(*t)])).as_rotvec(),M[:,3],s.mean(),0.001]
def project(p,cam):
 t=p@R.from_rotvec(cam[:3]).as_matrix().T
 return 500+(t[:,:2]*cam[5]+cam[3:5]-500)/(1+cam[6]*t[:,2:])
def circle(p,i,j,r):
 t=np.arange(64)*np.pi/32
 return p+r*(np.outer(np.cos(t),i)+np.outer(np.sin(t),j))
def lengths(x):
 x=x-x.mean(0)
 return np.sqrt(2*np.linalg.eigvalsh(x.T@x/len(x)))
size=np.array([[70,141,13,23],[39,122,19,19],[49,141,9,21],[60,145,15,23],[16,151,16,19]])
def fun(x,debug=False):
 a=x[:27];q=points(a);err=[]
 u=q[2]/np.linalg.norm(q[2]);v=np.cross(u,np.cross(q[4],u));v/=np.linalg.norm(v)
 side=circle(q[9],u,v,a[-2]);t=q[8].copy();t[0]=0;t/=np.linalg.norm(t)
 top=circle(q[8],[1,0,0],t,a[-1])
 for i,cam in enumerate(x[27:].reshape(-1,7)):
  z=project(q,cam);dif=z-obs[i];ds=np.r_[lengths(project(side,cam)),lengths(project(top,cam))]
  w=np.array([6,6,7,10,14,10,9,9,4,6,7,7])[:,None]
  if i==4:w[2:4]=30;w[10:]=1e7
  if debug:print(i,'errors',np.round(np.linalg.norm(dif,axis=1),1),'ellipse',ds.round(1),'camera',round(cam[-1],5))
  err.extend((dif/w).flatten());err.extend((ds-size[i])/[6,5,2,2]);err.extend([(cam[-1]-.0009)/.0009])
 err.extend([(a[14]-90)/6,(a[15]+13)/5,a[16]/6,(a[19]-a[22])/7,(a[20]-a[23])/3,(a[21]-a[24])/7])
 return np.array(err)
x=np.r_[a,np.concatenate([camera(points(a),v) for v in obs])]
sol=least_squares(fun,x,x_scale='jac',loss='soft_l1',max_nfev=120)
x=sol.x
print(sol.cost,x[:27].round(2));print(points(x[:27]).round(2));fun(x,True)
(root/'build/r15-fit.json').write_text(json.dumps(dict(landmarks=points(x[:27]).tolist(),cameras=x[27:].reshape(-1,7).tolist()),indent=2))
