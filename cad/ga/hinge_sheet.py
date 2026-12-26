"""Plot side cuts at a common station and scale for each pair."""
from pathlib import Path
import json
from PIL import Image, ImageDraw, ImageFont
here=Path(__file__).resolve().parent
runs=json.loads((here.parents[1]/'build/ga/trace-sections.json').read_text())
reports=[json.loads((here/(name+'-motion.json')).read_text()) for name in ('hood','trace')]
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

text(54,43,'914    /    Front hinge comparison',53,navy,True)
text(55,121,'Left side     •     Front to the left     •     Identical section scales',32,slate)
for x,c,label in [(1215,navy,'Cowl'),(1430,red,'Hinge arm'),(1740,ochre,'Overlap')]:
    canvas.rectangle((x,75,x+40,115),fill=c)
    text(x+56,77,label,31,c if c!=ochre else navy,True)
for i,name in enumerate(['Previous throat','Revised throat']):
    x=54+962*i
    text(x,204,name,40,navy,True)
    for j,run in enumerate(runs):
        angle=run['angle']
        cx,y,cz=run['center']
        z=273+429*j
        panel=Image.new('RGB',(930,346),'white')
        d=ImageDraw.Draw(panel)
        scale=12
        def screen(p):return (round(465+(p[0]-cx)*scale),round(156-(p[1]-cz)*scale))
        for loops,c in [(run['cowl'],navy),(run['arms'][i],red),(run['hits'][i],ochre)]:
            for loop in loops:
                d.polygon([screen(p) for p in loop],fill=c)
        sheet.paste(panel,(x,z))
        volume=next(p for p in reports[i]['poses'] if p['angle']==angle)['tested_mm3'][['HingeArmL U01','TraceArmL U01'][i]]
        text(x,z+368,str(angle)+'°',33,navy,True)
        text(x+105,z+369,('%.2f mm³ overlap'%volume if volume else 'No overlap'),31,slate)
        text(x+594,z+369,'Y = %.2f mm'%y,30,slate)
canvas.line((56,1179,176,1179),slate,6)
text(192,1163,'10 mm',30,slate,True)
text(365,1163,'Photo-based geometry    /    Yellow marks the intersection with the cowl.',32,navy,True)
sheet.save(here/'hinge-compare.png')
