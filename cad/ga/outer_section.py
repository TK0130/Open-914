"""Unscaled sections through the middle M10 fastener and the seated stack."""
from rear_car import *
from mount_check import axes
from console_bolts import tap

def draw():
    q=module()
    x,y,_=axes(q['TAPlateR'],Z,5.6)[1]
    a=V(x,y,107.8)
    svg=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1360 798">',
         '<title>Right console, middle fastener along the nominal bolt axis</title>',
         '<rect width="1360" height="798" fill="#f4f7f6"/>',
         '<g fill="#173743" font-family="Segoe UI,Arial,sans-serif">']
    def text(x,y,size,msg,b=400,c='#173743'):
        svg.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{b}" fill="{c}">{msg}</text>')
    text(44,49,17,'OPEN–914    /    REAR SUSPENSION    /    PET 501–00    /    RIGHT SIDE    /    mm',650)
    text(44,106,39,'Outer console   ·   M10 × 55 mounting screw',700)
    text(44,151,20,'Section through the middle screw. The underside of the head is the axial datum. Vehicle vertical runs to the right.')
    u,v,sc=223,423,16.8
    svg.append('<clipPath id="section"><rect x="89" y="221" width="1092" height="404"/></clipPath>')
    colors=['#d7aa5a','#8c9ead','#b79e82','#6b848a','#70b6aa','#b5c9d0']
    for key,col in zip(['OCBolt2R','OCLock2R','TAPlateR','OCCarrierR','JigShimR','OCPadR'],colors):
        if key=='OCPadR':
            # Section the two construction solids before fusion. OpenCASCADE
            # sometimes cannot chain a closed wire across the helical seam.
            base=read_set(dest/'Mounts.FCStd')['JigR08R']
            axis=V(x,y,122)
            base=base.cut(Part.makeCylinder(9,19,axis-Z))
            full=cyl(0,0,-4,4.25,25).fuse(spun(tap(),Z,15))
            core=cyl(0,0,0,9,16.2).cut(full).cut(Part.makeCone(5.25,4.25,1))
            wires=base.slice(X,x)+[moved(w,axis) for w in core.slice(X,0)]
        else:wires=q[key].slice(X,x)
        print(key,len(wires),[w.isClosed() for w in wires],flush=True)
        assert wires and all(w.isClosed() for w in wires)
        path=''
        for w in wires:
            path+='M'+'L'.join('%.2f %.2f'%(u+(p.z-a.z)*sc,v-(p.y-a.y)*sc) for p in w.discretize(Deflection=.002))+'Z'
        svg.append(f'<path clip-path="url(#section)" d="{path}" fill="{col}" stroke="#173743" stroke-width="1" fill-rule="evenodd"/>')
    for t in (0,14.2,30.4,55):
        cx=u+t*sc
        svg.append(f'<path d="M{cx} 207V636" stroke="#3c6265" stroke-dasharray="4 5"/>')
        text(cx-10,200,18,str(t),650)
    svg.append('<path d="M60 423H1300" stroke="#294952" stroke-dasharray="16 5 3 5"/>')
    for cx,s,col in zip([49,256,455,610,803,970],['Full thread','Washer 2.2','Plate 3','Carrier 6','Shim 3','Tapped boss 16.2'],colors):
        svg.append(f'<rect x="{cx}" y="661" width="22" height="22" fill="{col}" stroke="#334955"/>')
        text(cx+31,679,19,s,600)
    text(44,729,20,'Earlier bolt comparison   /   The 29 mm plain shank would enter the tapped boss by about 14.8 mm.',600,'#983819')
    text(44,768,18,'Trial only. Confirm the original grip, bore, thread length, available tip clearance and washer section before use.')
    (dest/'outer-stack.svg').write_text('\n'.join(svg+['</g></svg>'])+'\n',encoding='utf8')
if __name__=='__main__':draw()
