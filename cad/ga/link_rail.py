"""Sensitivity only. Move the cork and cover without remachining the head."""
from link_check import *

def inspect():
    base={**get('InclinedFit'),**get('LinkGear')}
    head=base['GASlopeHeadR']
    pivot=datum+V(0,kin.pivot_y,kin.pivot_z)
    samples={}
    for code,x,p,n in tracks(bank_x):
        tag=code+'R'
        body=Part.makeCompound([base['GALink'+stem+tag] for stem in ('Arm','Screw','Nut')])
        for i in (0,11,16):
            samples[tag+'-'+str(i)]=spun(body,X,degrees(kin.fitting(tag)[0]*i/16),pivot)
    out=[]
    for drop in (0,1,2,3):
        gasket=moved(base['GAFormCorkR'],-drop*Z)
        metal=moved(base['GAFormCoverR'],-drop*Z)
        row=dict(drop_mm=drop,**contact(gasket,head,308),checks={})
        housing=Part.makeCompound([gasket,metal])
        for k,body in samples.items():
            gap=body.distToShape(housing)[0]
            row['checks'][k]=[round(gap,6),volume(body,housing) if gap<.00001 else 0]
        out.append(row)
        print(drop,row['bearing_mm2']/row['face_mm2'],min(r[0] for r in row['checks'].values()),
              max(r[1] for r in row['checks'].values()),flush=True)
    (dest/'link-rail.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':inspect()
