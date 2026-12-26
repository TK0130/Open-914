"""Dimension the trial firewall conflict from a horizontal B-rep cut."""
from pathlib import Path
import json
here=Path(__file__).resolve().parent
curves=json.loads((here.parents[1]/'build/ga/cooling-cut.json').read_text())
report=json.loads((here/'cooling-space.json').read_text())
wall='#b23b24'
ink='#132f3c'
teal='#177c80'
lines=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1580 980" width="1580" height="980">',
       '<rect width="1580" height="980" fill="#f6f8f7"/>',
       '<rect width="1580" height="132" fill="#132f3c"/>',
       '<clipPath id="cut"><rect x="45" y="221" width="1490" height="547"/></clipPath>']
def text(x,y,t,size=24,c=ink,w=500,a='start'):
    lines.append(f'<text font-family="Segoe UI,Arial,sans-serif" x="{x}" y="{y}" fill="{c}" font-size="{size}" font-weight="{w}" text-anchor="{a}">{t}</text>')
def line(x,y,u,v,c):
    lines.append(f'<path d="M{x} {y}L{u} {v}" stroke="{c}" stroke-width="2"/>')
text(53,44,'OPEN 914     /     GA 2.0     /     HORIZONTAL SECTION AT CRANK HEIGHT     /     Z 216 mm',22,'#9de1d7',600)
text(50,103,'Fan clearance at the cabin firewall',45,'white',700)
def u(y):return round(790+3.3*y,2)
def v(x):return round(243+3.3*(x-1260),2)
for x,c,t in [(55,wall,'C05 firewall'),(351,teal,'Fan and pulley'),(720,'#6d8da1','Split housing'),(1060,'#897450','Crankshaft and case')]:
    lines.append(f'<rect x="{x}" y="166" width="32" height="24" fill="{c}"/>')
    text(x+45,187,t)
lines.append('<g clip-path="url(#cut)">')
for k,loops in curves.items():
    if k=='C05':continue
    color=teal if k.startswith('GAFan') else '#94b0c0' if k.startswith('GAAir') else '#c7b48d'
    path=''.join('M'+'L'.join(f'{u(y)},{v(x)}' for x,y in points)+'Z' for points in loops)
    lines.append(f'<path d="{path}" fill="{color}" fill-rule="evenodd" stroke="{ink}" stroke-width="1.2"><title>{k}</title></path>')
for points in curves['C05']:
    path='M'+'L'.join(f'{u(y)},{v(x)}' for x,y in points)+'Z'
    lines.append(f'<path d="{path}" fill="{wall}" stroke="{wall}" stroke-width="3"><title>C05</title></path>')
lines.append('</g>')
for p in report['sections']:
    if abs(p['y'])!=110:continue
    s=p['y']/110
    x=u(175*s)
    y0,y1=v(p['forward_x']),v(p['wall_aft_x'])
    line(u(p['y']),y0,x+12*s,y0,wall)
    line(x,y0,x,y1,wall)
    for y in (y0,y1):line(x-8,y+8,x+8,y-8,wall)
    text(x+13*s,(y0+y1)/2+9,f"{-p['gap_mm']:.1f}",29,wall,700,'start' if s>0 else 'end')
text(790,252,'FRONT',21,ink,600,'middle')
line(50,795,1530,795,'#b2c7c9')
text(52,844,'Trial fit only',28,wall,700)
text(265,844,'At Y ±110 mm, each pulley tie projects 68 mm forward of the firewall’s engine face.',26)
text(52,896,'The hub bolt clears the wall by 12.6 mm at the centerline. The rotating assembly crosses the wall on both sides.')
text(52,939,'These distances describe the CAD models. Measure the car before changing the firewall or the engine position.',23,teal,600)
(here/'cooling.svg').write_text('\n'.join(lines+['</svg>'])+'\n',encoding='utf8')
