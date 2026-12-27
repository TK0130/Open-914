"""GA study. Use the pilot axis as the shared datum with the 914 gearbox."""
from pathlib import Path
import sys
dest=Path(__file__).resolve().parent
sys.path.insert(0,str(dest.parent/'drive'))
from layout import *
dest=Path(__file__).resolve().parent
stage=build/'ga'
stage.mkdir(exist_ok=True)
datum=V(1558,0,216)
pitch=124.
throw=35.5
rod=131.
pin_height=35.2
deck=203.1
base=110.
alloy='#b0aea3'
mag='#99988c'
oxide='#494748'
brass='#c49a5d'
stations=[(-82,1,'RF'),(-42,-1,'LF'),(42,1,'RA'),(82,-1,'LA')]
def stud_grid(half_pitch):
    return [(x+dx,z) for x in (-half_pitch,half_pitch) for dx in (-48,48) for z in (-39,39)]
studs=stud_grid(62)
def put(key,label,row,q,c,d,group):
    add('GA'+key,label,row,moved(q,datum),c,d,group)
def bank(key,label,row,q,c,d,group,bank_x=-20):
    for s,side in [(1,'R'),(-1,'L')]:
        a=moved(q,bank_x*X)
        put(key+side,label+' '+side,row,a if s>0 else spun(a,Z,180),c,V(s*d.x,s*d.y,d.z),group)
def along(q):
    return spun(q,X,-90)
def bore(x,y,z,r,l):
    return cyl(x,y,z,r,l,Y)
def turn(points,r=0):
    return axis_x(lathe(points,r),0,0,0)
def halves(q,axis):
    for s in (1,-1):
        yield q.common(box(-300,.01 if s>0 else -400,-300,600,399.99,600)) if axis==Y else q.common(box(-300,-300,.01 if s>0 else -400,600,600,399.99))
def radial_holes(r,h,z,d,n,a=0):
    return orbit(cyl(r,0,z,h,d),[a+j*360/n for j in range(n)])
