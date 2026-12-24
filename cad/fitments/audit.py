"""Static common volume checks. Never infer fit or swept clearance from these."""
from common914 import *
def compare(q,p,k,b):
    if not q.BoundBox.intersect(p.BoundBox):return
    s=q.common(p)
    v=round(abs(s.Volume),6)
    b[k]=v
    if v>.01:print('HIT',k,v,s.optimalBoundingBox(False),flush=True)
def wheel_test():
    b={};parts={k:get(k) for k in ['Rubber','Sport','Cap']}
    parts.update({'Lug'+str(i):polar(at(get('Lug'),65),i*90) for i in range(4)})
    for i,(k,q) in enumerate(parts.items()):
        for key,p in list(parts.items())[:i]:compare(q,p,k+' '+key,b)
    for name,face in [('FrontDisc',74),('RearDisc',72.5)]:
        d=at(read_doc(folder.parent/'discs'/(name+'.FCStd'))[name],z=40-face)
        for k,q in parts.items():compare(q,d,k+' '+name,b)
    return b
def lights():
    b={}
    src=read_doc(folder.parent/'fenders/FrontSet.FCStd')
    for hand in 'LR':
        for name in ['L14','L16','E01']:
            compare(get('L15'+hand),src[name+hand],'L15'+hand+' '+name+hand,b)
    return b
def car():
    b={}
    from road import tire
    body=read_doc(folder.parent/'review/chassis/Vehicle/Vehicle.FCStd')
    body.update(read_doc(folder.parent/'fenders/FrontSet.FCStd'))
    body.update(read_doc(folder.parent/'rear/RearSet.FCStd'))
    if name=='vehicle':
        # Check against the exact parts in the new master. Avoid including
        # the wheel set itself and the separate study objects.
        master=read_doc(folder.parent/'master/Open914.FCStd')
        body={k:master[k] for k in body}
    for axle,x,track,face,disc in [('F',-510,1343,74,'FrontDisc'),('R',1940,1383,72.5,'RearDisc')]:
        q=at(read_doc(folder.parent/'discs'/(disc+'.FCStd'))[disc],z=40-face)
        for k,p in [('Tire',tire(True)),('Rim',get('Sport')),('Rotor',q)]:
            if name=='vehicle':
                p=master[{'Tire':'Rubber'+axle+'R','Rim':'Sport'+axle+'R','Rotor':disc+'R'}[k]]
            else:
                p=at(spun(p,X,-90),x,track*.5,150)
            bb=p.optimalBoundingBox(False)
            for key,s in body.items():
                if name=='vehicle' and (axle!='R' or key not in ('B11R','R06R','R08R','R12R','R13R','R14R','U15R') or k=='Rotor'):continue
                if not bb.intersect(s.optimalBoundingBox(False)):continue
                print(axle,k,key,flush=True)
                compare(p,s,axle+k+' '+key,b)
    return b
if __name__=='__main__':
    name=sys.argv[1]
    b={'wheel':wheel_test,'lights':lights,'vehicle':car,'installed':car}[name]()
    print('Comparisons',len(b),flush=True)
    (folder/(name+'-checks.json')).write_text(json.dumps(b,indent=2)+'\n')
