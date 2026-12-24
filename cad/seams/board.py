"""Lay out matching orthographic renders and distances from the station audit."""
from pathlib import Path
import json
from PIL import Image, ImageDraw, ImageFont

here = Path(__file__).resolve().parent
work = here.parents[1]/'build/seams'
stations = json.loads((here/'stations.json').read_text())
navy, teal, gray = '#112d38', '#146469', '#405966'
paper = '#f5f6f3'
def plate(name, title, rows):
    im = Image.new('RGB', (2120, 2030), paper)
    draw = ImageDraw.Draw(im)
    def label(x, y, value, size, color=navy, bold=False):
        face = 'segoeuib' if bold else 'segoeui'
        try:
            font = ImageFont.truetype('C:/Windows/Fonts/'+face+'.ttf',size)
        except OSError:
            font = ImageFont.truetype('DejaVuSans'+('-Bold' if bold else '')+'.ttf',size)
        draw.text((x,y), value, font=font, fill=color, anchor='lt')
    draw.rectangle((0,0,2120,162),fill=navy)
    label(60,34,'OPEN 914     /     1974 US     /     BODY SHELL',27,'#94d8ce',True)
    label(57,79,title,56,'white',True)
    label(65,194,'PREVIOUS',27,gray,True)
    label(1080,194,'REVISED',27,teal,True)
    for i,(view,desc,features) in enumerate(rows):
        y=245+i*858
        for col,status in enumerate(('before','after')):
            src=Image.open(work/(view+status+'.png')).convert('RGBA')
            src.thumbnail((985,674),Image.Resampling.LANCZOS)
            x=60+col*1015
            draw.rectangle((x,y,x+985,y+674),fill='white')
            im.paste(src,(x,y),src)
        points=[s for s in stations if s['feature'] in features]
        def span(stage):
            data=[s[stage+'_mm'] for s in points]
            fmt='.1f' if stage=='before' else '.2f'
            return '–'.join(dict.fromkeys(format(v,fmt) for v in [min(data),max(data)]))
        label(60,y+703,desc,37,navy,True)
        label(60,y+762,f"Gap at {len(points)} CAD landmarks on both sides combined     {span('before')} mm   →   {span('after')} mm",32,gray)
    draw.line((60,1940,2060,1940),fill='#b7c8c7',width=2)
    label(60,1968,'Teal and orange identify the panels under review. Distances describe the model only. Factory tolerances are unknown.',29,gray)
    im.save(here/name)
plate('review.png','Front and rear luggage compartments',[
    ('Front','Front floor, wheelhouses, tank divider and lamp pockets',['tank divider','pan edge','headlight pocket']),
    ('Rear','Stepped rear floor beside the shock towers',['luggage side'])])
plate('posts.png','Front footwell and door pillars',[
    ('Foot','Toe board and curved floor edge at the left wheelhouse',['inclined toe wall','footwell curve']),
    ('Post','Left hinge pillar at the inner and outer sill',['inner foot','outer foot'])])
