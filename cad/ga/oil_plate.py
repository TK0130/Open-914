"""Pump cross-section and clearance samples from oil_check.py."""
from pathlib import Path
import json
here=Path(__file__).resolve().parent
data=json.loads((here/'oil-dimensions.json').read_text())
paths=json.loads((here.parents[1]/'build/ga/pump-cut.json').read_text())
dims=data['dimensions']
navy,teal,rust='#12303c','#146b70','#a64a30'
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="1850" height="1220" viewBox="0 0 1850 1220">',
     '<rect width="1850" height="1220" fill="#f8faf9"/><rect width="1850" height="145" fill="#12303c"/>']
def label(x,y,t,size=26,col=navy,bold=False,align='start'):
    svg.append(f'<text x="{x}" y="{y}" fill="{col}" font-family="Segoe UI,Arial,sans-serif" font-size="{size}" text-anchor="{align}" font-weight="{680 if bold else 400}">{t}</text>')
def line(x,y,u,v,col=navy,w=1.6):
    svg.append(f'<path d="M{x},{y}L{u},{v}" fill="none" stroke="{col}" stroke-width="{w}"/>')
label(58,49,'OPEN 914    /    GA 2.0    /    OIL PUMP    /    SECTION AT X 1395 mm',26,'#9cdad5',True)
label(56,110,'Pump body and gears',50,'white',True)
colors=dict(PumpBody='#c4d0d0',PumpDrive='#589e9c',PumpIdler='#d9aa5e',PumpPin='#687b89',PumpSleeve='#577780')
def x(u):return round(494+12.1*u,2)
def y(v):return round(628-12.1*v,2)
for k,wires in paths.items():
    d=''.join('M'+'L'.join(f'{x(u)},{y(v)}' for u,v in wire)+'Z' for wire in wires)
    svg.append(f'<path d="{d}" stroke="{navy}" stroke-width="1.45" fill="{colors.get(k,"#69777a")}" fill-rule="evenodd"><title>{k}</title></path>')
for q in (-12.5,12.5):
    line(x(-2),y(q),x(2),y(q))
    line(x(0),y(q-2),x(0),y(q+2))
    line(x(3),y(q),978,y(q),rust)
    line(949,y(q)+8,965,y(q)-8,rust,3)
line(957,y(-12.5),957,y(12.5),rust)
label(972,637,'25',26,rust,True)
label(1062,235,'Model dimensions    /    mm',36,teal,True)
for i,(k,t) in enumerate([('gear_face','Gear width'),('center_distance','Shaft centres'),('idler_pin','Idler pin diameter'),('idler_bore','Idler bore diameter'),('idler_radial_gap','Radial gap at pin')]):
    v=310+i*55
    label(1062,v,t,29)
    label(1770,v,f'{dims[k]:g}',29,navy,True,'end')
    line(1062,v+15,1770,v+15,'#dae3e0')
label(1062,637,'Tooth separation    /    mm',32,teal,True)
for j in range(4):
    h=962-j*82
    line(1122,h,1760,h,'#b9c9c9')
    label(1110,h+8,f'{.1*j:.1f}',21,navy,False,'end')
for r in data['gear_samples']:
    u=1122+15.95*r['deg']
    v=962-820*r['separation']
    line(u,962,u,v,'#85b7af',4)
    svg.append(f'<circle cx="{u}" cy="{v}" r="6.5" fill="{teal}"/>')
    if r['deg']%10==0:label(u,998,str(r['deg'])+'°',23,navy,False,'middle')
label(1441,1054,'Equal and opposite shaft rotation',25,navy,False,'middle')
line(55,1100,1795,1100,'#afc2c3')
label(57,1158,'Image reference CAD    /    Estimated tooth curves and centre spacing. The sampled gears have a gap and cannot transmit torque in this pose.',24,teal,True)
svg.append('</svg>')
(here/'pump.svg').write_text('\n'.join(svg)+'\n',encoding='utf8')
