"""Late-1974 GA vacuum routing on alternate drilled intake parts, mm."""
from ignition import *
from front_systems import path,run,length_fit
vac='GA vacuum connections'
def manifold():
    installed=zipfile.ZipFile(dest/'InductionDrive.FCStd')
    q=unpack(installed,'AuxGADistributor')
    for x,y,r in [(1496,40,4),(1516,46,5),(1631,22,2.5)]:
        q=q.fuse(cyl(x,y,467,r,23)).cut(cyl(x,y,460,r-1,32)).removeSplitter()
    add('VacPlenum','Distributor with three manifold takeoffs','P126-19',q,'#424748',-65*Z,vac)
    q=unpack(installed,'TBHousing')
    q=q.fuse(bore(1558,25,518,5,24)).cut(bore(1558,18,518,4,32)).removeSplitter()
    add('VacNeck','Throttle with clean air and retard takeoffs','P126-38',q,'#b2b1a4',40*Z,vac)
# Diagram item, ID, wall, bend radius, cut inches, layout bounds, reference row.
specs=[
 ('Open advance vent',3.5,2,14,8,-46,0,'P127-21'),
 ('Vacuum retard',4.5,2.5,18,24,250,410,'P396-13'),
 ('Manifold sensing',7,2.5,24,24,-1570,-1470,'P117-04'),
 ('Filtered air to side inlet',9,2.5,24,21,1735,1800,'P127-08'),
 ('End port to manifold',9,2.5,21,17,511,615,'P127-08'),
 ('Overrun signal',4.5,2.5,14,18,1778,1820,'P127-08')]
layouts={
    10:lambda x:[V(1453,184,410),V(1474,184,410),V(1474,129,374),V(1450,87,374),V(1450,-x,374)],
    11:lambda x:[V(1413,201,410),V(1367,201,410),V(1350,x,503),V(1490,x,553),V(1558,128,496),V(1558,33,496)],
    12:lambda x:[V(1496,40,480),V(1496,40,530),V(-x,206,493),V(1700,355,448),V(1700,468,434),V(1744,468,434)],
    13:lambda x:[V(1558,39,518),V(1558,124,518),V(x,136,529),V(x,255,529),V(1682,256,513),V(1682,321,513)],
    14:lambda x:[V(1516,46,480),V(1516,46,518),V(1540,211,x),V(1588,352,513),V(1662,352,513)],
    15:lambda x:[V(1631,22,480),V(1631,22,498),V(1670,119,480),V(x,213,488),V(x,352,513),V(1749,352,513)],
}
def lines():
    lengths={}
    for i,(label,id_,wall,r,n,lo,hi,row) in enumerate(specs,10):
        pts=length_fit(layouts[i],r,n*25.4,lo,hi)
        lengths[i]=round(path(pts,r).Length,4)
        print(i,lengths[i],pts,flush=True)
        q=run(pts,r,id_/2,id_/2+wall)
        # Local expansion over the nipple. Leave the vent end open.
        for p,v in [(pts[0],pts[1])]+([] if i==10 else [(pts[-1],pts[-2])]):
            e=(v-p).normalize()
            seat={10:2.03,11:2.94,12:4.03,13:5.03,14:5.03,15:2.53}[i]
            q=q.cut(Part.makeCylinder(seat,12,p-e,e)).removeSplitter()
        add('VacLine'+str(i),str(i)+' '+label+' '+str(n)+' in',row,q,
            '#303438' if i in (10,12) else '#417354' if i in (11,15) else '#a44839',Z*(70+17*(i-10)),vac)
    (dest/'vacuum-lengths.json').write_text(json.dumps(lengths,indent=2)+'\n')
if __name__=='__main__':
    manifold()
    lines()
    save_study('VacuumLines',.04,check_fit)
