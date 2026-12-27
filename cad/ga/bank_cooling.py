"""GA cooling tin and left heater inlet for the revised bank positions."""
from bank_core import *
from plug_seats import holes
from tin import covers
from heater_flow import manifold,mouth,jy,steel,run
neck_x=1350.
def route():
    return [V(1334,-341,346),V(1334,-341,278),V(neck_x,-324,234),
            V(neck_x,-jy,190),V(neck_x,-jy,mouth-13)]
def generate():
    covers(lambda s:holes(s,bank_x),bank_x)
    for h in 'LR':
        q,(name,row,col,d,g)=parts.pop('GATin'+h)
        # Roll the inner aft cutaway around the flywheel flange. The right
        # cover now extends past X +148. Keep 3 mm radial space to R164.5.
        if h=='R':q=trim(q,[axle(1704,0,216,167.5,60)])
        add('GAPathTin'+h,'Upper tin for revised three-stud bank '+h,row,q,col,V(*d),'GA bank tin')
    add('GAPathBranchL','Left heater branch with forward socket','P169-14',
        manifold(-1,neck_x),steel,-55*Z,'GA bank heater')
    add('GAPathPipeL','Left heater pipe to forward socket','P168-54',
        run(route(),30,25.5,27.4),gun,105*Z,'GA bank heater')
if __name__=='__main__':
    generate()
    save_study('BankCooling',.055,check_fit)
