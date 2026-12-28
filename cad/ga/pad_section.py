"""Draw the measured CAD sections directly from the saved brake solids."""
from tub_check import *

def draw():
    q=read_set(dest/'RearBrakes.FCStd')
    q['Disc']=original(body,'RearDiscR')
    svg=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1360 798">',
         '<title>914-4 rear pad and retaining pin sections, right side</title>',
         '<rect width="1360" height="798" fill="#f4f7f6"/>',
         '<g fill="#173743" font-family="Segoe UI,Arial,sans-serif">']
    def text(x,y,size,msg,b=400,c='#173743'):
        svg.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{b}" fill="{c}">{msg}</text>')
    def section(k,axis,level,xy,col,extra=''):
        wires=q[k].slice(axis,level)
        assert wires and all(w.isClosed() for w in wires),k
        path=''.join('M'+'L'.join('%.2f %.2f'%xy(p) for p in w.discretize(Deflection=.006))+'Z' for w in wires)
        svg.append(f'<path d="{path}" fill="{col}" stroke="#183843" stroke-width="1.3" fill-rule="evenodd" {extra}/>')
    text(44,47,17,'OPEN–914    /    REAR BRAKES    /    PET 603–00    /    RIGHT SIDE    /    mm',650)
    text(44,104,39,'914-4    ·    Two pin sizes, one pad outline',700)
    text(44,148,20,'Sections from the CAD study. The pad envelope follows the Porterfield AP30 drawing. Pin dimensions are estimates.')
    text(66,202,21,'Friction face and backing',650)
    text(606,202,21,'Section through the larger pin',650)
    front=lambda p:(285-(p.z-150)*7,619+(p.x-1839.6)*7)
    axial=lambda p:(946+(p.y-663.75)*7.7,637+(p.x-1839.6)*7.7)
    steel,block,disc,pin='#849daa','#c9b498','#b8d5ce','#e6b65f'
    section('RBPlateOutR',Y,681,front,steel)
    section('RBPadOutR',Y,672,front,block)
    svg.append('<clipPath id="box"><rect x="580" y="208" width="740" height="432"/></clipPath>')
    section('Disc',Z,167.9,axial,disc,'clip-path="url(#box)"')
    for end in ('In','Out'):
        section('RBPlate'+end+'R',Z,167.9,axial,steel)
        section('RBPad'+end+'R',Z,167.9,axial,block)
    section('RBHeavyR',Z,167.9,axial,pin)
    section('RBClipHeavyR',Z,167.9,axial,'#b7c6cd')
    svg.append('<path d="M90 633V652M480 633V652M90 644H480M66 248H82M66 619H82M74 248V619M610 288.575H1282" fill="none" stroke="#34565a" stroke-dasharray="5 3"/>')
    text(260,671,19,'55.7',600)
    text(17,442,19,'53.0',600)
    text(597,382,18,'Inboard',600)
    text(1200,382,18,'Outboard',600)
    for x,title,color in [(600,'Backing',steel),(766,'Lining',block),(907,'Disc  9.5',disc),(1090,'Stepped pin',pin)]:
        svg.append(f'<rect x="{x}" y="655" width="22" height="22" fill="{color}" stroke="#254650"/>')
        text(x+32,673,19,title,600)
    text(44,727,20,'Trial stack    /    Two 15 mm pads with a modeled 0.20 mm gap per side. The caliper is still missing.',600)
    text(44,768,18,'The round opening is a 914-4 comparison. A second plate with equal openings is included in the file. No physical fit test.',500,'#85401f')
    (dest/'pad-section.svg').write_text('\n'.join(svg+['</g></svg>'])+'\n',encoding='utf8')
if __name__=='__main__':draw()
