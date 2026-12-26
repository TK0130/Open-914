"""Review of the fuel tank installation, directly from BRep cuts."""
from pathlib import Path
import json
from PIL import Image,ImageDraw,ImageFont
here=Path(__file__).resolve().parent
data=json.loads((here.parents[1]/'build/ga/fuel-sections.json').read_text())
navy='#132f40'
slate='#466171'
red='#b43629'
gray='#92a1a9'
blue='#007a9a'
brass='#b17711'
sheet=Image.new('RGB',(2000,1700),'#eff4f5')
def label(x,y,s,size=32,col=navy,bold=False):
    try:font=ImageFont.truetype('C:/Windows/Fonts/'+('segoeuib' if bold else 'segoeui')+'.ttf',size)
    except OSError:font=ImageFont.truetype('DejaVuSans'+('-Bold' if bold else '')+'.ttf',size)
    ImageDraw.Draw(sheet).text((x,y),s,font=font,fill=col,anchor='lt')
def panel(w,h,left,top,scale):
    im=Image.new('RGB',(w,h),'white')
    d=ImageDraw.Draw(im)
    def uv(p):return round((p[0]-left)*scale),round((top-p[1])*scale)
    for n in range(-1200,1000,50):
        x,z=uv((n,n))
        d.line((x,0,x,h),'#e7eef0',2)
        d.line((0,z,w,z),'#e7eef0',2)
    def lines(cuts,col,width=2):
        for loop in cuts:
            d.line([uv(p) for p in loop],col,width,joint='curve')
    return im,lines,uv
label(49,42,'914    /    Front fuel tank installation',50,navy,True)
label(50,122,'1974 US     /     Longitudinal cuts     /     Front to the left     /     50 mm grid     /     Image reference CAD',30,slate)
for i,(name,c) in enumerate([('Body',navy),('Tank',blue),('Divider',red),('Hardware',brass)]):
    x=1150+i*205
    ImageDraw.Draw(sheet).rectangle((x,62,x+31,93),fill=c)
    label(x+42,66,name,26,navy,True)
def view(key,x,y,title,caption,w,left,top,scale):
    label(x,y,title,32,navy,True)
    im,draw,_=panel(w,565,left,top,scale)
    for k,curves in data[str(key)].items():
        color=red if k=='StowDivider' else blue if k in ['FuelCell','FuelExpansion'] else (
              brass if k.startswith(('Fuel','Cardan','LowerShaft','Column')) else navy)
        draw(curves,color,3 if color in (red,blue) else 2)
    sheet.paste(im,(x,y+55))
    label(x,y+643,caption,25,slate)
view(0,50,201,'01    Centreline   /   spare, divider and restraint',
     'The strap crosses the tank seam on a bridge and lands on both bulkheads.',1180,-1110,637,1.04)
view(-225,1250,201,'02    Left   /   steering relief',
     'The raised floor clears the lower shaft at Y = -225 mm.',700,-557,616,1.12)
view(321.0,50,935,'03    Right   /   recessed filler',
     'Section at Y = 321 mm through the cap, neck and upper flange.',930,-497,664,2.04)
view(166.0,1000,935,'04    Right   /   level sender',
     'The tube projects below the five-hole flange at Y = 166 mm.',950,-606,638,1.14)
sheet.save(here/'fuel.png',optimize=True)
