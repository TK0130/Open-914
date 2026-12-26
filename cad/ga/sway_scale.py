"""Measure reference silhouettes. Pass original DSCN8575 and DSCN8578 in order."""
from PIL import Image
from pathlib import Path
import sys,json
import numpy as np

def trace(path,flip):
    gray=np.asarray(Image.open(path).convert('L'))
    assert gray.shape==((1489,3648) if flip else (1405,3648))
    if flip:gray=gray[::-1]
    def run(row):
        edges=np.where(np.diff(np.r_[False,row<150,False]))[0]
        return [(float((a+b)/2),int(b-a)) for a,b in edges.reshape(-1,2) if b-a>8]
    def sample(xs):return [run(gray[:,x])[0] for x in xs]
    main=sample(range(1100,2510,20))
    lands=sample([320,380,430,495,3220,3270,3320,3370])
    dia=np.median([w for v,w in main])
    offset=np.mean([v for v,w in lands])-np.mean([v for v,w in main])
    # Horizontal section near the end of the legs. The diameter reads
    # across the car here. Foreshortening and cropping differ by view.
    legs=run(gray[1110])
    ball_px=[366,3232] if flip else [235,3360]
    width=np.mean([w for v,w in legs])
    return dict(main_diameter_px=float(dia),offset_px=round(offset,2),
        apparent_offset_mm=round(16*offset/dia,2),leg_width_px=float(width),
        ball_picks_x_px=ball_px,apparent_centers_mm=round(16*(ball_px[1]-ball_px[0])/width,2))

if __name__=='__main__':
    data={k:trace(path,i) for i,(k,path) in enumerate(zip(('8575','8578'),sys.argv[1:],strict=True))}
    # PR02006P 800x533. Correct apparent eye spacing using the mean
    # ellipse ratio, assuming the link eyes are circular and coplanar.
    data['link']=dict(outer_widths_px=[106,122],heights_px=[77,102],
        spacing_px=281,assumed_eye_od=28.6,apparent_pitch_mm=round(281*28.6/89.5,2))
    Path(__file__).with_name('sway-scale.json').write_text(json.dumps(data,indent=2)+'\n')
