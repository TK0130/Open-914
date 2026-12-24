"""Dimensioned visual index of the right-side B-rep sections. No manual tracing."""
from pathlib import Path
import json
from html import escape
here=Path(__file__).resolve().parent
curves=json.loads((here.parents[1]/'build/drive/cut.json').read_text())
meta=json.loads((here/'parts.json').read_text())
measure=json.loads((here/'interfaces.json').read_text())
navy='#132f3c'
teal='#176a6f'
red='#a5492b'
ink='#132e38'
paper='#f7f9f7'
out=['<svg xmlns="http://www.w3.org/2000/svg" width="2000" height="1780" viewBox="0 0 2000 1780">']
def add(s):out.append(s)
def text(x,y,t,size=26,color=navy,anchor='start',weight=400):
    add(f'<text x="{x}" y="{y}" fill="{color}" font-family="Segoe UI,Arial,sans-serif" font-size="{size}" text-anchor="{anchor}" font-weight="{weight}">{escape(t)}</text>')
def line(x,y,u,v,color=ink,width=2,extra=''):
    add(f'<path d="M{x},{y}L{u},{v}" fill="none" stroke="{color}" stroke-width="{width}" {extra}/>')
def dim(x1,x2,y,top,label):
    for a in [x1,x2]:
        line(a,top,a,y-10 if top>y else y+10,red,1.8)
        line(a-7,y+7,a+7,y-7,red,3)
    line(x1,y,x2,y,red)
    text((x1+x2)/2,y-14 if top>y else y+36,label,26,red,'middle',600)
def section(tag,left,right,y,s,a,b):
    # A cut through each closed wire, with inner loops treated as voids.
    add(f'<clipPath id="{tag}"><rect x="{left}" y="{y-b*s}" width="{right-left}" height="{2*b*s}"/></clipPath>')
    add(f'<g clip-path="url(#{tag})">')
    def p(x):return round(left+s*(x-a),2)
    for key,paths in curves.items():
        color=meta[key][2]
        if 'Ball' in key:color='#da9a49'
        if key.startswith(('DriveFlange','RearStub')):color='#5ca6a4'
        if key=='RearHubR':color='#8ea9c2'
        if key=='HalfShaftR':color='#466670'
        if key.startswith('CVStar'):color='#91b5b2'
        d=''.join('M'+'L'.join(f'{p(u)},{round(y-s*v,2)}' for u,v in path)+'Z' for path in paths)
        add(f'<path fill-rule="evenodd" fill="{color}" stroke="{ink}" stroke-linejoin="round" stroke-width="1.35" d="{d}"><title>{key} / {escape(meta[key][0])}</title></path>')
    add('</g>')
    line(left,y,right,y,red,1.55,'stroke-dasharray="28 8 5 8"')
    return p
add(f'<rect width="2000" height="1780" fill="{paper}"/><rect width="2000" height="141" fill="{navy}"/>')
text(58,51,'OPEN 914    /    1974 US    /    DRIVETRAIN    /    RIGHT SIDE',27,'#a0d8d3',weight=600)
text(55,110,'Axial section through the rear drive',49,'white',weight=700)
text(60,193,'01    Gearbox centerline to passenger hub',32,teal,weight=700)
text(1940,193,'X = 1940 mm    /    Axle height Z = 150 mm',25,navy,'end')
p=section('full',75,1940,482,2.4,0,103)
dim(p(118.5),p(633.5),270,369,f"{measure['shaft_across_races']:g} mm across joint faces")
dim(p(0),p(118),787,607,'118 mm to flange')
text(1000,755,'The cut passes between the balls in the first bearing row.',25,navy,'middle')
line(60,854,1940,854,'#afc2c3')
text(60,920,'02    Output seal, flange and inner CV',31,teal,weight=700)
text(1040,920,'03    Outer CV, stub and bearing',31,teal,weight=700)
p=section('inner',65,952,1290,5.85,62,53)
dim(p(118.5),p(150.5),989,1057,'32 mm race')
p=section('outer',1045,1930,1300,4.32,564,80)
dim(p(661.25),p(698.25),1019,1128,f"{measure['wheel_bearing_width']:g} mm")
for x,c,label in [(65,'#5ca6a4','Flange and stub'),(448,'#466670','Shaft'),(725,'#da9a49','Balls'),(984,'#8ea9c2','Hub')]:
    add(f'<rect x="{x}" y="1656" width="35" height="24" fill="{c}"/>')
    text(x+52,1678,label,25)
line(60,1702,1940,1702,'#afc2c3')
text(60,1749,'Image reference CAD    /    Section views at different scales    /    All dimensions describe the model and require physical verification.',25)
add('</svg>')
(here/'section.svg').write_text('\n'.join(out)+'\n',encoding='utf8')
