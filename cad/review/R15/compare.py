import numpy as np,json
from PIL import Image,ImageDraw
from pathlib import Path
root=Path(__file__).resolve().parents[3]
g=json.loads((root/'build/r15-geo.json').read_text())
v=np.array(g['v'])/g['scale']
f=np.array(g['f'])
cameras=np.array(json.loads((Path(__file__).with_name('cameras.json')).read_text())) 
r=np.arctan2(63.64436411,120.2708668)
c=np.cos(r);s=np.sin(r);rot=np.array([[1,0,0],[0,c,s],[0,-s,c]])
def project(v,cam):
    a=cam[:3];theta=np.linalg.norm(a);x,y,z=a/theta
    K=np.array([[0,-z,y],[z,0,-x],[-y,x,0]])
    M=np.eye(3)+np.sin(theta)*K+(1-np.cos(theta))*(K@K)
    q=v@rot.T@M.T
    return 500+(q[:,:2]*cam[5]+cam[3:5]-500)/(1+cam[6]*q[:,2:])
out=Image.new('RGB',(1500,1000),'white')
for i,(cam,src) in enumerate(zip(cameras,['r15v0','r15v2','r15v3','r15a','r15v1'])):
    pix=project(v,cam)
    im=Image.new('1',(1000,1000));d=ImageDraw.Draw(im)
    for tri in pix[f]:d.polygon(tri.flatten().tolist(),fill=1)
    shape=np.array(im)
    raw=Image.open(root/('reference-local/'+src+'.jpg')).convert('RGB').resize((1000,1000))
    mask=np.min(np.asarray(raw),axis=2)<230
    print(src,'IoU',round((mask&shape).sum()/(mask|shape).sum(),4),'ref only / model only',np.sum(mask&~shape),np.sum(shape&~mask))
    a=np.full((1000,1000,3),249,dtype='uint8');a[mask&shape]=[55,81,94];a[mask&~shape]=[236,92,21];a[shape&~mask]=[22,184,201]
    out.paste(Image.fromarray(a).resize((500,500)),(i%3*500,i//3*500))
out.save(root/'build/r15-diff.png')
