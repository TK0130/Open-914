"""Use the earlier vehicle datum and surviving surfaces as blanks for rework."""
from forms import *
def originals(module):
    doc=App.openDocument(str(root/'cad'/(module+'.FCStd')))
    q={ob.Name:ob.Shape.copy() for ob in doc.Objects if ob.Name in index}
    App.closeDocument(doc.Name)
    return q
def hands(group,items,notes):
    for k,h in [(1,'R'),(-1,'L')]:
        export(group+h,[(key+h,q if k>0 else q.mirror(O,Y),V(d.x,k*d.y,d.z),c) for key,q,d,c in items],notes)
def punch_xz(w,h,r,x,y,z,d):
    return moved(spun(slab(w,h,r,0,d),X,90),V(x,y,z))
def lip_y(r,bore,depth,x,y,z,direction):
    # Rolled round seat oriented normal to the door / wing.
    return moved(spun(lathe([(bore,0),(r,0),(r,.8),(bore+2,.8),(bore+1,depth),(bore,depth)],[0,0,.32,.48,.4,0]),X,-90*direction),V(x,y,z))
