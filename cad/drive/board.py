"""Lay out the FreeCAD mesh renders, using the same sheet style as the dash."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
here=Path(__file__).resolve().parent
work=here.parents[1]/'build/drive'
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
    label(64,33,'OPEN 914     /     1974 US     /     DRIVETRAIN',29,'#97d8cf',True)
    label(61,80,title,58,'white',True)
    d.line((64,h-89,2064,h-89),fill='#a7b8b8',width=2)
    label(65,h-57,'Image reference CAD     /     Static assembly     /     Dimensions and operation need physical verification',30)
def plate(k,title,x,y,w,h):
    src=Image.open(work/(k+'.png')).convert('RGBA')
    src=src.crop(src.getbbox())
    src.thumbnail((w-64,h-82),Image.Resampling.LANCZOS)
    im.paste(src,(x+(w-src.width)//2,y+(h-70-src.height)//2),src)
    label(x+20,y+h-55,title,35,teal,True)

sheet('Side-shift transaxle and rear drive',2220)
plate('Drive','01    Clutch to rear hubs    /    Static assembly',45,199,2040,876)
plate('Box','02    Differential cover and selector',45,1102,1000,606)
plate('Stack','03    Clutch and release bearing',1080,1102,1000,606)
plate('Shaft','04    Half-shaft and plunging joints',45,1732,1000,367)
plate('WheelEnd','05    Stub axle, bearing and hub',1080,1732,1000,367)
im.save(here/'review.png')
sheet('Rear axle    /    Joint and hub details',2180)
plate('Joint','01    Outboard joint    /    Dowels, races, six balls, cage, seals and boot',45,195,2040,781)
plate('Star','02    33-spline star and ball cage',45,997,1000,617)
plate('Hub','03    Four-lug hub and axle nut',1080,997,1000,617)
plate('WheelEnd','04    Bearing rings and wheel-end hardware    /    Offsets for inspection only',45,1638,2040,426)
im.save(here/'joints.png')
sheet('Gearbox housing    /    Service components',2080)
plate('Box','01    Starter opening and side shift',45,195,1000,708)
plate('Tail','02    Rear cover and mounting slots',1080,195,1000,708)
plate('Casting','03    Open carrier, flanges and intermediate bearing plate',45,940,2040,1005)
im.save(here/'case.png')
