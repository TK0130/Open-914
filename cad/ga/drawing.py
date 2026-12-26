"""Dimensioned visual index of the engine B-rep sections. No manual tracing."""
from pathlib import Path
import json
from html import escape
here=Path(__file__).resolve().parent
curves=json.loads((here.parents[1]/'build/ga/cut.json').read_text())
meta=json.loads((here/'parts.json').read_text())
measure=json.loads((here/'stations.json').read_text())
navy='#132f3c'
teal='#176a6f'
red='#a5492b'
ink='#132e38'
paper='#f7f9f7'
out=['<svg xmlns="http://www.w3.org/2000/svg" width="2000" height="1430" viewBox="0 0 2000 1430">']
def add(s):out.append(s)
def text(x,y,t,size=26,color=navy,anchor='start',weight=400):
    add(f'<text x="{x}" y="{y}" fill="{color}" font-family="Segoe UI,Arial,sans-serif" font-size="{size}" text-anchor="{anchor}" font-weight="{weight}">{escape(t)}</text>')
def line(x,y,u,v,color=ink,width=2,extra=''):
    add(f'<path d="M{x},{y}L{u},{v}" fill="none" stroke="{color}" stroke-width="{width}" {extra}/>')
add(f'<rect width="2000" height="1430" fill="{paper}"/>')
add(f'<rect width="2000" height="148" fill="{navy}"/>')
text(60,51,'OPEN 914    /    1974 US    /    GA 2.0    /    SECTION AT Z 216 mm',26,'#a3e2d6',weight=600)
text(58,113,'Crankshaft and cylinder axes',49,'white',weight=700)
scale=2.35
def px(y):return round(1000+scale*y,2)
def py(x):return round(672+scale*x,2)
for k,paths in curves.items():
    color=meta[k][2]
    for prefix,col in [('GACase','#acb9bc'),('GAHead','#b9c7c6'),('GAPiston','#d89f53'),('GAPin','#f2d29a'),
                       ('GABarrel','#5d777e'),('GARod','#62ada7'),('GACrank','#416c87'),('GAFlywheel','#6f8595')]:
        if k.startswith(prefix):color=col
    d=''.join('M'+'L'.join(f'{px(y)},{py(x)}' for x,y in path)+'Z' for path in paths)
    add(f'<path d="{d}" fill-rule="evenodd" stroke="{ink}" stroke-width="1.15" fill="{color}"><title>{k}  {escape(meta[k][0])}</title></path>')
for side,s in [('L',-1),('R',1)]:
    a,b=[py(x-1558) for x in measure[side]['pin_axis_x_mm']]
    x=px(368*s)
    for y in [a,b]:
        line(px(42*s),y,px(375*s),y,red,1.6,'stroke-dasharray="20 6 3 6"')
        line(x-7,y+7,x+7,y-7,red,3)
    line(x,a,x,b,red,2)
    text(x+s*55,(a+b)/2+8,'124',24,red,'middle',600)
    text(px(234*s),213,'LEFT   /   DRIVER' if s<0 else 'RIGHT   /   PASSENGER',24,teal,'middle',600)
line(1000,206,1000,1145,red,1.4,'stroke-dasharray="20 6 3 6"')
text(1000,194,'FAN END',23,navy,'middle',600)
text(1000,1180,'FLYWHEEL END',23,navy,'middle',600)
for i,(col,t) in enumerate([('#416c87','71 mm crank'),('#62ada7','131 mm rods'),('#d89f53','Dished pistons'),('#5d777e','94 mm barrels')]):
    x=82+483*i
    add(f'<rect x="{x}" y="1222" width="36" height="30" fill="{col}"/>')
    text(x+55,1247,t,29,navy,weight=600)
text(82,1321,'Model displacement  '+str(measure['displacement_cc'])+' cm³     /     Bore pitch  124 mm (provisional)     /     Crown to barrel deck  1.4 mm (estimated)',26,teal,weight=600)
text(82,1382,f'Sectioned from {len(curves)} solids in the saved model. Image reference CAD. Confirm all dimensions on an original engine before use.',25,navy)
add('</svg>')
(here/'section.svg').write_text('\n'.join(out)+'\n',encoding='utf8')
