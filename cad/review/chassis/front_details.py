"""Scaled front compartment repair parts in independent local coordinates."""
from forms import *
def bridge():
    # Flat-pattern centerline inferred from PP337H side elevation, plus four neutral radii.
    s=strip([V(x,-16,z) for x,z in [(-50,1.75),(-33,1.75),(-18,24),(18,24),(33,1.75),(50,1.75)]],32*Y,3.5,6.5)
    s=edge_round(s,1.2,lambda e:abs(e.CenterOfMass.x)>49.99 and e.BoundBox.ZLength>3)
    s=edge_round(s,.45,lambda e:abs(e.CenterOfMass.y)>15.99 and e.Length>8)
    s=s.cut(cyl(0,0,20,5.65,8))
    nut=hexagon(17,14.25,8).common(Part.makeCone(8.1,22,8,V(0,0,14.25),Z))
    nut=nut.cut(cyl(0,0,13,4.25,11))
    for z,axis in [(14.25,Z),(22.25,-Z)]:
        nut=nut.cut(Part.makeCone(5.1,4.25,.85,V(0,0,z),axis))
    return s,nut
def eye():
    # Circular nose with tangent flanks. Photo pixel centers (335,150) and (305,322) at 652 px.
    r=33.5; theta=math.asin(.162)
    a=V(-r*cos(theta),-r*sin(theta),0);b=V(-a.x,a.y,0)
    w=abs(a.x)+(89+a.y)*math.tan(theta)
    chain=[b,V(w,-89,0),V(w-6,-95,0),V(-w+6,-95,0),V(-w,-89,0),a]
    s=Part.Face(Part.Wire([arc(a,Y*r,b)]+[line(p,q) for p,q in zip(chain,chain[1:])])).extrude(5*Z)
    s=edge_round(s,1.25,lambda e:e.BoundBox.ZLength>4.9 and e.CenterOfMass.y< -86)
    s=edge_round(s,.65,lambda e:e.BoundBox.ZLength<.001)
    s=s.cut(cyl(0,0,-2,20,10)).cut(cyl(0,-64.5,-2,15.6,10))
    for rad,fillet in [(20,1.85),(15.6,.35)]:
        s=edge_round(s,fillet,lambda e:isinstance(e.Curve,Part.Circle) and abs(e.Curve.Radius-rad)<.001 and e.Length>90)
    return s
if __name__=='__main__':
    index['F02N']={'row':'S24','reference':'PP337H underside','name':'Captive hex nut'}
    s,b=bridge()
    export('Spare',[('F02',s,O,steel),('F02N',b,-Z*19,zinc)],{'bore_mm':11.3,'nominal_nut_flat_mm':17})
    export('Tow',[('F12',eye(),O,steel)],{'opening_mm':[40,31.2],'bore_spacing_mm':64.5,'plate_mm':5})
