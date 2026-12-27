"""Alternative GA bank stations. Positive X runs from the fan to the flywheel."""
from front_comparison import *
from assembly import check_fit
from bench import save_study
from breather_pad import socket
from datums import case_land
from rotating import crankshaft
from case import crankcase

# 124.5 mm from the Type 4 spacing references. The half stagger is a
# rounded photographic estimate. See bank-check.json for image picks.
half_pitch=124.5/2
bank_x=25.
def station(s,end):
    return s*bank_x+end*half_pitch
def shift(s):
    return s*(bank_x+20)
pins=sorted((station(s,end),s,h+e) for s,h in [(-1,'L'),(1,'R')] for end,e in [(-1,'F'),(1,'A')])
def adapt(old,key,title,group,process=None):
    q,(label,row,color,d,_) = parts.pop(old)
    add('GAOffset'+key,title,row,process(q) if process else q,color,V(*d),group)
def generate():
    crankshaft(pins)
    crank=parts['GACrank']
    parts.clear()
    parts['GACrank']=crank
    adapt('GACrank','Crank','71 mm crankshaft with revised pin centers','GA bank crank')
    crankcase(socket,bank_x,half_pitch)
    for s,h in [(1,'R'),(-1,'L')]:
        adapt('GACase'+h,'Case'+h,'Revised cylinder and lifter registers '+h,'GA bank case',
              lambda q:case_land(q,s))
if __name__=='__main__':
    generate()
    save_study('BankCore',.045,check_fit)
