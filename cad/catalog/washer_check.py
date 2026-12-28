"""Independent coaxial washer trials with hardware on the same PET plates."""
from build import App,here,register,v,X,Y,save,sqrt

pairs={'90015100802':['N0103404'],'90015102702':['N0102644'],'90015102703':['N0102644'],
       '90015102801':['90014300702','90014302902'],'90015102802':['90014300702','90014302902'],
       'N0116631':['N0139567']}

def check():
    data=register()
    docs={title:App.openDocument(str(here/(title+'.FCStd'))) for title in ('WideWashers','PanelScrews','HexBolts')}
    def part(n):
        item=data['PET'+n]
        return docs[item['group']].getObject('PET'+n).Shape.copy(),item['dimensions']
    results={}
    for number,fasteners in pairs.items():
        trials={}
        for fastener in fasteners:
            washer,s=part(number)
            screw,b=part(fastener)
            center=washer.optimalBoundingBox(False).Center
            washer.translate(-center)
            washer.rotate(v(),X,-90)
            box=screw.optimalBoundingBox(False)
            washer.translate(v(box.Center.x,box.YMax-b['length']+s['height']/2,box.Center.z))
            g=(s['bore']-b.get('major',b.get('diameter')))/2
            assert g>0
            r=b.get('rootRadius',0.)
            lift=r-sqrt(r*r-(r-g)**2) if r>g else 0.
            common=washer.common(screw)
            volume=common.Volume if common.Solids else 0.
            assert (volume>1e-6)==(lift>0),(number,fastener,volume,lift)
            if lift:
                # Prove contact is at the fillet by bracketing lift-off.
                washer.translate((lift-.002)*Y)
                assert washer.common(screw).Solids
                washer.translate(.004*Y)
                assert not washer.common(screw).Solids
            else:
                # Compare the thread in the bore away from the head runout.
                washer.translate(1.35*b['pitch']*Y)
                assert not washer.common(screw).Solids
                washer.translate((g+.025)*X)
                # The strip can be thinner than one pitch. Rotate through
                # quadrants by moving the washer axis around the helix.
                for direction in [v(0,0,1),-X,v(0,0,-1)]:
                    if washer.common(screw).Solids:break
                    now=washer.optimalBoundingBox(False).Center
                    washer.translate(v(box.Center.x,now.y,box.Center.z)+(g+.025)*direction-now)
                assert washer.common(screw).Solids
            trials[fastener]=dict(radial=round(g,6),flushMm3=round(volume,8),axialLift=round(lift,7))
            print(number,fastener,trials[fastener],flush=True)
        results[number]=trials
    for doc in docs.values():App.closeDocument(doc.Name)
    save(here/'washer-check.json',results)

if __name__=='__main__':check()
