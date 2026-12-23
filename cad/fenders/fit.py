"""Fit the existing US lamps into the new pressings and check the closed master."""
from wing import *
from body_tools import export_checked
def original():
    d=App.openDocument(str(folder.parent/'review/chassis/Vehicle/Vehicle.FCStd'))
    shapes={o.Name:o.Shape.copy() for o in d.Objects if o.TypeId=='Part::Feature'}
    App.closeDocument(d.Name)
    return shapes
def brow():
    # Match the circular leading edge of the R09 pop-up panel with a 4 mm setback.
    from lids import surface
    a,b,c=V(-1142,392,325),V(-1197,536,325),V(-1142,680,325)
    d,e=V(-1215,680,325),V(-1215,392,325)
    trim=Part.Face(Part.Wire([arc(a,b,c),line(c,d),line(d,e),line(e,a)])).extrude(210*Z)
    return surface(True,0,1.15).common(trim)
def parts(base):
    result={'E01R':Part.read(str(build/'wing-new.brp')),'BrowR':brow()}
    theta=math.degrees(math.asin(1212.5/3550))
    pos=V(-1112.5,728.5,hood_z(-1112.5))
    for prefix in ['L14','L15','L16','L17','L18']:
        k=prefix+'R'
        result[k]=(on_ramp(moved(spun(moved(base[k],-pos),Y,theta),.24*Z)) if prefix<'L17'
                   else moved(base[k],marker-V(-1031,826,341)+.32*Y))
    for k,q in list(result.items()):
        q=check(q,k)
        result[k]=q
        result[k[:-1]+'L']=q.mirror(O,Y)
    from bumper import bumper_set
    result.update(bumper_set())
    return result
def preview(base,updated,filename='wing-focus.json'):
    from mesh import mesh
    data=[]
    for k in dict.fromkeys(['E05','E06','B01','B03R','B03L','B04R','B04L','B09','U01','E07R','E07L',*updated]):
        q=updated[k] if k in updated else base[k]
        col=('#fa870c' if k.startswith(('L15','L18')) else '#c83422' if k.startswith(('E0','Brow','U01'))
             else '#c1c6ca' if k=='B01' or k.startswith('B04') else '#26282a')
        data.append(mesh(k,q,color=col))
    (build/filename).write_text(json.dumps(data))
def audit(base,updated):
    tests={};hits=[]
    assembly={**base,**updated}
    bounds={k:q.optimalBoundingBox(False) for k,q in assembly.items()}
    for k,q in updated.items():
        print('checking',k,flush=True)
        for name,other in assembly.items():
            if k==name or name+' '+k in tests:continue
            if not bounds[k].intersect(bounds[name]):continue
            print(k,name,flush=True)
            common=q.common(other)
            vol=abs(common.Volume)
            tests[k+' '+name]=round(vol,7)
            if vol>.01:
                print('collision',k,name,vol,common.optimalBoundingBox(False),flush=True)
                hits.append((k,name,vol))
    print('pairs',len(tests),'hits',len(hits),flush=True)
    assert not hits,hits
    (folder/'interference.json').write_text(json.dumps(tests,indent=2)+'\n')
if __name__=='__main__':
    src=original()
    new=parts(src)
    if 'preview' in sys.argv:preview(src,new)
    if 'before' in sys.argv:preview(src,{k:src[k] for k in new if k in src},'wing-before.json')
    if 'previous' in sys.argv:
        # Use the first raised-fender release for the matched comparison board.
        import subprocess
        ref=build/'previous-front.FCStd'
        ref.write_bytes(subprocess.check_output([
            'git','-c','safe.directory='+root.as_posix(),'show',
            '0d966ce72a2fafb89c5675872903793f66ff6587:cad/fenders/FrontSet.FCStd'
        ],cwd=root))
        d=App.openDocument(str(ref))
        old={o.Name:o.Shape.copy() for o in d.Objects if o.TypeId=='Part::Feature'}
        App.closeDocument(d.Name)
        preview(src,old,'first-nose.json')
    if 'audit' in sys.argv:audit(src,new)
