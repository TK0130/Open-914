"""Standalone FreeCAD and STEP exports and reimport checks."""
from common914 import *
from exchange import check_fit
from body_tools import export_checked
def prepare(name,items):
    doc=App.newDocument(name);objs=[]
    for k,(shape,label,row,col,d) in items.items():
        o=doc.addObject('Part::Feature',k);o.Label=k+'  '+label;o.Shape=verify(shape,k)
        for key,val in [('Tracker',row),('DisplayColor',col),('Evidence','Reconstruction. Fit unverified')]:
            o.addProperty('App::PropertyString',key,'Open914');setattr(o,key,val)
        objs.append(o)
    doc.recompute();doc.saveAs(str(folder/(name+'.FCStd')))
    data={k:[label,row,col,d] for k,(q,label,row,col,d) in items.items()}
    (folder/(name+'.json')).write_text(json.dumps(data,indent=1)+'\n')
    export_checked(folder/(name+'.step'),objs,check_fit)
    App.closeDocument(doc.Name)
    read=read_doc(folder/(name+'.FCStd'))
    for k,q in read.items():
        verify(q,k);assert abs(items[k][0].Volume-q.Volume)<.01
def wheels():
    items={'Sport':(get('Sport'),'Sport steel wheel 5.5J x 15 ET40','P251-29','#b5bbbe',130),
           'Rubber':(get('Rubber'),'165 R15 radial tire','P251-02','#343537',350),
           'Cap':(get('Cap'),'Wheel center cap','P251-31','#323336',480)}
    for i in range(4):
        items['Lug'+str(i+1)]=(polar(at(get('Lug'),65),90*i),'Wheel bolt '+str(i+1),'P251-12','#707779',410)
    prepare('Road',items)
def signals():
    prepare('Signals',{'L15'+h:(get('L15'+h),'Domed amber turn signal lens '+h,'P450-03','#ff9109',0) for h in 'LR'})
if __name__=='__main__':{'wheel':wheels,'lamp':signals}[sys.argv[1]]()
