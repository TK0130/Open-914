"""Dimensioned sections from the saved right bracket and pocket solids."""
import json
from pathlib import Path
folder=Path(__file__).resolve().parent
cuts=json.loads((folder.parents[1]/'build/ga/carrier-sections.json').read_text())
parts=json.loads((folder/'carrier.json').read_text())
fit=json.loads((folder/'carrier-space.json').read_text())
ink='#15303d'
teal='#166e75'
rust='#a4462e'
out=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1740 1300" width="1740" height="1300">',
     '<rect width="1740" height="1300" fill="#f6f8f7"/>',
     '<rect width="1740" height="135" fill="#112d38"/>']
def text(x,y,t,size=24,c=ink,w=500,a='start'):
    out.append(f'<text font-family="Segoe UI,Arial,sans-serif" x="{x}" y="{y}" fill="{c}" font-size="{size}" font-weight="{w}" text-anchor="{a}">{t}</text>')
def line(x,y,u,v,col=ink,extra=''):
    out.append(f'<path d="M{x},{y} L{u},{v}" stroke="{col}" stroke-width="2" {extra}/>')
text(49,43,'OPEN 914     /     GA 2.0     /     RIGHT SIDE     /     X INCREASES TO THE REAR',22,'#9de1d7',600)
text(47,103,'Engine support sections',46,'white',700)
for y,center,base,label in [('60',401,907,'Isolator and case bracket'),('450',1266,982,'Carrier eye and body pocket')]:
    text(center,191,label,31,teal,700,'middle')
    text(center,230,'Y = +'+y+' mm',23,ink,500,'middle')
    def px(x):return round(center+4.55*x,2)
    def pz(z):return round(base-4.55*z,2)
    for k,loops in cuts[y].items():
        fill=parts[k][2]
        if k=='MountRubberR':fill='#485562'
        if k=='MountBar':fill='#be9158'
        path=''.join('M'+'L'.join(f'{px(x)},{pz(z)}' for x,z in loop)+'Z' for loop in loops)
        out.append(f'<path d="{path}" stroke="{ink}" stroke-width="1.55" fill="{fill}" fill-rule="evenodd"><title>{k}</title></path>')
    line(center,270,center,1018,teal,'stroke-dasharray="17 5 3 5"')
    def vertical(x,low,high,edge,caption):
        u=px(x);v=pz(low);t=pz(high)
        line(u,v,u,t,rust)
        for i in (v,t):
            line(u-7,i+7,u+7,i-7,rust)
            line(u,i,px(edge),i,rust)
        text(u-13,(v+t)/2+8,caption,24,rust,650,'end')
    if y=='60':
        vertical(-39,35,65,-23,'30')
        vertical(-39,0,35,-17,'35')
        for z in (92,121):
            line(px(38),pz(z),px(52),pz(z))
            text(px(54),pz(z)+7,'M8 × 20',23)
        text(center,1003,'Long stud faces down',22,teal,600,'middle')
    else:
        vertical(-63,18,103,-8,'85')
        for x in (-35,35):
            line(px(x),pz(96),px(x),pz(132),rust)
            line(px(x)-7,pz(127)+7,px(x)+7,pz(127)-7,rust)
        line(px(-35),pz(127),px(35),pz(127),rust)
        text(center,pz(127)-14,'70',25,rust,650,'middle')
        text(center,1030,'M10 × 85 through bolt',22,teal,600,'middle')
line(815,174,815,1030,'#b1c6ca')
line(50,1065,1690,1065,'#b1c6ca')
text(50,1116,'Registration check',28,teal,700)
s=fit['samples'][0]
text(50,1165,f"Plate face X {s['plate_x']:.0f} mm     /     Case face X {s['case_x']:.0f} mm     /     Difference {s['offset']:.0f} mm",29,rust,650)
text(50,1213,'The bar follows the existing pocket centers. Moving the gearbox to close this difference misaligns both drive flanges.')
text(50,1260,'Image reference CAD     /     All values in mm     /     Verify on the car before using any mounting dimension.',22,ink)
(folder/'carrier.svg').write_text('\n'.join(out+['</svg>'])+'\n',encoding='utf8')
