"""Compare a replacement shaft photo to the known M14 x 1.5 thread.
Pass the original 800 x 533 PR98025P.jpg as the sole argument.
"""
import sys,json
import numpy as np
from PIL import Image
from pathlib import Path
image=Image.open(sys.argv[1])
assert image.size==(800,533)
p=np.asarray(image.convert('L'),float)
rows=[]
for x0,x1,y in [(57,86,268),(714,744,274)]:
    # Row-wise power avoids cancellation of features around a helix.
    z=np.diff(p[y-10:y+10,x0:x1],axis=1)
    period=np.linspace(2.2,3.4,601)
    wave=np.exp(2j*np.pi*np.arange(z.shape[1])/period[:,None])
    power=np.sum(abs(wave@z.T)**2,axis=1)
    px=period[power.argmax()]
    scale=1.5/px
    rows.append(dict(thread_roi=[x0,x1,y],period_px=round(px,3),
                     shoulder_span=round(615*scale,2),journal_diameter=round(53*scale,2),
                     crest_check=round(26*scale,2)))
# Bushing end-on image oem91433105b_2_1_1.jpg, 2000 square. Approximate
# major widths on the upper face. The flange lies deeper in the frame.
d=28
report=dict(comparator=rows,trial_shoulder_span=316,trial_journal_diameter=d,
            projected_bushing_body=round(726/531*d,2),
            projected_flange=round(915/531*d,2))
Path(__file__).with_name('arm-scale.json').write_text(json.dumps(report,indent=2)+'\n')
