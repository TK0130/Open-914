"""Right pivot axial section and console mismatch, from saved native geometry."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json
here=Path(__file__).resolve().parent
work=here.parents[1]/'build/ga'
wires=json.loads((work/'arms-sections.json').read_text())
report=json.loads((here/'arms-registration.json').read_text())['R']
ink,teal,gray,rust='#102c3f','#006d6d','#466474','#a74625'
paper='#f4f7f6'
im=Image.new('RGB',(2200,1440),paper)
d=ImageDraw.Draw(im)
def text(x,y,s,size=29,color=ink,b=False,anchor='lt'):
    try:f=ImageFont.truetype('C:/Windows/Fonts/'+('segoeuib' if b else 'segoeui')+'.ttf',size)
    except OSError:f=ImageFont.truetype('DejaVuSans'+('-Bold' if b else '')+'.ttf',size)
    d.text((x,y),s,font=f,fill=color,anchor=anchor)
palette={'TATube':'#77a2aa','TAShaft':'#b1bfc5','TAEnd':'#ebaa57','TABush':'#344959','TALink':'#649882'}
d.rectangle((0,0,2200,146),fill=ink)
text(54,25,'OPEN 914     /     1974 US     /     PET 501-00     /     RIGHT SIDE     /     mm',26,'#96dad5',True)
text(52,70,'Trailing arm pivot and outer mount',50,'white',True)
text(54,189,'01   Section through the pivot axis',34,ink,True)
d.rectangle((54,250,2146,758),fill='white')
for key,paths in wires.items():
    for path in paths:
        color=next(c for p,c in palette.items() if key.startswith(p))
        pts=[(round(141+(y-399)*5.35),round(531-z*5.35)) for y,z in path]
        if len(pts)>2:d.polygon(pts,fill=color,outline=ink,width=2)
for x in range(78,2120,36):d.line((x,531,x+18,531),fill=gray,width=2)
for i,(title,c) in enumerate([('End plug','TAEnd'),('Rubber bush','TABush'),('Pivot tube','TATube'),('Hollow shaft','TAShaft'),('Outer carrier','TALink')]):
    x=98+407*i
    d.rectangle((x,696,x+30,726),fill=palette[c],outline=ink)
    text(x+48,699,title,26,ink,True)
text(98,280,'INBOARD',24,gray,True)
text(565,280,'316 between shoulders  ·  estimated from photos',28,teal,True)
text(54,817,'02   Plan at the outer mount',34,ink,True)
text(1190,817,'03   Why the trial cannot be installed',34,ink,True)
def xy(p):return (round(160+5.3*(p[0]-1490)),round(931+5.3*(p[1]-640)))
for p in report['plate_xy']:
    x,y=xy(p)
    d.rounded_rectangle((x-53,y-32,x+53,y+32),radius=18,fill='#b9dddd',outline=teal,width=4)
    d.ellipse((x-30,y-30,x+30,y+30),outline=teal,width=3)
for p in report['pilot_xy']:
    x,y=xy(p)
    d.ellipse((x-23,y-23,x+23,y+23),outline=rust,width=5)
    d.line((x-30,y,x+30,y),rust,3)
    d.line((x,y-30,x,y+30),rust,3)
text(720,942,'Trial slot and',29,teal,True)
text(720,984,'plate hole',29,teal,True)
text(720,1103,'Chassis pilot',29,rust,True)
text(720,1146,'Ø8.5 for M10',27,rust)
text(720,1240,'Aft →',25,gray)
for i,(label,val) in enumerate([('Longest slot spacing',report['plate_sides'][-1]),('Longest pilot spacing',report['pilot_sides'][-1]),
        ('Maximum M10 allowance',2*26**.5),('Minimum mismatch',report['minimum_unabsorbed_span_mm']),('Height error with 3 mm shim',report['example_shim_top_z']-report['console_land_z'])]):
    y=930+77*i
    text(1190,y,label,30,gray)
    text(2145,y,f'{val:.2f} mm',32,rust if i>2 else ink,True,'rt')
text(54,1366,'IMAGE REFERENCE CAD     /     The trial arm shares the inner pivot axis. Both pressings intersect the current rail. No travel or fit claim.',27,rust,True)
im.save(here/'arms.png',optimize=True)
