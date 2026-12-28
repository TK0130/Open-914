"""Clip actual sections of the saved circuit through the port centre lines."""
from tub_check import *

def drawing():
    q=read_set(dest/'BrakeCircuit.FCStd')
    svg=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1320 920">',
         '<title>Open 914 brake line connections in section</title>',
         '<rect width="1320" height="920" fill="#f2f5f3"/>',
         '<g font-family="Segoe UI,Arial,sans-serif" fill="#173b48">']
    def label(x,y,t,size=18,w=400):
        svg.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{w}">{t}</text>')
    def view(key,frame,d,offset,u,v,s,shapes):
        x,y,w,h=frame
        svg.append(f'<clipPath id="{key}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath><g clip-path="url(#{key})">')
        for k,c in shapes:
            wires=q['HP'+k].slice(d,offset)
            assert wires and all(w.isClosed() for w in wires),k
            path=''
            for wire in wires:
                path+='M'+'L'.join('%.2f %.2f'%(x+w/2+((p.x if d==Y else p.y)-u)*s,
                       y+h/2-(p.z-v)*s) for p in wire.discretize(Deflection=.007))+'Z'
            svg.append(f'<path d="{path}" fill="{c}" stroke="#193b47" stroke-width="1.05" fill-rule="evenodd"/>')
        svg.append('</g>')
    gray='#9db2be';gold='#e0a55a';dark='#3e535b';green='#87bdab';blue='#628cab';copper='#cb7756'
    label(47,45,'OPEN–914    /    1974 US    /    PET 604–05    /    IMAGE REFERENCE CAD    /    mm',16,650)
    label(46,99,'Brake pipe connections in section',39,700)
    label(47,150,'Master cylinder and front distribution eye',22,650)
    view('eye',(46,173,714,346),Y,-1488,211,10,10.4,[('Master',gray),('Seal10',copper),
        ('Banjo',blue),('Eye',gold),('Seal12',copper),('Left',green),('Right',green),
        ('LeftA',gray),('RightA',gray)])
    for i,(t,c) in enumerate([('Master casting and tube nuts',gray),('Axially drilled bolt, 34 overall',blue),
              ('10 and 12 sealing rings',copper),('Radial eye to right front pipe',gold),('4.75 OD tube with formed flare',green)]):
        y=222+42*i
        svg.append(f'<rect x="822" y="{y-16}" width="20" height="20" fill="{c}"/>')
        label(860,y,t,19)
    label(822,459,'The opposite port feeds the rear circuit.',18,500)
    label(822,489,'Thread profiles are omitted.',18)
    label(47,578,'Tunnel coupling',22,650)
    label(660,578,'Rear hose end and retaining clip',22,650)
    view('union',(45,601,559,191),X,28,-166,-113,11.65,[('Union',blue),('Tunnel',green),
        ('Inlet',green),('TunnelB',gray),('InletB',gray)])
    view('hose',(657,601,621,191),X,448,241.61,-132,10.25,[('RLFlex',dark),('RLEndB',gold),
        ('RLCrimpB',blue),('RLClipB',copper),('RLArch',green),('RLArchA',gray)])
    label(47,824,'24 overall    ·    14 across flats    ·    two M10 × 1 ends',17,550)
    label(660,824,'Swaged sleeve, socket groove and captive nut',17,550)
    label(47,884,'Sections at different scales. Seat angles, wall thicknesses and crimp profiles need original-part measurements.',18)
    (dest/'brake-circuit-section.svg').write_text('\n'.join(svg+['</g></svg>'])+'\n',encoding='utf8')

if __name__=='__main__':drawing()
