"""Paired radial gauges in the constant-pitch region of three screw and nut sets."""
from build import App,Part,here,register,save,pi,sqrt,sin,cos,X,Y,Z,v

def check():
    data=register()
    screws=App.openDocument(str(here/'MachineScrews.FCStd'))
    nuts=App.openDocument(str(here/'HexNuts.FCStd'))
    results={}
    for sk,nk in [('PETN0106971','PETN0110046'),('PETN0107042','PET90007602702'),
                  ('PETN0107108','PET9000760100B')]:
        s,n=[data[k]['dimensions'] for k in (sk,nk)]
        p=s['pitch']
        H=sqrt(3)*p/2
        assert n['diameter']==s['diameter'] and n['pitch']==p
        q=screws.getObject(sk).Shape
        b=nuts.getObject(nk).Shape
        qb,bb=[i.optimalBoundingBox(False) for i in (q,b)]
        qs=v(qb.Center.x,qb.YMax,qb.Center.z)
        bs=v(bb.Center.x,bb.Center.y,bb.ZMin)
        gauge=.003
        gaps=[]
        clashes=0
        # Screw rotated 11 degrees relative to its tray orientation to
        # match the starting phase in nut_shape. Both axes advance by P.
        for j in range(8):
            t=(j+.23)/8
            a=2*pi*t
            u=X*cos(a)+Z*sin(a)
            a+=11*pi/180
            w=X*cos(a)+Y*sin(a)
            def screw(x,r):
                return q.isInside(qs+u*r-Y*((3.79+t+x)*p),1e-6,False)
            def nut(x,r):
                return b.isInside(bs+w*r+Z*((1.78+t+x)*p),1e-6,False)
            for x in (-.42,-.25,-.10,0,.10,.25,.42,.5):
                drop=min(5*H/8,max(0,sqrt(3)*p*(abs(x)-1/16)))
                inner=n['diameter']/2-drop
                outer=s['major']/2-drop
                if abs(x)>.375:
                    rho=H/6
                    outer=s['major']/2-17*H/24+rho-sqrt(rho*rho-((.5-abs(x))*p)**2)
                assert screw(x,outer-gauge) and not screw(x,outer+gauge),(sk,j,x,outer)
                assert nut(x,inner+gauge) and not nut(x,inner-gauge),(nk,j,x,inner)
                assert inner-outer>2*gauge
                gaps.append(inner-outer)
            # Displace one member half a pitch. The screw crest then
            # occupies the same point as the nut crest on this radial line.
            radius=(n['minor']+s['major'])/4
            clashes+=int(screw(0,radius) and nut(.5,radius))
        assert clashes==8
        results[sk]=dict(nut=nk,diameter=s['diameter'],pitch=p,probe=gauge,
                         rays=len(gaps),minimumNominalRadial=round(min(gaps),6),
                         halfPitchHits=clashes)
        print(sk,results[sk],flush=True)
    for doc in (nuts,screws):App.closeDocument(doc.Name)
    save(here/'machine-check.json',results)

if __name__=='__main__':check()
