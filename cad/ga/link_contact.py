"""Resolve rocker cup strikes separately from the housing sweep, in the RH bank frame."""
from link_check import *
def inspect():
    base=get('InclinedFit')
    arms=get('LinkGear')
    result={}
    for code,x,p,n in tracks(bank_x):
        tag=code+'R'
        peak=kin.fitting(tag)[0]
        pivot=datum+V(0,kin.pivot_y,kin.pivot_z)
        row=[]
        for i in range(17):
            a=peak*i/16
            q=spun(arms['GALinkArm'+tag],X,degrees(a),pivot)
            hits={}
            for stem in ('Cork','Cover','Head'):
                body=base[('GASlope' if stem=='Head' else 'GAForm')+stem+'R']
                if body.BoundBox.intersect(q.BoundBox) and q.distToShape(body)[0]<1.e-5:
                    v=volume(body,q)
                    if v>0:hits[stem]=v
            row.append([a,hits])
        print(tag,row,flush=True)
        result[code]=row
    (dest/'link-contact.json').write_text(json.dumps(result,indent=2)+'\n')
if __name__=='__main__':inspect()
