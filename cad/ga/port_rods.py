"""Resolve the old outer pushrod minimum separately from the nearer rocker-to-post gap."""
from port_motion import *
def examine():
    trial=hardware()
    rods=read_set(dest/'BankService.FCStd',{'GAPathPush'+t for t in data(dest/'box-check.json')})
    results={}
    for tag in data(dest/'box-check.json'):
        key='GAPathPush'+tag
        peak=data(dest/'cycle-events.json')[tag[:2]]['peak_deg']
        head=trial['GAPortHead'+tag[-1]]
        def gap(t):
            q=pose(key,rods[key],cy.order[tag[1:]][1]+t)
            d,pairs,_=q.distToShape(head)
            a,b=pairs[0]
            return dict(gap_mm=d,rod_xyz_mm=list(a-datum),head_xyz_mm=list(b-datum))
        results[tag]=dict(rest=gap(0),peak=gap(peak))
        print(tag,results[tag]['peak']['gap_mm'],flush=True)
    (dest/'port-rods.json').write_text(json.dumps(results,indent=2)+'\n')
if __name__=='__main__':examine()
