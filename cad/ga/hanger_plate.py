"""Create a metric review sheet from sections of the saved FreeCAD solids."""
from tub_check import *
from html import escape

exhaust=read_set(dest/'HungExhaust.FCStd')
fuel=read_set(dest/'PumpHardware.FCStd')
fit=data(dest/'hanger-check.json')
xx,yy,zz=fit['boss_x_y_z']
half=fit['inner_bolt_centres_y'][1]
ink='#153041'
accent='#107372'
dim='#a34c29'
paper='#f5f7f6'
out=['<svg xmlns="http://www.w3.org/2000/svg" width="1440" height="1080" viewBox="0 0 1440 1080">',
     '<rect width="1440" height="1080" fill="'+paper+'"/>',
     '<rect width="1440" height="102" fill="'+ink+'"/>']
def label(x,y,msg,n=21,colour=ink,anchor='start',weight=500):
    out.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{n}" font-weight="{weight}" fill="{colour}" font-family="Segoe UI,Arial,sans-serif">{escape(msg)}</text>')
def line(x,y,u,v,c=accent,style=''):
    out.append(f'<path d="M{x:.2f} {y:.2f}L{u:.2f} {v:.2f}" stroke="{c}" stroke-width="1.8" {style}/>')
def section(q,axis,pos,project,fill,stroke=ink):
    path=''
    for w in q.slice(axis,pos):
        assert w.isClosed()
        pts=[project(a) for a in w.discretize(Deflection=.016)]
        path+='M'+' L'.join(f'{x:.2f} {y:.2f}' for x,y in pts)+'Z'
    assert path
    out.append(f'<path d="{path}" fill-rule="evenodd" fill="{fill}" stroke="{stroke}" stroke-width="1.4" stroke-linejoin="round"/>')
def dimension(y,x0,x1,level,msg,c):
    for x in (x0,x1):
        line(x,level,x,y+8 if y>level else y-8,c)
        line(x-6,y+6,x+6,y-6,c)
    line(x0,y,x1,y,c)
    label((x0+x1)/2,y-10,msg,21,c,'middle',650)

label(48,36,'OPEN 914     /     US 1974     /     GA 2.0     /     PET 202-05, 302-05, 201-10',18,'#90e4d9')
label(46,81,'Exhaust hanger and fuel clamp sections',36,'white',weight=650)
label(1390,66,'IMAGE REFERENCE CAD     /     mm',19,'white','end')
label(48,151,'01    Hanger at mid-thickness',24,ink,weight=650)
label(48,182,'Looking forward from the muffler',19)
label(1390,152,'039 251 067',25,ink,'end',650)
label(1390,182,'2.0 L bracket B',19,ink,'end')
scale=2.24
px=lambda v:720+scale*v
pz=lambda v:628-scale*v
front=lambda p:(px(p.y),pz(p.z))
section(exhaust['HungBrace'],X,xx+1,front,'#526c7a')
for h,s in [('L',-1),('R',1)]:
    section(exhaust['HungPost'+h],X,xx+1,front,'#edb67f')
    section(exhaust['HungJointStud'+h+('3' if h=='L' else '1')],X,xx+1,front,'#edb67f')
dimension(158,px(-yy),px(yy),pz(zz),'130   estimated pitch',dim)
dimension(644,px(-half+4),px(half-4),pz(32),'488.95   inside edges of the M8 studs   /   19 1/4 in',accent)
label(720,439,'496.95 mm between stud centres',24,ink,'middle',650)
label(720,474,'The outer slots open sideways.',20,ink,'middle')
label(720,503,'The long openings in this cut are pressed ribs.',20,ink,'middle')
line(46,685,1394,685,'#bdcfce')
line(741,712,741,1024,'#bdcfce')
label(48,736,'02    Right boss and stud',25,ink,weight=650)
label(48,767,'Y +65 mm    /    Front to the left',19)
label(773,736,'03    Pump delivery clip',25,ink,weight=650)
label(773,767,'X 1415 mm    /    12 mm hose diameter',19)
out.append('<clipPath id="window"><rect x="48" y="791" width="658" height="207"/></clipPath><g clip-path="url(#window)">')
for key,col in [('Cover','#b2c2c9'),('Brace','#526c7a'),('Post','#eac095'),('Ring','#42afa1'),('Lock','#c58b64')]:
    section(exhaust['Hung'+key+'R' if key in ('Post','Ring','Lock') else 'Hung'+key],Y,yy,
            lambda p:(510+(p.x-xx)*6.7,891-(p.z-zz)*6.7),col)
out.append('</g>')
for key,col in [('Band','#526c7a'),('Screw','#eac095'),('Plate','#42afa1')]:
    section(fuel['ClipD'+key],X,1415,lambda p:(1065+(p.y-456)*12.6,890-(p.z-254)*12.6),col)
label(48,1029,'M8 x 16 stud    /    2 mm sheet    /    8.4 mm washer',19,ink)
label(773,1029,'S12/9 band    /    Slotted screw and captive plate',19,ink)
label(48,1065,'Confirm mounting planes, sheet thickness and clamp positions on an original car before use.',19,dim,weight=650)
(dest/'hanger.svg').write_text('\n'.join(out+['</svg>'])+'\n',encoding='utf8')
