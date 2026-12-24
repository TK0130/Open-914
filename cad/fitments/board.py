from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
W,H=2280,2370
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
for i,(key,title) in enumerate([('Scan','01    DRIVER SEAT SCAN'),('Seat','02    RECONSTRUCTED SEAT'),('Loose','03    SHELL, FOAM AND COVERS')]):
 x=72+730*i
 caption(x,268,title)
 pic(key,x,327,673,609)
rule(70,985,2210,985)
caption(72,1034,'04    ONE-PIECE FIBERGLASS SHELL')
caption(807,1034,'05    FIVE FOAM PIECES ON THE SHELL')
caption(1537,1034,'06    COMPARISON SURFACES')
pic('Mould',83,1107,645,575)
pic('Padding',790,1107,660,575)
for i,t in enumerate(['The driver scan sets the seat profile.', 'The inside of the shell is inferred.', '', 'The cushion, bolsters, backrest and', 'headrest each have a separate foam', 'core and a cover with turned edges.', '', 'Inspect the shell and padding views', 'before using Explode on the seat.']):
 text(1539,1160+50*i,t,'segoeui',32,gray)
rule(70,1745,2210,1745)
caption(72,1795,'07    5½J × 15   /   ET40   /   165 R15')
caption(935,1795,'08    US TURN SIGNAL   /   914 631 934 11')
pic('Wheel',85,1864,755,356)
rule(879,1790,879,2225)
pic('SignalFace',937,1866,447,345)
pic('Signal',1411,1863,755,354)
rule(70,2260,2210,2260)
text(70,2301,'PHOTO AND SCAN STUDY    /    Hidden profiles and trim thickness unverified. Rear chassis clearance unresolved.','consolab',25,orange)
o.save(folder/'review.png',optimize=True)

# Standalone seat review for the assembly index.
W,H=2280,1150
o=Image.new('RGB',(W,H),'#f6f7f5'); d=ImageDraw.Draw(o)
caption(70,51,'OPEN 914    /    1974 US     914-4                                         INTERIOR    /    DRIVER SEAT')
text(67,110,'From the fiberglass shell to the finished seat','segoeuib',58)
rule(70,211,2210,211)
for i,(key,title) in enumerate([('Mould','01    ONE-PIECE SHELL'),('Padding','02    FOAM'),('Seat','03    UPHOLSTERY'),('Loose','04    EXPLODED VIEW')]):
 x=64+540*i
 caption(x,268,title)
 pic(key,x-9,344,509,646)
rule(70,1030,2210,1030)
text(69,1070,'The cushion, backrest, headrest and two bolsters each have a foam core and a separate cover. Shell thickness and mounting holes are estimated.','segoeui',29,gray)
o.save(folder/'seat-layers.png',optimize=True)
