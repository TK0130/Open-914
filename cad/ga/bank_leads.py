"""Reroute the four HT wires between the fixed distributor and the revised plugs."""
from bank_core import *
from plug_seats import axes
from ignition import post,tower
from ga_exhaust import sweep
from front_systems import path

turns={1:[(1415,103,584),(1310,43,583),(1310,-393,537),(1635,-397,500)],
       2:[(1445,103,538),(1455,19,480),(1472,-110,478),(1439,-277,474),(1418,-380,439)],
       3:[(1445,133,533),(1528,214,598),(1678,393,530)],
       4:[(1415,133,531),(1431,238,515),(1466,367,469)]}
def wire(i):
    p,n=axes(i,bank_x)
    end=p+(66+(62 if i in (1,3) else 68)-8.5)*n
    a,b=tower[i]
    start=post+V(a,b,118.9)
    return [start]+[V(*v) for v in turns[i]]+[end+n*69,end],17 if i in (2,4) else 23
def generate():
    lengths={}
    for i in range(1,5):
        pts,r=wire(i)
        q=sweep(pts,3.5,r)
        add('GAPathWire'+str(i),'Ignition lead '+str(i),'P396-59',q,'#292d31',
            Z*(76+19*i),'GA bank leads')
        lengths[i]=round(path(pts,r).Length,4)
    return lengths
if __name__=='__main__':
    lengths=generate()
    save_study('BankLeads',.039,check_fit)
    (dest/'bank-wire-lengths.json').write_text(json.dumps(lengths,indent=2)+'\n')
