"""Compare uncut GA journals with two key seats. No material removed from the engine."""
from records import *
from shaft_check import load
from FreeCAD import Vector as V
from math import sqrt

import Part

def render(shapes,trials):
    out=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1140 690">',
         '<rect width="1140" height="690" fill="#f2f6f6"/>',
         '<g font-family="Segoe UI,Arial,sans-serif" fill="#173942">']
    def label(x,y,size,text,weight=400,color='#173942'):
        out.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{color}">{text}</text>')
    label(37,43,16,'OPEN–914     /     GA 2.0     /     CRANK NOSE     /     AXIAL SECTION AT Y = 1 mm',650)
    label(37,88,34,'Woodruff keys cross a bearing and a seal',700)
    label(37,125,18,'Amber shows the trial keys over uncut journals and hubs. Red shows unintended overlap at the middle station.')
    def panel(left,title,x0,r0,span,key,hub,blocker,caption,detail):
        label(left,184,22,title,650)
        px=515/span
        def xy(p):
            return (left+(p.x-1558-x0)*px,545-(p.z-216-r0)*px)
        pts=[V(x+1558,1,216+r) for x,r in [(x0,r0),(x0+span,r0),(x0+span,r0+330/px),(x0,r0+330/px)]]
        face=Part.Face(Part.makePolygon(pts+[pts[0]]))
        out.append(f'<rect x="{left}" y="215" width="515" height="330" fill="#fff" stroke="#b3c7c9"/>')
        def fill(q,color,alpha=1):
            faces=q.common(face).Faces
            assert faces
            for f in faces:
                paths=['M'+' L'.join('%.2f %.2f'%xy(p) for p in w.discretize(Deflection=.002))+' Z' for w in f.Wires]
                path=' '.join(paths)
                out.append(f'<path d="{path}" fill="{color}" fill-opacity="{alpha}" fill-rule="evenodd" stroke="#173942" stroke-width="1.4"/>')
        q=trials[key]
        fill(shapes['GACrank'],'#3d5f6b')
        fill(shapes[hub],'#88b2af')
        fill(shapes[blocker],'#b1bfc7')
        fill(q,'#ffb43c',.86)
        fill(q.common(shapes[blocker]),'#cd4939')
        label(left,582,20,caption,650)
        label(left,613,17,detail)
    panel(37,'01    Timing gear    /    111 105 213',-167,7,36,'PET111105213',
          'GATimingPinion','GAMain4','No. 4 main bearing   ·   280.86 mm³ overlap',
          '8 × 13 key on the 40 mm journal. Gear at right.')
    panel(588,'02    Fan hub    /    N 012 708 2',-181,10,18,'PETN0127082',
          'GAFanHub','GAFanSeal','Hub O-ring   ·   9.71 mm³ overlap',
          '4 × 5 key on the 32 mm nose. Hub at left.')
    label(37,663,16,'Both views use true proportions at different scales. Trial locations assume DIN seat depths and the current journal limits.')
    out.append('</g></svg>')
    (here/'key-section.svg').write_text('\n'.join(out)+'\n',encoding='utf8',newline='\n')

def check():
    ga=here.parent/'ga'
    shapes=load(ga,'GA20',['GACrank','GATimingPinion','GAMain4','GAMain3'])
    shapes.update(load(ga,'BankCore',['GAOffsetCrank']))
    shapes.update(load(ga,'Cooling',['GAFanHub','GAFanSeal']))
    specs=read(here/'WoodruffKeys.json')
    keys=load(here,'WoodruffKeys',specs)
    report={}
    mid={}
    for key,q in keys.items():
        small=key=='PETN0127082'
        d=specs[key]['dimensions']
        # Journal limits in rotating.py. The 32 mm nose begins after the lead bevel.
        x0,x1,r=(-178,-166,16) if small else (-164,-134,20)
        h=d['height']
        t=d['shaftDepth']
        # Minimum axial contact length even on the central radial section.
        chord=2*sqrt(t*(d['cutter']-t))
        limits=[x0+chord/2,x1-chord/2]
        z=r-t
        box=q.optimalBoundingBox(False)
        q.translate(V(1558-box.Center.x,-box.Center.y,216+z-box.ZMin))
        traces=[]
        for x in (limits[0],(x0+x1)/2,limits[1]):
            trial=q.copy()
            trial.translate(V(x,0,0))
            if len(traces)==1:mid[key]=trial
            trace={k:round(trial.common(s).Volume,6) for k,s in shapes.items()}
            traces.append(dict(station=x,overlap=trace))
        report[key]=dict(journal=[x0,x1],radius=r,seatDepth=t,flatRadius=z+h,
                         contactChord=chord,trial=traces)
    render(shapes,mid)
    save(here/'key-seats.json',report)
if __name__=='__main__':check()
