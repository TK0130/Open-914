"""1974 GA valve gear. Turned sections use radius and distance from the crank axis."""
from common import *

# Local right head, copied as a unit by bank(). E and I denote exhaust and inlet.
# key, x, head radius, stem radius, guide OD, guide length, seat OD and throat radius
types={'I':(40,21,4,12,58,45,17.5),'E':(84,18,4.5,13,55,39,15)}
height=39.60
spring_base=275.5
face_plane=210.5
tip=face_plane+117
wire=4.89
coil_radius=14.585
grooves=(318.4,320.4,322.4)
def seats_and_bores(head):
    # Raise the spring platforms clear of the port roofs. Leave stock for the
    # guide where the former model had only an undrilled rocker gallery.
    pads=[];cuts=[]
    for kind,(x,r,stem,od,length,seat,throat) in types.items():
        for sign in (-1,1):
            u=x*sign
            pads.append(bore(u,266,3,18.3,spring_base-266))
            cuts.extend([bore(u,208,3,seat/2+.06,14.1),
                         bore(u,220,3,throat,35),
                         bore(u,230,3,od/2+.05,49)])
    return head.fuse(tuple(pads)).cut(tuple(cuts))

def spring(height=height):
    # Reduced pitch at the two inactive end turns. Clip the wound solid
    # against the two contact planes to leave flat ground lands.
    turns=5.5
    end_pitch=5.19
    travel=height-.84
    mid_pitch=(travel-2*end_pitch)/(turns-2)
    def center(t):
        a=2*pi*t
        z=.42+end_pitch*t+(mid_pitch-end_pitch)*max(0,min(t-1,turns-2))
        return V(coil_radius*cos(a),coil_radius*sin(a),z)
    spline=Part.BSplineCurve()
    spline.interpolate([center(i/32) for i in range(177)])
    e=spline.toShape()
    section=Part.Wire([Part.makeCircle(wire/2,center(0),e.tangentAt(e.FirstParameter))])
    coil=Part.Wire([e]).makePipeShell([section],True,True)
    return moved(coil.common(box(-20,-20,0,40,40,height)),spring_base*Z)


def poppet(r,stem):
    # Margin and 45 degree seat run into the blended tulip. The three
    # radiused lock grooves are paired with matching beads in each collet.
    p=[(0,face_plane),(r-.5,face_plane),(r,face_plane+.5),(r,212.42),
       (r-2.4,214.82),(stem+4,218.8),(stem,224),(stem,236)]
    radii=[0,.2,.2,.1,.45,4.2,8,0]
    for z in grooves:
        p.extend([(stem,z-.56),(stem-.48,z-.34),(stem-.48,z+.34),(stem,z+.56)])
        radii.extend([.11,.15,.15,.11])
    return lathe(p+[(stem,tip-.4),(stem-.4,tip),(0,tip)],radii+[.15,.15,0])

def locks(stem):
    p=[(stem+.06,316.9)]
    for z in grooves:
        p.extend([(stem+.06,z-.49),(stem-.39,z-.27),(stem-.39,z+.27),(stem+.06,z+.49)])
    p.extend([(stem+.06,323.5),(8.32,323.5),(7.33,316.9)])
    blank=lathe(p,[.06]+[.075]*12+[.06,.12,.12])
    return [blank.common(box(x,-10,315,9.95,20,10)) for x in (.05,-10)]

def retainer():
    # Recessed cone and 24.1 mm spring pilot.
    return lathe([(6.87,313.3),(9.4,313.3),(10.3,312.45),(11.75,312.45),
        (12.05,312.75),(12.05,315.17),(16.65,315.17),(17,315.52),
        (17,317.48),(16.55,318.1),(13.3,318.1),(10.6,322.6),(8.265,322.6)],
        [.15,.25,.22,.14,.1,.055,.12,.1,.12,.25,.75,.5,.09])

def valve_gear():
    coil=spring()
    cup=retainer()
    for kind,(x,r,stem,od,length,seat,throat) in types.items():
        inlet=kind=='I'
        valve=poppet(r,stem)
        a,b=locks(stem)
        # Only the head has a PET number for the inserted seat. Both insert
        # envelopes have a narrow sealing cone and a relief into the port.
        insert=lathe([(r+.08,212.5),(seat/2-.2,212.5),(seat/2,212.7),
                      (seat/2,221.7),(seat/2-.25,221.95),(throat,221.95),
                      (throat,217.7),(r-1.92,214.5)],.08)
        bottom=294-length
        u=od/2
        guide=lathe([(stem+.045,bottom+.35),(stem+.4,bottom),(u-.7,bottom),
                     (u,bottom+4.9),(u,275.6),(u+1,275.6),(u+1,277.7),
                     (u-.1,278.6),(u-.1,293.5),(u-.6,294),(stem+.6,294),
                     (stem+.045,293.45)],.13)
        for s,station in [(-1,'A'),(1,'B')]:
            def component(k,name,row,shape,c,shift,spread=0):
                suffix=kind+station
                label=('Inlet ' if inlet else 'Exhaust ')+name+' '+station
                pos=V(x*s,0,3)
                bank(k+suffix,label,row,moved(along(shape),pos),c,
                     V(x*s*.96+spread,shift,spread*.5),'GA valve gear')
            component('Valve','valve','P093-56' if inlet else 'P094-03',valve,bright,-108)
            component('Insert','valve seat insert','P089-46',insert,gun,74)
            component('Guide','valve guide','P090-34' if inlet else 'P090-49',guide,brass,171)
            component('Spring','valve spring','P094-05',coil,'#555e64',255)
            component('Retainer','spring retainer','P094-06',cup,iron,322)
            for i,q in enumerate((a,b)):
                component('Lock'+str(i+1),'split keeper '+str(i+1),'P094-07',q,turned,353,23 if i==0 else -23)
