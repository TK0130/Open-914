"""Project two independent side references onto the published wheelbase.
Use raw pixel distances. A closure error is a reason to avoid moving parts.
"""
from pathlib import Path
import json
import numpy as np
from PIL import Image,ImageDraw,ImageFont
here=Path(__file__).resolve().parent
build=here.parents[1]/'build'
audit=json.loads((here/'wheel-audit.json').read_text())
def mesh(k):
    with np.load(build/'master-mesh'/(k+'.npz')) as file:return file['v'],file['f']
def trace(columns):
    guard,front,door_a,door_b,rear,tail=columns
    ratio=2450/(rear-front)
    x=[round(-510+(u-front)*ratio,2) for u in columns]
    return dict(columns=columns,mm_per_pixel=round(abs(ratio),5),x=x,
                length_mm=round(x[-1]-x[0],2),misclosure_mm=round(x[-1]-x[0]-4095,2))
# P914 metric table/diagram (724 x 500) and US brochure p1 at 1800 x 1272.
refs=[trace([59.5,184.5,256,399,531.5,651]),trace([1535,1249,1051,661,313,19])]
extents=audit['overhang_with_guards']
door=mesh('E03R')[0]
edge=door[door[:,2]<181,0]
cad=[round(-510-extents[0],3),-510,round(float(edge.min()),3),round(float(edge.max()),3),1940,1940+extents[1]]
length=round(cad[-1]-cad[0],3)
results=dict(factory_mm=dict(length=4095,width=1650,height=1230,wheelbase=2450,front_track=1343,rear_track=1383),
             landmarks=['front guard','front axle','door leading foot','door trailing foot','rear axle','rear guard'],
             manual=refs[0],brochure=refs[1],cad_x=cad,cad_length=length,length_error=round(length-4095,3))
(here/'body-stations.json').write_text(json.dumps(results,indent=2)+'\n')
w,h=2100,1410
ink,teal,rust,gray='#132e3b','#0a7672','#b94726','#4f6a79'
im=Image.new('RGB',(w,h),'#f3f6f5')
d=ImageDraw.Draw(im)
def text(x,y,s,n=29,col=ink,b=False,anchor='lt'):
    try:f=ImageFont.truetype('C:/Windows/Fonts/'+('segoeuib' if b else 'segoeui')+'.ttf',n)
    except OSError:f=ImageFont.truetype('DejaVuSans'+('-Bold' if b else '')+'.ttf',n)
    d.text((x,y),s,fill=col,font=f,anchor=anchor)
d.rectangle((0,0,w,163),fill=ink)
text(60,31,'OPEN 914     /     1974 US     /     SIDE PROJECTION     /     X INCREASES AFT',26,'#93d7d0',True)
text(58,79,'Body stations relative to the axle centers',55,'white',True)
def px(x):return round(106+(x+1441)*.428)
def pz(z):return round(690-z*.428)
# Project the actual triangles in the side skins. A guide silhouette
# omits small trim, internal structures, suspension and front lights.
for color,keys in [('#96b5be',['G01','G11R','G10R']),('#405e6c',['B01','B02','B05','B06','B11R','E10','U03','U07','U12R']),
                   ('#779caa',['E01R','E02R','E08','E05','E07R']),('#417685',['E03R']), (rust,['B03R','B07R'])]:
    for k in keys:
        v,f=mesh(k)
        pts=np.column_stack((106+(v[:,0]+1441)*.428,690-v[:,2]*.428)).astype(int)
        for tri in pts[f]:d.polygon([tuple(a) for a in tri],fill=color)
for x in (-510,1940):
    a,b=px(x),pz(150)
    for r,color in [(138,ink),(87,'#becdd0'),(74,'#6a8490'),(34,'#cfdbdc')]:
        d.ellipse((a-r,b-r,a+r,b+r),fill=color)
    d.line((a-20,b,a+20,b),fill=ink,width=3)
    d.line((a,b-20,a,b+20),fill=ink,width=3)
    d.line((a,b+24,a,854),fill=teal,width=3)
for x in (cad[0],cad[-1]):d.line((px(x),632,px(x),854),fill=rust,width=3)
for lo,hi,label,col in [(cad[0],-510,'931',rust),(-510,1940,'2450 wheelbase',teal),(1940,cad[-1],'1015',rust)]:
    d.line((px(lo),832,px(hi),832),fill=col,width=3)
    text((px(lo)+px(hi))//2,782,label,33,col,True,'mt')
for x,title in zip([60,530,985,1460,1840],['Reference','Front guard','Door feet','Rear guard','Length']):
    text(x,912,title,29,gray,True)
for i,(name,values,total) in enumerate([('CAD',cad,length),('Manual drawing',refs[0]['x'],refs[0]['length_mm']),('US cover photo',refs[1]['x'],refs[1]['length_mm'])]):
    for x,label in zip([60,530,985,1460,1840],[name,f'{values[0]:.0f}',f'{values[2]:.0f}  /  {values[3]:.0f}',f'{values[-1]:.0f}',f'{total:.0f}']):
        text(x,974+i*67,label,34,ink if i==0 else gray,i==0)
d.line((60,1192,2040,1192),fill='#a7bdc4',width=2)
text(60,1235,'Porsche lists 4095 mm overall. CAD exceeds that by 301 mm with the guards fitted.',36,rust,True)
text(60,1315,'Both images use wheelbase scale. Their different projected lengths limit the accuracy of individual stations.',31,gray)
im.save(here/'body-stations.png')
