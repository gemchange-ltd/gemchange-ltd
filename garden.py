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
    html = response.read().decode()
    parser.feed(html)
days = parser.days
if len(days) < 350:
    raise ValueError('Incomplete calendar')
end = max(days)
start = end - timedelta(days=(end.weekday()+1)%7 + 52*7)
import re
import random
import numpy as np
from math import sin, cos, pi, tau
from PIL import Image, ImageDraw, ImageFont

counts = re.findall(r'>([0-9,]+) contributions? on ', html)
if len(counts) != sum(bool(v) for v in days.values()):
    raise ValueError("Unexpected public contribution count")
total = sum(int(v.replace(',', '')) for v in counts)
W,H = 600,280
rng = random.Random(192)
y,x = np.mgrid[:H,:W].astype('float32')
ground = 136 + (x-300)**2/1910
depth = y-ground
noise = np.random.default_rng(31).normal(0,1.1,(H,W))
def rgb(a,b,c):
    return np.stack(np.broadcast_arrays(a,b,c),-1)
def image(data):
    return Image.fromarray(np.clip(data+noise[:,:,None],0,255).astype('uint8'))

# Warm paper, two layers of stippled hills and a curved ink foreground.
paper = np.array([250,249,245])
sky = np.broadcast_to(paper,(H,W,3)).copy()
grain = np.random.default_rng(83).random((H,W))
for k in range(2):
    ridge = 124 + 18*k + 10*np.sin(x*.032+k*9)+7*np.sin(x*.081+k)+3*np.sin(x*.17)+1.2*np.sin(x*.82)
    ridge += 21*np.exp(-((x-305)/148)**2)-12*(x/600)**3
    mask = (y>ridge) & (grain<(.16+.18*k)*np.exp(-(y-ridge)/35))
    sky[mask] = [161-39*k,155-40*k,141-37*k]
sky[depth>=0] = [27,26,23]
sky[(depth>=0)&(depth<1)] = [86,82,73]
sky[(depth>1)&(grain<.08*np.exp(-depth/44))] = [82,77,68]
background=image(sky)
layer=Image.new('RGBA',(W,H))
draw=ImageDraw.Draw(layer)
# One column per week, Sunday at the horizon.
for row in range(7):
    for week in range(53):
        day=start+timedelta(days=week*7+row)
        if day not in days: continue
        u=round(300+(week-26)*(9.85+.07*row))
        v=round(144+(u-300)**2/1910+row*11)
        level=days[day]
        draw.ellipse((u-4,v-1,u+4,v+1),fill='#181713')
        if not level:
            draw.line((u-1,v-1,u+1,v-1),fill='#716e63')
            draw.point((u,v-2),fill='#9e9886')
            continue
        dark,mid,light=[None,('#918a78','#ded7c4','#fffbed'),('#b69067','#f0ca91','#fff2d1'),('#952c1b','#d74b28','#ff9465'),('#aa2414','#fa5326','#ffbc8b')][level]
        draw.line((u,v-5,u,v-1),fill='#b49d77')
        h=9+level*2+rng.randrange(3)
        for j in range(h-2):
            w=min(4,int(j*.55)-(1 if j in (4,7,10) else 0))
            w=max(0,w)
            yy=v-h+j
            draw.line((u-w-1,yy,u+w+1,yy),fill='#211e1b')
            draw.line((u-w,yy,u+w,yy),fill=dark)
            draw.line((u-w,yy,u,yy),fill=mid)
            if j%3: draw.point((u-w,yy),fill=light)
        draw.line((u,v-h,u,v-h+1),fill=light)

# A red fox on the ridge.
fox=['                    #   #  ','                   ### ##  ','##                 ####### ',' ###              ####.### ','  ##########  ###########..','   #####################   ','     #################     ','         ####    ####      ','         ##       ##       ','        ##         ##      ']
for j,line in enumerate(fox):
    for i,c in enumerate(line):
        if c!=' ': draw.point((100+i,146+j),fill='#b52c19' if c=='#' else '#211e1b')

def label(s,baseline,size,colour):
    f=ImageFont.truetype('fonts/Newsreader-Regular.ttf',size*2)
    return f,s,baseline,colour
labels=[label('gemchanger',84,60,'#191815'),label(f'{total:,} contributions in the last year',261,15,'#faf9f5')]

def flower(g,x,y,r,angle):
    for n in range(12):
        a=angle+n*tau/12
        points=[]
        for j in range(28):
            t=j*tau/28
            u,v=r*(.67+.34*cos(t)),r*.115*sin(t)
            points.append((round(x+u*cos(a)-v*sin(a)),round(y+u*sin(a)+v*cos(a))))
        g.polygon(points,fill='#b52c19')
    d=round(r*.34)
    g.ellipse((x-d,y-d,x+d,y+d),fill='#191815')

def render(phase):
    im=background.copy()
    g=ImageDraw.Draw(im)
    for i in range(5):
        u=round((phase/tau*720-60+i*14)%720-60)
        v=round(115+4*sin(phase*3)+abs(i-2)*4)
        lift=round(2*sin(phase*18+i))
        g.line([(u-3,v-lift),(u,v+1),(u+3,v-lift)],fill='#39332c')
    im.paste(layer,mask=layer.getchannel('A'))
    im=im.resize((1200,560),Image.Resampling.NEAREST)
    g=ImageDraw.Draw(im)
    for f,s,b,c in labels:
        g.text((600,b*2),s,font=f,fill=c,anchor='ms')
    flower(g,1009,119,55,phase/12)
    flower(g,262,78,27,-phase/12)
    return im

still=render(0)
still.save('activity.png')
frames=[render(tau*i/120) for i in range(120)]
frames[0].save('activity.webp',save_all=True,append_images=frames[1:],duration=100,loop=0,lossless=True,method=2)
