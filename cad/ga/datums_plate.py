"""Longitudinal registration plate. Parallel CAD sections share one X scale."""
from pathlib import Path
import json
folder=Path(__file__).resolve().parent
cuts=json.loads((folder.parents[1]/'build/ga/registration-cuts.json').read_text())
chain=json.loads((folder/'datum-chain.json').read_text())
fit=json.loads((folder/'datums-space.json').read_text())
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
text(49,43,'OPEN 914     /     1974 US     /     LONGITUDINAL SECTIONS     /     FRONT TO THE LEFT',22,'#9de1d7',600)
text(47,103,'Engine carrier to gearbox supports',46,'white',700)
def px(x):return round(125+(x-1060)*1.15,2)
def pz(z):return round(893-1.15*z,2)
m=chain['measured']
x0=m['bar_x']
x1=m['bell_x']
x2=chain['frame']['rear_x']
x3=m['fork_x']
def dash(x,z1,z2,c=teal):
    line(px(x),z1,px(x),z2,c,'stroke-dasharray="14 5 3 5"')
def dimension(a,b,y,label):
    line(px(a),y,px(b),y)
    for x in a,b:line(px(x)-6,y+6,px(x)+6,y-6)
    text((px(a)+px(b))*.5,y-13,label,24,ink,650,'middle')
text(500,197,'FORK AND CARRIER AXES',20,teal,700)
dimension(x0,x3,265,f"{m['bar_to_fork']:.0f} mm")
for x in x0,x3:dash(x,249,923)
for x in x1,x2:dash(x,324,923)
for a,b in ((x0,x1),(x1,x2),(x2,x3)):dimension(a,b,341,f'{b-a:.0f}')
for k,r in cuts.items():
    fill=r['color']
    if k=='RegBar':fill=rust
    if k in ('RegCaseR','GearCase','GearPlate'):fill='#bec8c6'
    if k=='ForkCover':fill='#d49a63'
    path=''.join('M'+'L'.join(f'{px(x)},{pz(z)}' for x,z in loop)+'Z' for loop in r['loops'])
    out.append(f'<path d="{path}" stroke="{ink}" stroke-width="1.15" fill="{fill}" fill-rule="evenodd"><title>{k} at Y {r["plane"]}</title></path>')
line(px(1260),pz(216),px(2100),pz(216),teal,'stroke-dasharray="14 5 3 5"')
for x,z in [(x2,150),(x3,236),(x0,17),(x1,216)]:
    out.append(f'<circle cx="{px(x)}" cy="{pz(z)}" r="6" fill="{teal}" stroke="white" stroke-width="2"/>')
old=x0+123
dash(old,762,901,rust)
line(px(x0),876,px(old),876,rust)
text(px(old)+14,868,'Old carrier',21,rust,600)
text(px(old)+14,895,'X 1493',21,rust,600)
for x,label in [(1060,'Firewall'),(x0,'Carrier'),(x1,'Bell face'),(x2,'Output'),(x3,'Rear bolt')]:
    text(px(x),955,label,24,teal,650,'middle')
    text(px(x),988,f'X {x:.0f}',22,ink,500,'middle')
line(50,1023,1690,1023,'#b1c6ca')
text(51,1071,'Saved solid measurements',28,teal,700)
text(51,1122,f"Plate and case X {m['case_x']:.0f}     /     Oil filter gap {fit['filter_gap']:.1f}     /     Bracket to fan housing {fit['axes']['R']['plate_to_scroll']:.1f}     /     Output to CV offset 0",25,ink,600)
text(51,1186,'Parallel slices at Y 2, 60 and 197 mm show the fan and gearbox, right engine mount and right rear hanger.',23)
text(51,1243,'Image reference CAD     /     Nominal model dimensions in mm     /     Body and seat conflicts remain open.',23,rust,600)
(folder/'datums.svg').write_text('\n'.join(out+['</svg>'])+'\n',encoding='utf8')
