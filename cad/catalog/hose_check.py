"""Unbent PET 201-05 lengths and an independent audit of GA fuel routing."""
from records import *
from shaft_check import load
from math import pi
import sys
sys.path.insert(0,str(here.parent))
from body_tools import App,Part,v,export_checked

def diameters(q):
    return sorted({round(2*f.Surface.Radius,6) for f in q.Faces if isinstance(f.Surface,Part.Cylinder)})

def route_check():
    # For an unbroken constant OD sweep, outside area = pi * OD * centerline length.
    paths={'FrontCircuits':{'LoopFeed':'P152-04','LoopReturn':'P152-10'},
           'RearConnections':{'RouteTee':'P152-37','RouteBranch':'P152-40',
                              'RouteRail':'P153-31','RouteRegulator':'P153-43'},
           'GAExhaust':{'FuelRearBypass':'P153-06','FuelRearDelivery':'P152-38','FuelRearSuction':'P152-57'},
           'VaporControl':{'VaporLine3':'P150-11'}}
    results={}
    for title,mapping in paths.items():
        for key,q in load(here.parent/'ga',title,mapping).items():
            rid=mapping[key]
            stock='N0203591' if key=='LoopFeed' else '99918003050'
            vapor=key=='VaporLine3'
            if vapor:stock='N0203612'
            di,od=(4,9) if vapor else hose_sections[stock][:2]
            r=rows[rid]
            length=int(re.search(r'(\d+) MM',r['name']+' '+r['detail'])[1])
            ds=diameters(q)
            assert ds[-1]==od
            outside=sum(f.Area for f in q.Faces if abs(
                getattr(f.Surface,'Radius',getattr(f.Surface,'MinorRadius',0))-od/2)<1.e-6)
            developed=outside/(pi*od)
            assert abs(developed-(101.6 if vapor else length))<1.e-5
            results[key]=dict(row=rid,stock=stock,bore=di,od=od,cylindricalDiameters=ds,
                boreIncrease=round(ds[0]-di,5),developed=round(developed,6),reference=length,
                difference=round(developed-length,6),application='compare only' if vapor else 'fuel line')
    return results

def build_cuts():
    doc=App.newDocument('HoseLengths')
    objects=[]
    results={}
    for i,rid in enumerate(hose_lengths):
        spec=cut_info(rid)
        k='Hose'+rid.replace('-','')
        outer=doc.addObject('Part::Cylinder',k+'Stock')
        outer.Radius=spec['outside']/2
        outer.Height=spec['length']
        outer.Placement=App.Placement(v(32*i,0,0),App.Rotation())
        tool=doc.addObject('Part::Cylinder',k+'Core')
        tool.Radius=spec['bore']/2
        tool.Placement=App.Placement(v(32*i,0,-1),App.Rotation())
        tool.setExpression('Height',outer.Name+'.Height + 2 mm')
        cut=doc.addObject('Part::Cut',k+'Section')
        cut.Base=outer
        cut.Tool=tool
        outer.Visibility=tool.Visibility=False
        cut.Label=f"{rid}  {spec['stock']}  {spec['length']} mm"
        for key,val in dict(StockPET=spec['stock'],Tracker=rid,CADCategory='image reference CAD',
                            CatalogQuantity=spec['quantity'],EvidencePath='cad/catalog/README.md').items():
            cut.addProperty('App::PropertyString',key,'Open914')
            setattr(cut,key,str(val))
        results[cut.Name]=spec
        objects.append(cut)
    doc.recompute()
    def audit(name,q,length):
        spec=results[name]
        assert q.isValid() and len(q.Solids)==1 and diameters(q)==[spec['bore'],spec['outside']]
        assert abs(q.optimalBoundingBox(False).ZLength-length)<1.e-5
        assert abs(q.Volume-pi/4*length*(spec['outside']**2-spec['bore']**2))<.001
    def exchange(path,key,a,b,dv,dc):
        audit(key,b,results[key]['length'])
        results[key]['exchange']=[dv,dc]
    native=here/'HoseLengths.FCStd'
    doc.saveAs(str(native))
    export_checked(here/'HoseLengths.step',objects,exchange)
    App.closeDocument(doc.Name)
    doc=App.openDocument(str(native))
    for k,s in results.items():
        obj=doc.getObject(k)
        audit(k,obj.Shape,s['length'])
        obj.Base.Height=s['length']+10
    doc.recompute()
    for k,s in results.items():
        audit(k,doc.getObject(k).Shape,s['length']+10)
    App.closeDocument(doc.Name)
    save(here/'hose-check.json',dict(lengths=results,routes=route_check()))

if __name__=='__main__':build_cuts()
