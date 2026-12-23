"""Cut the actual B-reps with two bounded planes and draw the wires at equal scale."""
from assembly import collect,original,here,Part,V
body={**original(),**collect()}
out=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 595" width="1200" height="595">',
     '<title>Window and rear seal sections of the removable roof</title>',
     '<rect width="1200" height="595" fill="#f6f7f5"/>',
     '<g font-family="Segoe UI, sans-serif" fill="#122f41">']
palette={'E10':'#273848','E11':'#80929b','E12R':'#26938d','E13R':'#bc5f36','E14R':'#26938d',
         'G39':'#bc5f36','G11R':'#9bd2e3','G43':'#80929b','G44':'#97a3b3','U07':'#aac0cd'}
def label(x,y,s,size=16):
    out.append(f'<text x="{x}" y="{y}" font-size="{size}">{s}</text>')
for i,(station,lo,zlo,keys,title,sub) in enumerate([
    (1010,584,1030,'E10 E11 E12R E13R G11R','Side glass and drip lip','X = 1010 mm   /   Vehicle right side, outboard at right'),
    (70,1454,1030,'E10 E14R G39 G43 G44 U07','Rear seal and targa bar','Y = 70 mm   /   Rear of car at right')]):
    x0=31+600*i
    label(x0,42,title,24)
    label(x0,72,sub,15)
    def pt(t,z):
        return V(station,t,z) if not i else V(t,station,z)
    plane=Part.Face(Part.makePolygon([pt(lo+a,zlo+b) for a,b in [(0,0),(77,0),(77,60),(0,60),(0,0)]]))
    for key in keys.split():
        faces=body[key].common(plane).Faces
        assert faces,key
        for f in faces:
            curves=[]
            for wire in f.Wires:
                pts=wire.discretize(Deflection=.015)
                assert (pts[0]-pts[-1]).Length<.001
                curves.append('M'+' L'.join(f'{x0+7*(p[i^1]-lo):.2f},{509-7*(p.z-zlo):.2f}' for p in pts)+' Z')
            out.append('<path fill="'+palette[key]+'" stroke="#142f40" stroke-width=".85" fill-rule="evenodd" d="'+' '.join(curves)+'"/>')
    out.append(f'<path d="M{x0+456} 114 v6 h70 v-6" fill="none" stroke="#122f41" stroke-width="2"/>')
    label(x0+469,110,'10 mm',14)
for j,(col,name) in enumerate([('#273848','Shell'),('#26938d','Channel / retainer'),('#bc5f36','Gasket'),('#9bd2e3','Glass'),('#80929b','Liner / bar trim')]):
    x=[31,171,423,596,750][j]
    out.append(f'<rect x="{x}" y="548" width="22" height="16" fill="{col}"/>')
    label(x+30,562,name)
label(1004,562,'Fit unverified',16)
out.append('</g></svg>')
(here/'sections.svg').write_text('\n'.join(out)+'\n')
