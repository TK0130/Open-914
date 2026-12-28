"""Draw a meridian through the native valve screw and alternate helical nut."""
from shaft_check import load
from records import here, read
import Part
from FreeCAD import Vector as V

def render():
    adjuster='GAAdjustIAR'
    nut='PET90007801100'
    ga=load(here.parent/'ga','BankService',[adjuster,'GALocknutIAR'])
    trial=load(here,'DriveNuts',[nut])[nut]
    check=read(here/'adjuster-check.json')['IAR']
    ref=V(*check['center'])
    base=trial.optimalBoundingBox(False).Center
    panel=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 692">',
           '<title>Valve adjuster section through the existing GA screw and the alternative M8 nut</title>',
           '<rect width="1200" height="692" fill="#f3f7f6"/>',
           '<g fill="#143b46" font-family="Segoe UI,Arial,sans-serif">']
    def note(x,y,s,msg,w=400,col='#143b46'):
        panel.append(f'<text x="{x}" y="{y}" font-size="{s}" font-weight="{w}" fill="{col}">{msg}</text>')
    note(44,43,16,'OPEN–914     /     VALVE DRIVE     /     GA BANK SERVICE     /     DIMENSIONS IN mm',650)
    note(44,92,36,'Can the M8 nut fit the modeled adjuster?',700)
    note(44,129,19,'One radial half of the inlet adjuster at IAR. The two profiles share the original locknut center.')
    x0,y0=384,552
    scale=72
    def project(z,r):return x0+scale*z,y0-scale*(r-2.5)
    panel.append('<rect x="60" y="192" width="648" height="360" fill="white"/>')
    for i in range(-4,5):
        x=project(i,0)[0]
        panel.append(f'<path d="M{x} 192 V552" stroke="#dae5e7"/>')
        note(x-7,579,16,str(i))
    for i in range(3,8):
        y=project(0,i)[1]
        panel.append(f'<path d="M60 {y} H708" stroke="#dae5e7"/>')
        note(34,y+5,16,str(i))
    note(60,175,16,'Radius',600)
    note(274,614,16,'Axial offset from nut center',600)
    def trace(q,origin,axis,radial,fill,stroke):
        pts=[origin+axis*z+radial*r for z,r in [(-4.5,2.5),(4.5,2.5),(4.5,7.5),(-4.5,7.5)]]
        faces=q.common(Part.Face(Part.makePolygon(pts+[pts[0]]))).Faces
        assert faces
        for f in faces:
            path=''
            for wire in f.Wires:
                uv=[project(axis.dot(t-origin),radial.dot(t-origin)) for t in wire.discretize(Deflection=.002)]
                path+='M'+' L'.join('%.2f %.2f'%p for p in uv)+' Z '
            panel.append(f'<path d="{path}" fill="{fill}" fill-rule="evenodd" stroke="{stroke}" stroke-width="1.6"/>')
    trace(ga[adjuster],ref,V(0,1,0),V(0,0,1),'#b6d6d5','#35777c')
    trace(trial,base,V(0,0,1),V(0,1,0),'#476473','#173942')
    x,y=project(-3.2,4.95)
    panel.append(f'<rect x="{x}" y="{y}" width="{6.4*scale}" height="{.55*scale}" fill="#ffbd5c" stroke="#ad5e0c"/>')
    note(242,324,19,'900 078 011 00   /   M8 × 1',650,'white')
    note(257,506,19,'GA adjuster   /   Ø10 shank',650)
    note(763,212,16,'RESULT     /     ALL EIGHT STATIONS',700)
    note(763,270,44,'Interference',700)
    note(763,316,23,'At least 103.39 mm³ per nut',650)
    note(763,364,18,'The amber band lies inside both solids.')
    note(763,393,18,'It spans radii 4.40 to 4.95 over an axial')
    note(763,422,18,'length of 6.40. Rotating that band about')
    note(763,451,18,'the shaft gives the lower bound.')
    note(763,515,18,'Keep the M8 alternative separate.',650)
    note(763,544,18,'Check the rocker thread, screw and')
    note(763,573,18,'engine number before fitting.')
    note(44,663,16,'Section from DriveNuts and BankService solids. The screw is a smooth major-diameter model. No thread fit is certified.')
    panel.append('</g></svg>')
    (here/'adjuster-section.svg').write_text('\n'.join(panel)+'\n',encoding='utf8',newline='\n')

if __name__=='__main__':render()
