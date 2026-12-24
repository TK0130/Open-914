"""Right transmission hanger and washer contact from the native solids."""
import json
from pathlib import Path
folder=Path(__file__).resolve().parent
cuts=json.loads((folder.parents[1]/'build/ga/transmission-sections.json').read_text())
parts=json.loads((folder/'transmission.json').read_text())
fit=json.loads((folder/'transmission-space.json').read_text())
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
values=json.loads((folder/'transmission-contact.json').read_text())
text(49,43,'OPEN 914     /     1974 US     /     GEARBOX SUPPORT     /     RIGHT SIDE',22,'#9de1d7',600)
text(47,103,'Rear hanger and fork contact',46,'white',700)
text(55,204,'Section through the bolt axes',31,teal,700)
text(55,247,'Y +197 mm     /     Front to the left',23)
def px(x):return round(471+x*5.28,2)
def pz(z):return round(1050-(z-200)*5.28,2)
for k,loops in cuts.items():
    fill={'ForkCover':'#c37a52','HangWasherR':'#3a9b9d','HangRubberR':'#404b58'}.get(k,parts[k][2])
    path=''.join('M'+'L'.join(f'{px(x)},{pz(z)}' for x,z in loop)+'Z' for loop in loops)
    out.append(f'<path d="{path}" stroke="{ink}" stroke-width="1.65" fill="{fill}" fill-rule="evenodd"><title>{k}</title></path>')
line(px(0),322,px(0),1071,teal,'stroke-dasharray="17 6 3 6"')
for x in (-43,43):
    line(px(x),pz(269),px(x),pz(343),teal,'stroke-dasharray="17 6 3 6"')
    line(px(x),pz(343),px(x),pz(336),rust)
    line(px(x),pz(341),px(x)-75*(x/43),pz(341),rust)
    line(px(x)-6,pz(341)+6,px(x)+6,pz(341)-6,rust)
text(px(0),pz(341)+7,'86 mm pitch',24,rust,650,'middle')
for z in (209,334):
    line(130,pz(z),px(-11),pz(z),rust)
    line(123,pz(z)+7,137,pz(z)-7,rust)
line(130,pz(209),130,pz(334),rust)
text(117,pz(271)+8,'125',25,rust,650,'end')
text(631,pz(235),'Fork',23,rust,650)
line(px(23),pz(234),619,pz(234),rust)
line(px(15),pz(210.5),619,pz(210.5),teal)
text(631,pz(210.5)+8,'Washer',23,teal,650)
line(860,178,860,1085,'#b1c6ca')
text(922,204,'Right washer contact area',31,teal,700)
text(922,247,'Fixed bolt     /     Gearbox moving aft',23)
def gx(i):return 1010+i*13
def gy(v):return round(765-v,3)
for v in range(0,401,100):
    line(gx(0),gy(v),gx(45),gy(v),'#cadae0')
    text(987,gy(v)+7,str(v),23,ink,500,'end')
text(964,316,'mm²',23,teal,600)
for i in range(0,46,5):
    line(gx(i),gy(0),gx(i),gy(0)+10)
    text(gx(i),gy(0)+43,str(i),22,ink,500,'middle')
text(gx(45)+31,gy(0)+43,'mm',22)
pts=' '.join(f'{gx(i)},{gy(v)}' for i,v in enumerate(values[:46]))
out.append(f'<polygon points="{gx(0)},765 {pts} {gx(45)},765" fill="#d6ece7"/>')
out.append(f'<polyline points="{pts}" fill="none" stroke="{teal}" stroke-width="5"/>')
zero=values.index(0)
line(gx(zero),524,gx(zero),765,rust,'stroke-dasharray="8 5"')
text(gx(zero)-13,502,f'{zero} mm',25,rust,700,'end')
text(gx(zero)-13,539,'First zero sample',23,rust,500,'end')
for i in [0,20,zero]:
    out.append(f'<circle cx="{gx(i)}" cy="{gy(values[i])}" r="7" fill="{rust}"/>')
text(923,891,f'At rest     /     {values[0]:.1f} mm²',27,teal,700)
last=fit['right_washer'][-1]
text(923,950,f"At +{last['shift']:.0f} mm     /     {last['gap_mm']:.1f} mm clear of washer",27,rust,700)
text(923,1014,'Area comes from the two contacting CAD faces.',23)
text(923,1052,'It does not establish load capacity or safe travel.',23)
line(50,1114,1690,1114,'#b1c6ca')
text(50,1174,'PET 302-05     /     M12 × 1.5 × 125 through bolt     /     Two M8 × 20 flange screws per mount',27,teal,650)
text(50,1238,'Image reference CAD     /     Verify mount spacing, stack height and gearbox position on a 1974 car.',24,ink)
(folder/'transmission.svg').write_text('\n'.join(out+['</svg>'])+'\n',encoding='utf8')
