"""Aligned half-section from the actual native solids. Axis along local Z."""
from shaft_check import load,V
from records import here,read
import Part
from math import radians,cos,sin

def render():
    key='PET99905303500'
    record=read(here/'RearBearing.json')[key]
    dims=record['dimensions']
    pick=['Outer']+[kind+bank for bank in 'AB' for kind in ('Inner','Seal','Shield','Cage')]+['BallA01','BallB01']
    shapes=load(here,'RearBearing',[key+k for k in pick])
    # Section at ball A01, rotate the second section plane onto ball B01.
    doc=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 700">',
         '<title>Aligned radial section of the rear bearing study, Porsche 999 053 035 00</title>',
         '<rect width="1200" height="700" fill="#f3f7f6"/>',
         '<g font-family="Segoe UI, Arial, sans-serif">']
    def text(x,y,size,msg,w=400,color='#173c48'):
        doc.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" font-weight="{w}">{msg}</text>')
    text(43,47,16,'OPEN–914     /     REAR AXLE     /     999 053 035 00     /     DIMENSIONS IN mm',650)
    text(43,98,38,'Rear bearing   /   Aligned half-section',700)
    text(44,139,19,'The section passes through one ball in each row. The rows are staggered in the assembly.')
    def uv(z,r):return 420+19*z,551-19*(r-21)
    def line(a,b,color='#8aa0a4',dash=''):
        doc.append(f'<path d="M{a[0]:.2f} {a[1]:.2f} L{b[0]:.2f} {b[1]:.2f}" stroke="{color}" stroke-width="1.5" stroke-dasharray="{dash or "none"}"/>')
    doc.append('<rect x="44" y="208" width="752" height="372" fill="white"/>')
    for name in pick:
        q=shapes[key+name]
        side='B' in name[4:]
        t=radians(180/dims['perRow']) if side else 0
        radial=V(cos(t),sin(t),0)
        pts=[radial*r+V(0,0,z) for z,r in [(-20,20),(20,20),(20,39),(-20,39)]]
        faces=q.common(Part.Face(Part.makePolygon(pts+[pts[0]]))).Faces
        assert faces,name
        color=next(c for k,c in [('Cage','#eeb45d'),('Seal','#314751'),('Shield','#a5c7cf'),
                                 ('Ball','#d7e9ed'),('Inner','#78abaa'),('Outer','#78abaa')] if name.startswith(k))
        for face in faces:
            path=''
            for wire in face.Wires:
                path+='M'+' L'.join('%.2f %.2f'%uv(p.z,radial.dot(p)) for p in wire.discretize(Deflection=.002))+' Z '
            doc.append(f'<path d="{path}" fill="{color}" fill-rule="evenodd" stroke="#173c48" stroke-width="1.2"/>')
    line(uv(0,20),uv(0,38.6),'#799297','8 6')
    for s in (-1,1):
        z,r=s*dims['spacing']/2,dims['pitch']/2
        t=radians(dims['angle'])
        ray=lambda a:uv(z-s*a*sin(t),r+a*cos(t))
        line(ray(-7.3),ray(7.3),'#ba4b23','7 4')
        for a in [-1,1]:
            x,y=ray(a*dims['ball']/2)
            doc.append(f'<circle cx="{x}" cy="{y}" r="4.1" fill="#ba4b23"/>')
        x=uv(s*18.5,21)[0]
        line((x,183),(x,230))
        line((x,191),(420+s*31,191))
    text(406,197,19,'37',650)
    text(65,612,17,'Inboard',650)
    text(325,612,17,'Ø42 bore   /   Ø75 outer',650)
    text(698,612,17,'Outboard',650)
    text(833,234,16,'DOCUMENTED ENVELOPE',700)
    text(833,280,32,'42 × 75 × 37',700)
    text(833,336,16,'ESTIMATED INTERNALS',700)
    text(833,375,19,'14 balls per row, Ø9.8')
    text(833,407,19,'17.5 between row centers')
    text(833,439,19,'0.14 radial pocket clearance')
    text(833,471,19,'25° contact lines in orange',600,'#a04124')
    text(833,526,18,'Each seal has two lips and a')
    text(833,554,18,'separate metal reinforcement.')
    text(44,663,16,'Section from RearBearing.FCStd. Verify internal geometry, hub fit and preload on an original bearing before use.')
    doc.append('</g></svg>')
    (here/'bearing-section.svg').write_text('\n'.join(doc)+'\n',encoding='utf8',newline='\n')

if __name__=='__main__':render()
