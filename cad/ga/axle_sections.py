"""True-scale X=1540 sections from saved right pivot hardware and mounts."""
from tub_check import *

def render():
    q={}
    for source in ('Mounts','Arms','AxlePivots'):
        q.update(read_set(dest/(source+'.FCStd')))
    svg=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1380 804">',
         '<title>Rear arm pivot comparison, right side, X = 1540 mm</title>',
         '<rect width="1380" height="804" fill="#f4f7f6"/>',
         '<g fill="#193a47" font-family="Segoe UI, Arial, sans-serif">']
    def text(x,y,s,msg,w=400,c='#193a47'):
        svg.append(f'<text x="{x}" y="{y}" font-size="{s}" font-weight="{w}" fill="{c}">{msg}</text>')
    text(40,43,16,'OPEN–914     /     PET 501–00     /     RIGHT TRAILING ARM     /     X = 1540 mm',650)
    text(40,97,38,'Rear pivot fit at both ends of the shaft',700)
    text(40,139,21,'Trial 26 mm studs   ·   M14 × 1.5 locknuts   ·   Both sections face from the journal toward the tip')
    for i,(tag,sign,y,boss,title,detail) in enumerate([
        ('In',-1,420,'JigR07R','Inner console','4 mm boss + 2.5 mm washer + 14 mm nut'),
        ('Out',1,736,'TALinkR','Outer carrier','9 mm carrier + 14 mm nut')]):
        x=40+668*i
        p=V(1540,y,74)
        u=x+208
        v=430
        scale=14.5
        text(x,201,24,title,650)
        text(x,234,19,detail)
        pts=[p+V(0,sign*t,z) for t,z in [(-14,-11.9),(28,-11.9),(28,11.9),(-14,11.9)]]
        plane=Part.Face(Part.makePolygon(pts+[pts[0]]))
        members=[('APEnd'+tag+'R','#8cb6b8'),('TAShaftR','#728993'),(boss,'#9eaaa9'),
            ('APNut'+tag+'R','#dbaf61'),('APRing'+tag+'R','#5283ab')]
        if not i:members.append(('APFlatInR','#c7d4d9'))
        for key,color in members:
            faces=q[key].common(plane).Faces
            assert faces,key
            for f in faces:
                path=''
                for w in f.Wires:
                    path+='M'+'L'.join('%.2f %.2f'%(u+sign*(a.y-y)*scale,v-(a.z-74)*scale)
                                      for a in w.discretize(Deflection=.0015))+'Z'
                svg.append(f'<path d="{path}" fill="{color}" stroke="#193a47" stroke-width=".9" fill-rule="evenodd"/>')
        svg.append(f'<path d="M{x} 430h622" stroke="#365661" stroke-dasharray="12 6 3 6"/>')
        for t,color,dash in [(21,'#a33921','5 4'),(26,'#116760','none')]:
            a=u+scale*t
            svg.append(f'<path d="M{a} 250V609" stroke="{color}" stroke-width="2" stroke-dasharray="{dash}"/>')
        text(x,650,20,('Prior CAD tip   +0.5 mm' if not i else 'Prior CAD tip   −2.0 mm'),650,'#a33921')
        text(x+328,650,20,('Trial tip   +5.5 mm' if not i else 'Trial tip   +3.0 mm'),650,'#116760')
    text(40,719,20,'Projection is measured past the nut face, including the 1 mm tip chamfer. Dashed red marks the previous CAD tip.')
    text(40,760,19,'Image reference CAD   /   Stud length, washer location, nut height and insert deformation require physical verification.',600)
    (dest/'axle-pivots.svg').write_text('\n'.join(svg+['</g></svg>'])+'\n',encoding='utf8')

if __name__=='__main__':render()
