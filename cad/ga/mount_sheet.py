"""Section cuts from the saved right-hand solids. No perspective projection."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json
here=Path(__file__).resolve().parent
work=here.parents[1]/'build/ga'
wires=json.loads((work/'mount-sections.json').read_text())
report=json.loads((here/'mount-check.json').read_text())['R']
ink,teal,gray,rust='#102c3f','#006d6d','#466474','#a74625'
paper='#f4f7f6'
im=Image.new('RGB',(2200,1440),paper)
d=ImageDraw.Draw(im)
def text(x,y,s,size=29,color=ink,b=False,anchor='lt'):
    try:f=ImageFont.truetype('C:/Windows/Fonts/'+('segoeuib' if b else 'segoeui')+'.ttf',size)
    except OSError:f=ImageFont.truetype('DejaVuSans'+('-Bold' if b else '')+'.ttf',size)
    d.text((x,y),s,font=f,fill=color,anchor=anchor)
def plot(clip,transform,items):
    x,y,w,h=clip
    tile=Image.new('RGB',(w,h),'white')
    g=ImageDraw.Draw(tile)
    for key,col,thick in items:
        for path in wires[key]:
            pts=[transform(*p) for p in path]
            if thick:g.line(pts,col,thick,joint='curve')
            else:g.polygon(pts,fill=col,outline=ink,width=2)
    im.paste(tile,(x,y))
d.rectangle((0,0,2200,146),fill=ink)
text(54,25,'OPEN 914     /     1974 US     /     RIGHT SIDE     /     mm     /     STATIC STUDY',26,'#96dad5',True)
text(52,70,'Rear longitudinal and trailing arm mounts',50,'white',True)
text(54,184,'01    Longitudinal section at Y = 547',34,ink,True)
for x,col,title in [(1050,rust,'Previous rail'),(1400,teal,'Trial rail'),(1720,ink,'Arm and pivot tube')]:
    d.line((x,203,x+54,203),col,7)
    text(x+74,186,title,27,col,True)
plot((54,244,2092,485),lambda x,z:((x-1440)*4.12,552-z*2.05),
     [('FitR06',rust,4),('TAOuter',ink,5),('TATube',ink,5),('JigR06',teal,6)])
for x in range(1450,1950,50):
    px=54+(x-1440)*4.12
    d.line((px,718,px,729),ink,2)
    text(px,739,str(x),24,gray,False,'mt')
text(2100,738,'X aft',24,gray,True,'rt')
text(54,799,'Minimum 3D gaps     /     Arm pressings  %.2f     ·     Pivot tube  %.2f'%(report['gaps_mm']['JigR06 TAOuter'],report['gaps_mm']['JigR06 TATube']),29,teal,True)
text(2140,800,'Plot scales    X 4.12 px/mm    Z 2.05 px/mm',25,gray,False,'rt')
text(54,878,'02    Inner boss at X = 1540',33,ink,True)
text(797,878,'03    Outer pivot at X = 1540',33,ink,True)
text(1515,878,'04    Seat pattern, plan',33,ink,True)
gold='#e3a34e'
for x,y,side,part in [(54,389,'In','JigR07'),(797,700,'Out','TALink')]:
    plot((x,941,680,342),lambda v,z:((v-y)*10,176-(z-74)*10),
        ([('FitR07',rust,3)] if side=='In' else [])+[(part,'#76c1b7',0),('TAEnd'+side,gold,0),('TABush'+side,gray,0)])
    for j in range(x+6,x+670,32):d.line((j,1117,j+16,1117),ink,2)
    text(x,1300,('17 mm exposed on trial inner stud' if side=='In' else '12 mm exposed on outer stud'),27,ink,True)
d.rectangle((1515,941,2146,1283),fill='white')
for i,(x,y) in enumerate(report['pilot_xy']):
    u,v=1652+(x-1500)*4.6,1018+(707-y)*3.4
    d.ellipse((u-40,v-40,u+40,v+40),fill='#bbdfd9',outline=teal,width=3)
    d.ellipse((u-15,v-15,u+15,v+15),fill='white',outline=ink,width=3)
    text(u+53,v-14,'ABC'[i],29,ink,True)
text(1515,1300,'C is the provisional gauge location',27,rust,True)
text(54,1377,'IMAGE REFERENCE CAD     /     The 846 mm body check and fastener engagement remain open. No travel or alignment claim.',27,rust,True)
im.save(here/'mounts.png')
