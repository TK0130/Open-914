from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
W,H=2160,1830
o=Image.new('RGB',(W,H),'#f6f7f5'); d=ImageDraw.Draw(o)
ink='#122f41';teal='#036868';gray='#496070';orange='#9a481c';line='#c8d3d4'
def text(x,y,s,f,size,color=ink,align='lt'):
 font=ImageFont.truetype('C:/Windows/Fonts/'+f+'.ttf',size)
 d.text((x,y),s,font=font,fill=color,anchor=align)
def caption(x,y,s):text(x,y,s,'consolab',25,teal)
def rule(x,y,x1,y1):d.line((x,y,x1,y1),fill=line,width=2)
def pic(n,x,y,w,h):
 im=Image.open('build/rocker-%s.png'%n).convert('RGBA');im=im.crop(im.getbbox());im.thumbnail((w,h),Image.Resampling.LANCZOS);o.paste(im,(int(x+(w-im.width)*.5),int(y+(h-im.height)*.5)),im)
folder=Path(__file__).resolve().parent
caption(64,45,'OPEN 914   /   1974 US    914-4')
text(61,96,'Removable rocker covers','segoeuib',59)
text(2094,113,'Photo study    /    Fit unverified','segoeui',33,gray,'rt')
rule(64,185,2096,185)
caption(64,224,'01   LEFT LONGITUDINAL    /    EXPLODED')
pic('Explode',53,274,1398,538)
caption(1522,224,'02   JACK RECEIVER')
pic('Receiver',1505,295,556,478)
text(64,845,'The cover comes off the sill. The square opening lines up with the jack tube behind the cap.','segoeui',34,gray)
rule(64,925,2096,925)
caption(64,966,'03   LEFT    /    914 503 125 10')
caption(1128,966,'04   RIGHT    /    914 503 126 10')
pic('Cover',60,1007,980,235)
pic('Back',1128,1007,966,235)
text(64,1268,'Outer face and recessed jack opening','segoeui',31,gray)
text(1128,1268,'Inner face and stepped lower return','segoeui',31,gray)
rule(64,1344,2096,1344)
for x,name,title,labels in [
 (64,'Rivet','05   TOP    /    SIX PER SIDE',['Expansion rivet','Drive pin and','split sleeve']),
 (712,'End','06   ENDS    /    TWO PER SIDE',['4.2 × 19 screw','Flat washer','Spacer and clip']),
 (1444,'Bolt','07   BOTTOM    /    THREE PER SIDE',['M6 × 12 screw','Toothed washer','Flat washer'])]:
    caption(x,1393,title)
    pic(name,x,1441,245,326)
    for i,label in enumerate(labels):
        text(x+270,1517+i*56,label,'segoeuib' if i==0 else 'segoeui',32,ink if not i else gray)
o.save(folder/'review.png',optimize=True)
