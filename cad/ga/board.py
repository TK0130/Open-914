"""Lay out the FreeCAD mesh renders, using the same sheet style as the dash."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
here=Path(__file__).resolve().parent
work=here.parents[1]/'build/ga'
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
    label(64,33,'OPEN 914     /     1974 US     /     TYPE 4 ENGINE',29,'#97d8cf',True)
    label(61,80,title,58,'white',True)
    d.line((64,h-89,2064,h-89),fill='#a7b8b8',width=2)
    label(65,h-57,'Image reference CAD     /     Static assembly     /     Dimensions and operation need physical verification',30)
def plate(k,title,x,y,w,h):
    src=Image.open(work/(k+'.png')).convert('RGBA')
    src=src.crop(src.getbbox())
    src.thumbnail((w-64,h-82),Image.Resampling.LANCZOS)
    im.paste(src,(x+(w-src.width)//2,y+(h-70-src.height)//2),src)
    label(x+20,y+h-55,title,35,teal,True)

sheet('GA 2.0    /    Crankcase, heads and rotating assembly',2630)
plate('GAfull','01    Engine assembly    /    Fan end and left rocker cover',45,190,2040,1050)
plate('GAbare','02    Crankshaft, pistons and flywheel',45,1262,1000,630)
plate('GAhalf','03    Right case and main bearing webs',1080,1262,1000,630)
plate('GAhead','04    Chambers and barrel registers',45,1915,1000,595)
plate('GArocker','05    Rocker gallery and intake face',1080,1915,1000,595)
im.save(here/'review.png')
sheet('94 mm cylinder    /    Piston group',1310)
plate('GAcylinder','Ring pack, hollow pin, relieved skirt and finned cylinder',45,190,2040,1000)
im.save(here/'piston.png')

sheet('GA 2.0    /    Valves and springs',2290)
plate('GAvalves','01    Right cylinder head    /    Rocker cover removed',45,188,2040,790)
plate('GAcomponents','02    Intake valve, seat, guide, spring, retainer and split keepers',45,1003,2040,520)
plate('GAseats','03    Chamber faces    /    42 and 36 mm',45,1570,1000,575)
plate('GAkeepers','04    Recessed retainer and lock grooves',1080,1570,1000,575)
im.save(here/'valves.png')
