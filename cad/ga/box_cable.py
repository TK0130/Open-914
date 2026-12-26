"""Keep the original union, wire length and pinch screw. Refit the pulley to the LF barrel."""
from box_fit import *
from regulator import cable_length,pitch_radius,cable_y
from hanger_check import screen

# The installed image places the roller axis just inboard of the fin edge.
# Use the opposite side of the clamp screw, 3 mm from its axis.
roller=-137.25
def route():
    a=V(55,cable_y,-133)
    b=V(roller,cable_y,-133)
    c=V(roller,cable_y,-116)
    clamp=V(-145,cable_y,124)
    d=clamp-c
    theta=math.atan2(d.z,d.x)+math.acos(pitch_radius/d.Length)
    def point(t):return c+pitch_radius*V(cos(t),0,sin(t))
    e=point(theta)
    middle=arc(b,point((1.5*pi+theta)/2),e)
    tail=cable_length-(a-b).Length-middle.Length-(clamp-e).Length
    assert tail>0
    last=clamp+tail*unit(clamp-e)
    path=Part.Wire([line(a,b),middle,line(e,last)])
    assert abs(path.Length-cable_length)<1.e-6 and abs(unit(e-c).dot(unit(last-e)))<1.e-7
    wire=path.makePipeShell([Part.Wire([Part.makeCircle(.65,a,X)])],True,False)
    return moved(wire,datum),tail
def hardware():
    car=zipfile.ZipFile(dest/'InductionDrive.FCStd')
    wire,tail=route()
    meta=data(dest/'cooling.json')
    for name in ('Wire','Wheel','Bolt','Seal'):
        k='GAStat'+name
        title,row,color,delta,g=meta[k]
        q=wire if name=='Wire' else moved(unpack(car,k),X*(roller+122))
        add('GAFormStat'+name,title+' for revised left bank',row,q,color,V(*delta),'GA cable trial')
    save_study('BoxCable',.036,check_fit)
    print('tail',tail,flush=True)
if __name__=='__main__':hardware()
