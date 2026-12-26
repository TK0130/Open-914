"""Measured datums and the installed exterior study. This is an alternative to the master."""
from stations_fit import *
from returns_fit import pivot_x
import re

def pose():
    # Only rigid translations here. Each shaped replacement has its own
    # geometry in the car's coordinates, never a scale in the viewer.
    offsets={}
    for k,r in rows.items():
        g=r['group']
        if g not in ('Upper structure','Exterior','Sills','Glass and seals','Road wheels',
                     'Lighting and mirrors','Trim and bumpers','Door furniture'):continue
        if k in ('E05','E06','E08','E09','U18') or k[:3] in ('E01','E02','U05','U14','U15'):continue
        if g in ('Road wheels','Sills') or k.startswith('U16'):dx=0
        elif re.match('Brow|B0[1-49]|E07|L(0[1-9]|1[0-8])',k):dx=dx_f
        elif re.match('B(0[5-8]|10)|L(19|2[01])',k):dx=dx_r
        else:dx=dx_d
        offsets[k]=dx
    return offsets

def assemble():
    doc=App.newDocument('BodyFit')
    records={}
    groups={}
    def install(k,q,name,row,color,category,family):
        if family not in groups:
            groups[family]=doc.addObject('App::DocumentObjectGroup','Assembly')
            groups[family].Label=family
        o=doc.addObject('Part::Feature',k)
        o.Label=k+'  '+name
        o.Shape=q
        for attr,value in dict(Tracker=row,DisplayColor=color,CADCategory=category,
                               EvidencePath='cad/ga/README.md#body-registration').items():
            o.addProperty('App::PropertyString',attr,'Open914')
            setattr(o,attr,value)
        groups[family].addObject(o)
        records[k]=(q.Solids[0].CenterOfMass,q.Volume)
    for title in ['Skins','Returns','Arches']:
        meta=data(dest/(title.lower()+'.json'))
        for k,q in read_set(dest/(title+'.FCStd')).items():
            name,row,col,_,group=meta[k]
            install(k,q,name,row,col,'image reference CAD',group)
    for k,dx in pose().items():
        r=rows[k]
        install(k,moved(shape(k),dx*X),r['name'],r['row'],r['color'],r['category'],r['group'])
    doc.recompute()
    doc.saveAs(str(dest/'BodyFit.FCStd'))
    App.closeDocument(doc.Name)
    print('Saved',len(records),flush=True)
    saved=read_set(dest/'BodyFit.FCStd',set(records))
    assert records.keys()==saved.keys()
    for k,(c,v) in records.items():
        q=saved[k]
        assert len(q.Solids)==1 and (q.Solids[0].CenterOfMass-c).Length<.0001 and abs(v-q.Volume)<.005,k
    (dest/'body-pose.json').write_text(json.dumps(pose(),indent=2)+'\n')
    return saved

def measure(saved):
    def ext(k):return saved[k].optimalBoundingBox(False)
    def probe(k,y,z,x):
        hit=saved[k].common(line(V(x-15,y,z),V(x+15,y,z)))
        assert len(hit.Edges)==1,(k,hit.Edges)
        return hit.optimalBoundingBox(False)
    report=dict(parts=len(saved),front=round(dx_f,5),rear=round(dx_r,5),door=dx_d)
    for s,n in [('R',1),('L',-1)]:
        x1,x2=ext('B03'+s).XMin,ext('B07'+s).XMax
        door=ext('E03'+s)
        # Probe the flat annular boss at r=13 and striker land between the bores.
        start=probe('FitU05'+s,n*710,386,0).XMax
        end=probe('U11'+s,n*710,386,1039).XMin
        def axes(k,direction,radius):
            found=set()
            for f in saved[k+s].Faces:
                a=f.Surface
                if isinstance(a,Part.Cylinder) and abs(a.Axis.dot(direction))>.99999 and abs(a.Radius-radius)<.0001:
                    found.add(tuple(round(t,4) for t in a.Center-a.Center.dot(direction)*direction))
            return sorted(found)
        hinges=axes('FitU05',X,4.25)
        hinge=sorted([v[1] for v in hinges if abs(v[1])>740])
        pilots=axes('FitR08',Z,4.25)
        pivot=axes('FitR07',Y,7.6)
        metrics=[x1,-510,door.XMin,door.XMax,1940,x2]
        shut=[door.XMin-ext('FitE01'+s).XMax,ext('FitE02'+s).XMin-door.XMax]
        report[s]=dict(x=[round(x,4) for x in metrics],overhang=[round(-510-x1,4),round(x2-1940,4)],
                       length=round(x2-x1,4),switch_striker=[round(x,4) for x in (start,end,end-start)],
                       hinge_y=hinge,shut_lines=[round(x,4) for x in shut],
                       pilot_xy=[v[:2] for v in pilots],pivot_xz=[v[::2] for v in pivot])
        print(s,report[s],flush=True)
        assert abs(start+1039-end)<.001 and abs(x2-x1-4095)<.001 and max(abs(t-4) for t in shut)<.01
        assert abs(ext('Brow'+s).XMin-bounds('Brow'+s).XMin-dx_f)<.001
        assert len(hinge)==2 and len(pilots)==3 and (pivot_x,0,74) in pivot
    assert report['R']['hinge_y'][0]-report['L']['hinge_y'][0]==1503
    (dest/'body-fit.json').write_text(json.dumps(report,indent=2)+'\n')
if __name__=='__main__':
    if 'measure' in sys.argv:
        keys=set(pose())
        for name in ('returns','skins','arches'):keys.update(data(dest/(name+'.json')))
        measure(read_set(dest/'BodyFit.FCStd',keys))
    else:measure(assemble())
