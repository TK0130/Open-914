"""Review of the headlight and spare trials, directly from BRep cuts."""
from pathlib import Path
import json
from PIL import Image,ImageDraw,ImageFont
here=Path(__file__).resolve().parent
data=json.loads((here.parents[1]/'build/ga/lamp-spare-sections.json').read_text())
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
label(49,43,'914    /    Headlamp travel and front trunk',50,navy,True)
label(50,118,'Longitudinal sections     •     Front to the left     •     50 mm grid     •     Trial geometry',30,slate)
for i,(name,c) in enumerate([('Body',navy),('Revised',red),('Moving',blue),('Prior',gray)]):
    x=1190+i*202
    ImageDraw.Draw(sheet).rectangle((x,71,x+33,104),fill=c)
    label(x+45,75,name,28,navy,True)
for i,row in enumerate(data['lamp']):
    x=50+i*640
    im,draw,uv=panel(620,599,-1147,656,1.46)
    draw(data['previous'],gray,3)
    for k,v in data['fixed'].items():draw(v,red if k.startswith('Lift') else navy,3)
    for k,v in row['solids'].items():draw(v,blue,3)
    a,b=uv((data['pivot'][0],data['pivot'][2]))
    d=ImageDraw.Draw(im)
    d.ellipse((a-7,b-7,a+7,b+7),outline=brass,width=3)
    d.line((a-15,b,a+15,b),brass,2)
    d.line((a,b-15,a,b+15),brass,2)
    sheet.paste(im,(x,199))
    label(x,822,['Closed','Mid crank stroke','Raised'][i],32,navy,True)
    label(x+440,822,f"{row['angle']:.1f}°",32,blue,True)
label(50,892,'Right lamp at Y = 522 mm. Gold marks the pivot axis. Gray shows the previous top return through the lens path.',29,slate)
im,draw,uv=panel(1900,555,-1175,376,1.16)
for k in ['F04','LiftNose','StowPan','StowDivider','StowTire','StowRim','StowCup','StowBolt','StowSaddle','StowEye','StowBridge','StowNut']:
    draw(data['spare'][k],gray if k=='F04' else red if k in ['StowPan','StowDivider','LiftNose'] else
         blue if k in ['StowTire','StowRim'] else navy,3)
# Enlarged detail at the actual clamp centre, deliberately separate from the overview.
im=im.crop((0,0,1145,555))
sheet.paste(im,(50,973))
close,draw,uv=panel(733,555,-860,209,2.68)
for k in ['StowPan','StowRim','StowCup','StowBolt','StowBridge','StowNut']:
    draw(data['spare'][k],{'StowPan':red,'StowRim':blue,'StowCup':brass,'StowBolt':brass}.get(k,navy),3)
sheet.paste(close,(1217,973))
label(50,1558,'Spare and tow lug    /    Y = 0 mm',32,navy,True)
label(1218,1558,'Centre clamp and captive nut',32,navy,True)
label(50,1622,'Gray shows the prior divider. The fit study uses a 13.71° incline and a face-down 5½J × 15 wheel. Verify on a car.',29,slate)
sheet.save(here/'lamp-spare-sections.png')
