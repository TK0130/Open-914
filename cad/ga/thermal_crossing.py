"""Additional solid checks when the loose inner ring passes the exhaust port."""
from thermal_fit import *
def inspect():
    base=get('InclinedTubes')
    joint=get('PortJoints')
    out={}
    for h,s in [('R',1),('L',-1)]:
        for code,x,p,n in tracks(bank_x):
            tag=code+h
            pivot=datum+V(s*(bank_x+p.x),s*p.y,p.z)
            seal=base['GASlopeSealInner'+tag]
            a,b=trial(tag,{},{},True)[64::8]
            start=moved(spun(seal,X,a['deg'],pivot),V(*a['shift']))
            travel=V(*b['shift'])-V(*a['shift'])
            k='GAThermSeal'+('A' if (code[-1]=='A')==(s>0) else 'B')+h
            ref=joint[k]
            rows=[]
            for dy in range(-16,17,2):
                u=(s*(242+dy)-start.CenterOfMass.y)/travel.y
                assert 0<u<1
                q=moved(start,u*travel)
                d=q.distToShape(ref)[0]
                rows.append(dict(mm=a['mm']+u*(b['mm']-a['mm']),dy=dy,seal=k,distance_mm=d,
                                 overlap_mm3=volume(q,ref) if d<1.e-5 else 0))
            print(tag,min(r['distance_mm'] for r in rows),max(r['overlap_mm3'] for r in rows),flush=True)
            out[tag]=rows
    (dest/'thermal-crossing.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':inspect()
