"""Inspection cut through a front exhaust joint and planar overlap of the four copper seats."""
from thermal_ports import *
from math import pi

def surface(q,z):
    return Part.makeCompound([f for f in q.Faces if f.BoundBox.ZLength<.00001 and abs(f.CenterOfMass.z-z)<.00001])

def inspect():
    new=get('PortJoints')
    report={}
    for h,s in [('R',1),('L',-1)]:
        head=surface(new['GAThermHead'+h],120)
        for t,x in zip('AB',centers(s)):
            tag=t+h
            ring=surface(new['GAThermSeal'+tag],120)
            pipe=moved(surface(new['GAThermPipe'+tag],118),2*Z)
            land=ring.common(head)
            supported=land.common(pipe)
            # A closed centered ellipse must have its entire length on both
            # bearing faces. This is only a geometric support test.
            routes=[]
            for i in range(1,10):
                r=15.65+.23*i
                loop=ellipse(x,242*s,120,r,r+3)
                supported_length=loop.common(supported).Length
                routes.append([r,loop.Length,supported_length])
            row=dict(ring_mm2=ring.Area,land_mm2=land.Area,pipe_mm2=ring.common(pipe).Area,
                     backed_mm2=supported.Area,tracks_mm=routes)
            print(tag,row['backed_mm2'],[round(b-c,2) for a,b,c in routes],flush=True)
            report[tag]=row
    (dest/'thermal-seats.json').write_text(json.dumps(report,indent=2)+'\n')
    x=centers(1)[0]
    window=box(x,199,67,25,86,82)
    for k,label,color,row,d in [('HeadR','Head socket',alloy,'P089-46',44),
                               ('SealAR','Copper seal',collar,'P168-08',14),
                               ('PipeAR','Primary neck',tube_color,'P167-30',-16),
                               ('EarAR','Stud sleeves',iron,'P167-30',-50)]:
        part=new['GATherm'+k].common(window)
        print(k,len(part.Solids),[round(q.Volume,2) for q in part.Solids],flush=True)
        assert len(part.Solids)==1
        add('GAPortCut'+k,label+' section',row,part.Solids[0],color,d*Z,'GA exhaust sections')
    save_study('PortSection',.018,check_fit)
if __name__=='__main__':inspect()
