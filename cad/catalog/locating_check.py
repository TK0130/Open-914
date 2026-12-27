"""Inventory modeled cylindrical seats before trying to install a locating dowel."""
from shaft_check import load
from records import here, read, save
import Part

def check():
    sizes=read(here/'LocatingPins.json')
    gear,main=[sizes['PET'+k]['checks']['diameters'][0] for k in ('90001202800','111101123')]
    plate=load(here.parent/'drive','Drivetrain',['GearPlate'])['GearPlate']
    def diam(q,axial):
        return sorted(set(round(2*f.Surface.Radius,5) for f in q.Faces
                      if isinstance(f.Surface,Part.Cylinder) and (abs(f.Surface.Axis.x)>.99999)==axial))
    seats=diam(plate,True)
    w=round(plate.optimalBoundingBox(False).XLength,5)
    print(seats,w,flush=True)
    results=dict(plate=dict(thickness=w,landOverhang=round(sizes['PET90001202800']['checks']['land']-w,5),
                          axialDiameters=seats),bearing={})
    assert min(abs(t-gear) for t in seats)>1
    code='PET021198481A'
    parts=read(here/'MainSets.json')[code]['components']
    kit=load(here,'MainSets',[code+role for role in parts])
    ga=load(here.parent/'ga','GA20',['GAMain'+k for k in ('1','2A','2B','3','4')])
    for role,other in zip(parts,ga):
        # Only the existing radial drillings are inventoried. No invented seat station.
        old=diam(ga[other],False)
        new=sorted(set(round(2*f.Surface.Radius,6) for f in kit[code+role].Faces
                    if isinstance(f.Surface,Part.Cylinder) and abs(f.Surface.Axis.z)<1.e-6))
        print(role,old,new,flush=True)
        assert min(abs(t-main) for t in old+new)>.15
        results['bearing'][role]=dict(original=old,kit=new)
    save(here/'locating-check.json',results)

if __name__=='__main__':check()
