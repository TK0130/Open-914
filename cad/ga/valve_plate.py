"""Valve sections through the centres of both stems. Coordinates in millimetres."""
import json
from html import escape
from pathlib import Path
folder=Path(__file__).resolve().parent
src=json.loads((folder.parents[1]/'build/ga/valve-cuts.json').read_text())
dims=json.loads((folder/'valve-dimensions.json').read_text())
meta=json.loads((folder/'parts.json').read_text())
ink,teal,red='#132f3c','#126b6d','#a34d30'
colors={'Head':'#d2dcdb','Valve':'#50879a','Insert':'#56656d','Guide':'#e2aa58',
        'Spring':'#576b83','Retainer':'#54a99a','Lock1':'#dc7857','Lock2':'#dc7857'}
out=['<svg xmlns="http://www.w3.org/2000/svg" width="2000" height="1670" viewBox="0 0 2000 1670">',
     '<rect width="2000" height="1670" fill="#fafbf9"/><rect width="2000" height="144" fill="#132f3c"/>']
def label(x,y,t,size=25,color=ink,weight=400,anchor='start'):
    out.append(f'<text x="{x}" y="{y}" fill="{color}" font-family="Segoe UI,Arial,sans-serif" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}">{escape(t)}</text>')
def line(x,y,u,v,c=red,width=1.8):
    out.append(f'<path d="M{x},{y}L{u},{v}" stroke="{c}" stroke-width="{width}"/>')
def dimension(a,b,y,t):
    line(a,y,b,y)
    for x in (a,b):line(x-7,y+7,x+7,y-7,red,3)
    label((a+b)/2,y-12,t,24,red,600,'middle')
def section(tag,name,left,center,y0,scale,w,h,include_head):
    axis=dims[tag]['axis_x']
    def px(y):return round(left+(y-y0)*scale,2)
    def py(x):return round(center-(x-axis)*scale,2)
    out.append(f'<clipPath id="{name}"><rect x="{left}" y="{center-h/2}" width="{w}" height="{h}"/></clipPath><g clip-path="url(#{name})">')
    for key,curves in src.items():
        if key=='GAHeadR':
            if not include_head:continue
            part='Head'
        elif key.endswith(tag):part=key[2:-3]
        else:continue
        path=''.join('M'+'L'.join(f'{px(y)},{py(x)}' for y,x in p)+'Z' for p in curves)
        out.append(f'<path d="{path}" fill-rule="evenodd" stroke="{ink}" stroke-width="1.25" fill="{colors[part]}"><title>{escape(meta[key][0])}</title></path>')
    out.append(f'<path d="M{left},{center}h{w}" stroke="{red}" stroke-width="1.7" stroke-dasharray="18 7 3 7"/></g>')
    return px
label(66,51,'OPEN 914     /     1974 US     /     GA 2.0     /     RIGHT CYLINDER HEAD',26,'#9de2d4',600)
label(63,109,'Valve sections at Z 219 mm',48,'white',700)
for tag,name,y in [('IBR','Intake',503),('EBR','Exhaust',1053)]:
    d=dims[tag]
    label(63,y-273,f"{name}     /     Ø{d['head']:g} head     ·     Ø{d['stem']:g} stem",33,teal,700)
    label(1938,y-273,f"Guide length   {d['guide_length']:g} mm      /      X {d['axis_x']:g}",25,ink,500,'end')
    px=section(tag,name,65,y,201,10.45,1390,451,True)
    sx=section(tag,'detail'+name,1496,y,310,22,442,451,False)
    dimension(px(275.5),px(315.1),y-240,'39.6 installed')
    for u in (275.5,315.1):line(px(u),y-245,px(u),y-165)
    label(1718,y-237,'Keeper and grooves',23,teal,600,'middle')
    if tag=='EBR':
        dimension(px(210.5),px(327.5),y+303,'117 overall')
        for u in (210.5,327.5):line(px(u),y+135,px(u),y+308)
for i,(k,t) in enumerate([('Valve','Valve'),('Insert','Seat insert'),('Guide','Guide'),('Spring','Spring'),('Retainer','Retainer'),('Lock1','Split keepers')]):
    x=68+i*313
    out.append(f'<rect x="{x}" y="1410" width="35" height="29" fill="{colors[k]}"/>')
    label(x+51,1435,t,27,ink,600)
line(66,1487,1935,1487,'#b5c9c7')
label(66,1543,'Dimensions in mm. Sections come from the saved solids. The inserts, keeper profiles and casting details are estimates.',27)
label(66,1598,'Image reference CAD     /     Assembly gaps are intentional. Verify all fits on an identified engine.',27,teal,600)
out.append('</svg>')
(folder/'valves.svg').write_text('\n'.join(out)+'\n',encoding='utf8')
