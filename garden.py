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
noise = np.random.default_rng(31).normal(0,1.8,(H,W))
def rgb(a,b,c):
    return np.stack(np.broadcast_arrays(a,b,c),-1)
def image(data):
    return Image.fromarray(np.clip(data+noise[:,:,None],0,255).astype('uint8'))

glow = np.exp(-abs(depth)/22)
halo = np.exp(-((x-522)**2+(y-51)**2)/1050)
sky = rgb(6+12*glow+halo*11,13+90*glow+halo*37+y*.1,34+147*glow+halo*56+y*.19)
ocean = rgb(5+glow*20,16+glow*132,36+glow*107)
ocean += (np.sin(x*.026+y*.16+np.sin(x*.03))*4)[:,:,None]
sky = np.where((depth>=0)[:,:,None],ocean,sky)
sky[(depth>=0)&(depth<1.6)] = [151,252,230]
stars=[(rng.randrange(W),rng.randrange(128),rng.random()*tau,rng.random()) for _ in range(158)]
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
        draw.ellipse((u-4,v-1,u+4,v+1),fill='#0b343e')
        if not level:
            draw.line((u-1,v-1,u+1,v-1),fill='#497984')
            draw.point((u,v-2),fill='#76b3ae')
            continue
        dark,mid,light=[None,('#07604e','#19ac78','#7de9a6'),('#09614e','#43cd78','#b1f383'),('#954427','#f69a37','#ffdd76'),('#982f35','#f65532','#ffac57')][level]
        draw.line((u,v-5,u,v-1),fill='#693b32')
        h=9+level*2+rng.randrange(3)
        for j in range(h-2):
            w=min(4,int(j*.55)-(1 if j in (4,7,10) else 0))
            w=max(0,w)
            yy=v-h+j
            draw.line((u-w-1,yy,u+w+1,yy),fill='#083945')
            draw.line((u-w,yy,u+w,yy),fill=dark)
            draw.line((u-w,yy,u,yy),fill=mid)
            if j%3: draw.point((u-w,yy),fill=light)
        draw.line((u,v-h,u,v-h+1),fill=light)

# A white fox on the ridge.
fox=['                    #   #  ','                   ### ##  ','##                 ####### ',' ###              ####.### ','  ##########  ###########..','   #####################   ','     #################     ','         ####    ####      ','         ##       ##       ','        ##         ##      ']
for j,line in enumerate(fox):
    for i,c in enumerate(line):
        if c!=' ': draw.point((118+i,148+j),fill='#ffefe0' if c=='#' else '#132336')

def label(s,baseline,size,colour):
    f=ImageFont.truetype('fonts/Newsreader-Regular.ttf',size*2)
    return f,s,baseline,colour
labels=[label('gemchanger',86,53,'#fffaf0'),label(f'{total:,} contributions in the last year',263,15,'#d8eeeb')]
def render(phase):
    wave=67+16*np.sin(x*.019+phase)+12*np.cos(x*.039+phase*.5+y*.008)
    d=wave-y
    curtain=np.exp(-np.abs(d)/32)*np.clip(1+d*.09,0,1)
    curtain*=.54+.25*np.sin(x*.081+y*.014+phase)+.12*np.cos(x*.38+phase)+.09*np.cos(x*.93+y*.023)
    curtain*=.3+.7*np.clip(abs(x-300)/173,0,1)
    curtain[depth>=0]=0
    im=image(sky+rgb(curtain*5,curtain*127,curtain*94))
    g=ImageDraw.Draw(im)
    for u,v,p,r in stars:
        k=int(137+88*sin(p+phase))
        col=(k,k,min(255,k+34))
        if r>.94:
            g.line((u-1,v,u+1,v),fill=col)
            g.line((u,v-2,u,v+2),fill=col)
        g.point((u,v),fill=col)
    for i in range(-16,17):
        for j in range(-16,17):
            if i*i+j*j<=225 and (i-7)**2+(j+5)**2>196:
                g.point((522+i,51+j),fill='#fff6d5')
    im.paste(layer,mask=layer.getchannel('A'))
    im=im.resize((1200,560),Image.Resampling.NEAREST)
    g=ImageDraw.Draw(im)
    for f,s,b,c in labels:
        g.text((600,b*2+3),s,font=f,fill="#061426",anchor="ms")
        g.text((600,b*2),s,font=f,fill=c,anchor='ms')
    return im

still=render(0)
still.save('activity.png')
frames=[render(tau*2*i/72) for i in range(72)]
frames[0].save('activity.webp',save_all=True,append_images=frames[1:],duration=125,loop=0,quality=84,method=3)
