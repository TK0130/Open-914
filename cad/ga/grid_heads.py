"""Check an independently machined rocker pad row against the offset stud grid."""
from head_grid import *
from port_heads import refine,transition,heads,drill
from timing import shaft_z

# Limit study only. Keep the socket path open above the lower seat.
# A socket register of radius 11.4 and a bearing pad half-width of 7.6
# set the 19 mm test separation. Do not change the timed rocker pivots.
post_z=-39+11.4+7.6
pad_y=305.9

def supports(head,post_z=post_z):
    pads=[];tools=[]
    for x in post_x():
        # Root spreads into the wall. Rounded rectangular machined pad
        # and a blind tapped envelope with pilot point and entry lead.
        pads.extend([card(266,x,post_z,20,24,4,15),card(279,x,post_z,16,23,3,26.9)])
        tools.extend([bore(x,285.5,post_z,5.09,24),
            Part.makeCone(.05,5.09,2.9,V(x,282.6,post_z),Y),
            Part.makeCone(5.09,5.69,.6,V(x,pad_y-.6,post_z),Y)])
    for x,z in grid():
        y=counterface(z)
        if z<0:
            tools.append(bore(x,y,z,11.4,32))
            # Spot face lead-in at the open end of the boss.
            tools.append(Part.makeCone(11.4,12.1,.7,V(x,pad_y-.7,z),Y))
        tools.append(Part.makeCone(5.55,5.95,.4,V(x,y-.4,z),Y))
    return joined(head,pads).cut(tuple(tools)).removeSplitter()

if __name__=='__main__':
    heads(bank_x,half_pitch,transition,grid,supports)
    q=refine(drill(parts['GAHeadL'][0],-1),-1)
    parts.clear()
    for h,s in [('L',-1),('R',1)]:
        add('GAGridHead'+h,'Offset stud casting with trial rocker pads '+h,'P089-46',
            q if s<0 else spun(q,Z,180,datum),alloy,V(0,s*235,0),'GA head grid')
    save_study('GridHeads',.038,check_fit)
