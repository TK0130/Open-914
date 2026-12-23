from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
W,H=2280,1890
o=Image.new('RGB',(W,H),'#f6f7f5'); d=ImageDraw.Draw(o)
ink='#122f41';teal='#036868';gray='#496070';orange='#9a481c';line='#c8d3d4'
def text(x,y,s,f,size,color=ink,align='lt'):
 font=ImageFont.truetype('C:/Windows/Fonts/'+f+'.ttf',size)
 d.text((x,y),s,font=font,fill=color,anchor=align)
def caption(x,y,s):text(x,y,s,'consolab',25,teal)
def rule(x,y,x1,y1):d.line((x,y,x1,y1),fill=line,width=2)
def pic(n,x,y,w,h):
 im=Image.open('build/rear-%s.png'%n).convert('RGBA');im=im.crop(im.getbbox());im.thumbnail((w,h),Image.Resampling.LANCZOS);o.paste(im,(int(x+(w-im.width)*.5),int(y+(h-im.height)*.5)),im)
folder=Path(__file__).resolve().parent
caption(70,59,'OPEN 914    /    1974 US   914-4                                        REAR BODYWORK    /    E02 + E08 + E09 + B06')
text(66,113,'Rear fenders and trunk lid','segoeuib',67)
rule(70,222,2210,222)
caption(72,270,'PREVIOUS')
caption(1172,270,'REVISED')
pic('Before',56,339,1065,543)
pic('After',1158,339,1065,543)
rule(70,918,2210,918)
pic('OldSide',72,964,1024,568)
pic('Side',1172,964,1024,568)
rule(1138,269,1138,1530)
text(70,1596,'Previous quarter panel','segoeuib',38)
text(1171,1596,'Revised quarter panel','segoeuib',38)
text(70,1663,'The shoulder held a constant height from the door','segoeui',32,gray)
text(70,1709,'to the taillight, with a sharp step at the corner.','segoeui',32,gray)
text(1171,1663,'The shoulder rises over the wheel and follows the','segoeui',32,gray)
text(1171,1709,'trunk lid down to the wraparound lamp.','segoeui',32,gray)
rule(70,1785,2210,1785)
text(70,1823,'CAD COMPARISON   /   Matching camera angles. Sail panels and supporting body omitted for clarity. Physical fit remains unverified.','consolab',25,orange)
o.save(folder/'review.png')
