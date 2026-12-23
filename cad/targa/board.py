from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
W,H=2280,2040
o=Image.new('RGB',(W,H),'#f6f7f5'); d=ImageDraw.Draw(o)
ink='#122f41';teal='#036868';gray='#496070';orange='#9a481c';line='#c8d3d4'
def text(x,y,s,f,size,color=ink,align='lt'):
 font=ImageFont.truetype('C:/Windows/Fonts/'+f+'.ttf',size)
 d.text((x,y),s,font=font,fill=color,anchor=align)
def caption(x,y,s):text(x,y,s,'consolab',25,teal)
def rule(x,y,x1,y1):d.line((x,y,x1,y1),fill=line,width=2)
def pic(n,x,y,w,h):
 im=Image.open('build/targa-%s.png'%n).convert('RGBA');im=im.crop(im.getbbox());im.thumbnail((w,h),Image.Resampling.LANCZOS);o.paste(im,(int(x+(w-im.width)*.5),int(y+(h-im.height)*.5)),im)
folder=Path(__file__).resolve().parent
caption(70,59,'OPEN 914    /    1974 US   914-4                                       REMOVABLE ROOF    /    E10 – E14 + G39')
text(66,113,'Targa top','segoeuib',67)
text(2210,153,'Image reference CAD   /   Physical fit unverified','segoeuib',33,orange,'rt')
rule(70,222,2210,222)
caption(72,265,'01    PREVIOUS PANEL')
caption(1172,265,'02    REVISED PANEL')
# Keep both old and new panels at the same scale within the matching cameras.
for x,n in [(58,'Before'),(1158,'After')]:
 im=Image.open('build/targa-%s.png'%n).convert('RGBA')
 im=im.resize((1060,767),Image.Resampling.LANCZOS)
 o.paste(im,(x,155),im)
rule(1138,259,1138,765)
text(72,762,'The old panel stopped at the front of the targa bar.','segoeui',32,gray)
text(1172,762,'The new crown slopes down over the bar and rear seal.','segoeui',32,gray)
rule(70,841,2210,841)
caption(72,885,'03    UNDERSIDE   /   FRONT AT TOP')
caption(1172,885,'04    EXPLODED ASSEMBLY')
pic('Under',70,955,1038,623)
pic('Stack',1160,955,1045,623)
rule(1138,876,1138,1595)
text(72,1620,'Two hollow bows carry four recessed latch pads.','segoeui',32,gray)
text(1172,1620,'The rear gasket follows the two L-shaped retainers.','segoeui',32,gray)
rule(70,1692,2210,1692)
caption(72,1736,'05    ROOF PROFILE')
text(72,1805,'The crest falls about 12 mm toward the windshield','segoeui',32,gray)
text(72,1850,'and 25 mm toward the trailing edge in this model.','segoeui',32,gray)
pic('Profile',1040,1729,1170,186)
rule(70,1943,2210,1943)
text(70,1980,'REVIEW ONLY    /    Catches and fasteners omitted. Verify the roof sections, hole positions and seal compression on an original top.','consolab',25,orange)
o.save(folder/'review.png')
