"""Section through opposed retaining screws, taken from the saved right corner."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json
here=Path(__file__).resolve().parent
work=here.parents[1]/'build/ga'
wires=json.loads((work/'bearing-sections.json').read_text())
report=json.loads((here/'bearing-check.json').read_text())
ink,teal,gray,rust='#102c3f','#006d6d','#466474','#a74625'
paper='#f4f7f6'
im=Image.new('RGB',(2200,1670),paper)
d=ImageDraw.Draw(im)
def text(x,y,s,size=29,color=ink,b=False,anchor='lt'):
    try:f=ImageFont.truetype('C:/Windows/Fonts/'+('segoeuib' if b else 'segoeui')+'.ttf',size)
    except OSError:f=ImageFont.truetype('DejaVuSans'+('-Bold' if b else '')+'.ttf',size)
    d.text((x,y),s,font=f,fill=color,anchor=anchor)
palette={'WESeat':'#668694','WEPlate':'#ef9356','WEFix':'#dbc07b','WERing':'#ab7b33',
         'RBOuter':'#4eafab','RBInner':'#a2d7d0','RBSeal':'#364651',
         'RearHub':'#c2cdd3','RearStub':'#899baa','Stub':'#9ea5aa'}
def section(w,h,x0,y0,s,at):
    tile=Image.new('RGB',(w,h),'white')
    draw=ImageDraw.Draw(tile)
    for k,paths in wires.items():
        color=next((c for p,c in palette.items() if k.startswith(p)),'#cfdee1')
        for path in paths:
            pts=[(round((x-x0)*s),round((y0-y)*s)) for x,y in path]
            if len(pts)>2:draw.polygon(pts,fill=color,outline=ink,width=2)
    for x in range(0,w,32):draw.line((x,y0*s,x+18,y0*s),fill=gray,width=2)
    im.paste(tile,at)
d.rectangle((0,0,2200,146),fill=ink)
text(54,25,'OPEN 914     /     1974 US     /     PET 501-00     /     RIGHT SIDE     /     mm',26,'#96dad5',True)
text(52,70,'Rear bearing carrier and retaining plate',50,'white',True)
text(55,191,'01   Section through two mounting screws',34,ink,True)
text(1175,191,'02   Outboard shoulder and fastener',34,ink,True)
section(1060,1248,621,82,7.6,(54,251))
section(971,800,672,62,19,(1175,251))
for i,(n,c) in enumerate([('Arm end','WESeat'),('Retainer','WEPlate'),('Screw','WEFix'),('Outer ring','RBOuter')]):
    x=1175+245*i
    d.rectangle((x,1086,x+31,1117),fill=palette[c],outline=ink)
    text(x+43,1088,n,25,ink,True)
text(1175,1171,'Static CAD gaps',33,teal,True)
for i,(a,b,label) in enumerate([('WEPlate','RearHub','Plate to hub'),('WEPlate','RBSeal2','Plate to seal'),
                              ('WESeat','RearStub','Carrier to stub axle'),('WEFix1','RearHub','Screw to hub')]):
    y=1237+i*61
    text(1175,y,label,30,gray)
    text(2140,y,format(report['gaps_mm'][a+'R '+b+'R'],'.2f')+' mm',31,ink,True,'rt')
text(54,1540,'INBOARD',24,gray,True)
text(1114,1540,'OUTBOARD',24,gray,True,'rt')
text(1175,1509,'The 45° cut misses the ball centres.',26,gray)
text(55,1610,'IMAGE REFERENCE CAD     /     Nominal wheel axis only. Verify the casting, shoulder and fastener pattern on an original arm before use.',27,rust,True)
im.save(here/'wheelends.png',optimize=True)
