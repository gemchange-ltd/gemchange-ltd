"""Draw a rolling calendar from the public GitHub profile only."""
from html.parser import HTMLParser
from urllib.request import urlopen
from datetime import date, timedelta
from pathlib import Path


class Calendar(HTMLParser):
    def __init__(self):
        super().__init__()
        self.days = {}

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if 'data-date' in a and 'data-level' in a:
            self.days[date.fromisoformat(a['data-date'])] = int(a['data-level'])

parser = Calendar()
with urlopen('https://github.com/users/gemchange-ltd/contributions', timeout=30) as response:
    parser.feed(response.read().decode())
days = parser.days
if len(days) < 350:
    raise ValueError('Incomplete calendar')
end = max(days)
start = end - timedelta(days=(end.weekday()+1)%7 + 52*7)
from PIL import Image, ImageDraw, ImageFont
from math import sin, cos, pi, atan2, exp
from calendar import month_abbr

# All lettering uses the upright Newsreader face.
scale = 2
paper, ink, red = '#faf9f5', '#201c19', '#ae2a18'
base = Image.new('RGB', (2400, 776), paper)
d = ImageDraw.Draw(base)
def xy(x, y):
    return round(scale*x), round(scale*y)

def text(x, y, label, size, color=ink, anchor='ls'):
    font = ImageFont.truetype('fonts/Newsreader-Regular.ttf', size*scale)
    d.text(xy(x,y), label, fill=color, font=font, anchor=anchor)

def petal(draw, x, y, a, r, w, color):
    draw.polygon([xy(x+r*cos(t)*cos(a)-w*sin(t)*sin(a),
                     y+r*cos(t)*sin(a)+w*sin(t)*cos(a))
                  for t in (k*pi/16 for k in range(32))], fill=color)

def bloom(x,y,r):
    for i in range(11):
        a = 2*pi*i/11
        petal(d,x+.64*r*cos(a),y+.64*r*sin(a),a,.37*r,.13*r,red)
    petal(d,x,y,0,.31*r,.31*r,ink)

text(44,113,'quant & ai',102)
bloom(531,76,28)
count = sum(level > 0 for level in days.values())
text(1153, 80, f'{count} active day' + ('s' if count != 1 else ''), 39, anchor='rs')
text(1153,117,'Public activity over the past year',24,'#655b51','rs')
d.line([xy(48,151),xy(1152,151)],fill='#cabfb1',width=2)

active = []
for i in range(371):
    day = start + timedelta(days=i)
    x, y = 54+21*(i//7), 218+21*(i%7)
    if day not in days:
        continue
    if day.day == 1 and i//7 < 51:
        text(x-6,192,month_abbr[day.month],21,'#61564e')
    level = days[day]
    if level:
        active.append((x,y))
        bloom(x,y,6+level*1.35)
    else:
        d.rounded_rectangle([xy(x-6.5,y-6.5),xy(x+6.5,y+6.5)],radius=4,fill='#e7e1d7')

# A continuous ink stroke follows a path through the weeks, visiting active days.
def path(x):
    y = 281 + 43*sin(x*.024) + 13*sin(x*.05)
    weights = [(v, exp(-((x-u)/36)**2)) for u,v in active if abs(x-u)<120]
    total = sum(w for v,w in weights)
    return y + sum((v-y)*w for v,w in weights)/max(1,total)

def frame(t):
    head = -20 + 1410*t
    im = base.copy()
    g = ImageDraw.Draw(im)
    for j in range(165,-1,-1):
        x = head-j
        y = path(x)
        a = atan2(path(x+1)-path(x-1),2)
        r = 1+6*(1-j/166)**.7
        g.ellipse([xy(x-r,y-r),xy(x+r,y+r)],fill=ink)
    for j in range(15,150,10):
        x = head-j
        y = path(x)
        a = atan2(path(x+1)-path(x-1),2)
        petal(g,x,y,a,1.8,2.7*(1-j/166),paper)
    y = path(head)
    a = atan2(path(head+1)-path(head-1),2)
    def local(u,v):
        return head+u*cos(a)-v*sin(a),y+u*sin(a)+v*cos(a)
    for side in (-1,1):
        g.line([xy(*local(u,v)) for u,v in [(8,0),(16,0),(21,side*3)]],fill=red,width=3)
    petal(g,head,y,a,11,8,ink)
    for side in (-1,1):
        petal(g,*local(4,side*4),a,1.5,1.5,paper)
    # Activity stays visible even as the snake passes.
    for x,y in active:
        if head-180 < x < head+25:
            im.paste(base.crop((*xy(x-12,y-12),*xy(x+12,y+12))),xy(x-12,y-12))
    return im.resize((1200,388),Image.Resampling.LANCZOS)

palette = frame(.35).quantize(128)
frames = [frame((i/210+.35)%1).quantize(palette=palette,dither=0) for i in range(210)]
frames[0].save('activity.gif',save_all=True,append_images=frames[1:],
               duration=70,loop=0,optimize=False)
