from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
W,H=2280,1630
o=Image.new('RGB',(W,H),'#f6f7f5'); d=ImageDraw.Draw(o)
ink='#122f41';teal='#036868';gray='#496070';orange='#9a481c';line='#c8d3d4'
def text(x,y,s,f,size,color=ink,align='lt'):
 font=ImageFont.truetype('C:/Windows/Fonts/'+f+'.ttf',size)
 d.text((x,y),s,font=font,fill=color,anchor=align)
def caption(x,y,s):text(x,y,s,'consolab',25,teal)
def rule(x,y,x1,y1):d.line((x,y,x1,y1),fill=line,width=2)
def pic(n,x,y,w,h):
 im=Image.open('build/nose-%s.png'%n).convert('RGBA');im=im.crop(im.getbbox());im.thumbnail((w,h),Image.Resampling.LANCZOS);o.paste(im,(int(x+(w-im.width)*.5),int(y+(h-im.height)*.5)),im)
import csv
folder=Path(__file__).resolve().parent
caption(72,58,'OPEN 914     /     1974 US     /     BODYWORK                                           E01L   +   E01R')
text(67,112,'Front fenders and turn signals','segoeuib',67)
rule(70,218,2210,218)
caption(73,263,'PREVIOUS MASTER')
caption(1171,263,'REVISED MASTER')
pic('Before',60,332,1050,615)
pic('Angle',1160,332,1050,615)
rule(1139,263,1139,954)
rule(70,990,2210,990)
caption(73,1041,'LEFT FENDER   /   OUTER FACE')
pic('Contour',56,1115,1034,365)
caption(1173,1041,'FENDER CREST RELATIVE TO HOOD CENTER   /   MM')
data=list(csv.reader((folder/'stations.csv').open()))[1:]
px=lambda x:1340+(x+1190)*.79
py=lambda z:1375-z*1.72
for z in [0,50,100]:
 y=py(z)
 d.line((1315,y,2182,y),fill='#78929c' if z==0 else line,width=2)
 text(1283,y,str(z),'consola',27,gray,'rm')
for x,lab in [(-1147,'Signal'),(-510,'Front axle'),(-145,'Cowl')]:
 d.line((px(x),1120,px(x),1415),fill=line,width=2)
 text(px(x),1443,lab,'segoeui',26,gray,'mt')
for k,color in [(2,'#738697'),(3,'#ba3a22')]:
 p=[(px(float(r[0])),py(float(r[k])-float(r[1]))) for r in data]
 d.line(p,fill=color,width=6,joint='curve')
 for i in (2,13):
  x,y=p[i];d.ellipse((x-9,y-9,x+9,y+9),fill=color)
  if k==3:text(x+15,y-18,'+%.1f'%float(data[i][4]),'segoeuib',29,color,'lb')
text(1778,1162,'Revised','segoeuib',26,'#ba3a22')
text(1730,1416,'Previous','segoeuib',24,'#617b88')
rule(70,1510,2210,1510)
text(72,1555,'PHOTO STUDY    /    Dimensions compare CAD sections. Original contours, clearances and tooling tolerances remain unverified.','consolab',25,orange)
o.save(folder/'review.png')
