"""Cut the saved 604-00 solids. Section planes are local to the bench."""
from tub_check import *

def drawing():
    q=read_set(dest/'BrakeHydraulics.FCStd')
    svg=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1320 920">',
         '<title>914-4 hydraulic supply, longitudinal section and inlet detail</title>',
         '<rect width="1320" height="920" fill="#f2f5f3"/>',
         '<g font-family="Segoe UI,Arial,sans-serif" fill="#173b48">']
    def text(x,y,s,t,w=400):
        svg.append(f'<text x="{x}" y="{y}" font-size="{s}" font-weight="{w}">{t}</text>')
    def window(n,x,y,w,h):
        svg.append(f'<clipPath id="{n}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath><g clip-path="url(#{n})">')
    def section(k,y,x0,z0,u,v,s,c):
        wires=q[k].slice(Y,y)
        assert wires and all(w.isClosed() for w in wires),k
        path=''
        for w in wires:
            path+='M'+'L'.join('%.2f %.2f'%(u+(p.x-x0)*s,v-(p.z-z0)*s)
                             for p in w.discretize(Deflection=.008))+'Z'
        svg.append(f'<path d="{path}" fill="{c}" stroke="#193b47" stroke-width="1.1" fill-rule="evenodd"/>')
    gray='#9db2be';gold='#e0a55a';dark='#3e535b';green='#97c5b5';blue='#628cab'
    text(46,43,16,'OPEN–914    /    1974 US    /    PET 604–00    /    IMAGE REFERENCE CAD    /    mm',650)
    text(46,94,37,'Brake fluid supply and master cylinder',700)
    text(46,137,20,'ATE 010039    ·    17.46 mm bore    ·    two M10 × 1 outlets    ·    piston internals omitted')
    window('main',40,159,1240,254)
    for k,c in [('HMHousing',gray),('HMBellows',dark),('HMRod',gold),('HMNut',gray),('HMStop',dark),('HMEye',gray)]+[
               (k+i,c) for i in '12' for k,c in [('HMPlug',dark),('HMSeat',gold),('HTInlet',green)]]:
        section(k,0,0,0,649,313,4.32,c)
    svg.append('<path d="M44 313H1266" stroke="#2c5362" stroke-dasharray="14 5 3 5"/></g>')
    svg.append('<path d="M61.48 392V454 M649 394V454 M839.08 392V454 M61.48 440H839.08" fill="none" stroke="#34505b" stroke-width="1.4"/>')
    for x in [61.48,649,839.08]:
        svg.append(f'<path d="M{x-5} 446l10 -12" stroke="#34505b" stroke-width="2"/>')
    text(308,432,18,'L2   136',600);text(711,432,18,'L1   44',600)
    text(917,433,18,'Pushrod    95.2 overall',600)
    text(50,510,22,'Twin supply wells',650);text(667,510,22,'Inlet bead and grommet',650)
    window('bowl',40,520,566,307)
    for k,c in [('HFBottle',green),('HFCap',dark),('HFBasket',gold),('HFGasket',dark),
                ('HFHose1',blue),('HFHose2',blue)]:
        section(k,-64,-190,545,313,572,2.12,c)
    svg.append('</g>')
    text(438,583,16,'51 × 14 cap',600)
    text(438,611,16,'Removable basket')
    text(438,639,16,'Sloped floor')
    text(438,667,16,'Two 50 mm hoses')
    window('seat',647,526,274,294)
    for k,c in [('HMHousing',gray),('HTInlet1',green),('HMPlug1',dark),('HMSeat1',gold)]:
        section(k,0,-39,22.5,783,677,12,c)
    svg.append('</g>')
    for i,(label,c) in enumerate([('Beaded pipe end',green),('6.5 / 14 / 17 grommet',dark),
              ('7.5 × 14 support washer',gold),('Cylinder housing',gray)]):
        y=584+i*43
        svg.append(f'<rect x="945" y="{y-15}" width="18" height="18" fill="{c}"/>')
        text(980,y,18,label)
    text(46,867,18,'Sections use different scales. The reservoir location, bends and internal profiles require physical measurement.',500)
    (dest/'hydraulic-section.svg').write_text('\n'.join(svg+['</g></svg>'])+'\n',encoding='utf8')

if __name__=='__main__':drawing()
