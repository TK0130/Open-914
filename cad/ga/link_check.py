"""Reopen the real solids and check both ends of the linkage against the common cam law."""
from link_fit import *
from cycle_check import pose
from math import degrees, sin, cos
def mechanism(tag,base,angle):
    side=1 if tag[-1]=='R' else -1
    h,a,b,lift=kin.lift(tag,angle)
    axis=V(0,side*cos(kin.tilt),-sin(kin.tilt))
    pivot=datum+V(0,side*kin.pivot_y,kin.pivot_z)
    def rock(stem):return spun(base['GALink'+stem+tag],X,side*degrees(a),pivot)
    def valve(stem):return moved(base['GASlope'+stem+tag],-lift*axis)
    rod=moved(spun(base['GASlopePush'+tag],X,side*degrees(b),datum+V(0,side*50,cam_z)),side*h*Y)
    return rock('Arm'),rock('Screw'),rock('Nut'),rod,valve('Valve'),valve('Retainer')
def inspect(base=None,report_name='link-check.json'):
    if base is None:base={**get('InclinedFit'),**get('LinkGear')}
    pistons=read_set(dest/'BankService.FCStd',{'GAPiston'+v[0] for v in kin.order.values()})
    report={}
    for st,(p,phase,num) in kin.order.items():
        for kind in 'IE':
            tag=kind+st
            op,cl=kin.spec[kind][:2]
            peak=(op+cl)/2
            edge=base['GASlopeValve'+tag].optimalBoundingBox(False)
            y=edge.YMin if tag.endswith('R') else -edge.YMax
            def gap(t):return y-kin.crown(t)-kin.lift(tag,t+phase)[3]*cos(kin.tilt)
            t=min(range(2880),key=lambda i:gap(i/4))/4
            lo=t-.25;hi=t+.25
            for i in range(26):
                u=(2*lo+hi)/3;v=(lo+2*hi)/3
                if gap(u)<gap(v):hi=v
                else:lo=u
            t=(hi+lo)/2
            key='GAPiston'+p
            piston=pose(key,pistons[key],t+phase)
            valve=mechanism(tag,base,t+phase)[4]
            row=dict(cylinder=num,near_deg=(t+phase)%720,plane_gap_mm=gap(t),
                     piston_gap_mm=valve.distToShape(piston)[0],piston_mm3=volume(piston,valve))
            report[tag]=row
            for label,time in [('rest',0),('opening',op),('peak',peak),('closing',cl)]:
                arm,screw,nut,rod,valve,cap=mechanism(tag,base,time+phase)
                def test(u,v):
                    d=u.distToShape(v)[0]
                    return [round(d,7),volume(u,v) if d<1e-5 else 0]
                row[label]=dict(contact=test(screw,valve),cup=test(rod,arm),tube=test(rod,base['GASlopeTube'+tag]),
                    retainer=test(cap,arm),guide=test(cap,base['GASlopePortGuide'+tag]))
            print(tag,round(row['piston_gap_mm'],4),row['peak'],flush=True)
    (dest/report_name).write_text(json.dumps(report,indent=2)+'\n')
if __name__=='__main__':inspect()
