"""Trial the J8.2 lock washer in the fastener orders printed on PET 305 and 306."""
from build import App,here,register,read,save,X,Y,v,sqrt,teeth_shape

def check():
    data=register()
    def copy(n):
        item=data['PET'+n]
        doc=App.openDocument(str(here/(item['group']+'.FCStd')))
        shape=doc.getObject('PET'+n).Shape.copy()
        App.closeDocument(doc.Name)
        return shape,item['dimensions']
    bolt,b=copy('N0103404')
    locked,s=copy('90011402101')
    plate,w=copy('90015100802')
    bb=bolt.optimalBoundingBox(False)
    bearing=v(bb.Center.x,bb.YMax-b['length'],bb.Center.z)
    def station(shape,z):
        q=shape.copy()
        q.translate(-q.optimalBoundingBox(False).Center)
        q.rotate(v(),X,-90)
        q.translate(bearing+z*Y)
        return q
    def volume(a,b):
        overlap=a.common(b)
        assert overlap.isValid()
        return round(sum(c.Volume for c in overlap.Solids),8)
    radial=(s['bore']-b['diameter'])/2
    r=b['rootRadius']
    rise=r-sqrt(r*r-(r-radial)**2)
    reference=read(here/'washer-check.json')['90015100802']['N0103404']
    out=dict(radial=round(radial,6),fillet=r,clearanceLift=round(rise,7),
             wideOnly=reference['flushMm3'],trials={})
    for tag,factor in [('free',1),('half',.5),('flat',0)]:
        # Reduce the finger rise only. No attempt to calculate preload.
        piece=locked if factor==1 else teeth_shape(dict(s,tipRise=s['tipRise']*factor))[0]
        h=s['thickness']+factor*s['tipRise']
        first=station(piece,h/2)
        second=station(plate,h+w['height']/2)
        cut=volume(first,bolt)
        assert cut>0 and not volume(second,bolt) and not volume(first,second)
        # Verify the displaced wide washer remains clear while the 8.2
        # inner tips of the lock washer touch the unrelieved head radius.
        first.translate((rise-.02)*Y)
        assert first.common(bolt).Solids
        first.translate(.04*Y)
        assert not first.common(bolt).Solids
        out['trials'][tag]=dict(stack=h+w['height'],lockBolt=cut,wideBolt=0,lockWide=0)
        print(tag,cut,rise,flush=True)
    save(here/'bumper-washers.json',out)

if __name__=='__main__':check()
