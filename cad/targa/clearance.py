"""Nearest free-state gaps in the existing car coordinate system, in mm."""
from assembly import collect,installed,here,json
body={**installed(),**collect()}
gaps={}
for a,b in [('E10','U03'),('E10','U07'),('E10','G38'),('E10','G39'),('E10','G44'),('G39','G43'),('G39','G44'),
            ('E14L','G39'),('E14R','G39'),('E13L','G11L'),('E13R','G11R')]:
    distance,pairs,_=body[a].distToShape(body[b])
    assert pairs and distance>=0
    gaps[a+' '+b]=round(distance,4)
    print(a,b,distance,flush=True)
(here/'clearances.json').write_text(json.dumps(gaps,indent=2)+'\n')
