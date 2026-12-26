"""Review plate from orthographic CAD renders and native interface checks."""
from pathlib import Path
import json
from PIL import Image, ImageDraw, ImageFont
here=Path(__file__).resolve().parent
work=here.parents[1]/'build/ga'
fit=json.loads((here/'tub-space.json').read_text())
geometry=json.loads((here/'tub-datums.json').read_text())
im=Image.new('RGB',(2100,2160),'#f3f6f5')
d=ImageDraw.Draw(im)
ink,teal='#112d38','#14656a'
def label(x,y,s,size=30,color=ink,bold=False):
    try:font=ImageFont.truetype('C:/Windows/Fonts/'+('segoeuib' if bold else 'segoeui')+'.ttf',size)
    except OSError:font=ImageFont.truetype('DejaVuSans'+('-Bold' if bold else '')+'.ttf',size)
    d.text((x,y),s,font=font,fill=color,anchor='lt')
def plate(name,x,y,w,h):
    pic=Image.open(work/(name+'.png')).convert('RGBA')
    pic=pic.crop(pic.getbbox())
    pic.thumbnail((w,h),Image.Resampling.LANCZOS)
    im.paste(pic,(x+(w-pic.width)//2,y+(h-pic.height)//2),pic)
d.rectangle((0,0,2100,163),fill=ink)
label(60,34,'OPEN 914     /     1974 US     /     CABIN REGISTRATION     /     ALL DIMENSIONS IN MM',27,'#9dded3',True)
label(58,81,'Seat supports, floor and firewall on the GA drivetrain',54,'white',True)
plate('GAtub',30,192,1270,936)
d.rounded_rectangle((1340,242,2040,1030),24,fill='#e3edeb')
label(1392,296,'Longitudinal stations',40,teal,True)
label(1392,375,'X increases toward the rear',30)
rail=geometry['mounts'][0]
for i,(k,v) in enumerate([('Front beam holes',rail['beam_xy'][0][0]),('Rear beam holes',rail['beam_xy'][1][0]),
                           ('Hinge axis',rail['hinge_xz'][0]),('Lower firewall',1060),('Carrier pins',1370),('Rear axle',1940)]):
    y=457+67*i
    label(1392,y,k,33)
    label(1856,y,f'{v:.0f}',34,ink,True)
label(1392,895,'Seat shell to upper wall',29,teal,True)
label(1392,943,f"{fit['gaps_mm']['SeatShellL RegUpper']:.2f} mm at this setting",31)
label(60,1138,'01   Both seats and their mounts move forward 135 mm together. The axle and engine stay fixed.',34,teal,True)
d.line((60,1216,2040,1216),fill='#b1c5c4',width=2)
plate('GApans',32,1252,983,650)
plate('GAhinges',1050,1252,991,650)
label(60,1931,'02   Floor pressings and stepped rear wall',34,teal,True)
label(1070,1931,'03   Driver rails and tunnel bridge',34,teal,True)
d.line((60,2010,2040,2010),fill='#b1c5c4',width=2)
label(60,2051,'Image reference CAD    /    Static fit only    /    Confirm the floor, frame and axle datums on a 1974 shell.',32)
im.save(here/'tub.png')
