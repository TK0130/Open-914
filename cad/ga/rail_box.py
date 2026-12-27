"""Trial cast land, stamped return and forged cup in one engine coordinate system."""
from inclined_heads import *
from pressed_box import cover,rail_z
from link_gear import forging
from link_gear import cast as cast_color

center=-55.
corner=[25.5,44.5,25.5,44.5]
band=7.85
# Center positions on the machined rail. The photo shows the relaxed gasket.
def rail(y,inset=0):
    return outline([V(i*(140-inset),y,rail_z+j*(55-inset))
                    for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]],
                   [r-inset for r in corner])
def face(y,inset,depth):
    return Part.Face(rail(y,inset)).extrude(depth*Y)
def cast():
    heads(bank_x,half_pitch,lambda:landing(rail,center-rail_z,7.6,307),grid,pads,machine,tracks,14.85,neck=False)
    left=drill(parts['GAHeadL'][0],-1)
    parts.clear()
    for h,s in [('L',-1),('R',1)]:
        add('GARailHead'+h,'Three-stud head with revised gasket rail '+h,'P089-46',
            left if s<0 else spun(left,Z,180,datum),alloy,V(0,235*s,0),'GA revised rocker boxes')
def press():
    cork=face(308,0,4).cut(face(307,band,6))
    for k,name,q,num,col,d in [('Cork','Profiled cork seal',cork,'P090-53','#bc8952',115),
             ('Cover','Pressed steel cover with folded return',cover(face,6.5),'P090-52','#44494d',196)]:
        bank('Rail'+k,name,num,moved(q,Z*(center-rail_z)),col,d*Y,'GA revised rocker boxes',bank_x)
def arms():
    # Annular seat with a chamfered mouth, short barrel and rounded heel.
    barrel=lathe([(0,-2.4),(7.75,-2.4),(8.02,-2.08),(8.02,3.95),(7.48,5.8),
                  (6.2,7.25),(4.6,7.9),(0,7.9)],[0,.1,.12,.6,.7,.7,.6,0])
    bore=lathe([(0,-11),(6,-11),(6,-2.45),(5.17,-1.82),(5.17,0),(0,0)])
    for code,x,p,n in tracks(bank_x):
        body=forging(code,x,p+260*n,n,(barrel,bore))[0]
        bank('RailArm'+code,'Barrel socket rocker '+code,'P093-22' if code[0]=='I' else 'P093-29',
             body,cast_color,V(40 if x>0 else -40,110,0),'GA barrel rockers',bank_x)
if __name__=='__main__':
    if 'arms' in sys.argv:
        arms()
        save_study('RailArms',.032,check_fit,{k:.19 for k in parts})
    else:
        cast()
        press()
        save_study('RailBox',.038,check_fit)
