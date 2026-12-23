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
 im=Image.open('build/nose-%s.png'%n).convert('RGBA');im=im.crop(im.getbbox());im.thumbnail((w,h),Image.Resampling.LANCZOS);o.paste(im,(int(x+(w-im.width)*.5),int(y+(h-im.height)*.5)),im)
folder=Path(__file__).resolve().parent
caption(70,59,'OPEN 914    /    1974 US   914-4                                        FRONT BODYWORK    /    E01 + B01–04 + B09')
text(66,113,'Turn signal surround and front bumper','segoeuib',67)
rule(70,222,2210,222)
caption(72,270,'PREVIOUS')
caption(1172,270,'REVISED')
pic('Previous',56,339,1065,543)
pic('Revised',1158,339,1065,543)
rule(70,918,2210,918)
pic('OldCorner',72,964,1024,568)
pic('Corner',1172,964,1024,568)
rule(1138,269,1138,1530)
text(70,1596,'The metal around the lamp','segoeuib',38)
text(1171,1596,'The bumper profile','segoeuib',38)
text(70,1663,'The raised section now narrows at each end of the oval','segoeui',32,gray)
text(70,1709,'gasket and blends into the fender shoulder.','segoeui',32,gray)
text(1171,1663,'A bowed chrome face meets a deeper, sloped rubber cap.','segoeui',32,gray)
text(1171,1709,'The ends taper back to the front edge of each fender.','segoeui',32,gray)
rule(70,1785,2210,1785)
text(70,1823,'CAD COMPARISON   /   Matching camera angles. Front assemblies shown without the supporting body. Physical fit remains unverified.','consolab',25,orange)
o.save(folder/'review.png')
