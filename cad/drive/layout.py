"""Local Z is the outboard axle station. All lengths are in mm."""
from pathlib import Path
import sys
dest=Path(__file__).resolve().parent
sys.path.insert(0,str(dest.parent/'cabin'))
from core import *
stage=build/'drive'
stage.mkdir(exist_ok=True)
station=V(1940,0,150)
inner=118.5
span=515
outer=inner+span
gun='#444b50'
iron='#666b6c'
turned='#a2a9aa'
cast='#928e83'
bright='#c3caca'
gold='#b9a16c'
rubber='#25282c'
fiber='#a56947'
def ring(ro,ri,z,h):
    return cyl(0,0,z,ro,h).cut(cyl(0,0,z-1,ri,h+2))
def radial(q,a):
    return spun(q,Z,a)
def point(a,r):
    return V(r*cos(a*pi/180),r*sin(a*pi/180),0)
def orbit(q,angles):
    return [radial(q,a) for a in angles]
def joined(q,tools):
    return q.fuse(tuple(tools)).removeSplitter()
def teeth(n,root,tip,z,h,slack=0):
    # Straight sided section. Slack offsets both radii of the female piece.
    pts=[point(360*(i+f)/n,r+slack)+z*Z for i in range(n)
         for f,r in [(-.36,root),(-.18,tip),(.18,tip),(.36,root)]]
    return profile(pts,0,Z*h)
def wheelpart(k,label,row,q,color,d,group):
    for s,side in [(-1,'L'),(1,'R')]:
        shape=moved(spun(q,X,-90*s),station)
        add(k+side,label+' '+side,row,shape,color,V(d.x,s*d.z,-s*d.y),group)
def drivetrain(k,label,row,q,color,d,group='Transaxle'):
    add(k,label,row,moved(q,station),color,d,group)
bolts=[60,120,240,300]
pins=[0,180]
def flange(q):
    # Both flange faces are at Z -0.5 in joint-local coordinates.
    q=trim(q,orbit(cyl(39,0,-16,4.08,18),bolts)+orbit(cyl(39,0,-11.5,5.06,13),pins))
    return q
