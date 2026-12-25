"""Plot side cuts at a common station and scale for each pair."""
from pathlib import Path
import json
from PIL import Image, ImageDraw, ImageFont
here=Path(__file__).resolve().parent
runs=json.loads((here.parents[1]/'build/ga/opening-sections.json').read_text())
report=json.loads((here/'hood-motion.json').read_text())
navy='#132f42'
red='#ba4230'
ochre='#fbbd19'
slate='#476574'
sheet=Image.new('RGB',(2000,1260),'#edf3f4')
canvas=ImageDraw.Draw(sheet)
def text(x,y,s,size=32,col=navy,bold=False):
    try:font=ImageFont.truetype('C:/Windows/Fonts/'+('segoeuib' if bold else 'segoeui')+'.ttf',size)
    except OSError:font=ImageFont.truetype('DejaVuSans'+('-Bold' if bold else '')+'.ttf',size)
    canvas.text((x,y),s,font=font,fill=col,anchor='lt')

text(54,43,'914    /    Front lid opening',53,navy,True)
text(55,121,'Native CAD sections     •     Front to the left     •     Model coordinates in mm',32,slate)
for x,c,label in [(1215,navy,'Cowl'),(1430,red,'Moving part'),(1740,ochre,'Overlap')]:
    canvas.rectangle((x,75,x+40,115),fill=c)
    text(x+56,77,label,31,c if c!=ochre else navy,True)
for i,run in enumerate(runs):
    cx,y,cz=run['center']
    x=54+962*i
    title=['Left hinge arm','Lid skin'][i]
    text(x,204,title,40,navy,True)
    text(x+550,213,'Y = %.2f mm'%y,30,slate)
    for j,label in enumerate(['earlier','later']):
        angle=run['angle']-(1-j)*2
        z=273+429*j
        panel=Image.new('RGB',(930,346),'white')
        d=ImageDraw.Draw(panel)
        scale=[13,27][i]
        def screen(p):return (round(465+(p[0]-cx)*scale),round(173-(p[1]-cz)*scale))
        for k,c in [('cowl',navy),(label,red),('contact',ochre)]:
            if not j and k=='contact':continue
            for loop in run['paths'][k]:
                d.polygon([screen(p) for p in loop],fill=c)
        d.line((45,308,45+5*scale,308),slate,5)
        sheet.paste(panel,(x,z))
        text(x+44,z+261,'5 mm',24,slate,True)
        hit=next(p for p in report['poses'] if p['angle']==angle)['tested_mm3'][run['part']+' U01']
        text(x,z+368,str(angle)+'°',33,navy,True)
        text(x+120,z+369,('%.2f mm³ overlap for this part'%hit if j else 'No overlap for this part'),31,slate)
text(54,1163,'Photo-based geometry   /   The sampled angles do not establish the factory travel limit.',32,navy,True)
sheet.save(here/'opening.png')
