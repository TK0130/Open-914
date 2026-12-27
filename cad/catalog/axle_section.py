"""Sections from the right stub, washer and trial nut in assembly coordinates."""
from records import read,here
from shaft_check import load,V
import Part

def render():
    fit=read(here/'axle-check.json')['R']['nut']
    k='PET90133280600'
    nut=load(here,'AxleHardware',[k])[k]
    parts=load(here.parent/'drive','Drivetrain',['RearStubR','StubWasherR','StubPinR'])
    datum=V(1940,fit['washer'],150)
    b=nut.optimalBoundingBox(False)
    nut.translate(-V(b.Center.x,b.Center.y,b.ZMin))
    nut.rotate(V(),V(1,0,0),-90)
    nut.translate(datum)
    svg=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1320 796">',
         '<title>Right stub axle with low castle nut and cotter pin</title>',
         '<rect width="1320" height="796" fill="#f3f7f6"/>',
         '<g fill="#183a45" font-family="Segoe UI, Arial, sans-serif">']
    def text(x,y,s,msg,w=400,c='#183a45'):
        svg.append(f'<text x="{x}" y="{y}" font-size="{s}" font-weight="{w}" fill="{c}">{msg}</text>')
    def trace(q,x,limits,scale,u,v,fill):
        left,right,bottom,top=limits
        pts=[datum+V(x,y,z) for y,z in [(left,bottom),(right,bottom),(right,top),(left,top)]]
        plane=Part.Face(Part.makePolygon(pts+[pts[0]]))
        faces=q.common(plane).Faces
        assert faces
        for face in faces:
            outline=''
            for w in face.Wires:
                points=[p-datum for p in w.discretize(Deflection=.002)]
                outline+='M'+'L'.join('%.2f %.2f'%(u+p.y*scale,v-p.z*scale) for p in points)+'Z'
            svg.append(f'<path d="{outline}" fill="{fill}" fill-rule="evenodd" stroke="#163b48" stroke-width="1.25"/>')
    text(44,46,16,'OPEN–914     /     REAR AXLE     /     RIGHT SIDE     /     DIMENSIONS IN mm',650)
    text(44,99,38,'Castle nut and cotter pin clearance',700)
    text(44,143,20,'901 332 806 00   /   Low M20 × 1.5 trial on the revised stub. The washer face is the axial datum.')
    text(44,203,18,'A    Thread section through the shaft axis',650)
    text(800,203,18,'B    Section through the slot at radius 12',650)
    svg.append('<rect x="44" y="224" width="712" height="406" fill="white"/><rect x="800" y="224" width="476" height="406" fill="white"/>')
    for q,c in [(parts['RearStubR'],'#69aaa7'),(parts['StubWasherR'],'#b6c5cd'),
                (nut,'#efbd72')]:
        trace(q,0,(-4.5,22,4,19),26,168,726,c)
    for q,c in [(nut,'#efbd72'),(parts['StubPinR'],'#b54829')]:
        trace(q,12,(8.5,17.5,-4,4),48,414,427,c)
    svg.append('<path d="M168 228V625 M1066.8 229V625 M807 427H1269" stroke="#354f5b" stroke-dasharray="6 5"/>')
    svg.append('<circle cx="1066.8" cy="427" r="96" fill="none" stroke="#a13423" stroke-width="1.6" stroke-dasharray="4 3"/>')
    text(86,251,16,'Washer',650)
    text(294,251,16,'Low nut',650)
    text(320,586,19,'Threaded stub axle',650)
    text(174,619,15,'0',650)
    text(1029,402,16,'Split pin',650,'white')
    text(44,673,19,'The probe at radius 9.5 measures a 1.50 pitch on both parts.',600)
    text(800,673,19,'Dashed Ø4 gauge    /    1.60 floor margin',600)
    text(800,707,18,'0.25 per side    /    0.40 below crown')
    text(44,707,18,'The Ø4 gauge clears the Ø4.32 cross drilling at the trial phase.')
    text(44,764,16,'Sections show the split pin before bending. Check the original slot, washer, thread start and cross drilling before relying on fit.')
    svg.append('</g></svg>')
    (here/'axle-section.svg').write_text('\n'.join(svg)+'\n',encoding='utf8',newline='\n')

if __name__=='__main__':render()
