"""Register the new trial against the existing valvetrain, tin and exhaust system."""
from service_paths import *
def inspect():
    base={k:v for k,v in get('ClipFit').items() if not k.startswith(('GAClipBail','GARailHead'))}
    fresh=get('PivotBox')
    assert len(base)==220 and len(fresh)==4
    seated=check(fresh,base)
    assert max(seated.values())<.001
    model={**base,**fresh}
    ext=context()
    assert len(ext)==32
    print('Checking service context',flush=True)
    external=check(model,ext)
    tests=dict(seated_mm3=seated,service_mm3=external,context=list(ext))
    (dest/'pivot-fit.json').write_text(json.dumps(tests,indent=2)+'\n')
    save('PivotFit',model,[k.lower() for k in groups]+
         ['linkgear','railbox','railarms','clipset','pivotbox'],'ga-service-access')
    # Keep the interfering components in a separate inspection document.
    study={k:q for k,q in model.items() if k.startswith(('GAPivotHead','GASlopeCase','GASlopeTube','GASlopeSeal'))}
    save('TubeAccess',{**study,**ext},sources+['inclinedcase','inclinedtubes','pivotbox'],'ga-service-access')
if __name__=='__main__':inspect()
