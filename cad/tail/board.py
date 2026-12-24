from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
W,H=2160,1940
o=Image.new('RGB',(W,H),'#f6f7f5'); d=ImageDraw.Draw(o)
ink='#122f41';teal='#036868';gray='#496070';orange='#9a481c';line='#c8d3d4'
def text(x,y,s,f,size,color=ink,align='lt'):
 font=ImageFont.truetype('C:/Windows/Fonts/'+f+'.ttf',size)
 d.text((x,y),s,font=font,fill=color,anchor=align)
def caption(x,y,s):text(x,y,s,'consolab',25,teal)
def rule(x,y,x1,y1):d.line((x,y,x1,y1),fill=line,width=2)
def pic(n,x,y,w,h):
 im=Image.open('build/tail-%s.png'%n).convert('RGBA');im=im.crop(im.getbbox());im.thumbnail((w,h),Image.Resampling.LANCZOS);o.paste(im,(int(x+(w-im.width)*.5),int(y+(h-im.height)*.5)),im)
folder=Path(__file__).resolve().parent
caption(64,45,'OPEN 914   /   1974 US    914-4')
text(61,96,'Engine access lid and rear bumper','segoeuib',59)
text(2094,113,'Photo study    /    Fit unverified','segoeui',33,gray,'rt')
rule(64,188,2096,188)
caption(64,230,'01   ENGINE LID    /    CLOSED')
caption(1332,230,'02   RAIN TRAY    /    UNDERSIDE')
pic('Lid',55,284,1212,558)
pic('Tray',1332,299,760,493)
text(64,866,'Seven pinned letters sit over diamond mesh. The narrow end grilles stay on the car.','segoeui',34,gray)
rule(64,946,2096,946)
caption(64,994,'03   INNER PRESSING    /    TRAY REMOVED')
caption(1162,994,'04   REAR BUMPER    /    INSIDE')
pic('Underside',54,1052,1018,425)
pic('Inside',1152,1052,942,283)
text(1162,1360,'Two mounting bridges flank the plate recess.','segoeui',32,gray)
text(1162,1411,'The guard studs pass through the chrome shell.','segoeui',32,gray)
rule(64,1512,2096,1512)
caption(64,1564,'05   REAR BUMPER    /    EXTERIOR')
text(64,1640,'The tow plug sits inboard of the left guard.','segoeui',33,gray)
text(64,1700,'The rubber top rises over the plate opening.','segoeui',33,gray)
text(64,1760,'The apron clears a single left tailpipe.','segoeui',33,gray)
pic('Rear',817,1536,1281,369)
o.save(folder/'review.png',optimize=True)
