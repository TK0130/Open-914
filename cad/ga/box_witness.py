"""Identify the actual moving piece and nearest point at each sampled minimum."""
from box_fit import *

def inspect(kit_parts=None,prefix='box'):
    if kit_parts is None:kit_parts=kit()
    motion=data(dest/(prefix+'-motion.json'))
    parts=read_set(dest/'BankService.FCStd',{'GA'+stem+t for t in motion for stem in ('Adjust','Locknut','PathPush')})
    out={}
    for tag,r in motion.items():
        s=1 if tag[-1]=='R' else -1
        pivot=datum+V(0,s*318,-29)
        def closest(key):
            row=min(r['samples'],key=lambda x:x['gap_mm'][key])
            angle=row['angle_rad']
            rise,tilt=cy.arm(tag,angle)
            fixed=kit_parts['GAForm'+key+tag[-1]]
            def compare(stem):
                k='GA'+stem+tag
                q=kit_parts[k] if k in kit_parts else parts[k]
                if stem=='PathPush':
                    q=moved(spun(q,X,s*math.degrees(tilt),datum+V(0,s*50,-98)),s*rise*Y)
                else:q=spun(q,X,s*math.degrees(angle),pivot)
                d,points,_=q.distToShape(fixed)
                return d,k,points[0]
            d,k,(a,b)=min(compare(stem) for stem in ('PathPush','FormLever','Adjust','Locknut'))
            assert abs(d-row['gap_mm'][key])<1.e-5
            return dict(moving=k,angle_rad=angle,gap_mm=round(d,7),
                        moving_xyz_mm=list(a-datum),fixed_xyz_mm=list(b-datum))
        out[tag]={key:closest(key) for key in ('Cover','Cork','Head')}
        print(tag,[(v['moving'],v['gap_mm']) for v in out[tag].values()],flush=True)
    (dest/(prefix+'-witness.json')).write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':inspect()
