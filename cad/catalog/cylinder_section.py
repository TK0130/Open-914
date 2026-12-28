"""Trace both actual right-front radial sections at Z=216 on the isolated GA stack."""
from build import App,here,read,v,Part,Y

def render():
    g=read(here/'cylinder-check.json')['RF']
    x,z=g['axis']
    def load(file,name):
        doc=App.openDocument(str(here.parent/'ga'/(file+'.FCStd')))
        q=doc.getObject(name).Shape.copy()
        App.closeDocument(doc.Name)
        return q
    case=load('GridCase','GAGridCaseR')
    barrel=load('GridBarrels','GAGridBarrelRF')
    head=load('PortJoints','GAThermHeadR')
    out=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1160 752">',
         '<rect width="1160" height="752" fill="#f4f7f6"/>',
         '<g font-family="Segoe UI,Arial,sans-serif" fill="#173942">']
    def label(x0,y,size,text,weight=400,color='#173942'):
        out.append(f'<text x="{x0}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{color}">{text}</text>')
    label(40,44,17,'OPEN–914     /     GA 2.0     /     RIGHT FRONT CYLINDER     /     Z = 216 mm',600)
    label(40,92,36,'Where the free rings meet the castings',700)
    label(40,127,19,'Solid sections from the trial stack. The dashed lines mark the original barrel foot and head seat.')
    shade={'Barrel':'#365764','Case':'#86b2af','Head':'#86b2af','Ring':'#e2a13e'}
    def panel(left,title,members,seat,low,high,rmin,rmax,axial,info):
        label(left,182,24,title,650)
        W,H=516,390
        y0=215
        def project(r,y):
            return left+(r-rmin)*W/(rmax-rmin),y0+H-(y-low)*H/(high-low)
        corners=[v(x+r,y,z) for r,y in ((rmin,low),(rmax,low),(rmax,high),(rmin,high))]
        rect=Part.Face(Part.makePolygon(corners+[corners[0]]))
        out.append(f'<rect x="{left}" y="{y0}" width="{W}" height="{H}" fill="#fff" stroke="#b5c7cb"/>')
        for name,q,delta,caption in members:
            t=q.copy()
            t.translate(Y*delta)
            faces=t.common(rect).Faces
            assert len(faces)>0,name
            for face in faces:
                paths=[]
                for wire in face.Wires:
                    points=[project(p.x-x,p.y) for p in wire.discretize(Deflection=.002)]
                    paths.append('M'+' L'.join('%.2f %.2f'%p for p in points)+' Z')
                path=' '.join(paths)
                out.append(f'<path d="{path}" fill="{shade[name]}" fill-rule="evenodd" stroke="#193e47" stroke-width="1"/>')
            if caption:
                px,py=project(*caption)
                label(px,py,17,name,650,'#ffffff' if name=='Barrel' else '#123741')
        _,sy=project(0,seat)
        out.append(f'<path d="M{left} {sy}h{W}" stroke="#bd4335" stroke-width="2.5" stroke-dasharray="8 5"/>')
        label(left,638,20,axial,650)
        label(left,670,17,info)
    def ring(r,R,t):
        return Part.makeCylinder(R,t,v(x,0,z),Y).cut(Part.makeCylinder(r,t,v(x,0,z),Y))
    spec=read(here/'CylinderRings.json')
    def seal(key):
        d=spec['PET'+key]['dimensions']
        return ring(d['bore']/2,d['outside']/2,d['height'])
    a,b=g['barrelDelta'],g['headDelta']
    panel(40,'01   Base ring   /   021 101 341 A',[
        ('Case',case,0,(51.8,109.55)),('Barrel',barrel,a,(51.8,110.55)),
        ('Ring',seal('021101341A'),110,None)],110,109.2,110.9,49.1,55.4,
        '0.14 mm ring   ·   0.00 mm available','Trial barrel shift +0.14 mm outboard')
    panel(604,'02   Head ring   /   039 101 343 B',[
        ('Head',head,b,(49.2,204.5)),('Barrel',barrel,a,(49.2,202.57)),
        ('Ring',seal('039101343B'),g['deck']+a,None)],g['headSeat'],201.95,205,46.55,53.25,
        '0.70 mm ring   ·   0.10 mm initially available','Trial head shift +0.74 mm including the base ring')
    label(40,723,16,'Outboard is up. Axial scale enlarged independently in each view. Ring compression and service configuration remain unknown.')
    out.append('</g></svg>')
    (here/'cylinder-section.svg').write_text('\n'.join(out)+'\n',encoding='utf8',newline='\n')
if __name__=='__main__':render()
