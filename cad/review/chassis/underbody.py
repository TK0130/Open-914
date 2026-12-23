"""Combine the checked floor assemblies using their installation coordinates."""
from fit_center import read
from forms import *
if __name__=='__main__':
    index['F02N']={'row':'S24','reference':'PP337H underside','name':'Captive hex nut'}
    out=[]
    for group in ['Structure','RailR','RailL','Trunk']:
        solids=read(group)
        for k,label,c,points,faces,dr in json.loads((build/(group+'-review.json')).read_text()):
            offset=V(*dr)
            if group=='Trunk':offset+=315*X+175*Z
            if group.startswith('Rail'):offset+=140*X+(90 if group=='RailR' else -90)*Y
            out.append((k,solids[k],offset,c))
    export('Underbody',out,{'axes':'X aft, Y right, Z up','center_span_mm':1228,'upper_floor_Z_mm':436,
            'rear_lip_station_mm':2740,'note':'Provisional joins. Rear floor support stack and all welds require inspection.'})
