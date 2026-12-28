"""Double-ended engine studs, including reduced service replacements."""
from body_tools import X,Z,v,Part,cyl
from machine import check_profile
from machine import metric_thread
def stud_shape(s):
    lower,upper,L=s['tap'],s['nutEnd'],s['length']
    a,b=lower['length'],L-upper['length']
    assert b-a>1
    first=metric_thread(lower)
    second=metric_thread(upper)
    second.rotate(v(),X,180)
    second.translate(L*Z)
    r0,r1=[i['diameter']/2 for i in (lower,upper)]
    if r0==r1:
        neck=cyl(0,0,a,r1,b-a)
    else:
        # Shoulder set behind the last thread. Simple 45 degree reduction.
        h=.24
        neck=cyl(0,0,a,r0,h)
        neck=neck.fuse(Part.makeCone(r0,r1,r0-r1,(a+h)*Z))
        neck=neck.fuse(cyl(0,0,a+h+r0-r1,r1,b-a-h-r0+r1))
    q=first.fuse(neck).fuse(second)
    q.rotate(v(),X,90)
    q.check(True)
    assert len(q.Solids)==1 and q.isValid()
    left,right=lower['diameter'],upper['diameter']
    mark='M%d'%left if left==right else 'M%d to M%d'%(left,right)
    return q,f'{mark} stud, {L} overall, ends {a} and {L-b} estimated','#a3a8a9'

def check_stud(q,s):
    n=check_profile(q,s['tap'])
    other=q.copy()
    other.rotate(q.optimalBoundingBox(False).Center,X,180)
    return n+check_profile(other,s['nutEnd'])
