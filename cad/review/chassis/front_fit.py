"""Combine the front module and check adjacent groups in vehicle axes."""
from fit_center import read
from forms import *
def gather():
    index['F02N']={'row':'S24','reference':'PP337H underside','name':'Captive hex nut'}
    out=[]
    for group in ['Nose','TowMount','Closing','Divider','ArchR','ArchL']:
        solids=read(group)
        for k,label,c,points,faces,dr in json.loads((build/(group+'-review.json')).read_text()):
            offset=V(*dr)
            if group=='Closing':offset=-230*X
            if group=='Divider':offset=215*Z
            if group=='TowMount':offset-=160*Z
            if group.startswith('Arch'):offset+=190*Y*(1 if group=='ArchR' else -1)
            out.append((k,solids[k],offset,c))
    return out
if __name__=='__main__':
    out=gather()
    export('Front',out,{'nose_row_openings':9,'arm_pattern_mm':[77,62],'lamp_inner_span_mm':776,
           'cross_tube_span_mm':726,'bulkhead_base_x_mm':-533,'note':'Does not include moving lamps or front wings.'})
