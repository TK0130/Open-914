"""Cut the trial screw and the revised plate through one inner CV bolt axis."""
from records import here,read
from shaft_check import load,V
from axle_check import bounds
import Part

def render():
    key='PET893407237'
    screw=load(here,'AxleHardware',[key])[key]
    parts=load(here.parent/'drive','Drivetrain',['CVBridge1InR','CVCapInR','CVScrew1InR','CVLinerInR','CVRaceInR'])
    plate=parts['CVBridge1InR']
    b=bounds(plate)
    ref=bounds(parts['CVScrew1InR']).Center
    axis=V(0,1,0)
    radial=V(ref.x-1940,0,ref.z-150)
    assert abs(radial.Length-39)<1.e-5
    radial.normalize()
    origin=V(ref.x,b.YMin,ref.z)
    d=read(here/'AxleHardware.json')[key]['dimensions']
    head=bounds(screw)
    screw.translate(-V(head.Center.x,head.YMin+d['height'],head.Center.z))
    screw.rotate(V(),V(1,0,0),180)
    screw.translate(origin+b.YLength*axis)
    assert not plate.common(screw).Solids and plate.distToShape(screw)[0]<1.e-5
    shapes=[(parts['CVRaceInR'],'#a2b4bb'),(parts['CVLinerInR'],'#d6b494'),
            (parts['CVCapInR'],'#6eb1ad'),(plate,'#efba65'),(screw,'#859fb6')]
    svg=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1340 860">',
         '<title>CV plate contact with boot cap and trial twelve-point bolt</title>',
         '<rect width="1340" height="860" fill="#f3f7f6"/>',
         '<g font-family="Segoe UI,Arial,sans-serif">']
    def text(x,y,s,msg,w=400,c='#183a45'):
        svg.append(f'<text x="{x}" y="{y}" font-size="{s}" font-weight="{w}" fill="{c}">{msg}</text>')
    def frame(cx,cy,u,v,scale,width,height,items):
        left,right=cx-width/(2*scale),cx+width/(2*scale)
        low,high=cy-height/(2*scale),cy+height/(2*scale)
        pts=[origin+x*radial+y*axis for x,y in [(left,low),(right,low),(right,high),(left,high)]]
        plane=Part.Face(Part.makePolygon(pts+[pts[0]]))
        svg.append(f'<rect x="{u-width/2}" y="{v-height/2}" width="{width}" height="{height}" fill="white"/>')
        for idx in items:
            q,fill=shapes[idx]
            faces=q.common(plane).Faces
            assert faces,idx
            for face in faces:
                outline=''
                for w in face.Wires:
                    xyz=[p-origin for p in w.discretize(Deflection=.001)]
                    outline+='M'+'L'.join('%.2f %.2f'%(u+scale*(p.dot(radial)-cx),v-scale*(p.dot(axis)-cy)) for p in xyz)+'Z'
                svg.append(f'<path d="{outline}" fill="{fill}" fill-rule="evenodd" stroke="#183a45" stroke-width="1.4"/>')
    text(42,48,16,'OPEN–914     /     RIGHT INBOARD CV JOINT     /     BOLT 1     /     DIMENSIONS IN mm',650)
    text(42,101,38,'CV screw and clamping plate',700)
    text(42,143,20,'The 45 mm screw is seated on the paired plate. Both details are taken from the same radial section.')
    frame(0,4,394,483,39,706,560,[0,1,2,3,4])
    text(796,223,21,'A    Head seat',700)
    frame(-4.30,2.14,1039,359,190,484,216,[3,4])
    text(797,499,18,'Ø8.56 bore opening to Ø9.20 at the face')
    text(796,564,21,'B    Plate against boot cap',700)
    frame(-6.68,.14,1039,680,199,484,190,[2,3])
    text(797,810,18,'0.45 × 45° corner relief at the formed neck')
    for x,y,label in [(226,555,'A'),(133,634,'B')]:
        svg.append(f'<circle cx="{x}" cy="{y}" r="26" stroke="#a3351c" stroke-width="2.4" fill="none"/>')
        text(x-9,y-40,24,label,700,'#85290f')
    for x,c,name in [(43,'#859fb6','M8 screw'),(222,'#efba65','Plate'),(366,'#6eb1ad','Boot cap'),(550,'#d6b494','Liner')]:
        svg.append(f'<rect x="{x}" y="795" width="24" height="18" fill="{c}"/>')
        text(x+34,811,18,name,600)
    svg.append('</g></svg>')
    (here/'cv-section.svg').write_text('\n'.join(svg)+'\n',encoding='utf8',newline='\n')

if __name__=='__main__':render()
