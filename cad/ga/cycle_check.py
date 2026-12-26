"""Move the registered BReps through selected poses. Verify contact and clearance."""
from bank_service import *
from valves import spring
import cycle as cy
import re

def inputs():
    items=read_set(dest/'BankService.FCStd')
    keep=re.compile(r'^GA(OffsetCrank|TimingPinion|Cam(Gear|Fast|Bearing)|Rod|Bush|Shell|Piston|Pin|Ring|Main|Path(Push|Lever)|Tappet|Adjust|Locknut|Rocker|BearingBlock|SideWasher|Spread|Valve|Guide|Insert|Spring|Lock[12]|Retainer)')
    model={k:q for k,q in items.items() if keep.match(k)}
    model.update(read_set(dest/'CycleCam.FCStd'))
    return model,items

def pose(k,q,t):
    def rotate(a,y,z):return spun(q,X,a,datum+V(0,y,z))
    if k in ('GAOffsetCrank','GATimingPinion'):return rotate(t+180,0,0)
    if k.startswith(('GACycleCam','GACamGear','GACamFast')):return rotate(-t/2,0,-98)
    if k.startswith(('GAPiston','GAPin','GARing','GARod','GABush','GAShell')):
        s=1 if k[-2]=='R' else -1
        ph=1 if k[-1]=='F' else -1
        a=math.radians(t+180)
        y=ph*s*35.5
        if k.startswith(('GARod','GABush','GAShell')):
            return moved(rotate(-math.degrees(math.asin(ph*35.5*sin(a)/131)),y,0),
                         V(0,y*(cos(a)-1),y*sin(a)))
        return moved(q,Y*s*(cy.crown(t+(180 if ph==1 else 0))-(131+35.2+ph*35.5)))
    tag=k[-3:]
    if tag[1:] not in cy.order or tag[0] not in 'IE':return q
    s=1 if tag[-1]=='R' else -1
    h,a,b,l=cy.lift(tag,t)
    if k.startswith('GATappet'):return moved(q,s*h*Y)
    if k.startswith('GAPathPush'):return moved(rotate(s*math.degrees(b),s*50,-98),s*h*Y)
    if k.startswith(('GAPathLever','GAAdjust','GALocknut')):return rotate(s*math.degrees(a),s*318,-29)
    if k.startswith(('GAValve','GARetainer','GALock1','GALock2')):return moved(q,-s*l*Y)
    if k.startswith('GASpring') and l>1e-6:
        x=1558+s*(25+(40 if tag[0]=='I' else 84)*(-1 if tag[1]=='A' else 1))
        # Preserve the handed installation and end-turn clocking from bank().
        coil=along(spring(39.6-l))
        return moved(coil if s>0 else spun(coil,Z,180),V(x,0,219))
    return q

def validate(model,items,report_file='cycle-check.json'):
    events=data(dest/'cycle-events.json')
    report={}
    for station,(p,phase,num) in cy.order.items():
        for k in 'IE':
            tag=k+station
            e=events[tag[:2]]
            def at(name,t,tail=tag):
                key='GA'+name+tail
                return pose(key,model[key],t+phase)
            near=e['closest_deg']
            peak=e['peak_deg']
            head=at('Valve',near)
            piston=at('Piston',near,p)
            def gap(x,y):return round(x.distToShape(y)[0],6)
            r=dict(cylinder=num,piston=p,closest_crank_deg=round((near+phase)%720,6),
                piston_valve_mm=gap(piston,head),cold_lash_mm=gap(at('Valve',0),at('Adjust',0)),
                retainer_guide_mm=gap(at('Retainer',peak),model['GAGuide'+tag]),
                tube_rod_mm=gap(at('PathPush',peak),items['GAPathTube'+tag]),
                rocker_spring_mm=gap(at('PathLever',peak),at('Spring',peak)))
            print(tag,r,flush=True)
            for label,t in [('opening',e['check_deg'][0]),('maximum',peak),('closing',e['check_deg'][1])]:
                adjust=at('Adjust',t)
                val=at('Valve',t)
                push=at('PathPush',t)
                lever=at('PathLever',t)
                tappet=at('Tappet',t)
                cam=at('CycleCam',t,'')
                r[label]=dict(adjuster_mm=gap(adjust,val),adjuster_overlap_mm3=round(volume(adjust,val),6),
                    tappet_ball_mm=gap(push,tappet),cup_ball_mm=gap(push,lever),
                    cam_face_mm=gap(cam,tappet),cam_overlap_mm3=round(volume(cam,tappet),6))
                print(tag,label,r[label],flush=True)
            report[tag]=r
    (dest/report_file).write_text(json.dumps(report,indent=2)+'\n')

if __name__=='__main__':
    model,items=inputs()
    print(len(model),flush=True)
    if 'snapshot' in sys.argv:
        out={k:pose(k,q,360) for k,q in model.items()}
        save('ValveCycle',out,sources+['cyclecam'],'ga-valve-motion')
        (dest/'cycle-keys.json').write_text(json.dumps(sorted(out),indent=2)+'\n')
    else:validate(model,items)
