"""Axial cut through the right piston center and the current steel wheel."""
from tub_check import *
from mount_check import volume

def draw():
    q=read_set(dest/'RearCalipers.FCStd')
    q.update(read_set(dest/'RearBrakes.FCStd'))
    q['Disc']=shape('RearDiscR')
    q['Wheel']=shape('SportRR')
    svg=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1360 798">',
         '<title>914-4 right rear caliper and wheel interference</title>',
         '<rect width="1360" height="798" fill="#f4f7f6"/>',
         '<g fill="#173743" font-family="Segoe UI,Arial,sans-serif">']
    def text(x,y,size,msg,b=400,c='#173743'):
        svg.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{b}" fill="{c}">{msg}</text>')
    text(46,48,17,'OPEN–914    /    PET 603–00    /    RIGHT REAR    /    AXIAL SECTION    /    mm',650)
    text(46,104,39,'Wheel center interference at the rear caliper',700)
    text(46,147,20,'Section through the two piston axes. Red marks the intersection with the parked wheel in the 72.5 mm disc study.')
    def section(k,col):
        wires=q[k].slice(X,1820.3)
        print(k,len(wires),[w.isClosed() for w in wires],flush=True)
        assert wires and all(w.isClosed() for w in wires),k
        path=''
        for w in wires:
            path+='M'+'L'.join('%.2f %.2f'%(755+(p.y-663.75)*7.7,412-(p.z-150)*7.7)
                               for p in w.discretize(Deflection=.008))+'Z'
        svg.append(f'<path d="{path}" fill="{col}" stroke="#183843" stroke-width="1.1" fill-rule="evenodd"/>')
    svg.append('<clipPath id="cut"><rect x="64" y="200" width="1220" height="424"/></clipPath><g clip-path="url(#cut)">')
    shell,cup,boot,pad,wheel,hit='#d9ad64','#94adbd','#3a5055','#bca28b','#8bbfb4','#c3362a'
    section('Wheel',wheel)
    section('Disc','#aab4b6')
    for end in ('In','Out'):
        for part,c in [('RCBody',shell),('RCPiston',cup),('RCBoot',boot),('RCRing','#e7e3d6'),
                       ('RCSeal',boot),('RBPad',pad),('RBPlate','#687888')]:
            section(part+end+'R',c)
    for k in ('RCBodyOutR','RCPistonOutR'):
        q['Hit']=q['Wheel'].common(q[k])
        assert volume(q['Hit'])>300
        section('Hit',hit)
    svg.append('<path d="M85 412H1275" stroke="#284c59" stroke-dasharray="16 6 3 6"/></g>')
    text(76,191,17,'INBOARD',650)
    text(1170,191,17,'OUTBOARD',650)
    for x,title,color in [(74,'Casting',shell),(255,'Piston',cup),(423,'Seals',boot),(581,'Lining',pad),
                          (750,'Wheel center',wheel),(994,'Overlapping material',hit)]:
        svg.append(f'<rect x="{x}" y="650" width="22" height="22" fill="{color}" stroke="#254650"/>')
        text(x+32,668,19,title,600)
    text(46,722,21,'Moving the brake stack 7 mm inboard clears the piston. The casting still intersects the wheel.',600,'#873b28')
    text(46,765,18,'The alternative also separates the mounting faces. Measure the wheel profile, rotor offset and caliper before changing the model.')
    (dest/'caliper-section.svg').write_text('\n'.join(svg+['</g></svg>'])+'\n',encoding='utf8')
if __name__=='__main__':draw()
