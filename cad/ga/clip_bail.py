"""Check the seated clamp and test rigid release, without assuming wire stiffness."""
from clip_set import *
def inspect():
    base=get('ClipFit')
    out={}
    for s,h in [(1,'R'),(-1,'L')]:
        clamp=base['GAClipBail'+h]
        cover=base['GARailCover'+h]
        cast=base['GARailHead'+h]
        seal=base['GARailCork'+h]
        pivot=datum+V(s*bank_x,s*282,-9)
        contacts=[]
        for side in (-1,1):
            # Check each leg and latch independently. The bail spans the entire width.
            pad=Part.makeBox(30,11,20,pivot+V(side*69-15,s*82-5,-56))
            land=cover.common(pad)
            pin=clamp.common(Part.makeBox(12,10,10,pivot+V(side*135-6,-5,-5)))
            contacts.append(dict(pin_mm=pin.distToShape(cast)[0],seat_mm=clamp.distToShape(land)[0]))
        poses=[]
        for angle in [0,1,3,8,15,25,40,60,80]:
            q=spun(clamp,X,-s*angle,pivot)
            row=dict(deg=angle,cover_mm3=volume(q,cover),seal_mm3=volume(q,seal),head_mm3=volume(q,cast))
            print(h,row,flush=True)
            poses.append(row)
        out[h]=dict(contacts=contacts,poses=poses)
    (dest/'clip-bail.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':inspect()
