"""Review of the front compartment services, directly from BRep cuts."""
from pathlib import Path
import json
from PIL import Image,ImageDraw,ImageFont
here=Path(__file__).resolve().parent
data=json.loads((here.parents[1]/'build/ga/cowl-sections.json').read_text())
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
label(49,42,'914    /    Front compartment services',50,navy,True)
label(50,122,'1974 US     /     Longitudinal sections     /     Front to the left     /     50 mm grid     /     Image reference CAD',30,slate)
for i,(name,c) in enumerate([('Body',navy),('Air box',blue),('Wipers',red),('Fluids',brass)]):
    x=1150+i*205
    ImageDraw.Draw(sheet).rectangle((x,62,x+31,93),fill=c)
    label(x+42,66,name,26,navy,True)
def view(key,x,y,title,caption,left,top,scale):
    label(x,y,title,32,navy,True)
    im,draw,uv=panel(930,565,left,top,scale)
    for k,curves in data[str(key)].items():
        color=red if k.startswith('Wipe') else blue if k.startswith('Air') else (
              brass if k.startswith(('Pipe','Wash','Fuel')) else navy)
        draw(curves,color,3 if color!=navy else 2)
    sheet.paste(im,(x,y+55))
    label(x,y+643,caption,25,slate)
view(0,50,201,'01    Intake and blower   /   centreline',
     'The scroll sits above the tank band. The grille sits below the cowl slots.',-331,704,2.38)
view(182,1020,201,'02    Right spindle   /   Y = 182 mm',
     'The grommets seat on opposite faces of the recessed cowl pocket.',-263,710,2.9)
view(526,50,935,'03    Washer reservoir   /   Y = 526 mm',
     'The angled filler sits between the strut tower and hood reinforcement.',-509,674,1.74)
view(54,1020,935,'04    Fuel supply   /   Y = 54 mm',
     'The strainer sits above the feed union. The return is 40 mm farther right.',-386,283,2.7)
sheet.save(here/'cowl-services.png',optimize=True)
