"""Carry the asymmetric rocker box land into the earlier head casting."""
from bank_heads import *
from pressed_box import rim,pad

def transition():
    def shoulder(y,inner):
        x,z,r=(129,52.5,27) if inner else (136,59.5,32)
        return outline([V(x*i,y,-9+z*j) for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]],r)
    def form(inner):
        d=8 if inner else 0
        wires=[shoulder(268 if inner else 260,inner),shoulder(286,inner),
               rim(300,d),rim(313 if inner else 308,d)]
        return Part.makeLoft(wires,True,True)
    return form(False),form(True)

if __name__=='__main__':
    heads(bank_x,half_pitch,transition)
    for k in list(parts):
        if not k.startswith('GAHead'):parts.pop(k)
    for s,h in [(-1,'L'),(1,'R')]:
        q,(title,row,col,d,g)=parts.pop('GAHead'+h)
        add('GAFormHead'+h,'Three-stud head with continuous gasket land '+h,
            row,drill(q,s),col,V(*d),'GA rocker box heads')
    save_study('RimHeads',.046,check_fit)
