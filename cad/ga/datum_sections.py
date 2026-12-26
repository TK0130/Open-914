"""Trace the actual mounting assembly and compare independent drawing scales."""
from datums import *
doc=App.openDocument(str(dest/'MountedDrive.FCStd'))
data={}
def cut(k,y):
    q=doc.getObject(k).Shape
    loops=[]
    for w in q.slice(Y,y):
        assert w.isClosed(),k
        loops.append([[round(v.x,3),round(v.z,3)] for v in w.discretize(Deflection=.04)])
    assert loops,k
    data[k]=dict(plane=y,loops=loops,color=doc.getObject(k).DisplayColor)
for k in ['RegCaseR','RegBar','RegCaseBolt1R','RegCaseBolt2R','RegUpperR','RegLowerR','RegBracketR','RegRubberR','RegSpringR']:cut(k,60)
for k in ['RegWall','RegUpper','GAAirInlet','GAAirOutlet','GAFanWheel','GAFanPulley','GearCase','GearPlate']:cut(k,2)
cut('ForkCover',2)
data['RearCoverSection']=data.pop('ForkCover')
for k in ['HangTubeR','HangSaddleR','HangBoltR','HangWasherR','HangCupR','HangBaseR','HangNutR','HangShellR','HangRubberR','ForkCover','HangChannel']:cut(k,197)
(stage/'registration-cuts.json').write_text(json.dumps(data))
def bounds(k):return doc.getObject(k).Shape.optimalBoundingBox(False)
def mid(k):return bounds(k).Center
diff=mid('DriveFlangeR')
bell=bounds('GearCase').XMin
axis=mid('InputEnd')
pin=mid('RegPinR').x
fork=mid('HangBoltR').x
# Radial flange estimate from the early drawing, explicitly varied for sensitivity.
trace=[]
for ref in [92,94,96]:
    ratio=ref/158
    projected=335*ratio
    trace.append(dict(reference=ref,bell=round(projected,2),fork=round(544*ratio,2),
               separation=round(599*ratio*.844/.764,2),rise=round(projected*90/269,2)))
# Two independent wheelbase-scaled engine landmarks. Neither defines a
# mounting hole. Preserve the bank stagger rather than averaging it out.
def projection(u):return round(front+(u-251)*scale,2)
def cylinder(s):
    return round(sum(mid('GABarrel'+end+s).x for end in 'AB')/2,2)
result=dict(frame=dict(front_x=front,wheelbase=wheelbase,rear_x=round(diff.x,3)),
    measured=dict(bell=round(diff.x-bell,3),fork=round(fork-diff.x,3),
        separation=round(mid('HangBoltR').y-mid('HangBoltL').y,3),rise=round(axis.z-diff.z,3),
        bar_x=round(pin,3),fork_x=round(fork,3),bar_to_fork=round(fork-pin,3),
        bell_x=round(bell,3),case_x=face,wall_x=lower_x,fan_x=round(bounds('GAFanPulley').XMin,3),
        bank_x=[cylinder(s) for s in 'LR']),
    scale_check=trace,side_trace=dict(front_px=251,rear_px=907,wall=projection(671),
                fan=projection(725),port_mid=projection(804),five_pixel_shift=round(5*scale,2)))
print(result,flush=True)
(dest/'datum-chain.json').write_text(json.dumps(result,indent=2)+'\n')
App.closeDocument(doc.Name)
