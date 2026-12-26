"""Render the saved nose and adjacent sheet at identical before/after scales."""
from pathlib import Path
import json
from PIL import Image,ImageDraw,ImageFont
here=Path(__file__).resolve().parent
runs=json.loads((here.parents[1]/'build/ga/frontbay-sections.json').read_text())
navy='#102f40'
slate='#416177'
red='#bb402e'
gray='#657d88'
sheet=Image.new('RGB',(1960,1380),'#edf3f4')
canvas=ImageDraw.Draw(sheet)
def label(x,y,s,size=32,col=navy,bold=False):
    try:font=ImageFont.truetype('C:/Windows/Fonts/'+('segoeuib' if bold else 'segoeui')+'.ttf',size)
    except OSError:font=ImageFont.truetype('DejaVuSans'+('-Bold' if bold else '')+'.ttf',size)
    canvas.text((x,y),s,font=font,fill=col,anchor='lt')
label(48,42,'914    /    Front trunk sections',53,navy,True)
label(49,116,'Front to the left     •     Same scale throughout     •     20 mm grid',31,slate)
for x,c,title in [(1114,navy,'Cross panel'),(1409,gray,'Original'),(1656,red,'Revised')]:
    canvas.rectangle((x,65,x+38,103),fill=c)
    label(x+52,68,title,31,c,True)
for i,title in enumerate(['Original panels','Revised panels']):
    x=48+i*944
    label(x,197,title,39,navy,True)
    for j,run in enumerate(runs):
        z=263+j*531
        panel=Image.new('RGB',(915,420),'white')
        d=ImageDraw.Draw(panel)
        scale=3.54
        def screen(p):
            return round((p[0]+1220)*scale),round((([146,218][j])-p[1])*scale)
        for n in range(-1220,-959,20):
            u=screen((n,0))[0]
            d.line((u,0,u,420),fill='#e3ebef',width=2)
        for n in range(0,221,20):
            v=screen((0,n))[1]
            d.line((0,v,915,v),fill='#e3ebef',width=2)
        for k,c in [('nose',navy),('new' if i else 'old',red if i else gray)]:
            for loop in run[k]:
                pts=[screen(p) for p in loop]
                d.polygon(pts,fill=c)
                d.line(pts,fill=c,width=1)
        sheet.paste(panel,(x,z))
        label(x,z+444,['Floor','Right pocket'][j]+'     /     Y = '+str(run['y'])+' mm',30,slate,True)
        label(x+455,z+444,[['Open lower joint','Pan return seated'],['Shelf crosses panel','Shelf return seated']][j][i],30,red if i else slate)
label(48,1311,'Sections through the saved CAD surfaces. Sheet gauge and contact lengths need physical measurement.',29,slate)
sheet.save(here/'frontbay-sections.png')
