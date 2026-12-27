"""Separate the lower wall from the rear face and retain the failed photo fit."""
from rail_motion import trial
from link_check import *
from rail_box import face,rail_z,center
def inspect():
    items=trial()
    out={}
    for code,x,p,n in tracks(bank_x):
        tag=code+'R'
        row=[]
        for frac in (0,.5,1):
            a=degrees(kin.fitting(tag)[0])*frac
            def rotate(stem):
                return spun(items['GALink'+stem+tag],X,a,datum+V(0,318,-64))
            arm=rotate('Arm')
            fast=Part.makeCompound([rotate('Nut'),rotate('Screw')])
            cover=items['GAFormCoverR']
            d,pair,_=arm.distToShape(cover)
            measured=dict(fraction=frac,arm_cover_mm=d,points=[list(v-datum) for v in pair[0]],
                arm_cork_mm=arm.distToShape(items['GAFormCorkR'])[0],
                adjuster_cover_mm=fast.distToShape(cover)[0],
                adjuster_depth_mm=fast.optimalBoundingBox(False).YMax-312)
            row.append(measured)
        out[code]=row
        print(code,row[-1],flush=True)
    # A common strip on both sides of the undistorted cork, excluding radiused edges.
    strip=face(308,.15,4).cut(face(307,7.4,6))
    strip=moved(strip,datum+bank_x*X+Z*(center-rail_z))
    area=strip.Volume/4
    out['strip']=dict(area_mm2=area,width_mm=7.25)
    for k,y in [('GASlopeHeadR',308),('GAFormCoverR',312)]:
        out['strip'][k]=contact(strip,items[k],y)['bearing_mm2']
    # Place the current gasket and pressing at the naive 2.5 mm image offset.
    out['projected']={}
    for k in ['GAFormCorkR','GAFormCoverR']:
        shifted=moved(items[k],(-64+2.5-center)*Z)
        out['projected'][k]=volume(shifted,items['GASlopeSpringIAR'])
    print(out['strip'],out['projected'],flush=True)
    (dest/'rail-detail.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':inspect()
