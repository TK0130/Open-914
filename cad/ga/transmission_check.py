"""Reopen native solids. Check both end positions and sample the fork contact.
Keep the body hangers fixed at the location implied by the unshifted gearbox.
"""
from common import *
master=dest.parent/'master'
rear=App.openDocument(str(dest/'Transmission.FCStd'))
mounts={o.Name:o.Shape for o in rear.Objects}
fork=mounts.pop('ForkCover')
fit=json.loads((dest/'carrier-space.json').read_text())
dx=fit['trial_shift_x']
report={'shift_x':dx,'right_washer':[],'axes':{}}
def axis(q,r):
    centres={(round(f.Surface.Center.x,4),round(f.Surface.Center.y,4)) for f in q.Faces
             if isinstance(f.Surface,Part.Cylinder) and abs(f.Surface.Axis.z)>.999
             and abs(f.Surface.Radius-r)<.001}
    return sorted(centres)
for side in 'LR':
    x,y=axis(mounts['HangBolt'+side],6)[0]
    assert (x,y) in axis(fork,6.8)
    screws=axis(mounts['HangSaddle'+side],4.5)
    assert screws==axis(mounts['HangShell'+side],4.45)
    report['axes'][side]=dict(through=[x,y],flange=screws)
# A zero interference volume is insufficient. Check the actual horizontal
# contact patch under the casting at several offsets through disengagement.
washer=mounts['HangWasherR']
flat=max(washer.Faces,key=lambda f:f.CenterOfMass.z)
for shift in [0,5,10,15,20,25,30,35,40,45,dx]:
    casting=moved(fork,shift*X)
    area=sum(f.Area for f in casting.common(flat).Faces)
    gap=casting.distToShape(washer)[0]
    report['right_washer'].append(dict(shift=shift,contact_mm2=round(area,3),gap_mm=round(gap,3)))
print(report,flush=True)
car=App.openDocument(str(master/'Open914.FCStd'))
fixed={};moving={}
for r in json.loads((master/'parts.json').read_text()):
    if not r['base'] or r['key']=='TailCase':continue
    k=r['key']
    q=car.getObject(r['native']).Shape
    (moving if k.startswith('GA') or r['group'] in ('Transaxle','Gearbox outputs','Clutch') else fixed)[k]=q
report['replaced']='TailCase'
report['retained']=len(fixed)+len(moving)
for side in 'LR':
    flange=moving['DriveFlange'+side].optimalBoundingBox(False).Center
    axle=fixed['CVStarIn'+side].optimalBoundingBox(False).Center
    report['axes'][side].update(output_x=round(flange.x,3),cv_x=round(axle.x,3),shifted_x=round(flange.x+dx,3))
def compare(a,b,tag):
    hits={};n=0
    boxes={k:q.BoundBox for k,q in b.items()}
    for k,q in a.items():
        bb=q.optimalBoundingBox(False)
        for j,t in b.items():
            if not bb.intersect(boxes[j]) or not bb.intersect(t.optimalBoundingBox(False)):continue
            n+=1
            v=sum(abs(s.Volume) for s in q.common(t).Solids)
            if v>.001:hits[k+' '+j]=round(v,5)
    report[tag]=dict(candidates=n,overlap_mm3=hits)
    print(tag,n,hits,flush=True)
compare(mounts,fixed,'body')
compare({'ForkCover':fork},moving,'gearbox')
for delta,name in [(0,'current'),(dx,'aft')]:
    compare({'ForkCover':moved(fork,delta*X)},fixed,name+'_fork')
    compare(mounts,{k:moved(q,delta*X) for k,q in dict(moving,ForkCover=fork).items()},name+'_mounts')
    # A second counterfactual moves the body supports too, checking whether
    # the same upper flanges can still land on the trunk pressing.
    beam=moved(mounts['HangChannel'],delta*X)
    floor=fixed['R02']
    print('floor',name,flush=True)
    flange_faces=[f for f in beam.Faces if f.BoundBox.ZLength<.0001 and abs(f.CenterOfMass.z-434.8)<.001]
    assert len(flange_faces)==2
    report[name+'_land_mm2']=round(sum(face.Area for f in flange_faces for face in floor.common(f).Faces),3)
    report[name+'_floor_mm3']=round(sum(abs(s.Volume) for s in beam.common(floor).Solids),5)
(dest/'transmission-space.json').write_text(json.dumps(report,indent=2)+'\n')
for d in [car,rear]:App.closeDocument(d.Name)
