"""Lay out the FreeCAD mesh renders, using the same sheet style as the dash."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
here=Path(__file__).resolve().parent
work=here.parents[1]/'build/cabin'
navy,teal,gray='#112d38','#176a6f','#445e68'
def label(x,y,value,size=31,col=gray,bold=False):
    try:font=ImageFont.truetype('C:/Windows/Fonts/'+('segoeuib' if bold else 'segoeui')+'.ttf',size)
    except OSError:font=ImageFont.truetype('DejaVuSans'+('-Bold' if bold else '')+'.ttf',size)
    d.text((x,y),value,font=font,fill=col,anchor='lt')
def sheet(title,h):
    global im,d
    im=Image.new('RGB',(2130,h),'#f4f6f4')
    d=ImageDraw.Draw(im)
    d.rectangle((0,0,2130,169),fill=navy)
    label(64,33,'OPEN 914     /     1974 US     /     INTERIOR',29,'#97d8cf',True)
    label(61,80,title,58,'white',True)
    d.line((64,h-89,2064,h-89),fill='#a7b8b8',width=2)
    label(65,h-57,'Image reference CAD     /     Static assembly     /     Dimensions and operation need physical verification',30)
def plate(k,title,x,y,w,h):
    src=Image.open(work/(k+'.png')).convert('RGBA')
    src=src.crop(src.getbbox())
    src.thumbnail((w-64,h-82),Image.Resampling.LANCZOS)
    im.paste(src,(x+(w-src.width)//2,y+(h-70-src.height)//2),src)
    label(x+20,y+h-55,title,35,teal,True)
sheet('Pedals, seat tracks and transmission controls',2230)
plate('Pedals','01    Driver footboard and pedal pads',45,200,1000,660)
plate('PedalBack','02    Pedal cluster from the front',1080,200,1000,660)
plate('Tracks','03    Driver rails and tilt frame',45,901,1000,627)
plate('Brake','04    Parking brake and sector',1080,901,1000,627)
plate('Tower','05    Side-shift lever and housing',45,1550,637,550)
plate('Tunnel','06    Tunnel with inspection covers',712,1550,1370,550)
im.save(here/'review.png')
sheet('Inside releases, window cranks and passenger pull',1680)
plate('Release','01    Release and lock on a common pin',45,201,1000,648)
plate('Winder','02    Crank with separate spinner',1080,201,1000,648)
plate('Right','03    Passenger door assembly',45,889,1000,650)
plate('Grab','04    Padded pull and storage pocket',1080,889,1000,650)
im.save(here/'handles.png')
