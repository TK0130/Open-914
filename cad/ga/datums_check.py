"""Cross-check the saved registered components against both mounting ends,
the retained powertrain and finally the unmodified vehicle.
"""
from datums import *
def overlap(a,b):
    boxes={k:q.BoundBox for k,q in b.items()}
    n=0;hits={}
    for k,q in a.items():
        bb=q.optimalBoundingBox(False)
        for j,t in b.items():
            if not bb.intersect(boxes[j]) or not bb.intersect(t.optimalBoundingBox(False)):continue
            n+=1
            c=q.common(t)
            vol=sum(abs(s.Volume) for s in c.Solids)
            if vol>.001:
                hits[k+' '+j]=round(vol,5)
                print(k,j,round(vol,5),flush=True)
    return dict(candidates=n,overlap_mm3=hits)
def plane(q,y,z):
    return q.common(line(V(950,y,z),V(1620,y,z))).BoundBox
def compare(reg,motor):
    d={}
    for sign,s in [(-1,'L'),(1,'R')]:
        case=reg['RegCase'+s]
        plate=reg['RegBracket'+s]
        def bores(q,r):
            return sorted({(round(f.Surface.Center.y,3),round(f.Surface.Center.z,3))
                       for f in q.Faces if isinstance(f.Surface,Part.Cylinder)
                       and abs(f.Surface.Axis.x)>.999 and abs(f.Surface.Radius-r)<.0001
                       and abs(f.Surface.Center.y-sign*60)<1})
        target=bores(case,4.05)
        assert target==bores(plate,4.4) and len(target)==2,target
        samples=[]
        for y,z in target:
            a=plane(case,y-sign*6,z).XMin
            b=plane(plate,y-sign*6,z).XMax
            samples.append(dict(case=round(a,4),plate=round(b,4),residual=round(b-a,4)))
        def mid(k):return round(motor[k+s].optimalBoundingBox(False).Center.x,4)
        d[s]=dict(samples=samples,bores=target,cv=mid('CVStarIn'),output=mid('DriveFlange'),
          through_pin=round(reg['RegPin'+s].optimalBoundingBox(False).Center.x,4),
          bracket_to_case=round(case.distToShape(plate)[0],5),
          plate_to_scroll=round(plate.distToShape(motor['GAAirOutlet'])[0],5),
          pocket_to_rail=round(reg['RegSeat'+s].distToShape(reg['RegRail'+s])[0],5))
    return d
if __name__=='__main__':
    reg=read_set(dest/'Datums.FCStd')
    drive=read_set(dest.parent/'drive/Drivetrain.FCStd')
    del drive['TailCase']
    ga=read_set(dest/'GA20.FCStd')
    for s in 'LR':del ga['GACase'+s]
    air=read_set(dest/'Cooling.FCStd')
    rear=read_set(dest/'Transmission.FCStd')
    power={**drive,**ga,**air,**rear}
    report=dict(axes=compare(reg,power),filter_gap=round(reg['RegBar'].distToShape(ga['GAFilterCan'])[0],4))
    print(report,flush=True)
    report['motor']=overlap(reg,power)
    report['fan']=[]
    for point in json.loads((dest/'cooling-space.json').read_text())['sections']:
        k='RegUpper' if point['wall']=='R01' else 'RegWall'
        x=plane(reg[k],point['y'],point['z']).XMax
        report['fan'].append(dict(y=point['y'],z=point['z'],wall_x=round(x,3),
                                gap=round(point['forward_x']-x,3)))
    print(report['fan'],flush=True)
    (stage/'reg-progress.json').write_text(json.dumps(report,indent=2))
    master=dest.parent/'master'
    doc=App.openDocument(str(master/'Open914.FCStd'))
    rows=json.loads((master/'parts.json').read_text())
    replaced=['C05','R01','R06L','R06R','R09L','R09R','GACaseL','GACaseR','TailCase']
    retained={r['key']:doc.getObject(r['native']).Shape for r in rows if r['base']
             and r['key'] not in replaced and r['key'] not in power}
    report['replaced']=replaced
    report['retained']=len(retained)
    report['chassis']=overlap(reg,retained)
    report['air_to_body']=overlap(air,retained)
    report['rear_floor']=overlap(rear,{k:retained[k] for k in ('R02','R05')})
    (dest/'datums-space.json').write_text(json.dumps(report,indent=2)+'\n')
    print('retained',len(retained),flush=True)
    App.closeDocument(doc.Name)
