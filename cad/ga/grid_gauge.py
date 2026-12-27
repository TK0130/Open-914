"""Check the relaxed ring gauge through the revised bare head and across studs."""
from port_fit import *
def examine():
    heads=read_set(dest/'GridHeads.FCStd')
    studs=read_set(dest/'HeadFix.FCStd')
    out={}
    for h,s in [('R',1),('L',-1)]:
        head=heads['GAGridHead'+h]
        group=Part.makeCompound([q for k,q in studs.items() if k.startswith('GAGridStud') and k.endswith(h)])
        for code,x,p,n in ways(bank_x):
            gauge=local(tunnel(p,n,221,280,15.51),s)
            a=gauge.distToShape(head)[0]
            b=gauge.distToShape(group)[0]
            out[code+h]=dict(casting_mm=a,studs_mm=b)
            print(code+h,a,b,flush=True)
    (dest/'grid-gauge.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':examine()
