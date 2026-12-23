from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
W,H=2280,1610
o=Image.new('RGB',(W,H),'#f6f7f5'); d=ImageDraw.Draw(o)
ink='#122f41';teal='#036868';gray='#496070';orange='#9a481c';line='#c8d3d4'
def text(x,y,s,f,size,color=ink,align='lt'):
 font=ImageFont.truetype('C:/Windows/Fonts/'+f+'.ttf',size)
 d.text((x,y),s,font=font,fill=color,anchor=align)
def caption(x,y,s):text(x,y,s,'consolab',25,teal)
def rule(x,y,x1,y1):d.line((x,y,x1,y1),fill=line,width=2)
def pic(n,x,y,w,h):
 im=Image.open('build/axle-%s.png'%n).convert('RGBA');im=im.crop(im.getbbox());im.thumbnail((w,h),Image.Resampling.LANCZOS);o.paste(im,(int(x+(w-im.width)*.5),int(y+(h-im.height)*.5)),im)

caption(76,54,'OPEN 914    /    1974 US    /    FOUR-LUG BRAKES                                      COMPONENT STUDIES     01')
text(72,114,'Brake discs and front bearing hub','segoeuib',68)
rule(74,229,2208,229)
caption(76,261,'P254-18    /    FRONT DISC WITH INTEGRAL HUB')
caption(1225,261,'P258-06    /    REAR DISC')
pic('Front_cut',52,328,1100,715)
pic('Rear_whole',1212,328,1005,620)
text(77,1065,'Ø281 × 11 mm   /   92.2 mm overall','segoeuib',37)
text(77,1128,'Section through both bearing seats with the 40 mm seal study.','segoeui',31,gray)
text(1225,998,'Ø282 × 9.5 mm   /   72.5 mm overall','segoeuib',37)
text(1225,1063,'Two countersunk screws retain the disc.','segoeui',31,gray)
text(1225,1113,'A second catalog gives a height of 79.5 mm.','segoeui',31,gray)
rule(1174,260,1174,1160)
rule(74,1202,2208,1202)
pic('Front_whole',60,1230,570,285)
pic('Rear_cut',647,1230,533,285)
pic('Screw_whole',1230,1230,260,265)
caption(1542,1259,'P258-07    /    M6 × 12')
text(1541,1322,'Cross recess and 90° seat','segoeuib',35)
text(1541,1380,'Thread shown at major diameter.','segoeui',31,gray)
text(1541,1428,'Drive profile estimated.','segoeui',31,gray)
text(76,1547,'REFERENCE ONLY    /    Hat geometry, offsets, hole positions and fits require measurement before use.','consolab',28,orange)
o.save(Path(__file__).with_name('review.png'))
