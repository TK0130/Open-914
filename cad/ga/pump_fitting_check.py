"""Static pump fitting checks in the same registered car as the hanger study."""
from front_comparison import *
from front_bay_check import planar
from hanger_check import screen

def inspect():
    batch=read_set(dest/'PumpHardware.FCStd')
    installed=zipfile.ZipFile(dest/'ConnectedDrive.FCStd')
    replace={'Strap'+k+i:'Pump'+k+i for k in ('Buffer','Nut') for i in '12'}
    obsolete=set(replace.values())
    tests,refs=screen(batch,installed,obsolete)
    model={**refs,**batch}
    seats={}
    for i in '12':
        band='PumpBand'+i
        for a,b in [('StrapScrew'+i,band),('StrapSquare'+i,band),('StrapWasher'+i,band),
                    ('StrapLock'+i,'StrapWasher'+i),('StrapNut'+i,'StrapLock'+i),
                    ('StrapBuffer'+i,band),('StrapBuffer'+i,'RouteShelf')]:
            seats[a+' '+b]=planar(model[a],model[b])
    for k,hose in [('D','FuelRearDelivery'),('R','FuelRearBypass'),('Reg','RouteRegulator'),('Rail','RouteRail')]:
        band='Clip'+k+'Band'
        for kind in ['Plate','Screw']:
            a='Clip'+k+kind
            seats[a+' '+band]=planar(model[a],model[band])
        # The hose and band share a cylindrical surface. Intersect faces only.
        a,b=model[band],model[hose]
        seats[band+' '+hose]=round(sum(f.common(g).Area for f in a.Faces for g in b.Faces
          if isinstance(f.Surface,Part.Cylinder) and abs(f.Surface.Radius-6)<.001
          and isinstance(g.Surface,Part.Cylinder) and abs(g.Surface.Radius-6)<.001),4)
    print('Tested',len(tests),'contacts',len(seats),flush=True)
    print('Missing',[k for k,v in seats.items() if v<=0],flush=True)
    assert max(tests.values())<.001 and min(seats.values())>0
    (dest/'pump-fitting-check.json').write_text(json.dumps(dict(replacements=replace,contacts_mm2=seats,
        tested_mm3=tests),indent=2)+'\n')
if __name__=='__main__':inspect()
