"""Alternative hinge line based on the cover lands instead of the superseded gallery."""
from rail_box import *
from clip_set import formed,bail_r
hinge=center
def outline_points():
    y=361.6+bail_r
    return [(-129,282),(-148,282),(-148,350),(-131,368),
            (-93,368),(-81,y),(-57,y),(-42,372),(0,382)]
radii=[5,13,16,12,8,8,24]
def profile(half):
    full=half+[(-x,y) for x,y in reversed(half[:-1])]
    return formed([(x,y,center) for x,y in full],bail_r,radii+[116]+radii[::-1])
def generate():
    heads(bank_x,half_pitch,lambda:landing(rail,center-rail_z,7.6,307),grid,pads,machine,tracks,
          14.85,neck=False,hinge_z=hinge)
    left=drill(parts['GAHeadL'][0],-1)
    parts.clear()
    for h,s in [('L',-1),('R',1)]:
        add('GAPivotHead'+h,'Three-stud head with aligned hinge bosses '+h,'P089-46',
            left if s<0 else spun(left,Z,180,datum),alloy,V(0,235*s,0),'GA pivot study')
    bank('PivotBail','Aligned valve cover bail','P090-54',profile(outline_points()),turned,330*Y,'GA pivot study',bank_x)
    save_study('PivotBox',.032,check_fit)
if __name__=='__main__':generate()
