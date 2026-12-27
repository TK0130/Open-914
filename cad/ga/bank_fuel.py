"""Retain the registered steel supply pipe, regulator and return. Re-form the four connecting hoses."""
from bank_core import *
from front_systems import path,run
from fuel_loop import hose,length_fit,center,reg,lengths,delivery,returning
group='GA bank fuel'
def generate():
    left,right=[center(s)+shift(s)*X for s in (-1,1)]
    def cross(w):
        u=left-78*X+26*Y
        v=right-78*X-26*Y
        return [u,u+56*Y,V(u.x,-182,465),V(1500-w,-155,463),
                V(1500-w,164,463),V(v.x,190,464),v-48*Y,v]
    hose('Bridge','34 inch crossover',length_fit(cross,22,863.6,155,214),22,86*Z,delivery,863.6)
    a=V(1550,382,387)
    v=right+78*X+22*Z
    def feed(z):return [a,a-29*Y,V(v.x,v.y,z),v]
    hose('Delivery','210 mm supply to right rail',length_fit(feed,16,210,503,520),16,56*Z,
         delivery,210,'P153-31',(3.5,4.53))
    start=left+78*X+22*Z
    end=reg-15.7*X-29*Y
    hose('ToReg','Left rail to regulator',[start,V(start.x,start.y,reg.z),end-48*Y,end],17,65*Z,returning)
    a=left+12*Z
    def cold(x):return [a,a+31*Z,V(x,-275,472),V(x,-92,437),V(1674,-73,425),V(1674,-31,425)]
    hose('Start','17 inch cold start feed',length_fit(cold,17,431.8,1680,1702),17,97*Z,delivery,431.8)
    for k in list(parts):
        q,(name,row,col,d,_)=parts.pop(k)
        add('GAPath'+k,name,row,q,col,V(*d),group)
    # Keep the 24 in manifold pressure signal clear of the RH rail outlet.
    def signal(w):
        return [V(1496,40,480),V(1496,40,530),V(-w,206,493),V(1718,337,450),
                V(1700,468,434),V(1744,468,434)]
    pts=length_fit(signal,24,609.6,-1550,-1480)
    q=run(pts,24,3.5,6)
    for p,v in [(pts[0],pts[1]),(pts[-1],pts[-2])]:
        e=(v-p).normalize()
        q=q.cut(Part.makeCylinder(4.03,12,p-e,e)).removeSplitter()
    add('GAPathSignal','12 Manifold pressure signal','P117-04',q,'#303438',104*Z,'GA bank signal')
    lengths['Signal']=round(path(pts,24).Length,4)
if __name__=='__main__':
    generate()
    save_study('BankFuel',.038,check_fit)
    (dest/'bank-fuel-lengths.json').write_text(json.dumps(lengths,indent=2)+'\n')
