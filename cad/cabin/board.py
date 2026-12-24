"""Compose review sheets from the actual CAD tessellations."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
here=Path(__file__).resolve().parent
work=here.parents[1]/'build/cabin'
navy,teal,gray='#112d38','#176a6f','#445e68'
def page(h,title):
    global im,d
    im=Image.new('RGB',(2130,h),'#f4f6f4')
    d=ImageDraw.Draw(im)
    d.rectangle((0,0,2130,169),fill=navy)
    label(64,33,'OPEN 914     /     1974 US     /     INTERIOR',29,'#97d8cf',True)
    label(61,80,title,58,'white',True)
def label(x,y,value,size=31,col=gray,bold=False):
    try:font=ImageFont.truetype('C:/Windows/Fonts/'+('segoeuib' if bold else 'segoeui')+'.ttf',size)
    except OSError:font=ImageFont.truetype('DejaVuSans'+('-Bold' if bold else '')+'.ttf',size)
    d.text((x,y),value,font=font,fill=col,anchor='lt')
def plate(k,x,y):
    src=Image.open(work/(k+'.png')).convert('RGBA')
    im.paste(src,(x,y),src)
def finish(k,h):
    d.line((64,h-89,2064,h-89),fill='#a7b8b8',width=2)
    label(65,h-57,'Image reference CAD     /     Provisional fit     /     Measured parts or scans needed before fabrication',30)
    im.save(here/(k+'.png'))
page(1680,'Dashboard and door trim')
plate('Panel',65,173)
label(65,864,'01    Left-hand-drive dashboard',37,teal,True)
label(65,920,'The column opening is shown empty. The center panel carries the heating controls and a radio blank.')
plate('Left',48,990)
plate('Right',1080,990)
label(65,1516,'02    Driver side    /    Lidded map pocket',34,teal,True)
label(1084,1516,'03    Passenger side    /    Pull and lower bin',34,teal,True)
finish('review',1680)
page(1472,'Dashboard assembly    /    Exploded view')
plate('Bench',76,184)
label(65,1300,'Upper pad, folded support, instrument housings, fascia, controls and knee pad. Offsets are for inspection.')
finish('exploded',1472)
