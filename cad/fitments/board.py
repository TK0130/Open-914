from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
W,H=2280,1900
o=Image.new('RGB',(W,H),'#f6f7f5'); d=ImageDraw.Draw(o)
ink='#122f41';teal='#036868';gray='#496070';orange='#9a481c';line='#c8d3d4'
def text(x,y,s,f,size,color=ink,align='lt'):
 font=ImageFont.truetype('C:/Windows/Fonts/'+f+'.ttf',size)
 d.text((x,y),s,font=font,fill=color,anchor=align)
def caption(x,y,s):text(x,y,s,'consolab',25,teal)
def rule(x,y,x1,y1):d.line((x,y,x1,y1),fill=line,width=2)
def pic(n,x,y,w,h):
 im=Image.open('build/fit-%s.png'%n).convert('RGBA');im=im.crop(im.getbbox());im.thumbnail((w,h),Image.Resampling.LANCZOS);o.paste(im,(int(x+(w-im.width)*.5),int(y+(h-im.height)*.5)),im)
folder=Path(__file__).resolve().parent
caption(70,59,'OPEN 914   /   1974 US    914-4                                       INTERIOR   /   WHEELS   /   LIGHTING')
text(66,113,'Seat, road wheel and front indicator','segoeuib',62)
rule(70,222,2210,222)
for i,(key,title) in enumerate([('Scan','01    DRIVER SEAT SCAN'),('Seat','02    RECONSTRUCTED SEAT'),('Loose','03    SIX SEPARATE SOLIDS')]):
 x=72+730*i
 caption(x,268,title)
 pic(key,x,327,673,609)
rule(70,985,2210,985)
caption(72,1034,'04    5½J × 15   /   ET40   /   165 R15')
caption(935,1034,'05    US TURN SIGNAL   /   914 631 934 11')
pic('Wheel',85,1103,755,627)
rule(879,1030,879,1725)
pic('SignalFace',937,1104,447,610)
pic('Signal',1411,1100,755,622)
rule(70,1780,2210,1780)
text(70,1821,'REVIEW ONLY    /    Seat surfaces derived from scans and photos. Wheel and lens profiles estimated. Rear chassis clearance unresolved.','consolab',25,orange)
o.save(folder/'review.png')
