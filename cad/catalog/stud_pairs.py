"""Gauge both handed placements of the double-ended 6 and 8 mm studs."""
from build import App,X,here,register,save
from machine_check import gauge_pair

def check():
    data=register()
    screws=App.openDocument(str(here/'EngineStuds.FCStd'))
    nuts=App.openDocument(str(here/'HexNuts.FCStd'))
    results={}
    for sk,nk in [('PETN0145452','PET9000760100B'),('PETN0143979','PET90007602502')]:
        n=data[nk]['dimensions']
        q=screws.getObject(sk).Shape.copy()
        b=nuts.getObject(nk).Shape
        results[sk]={}
        for label in ('tap','nutEnd'):
            s=data[sk]['dimensions'][label]
            results[sk][label]=gauge_pair(sk,nk,q,b,s,n)
            print(sk,label,results[sk][label],flush=True)
            q.rotate(q.optimalBoundingBox(False).Center,X,180)
    for doc in (nuts,screws):App.closeDocument(doc.Name)
    save(here/'stud-pairs.json',results)

if __name__=='__main__':check()
