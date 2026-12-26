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
import numpy as np
from math import sin, cos, pi, tau
from PIL import Image, ImageDraw, ImageFont

counts = re.findall(r'>([0-9,]+) contributions? on ', html)
if len(counts) != sum(bool(v) for v in days.values()):
    raise ValueError("Unexpected public contribution count")
total = sum(int(v.replace(',', '')) for v in counts)

# Sum GitHub's public day tooltips by week, including partial weeks.
weeks = np.zeros(53)
cells = re.findall(r'for="contribution-day-component-\d-(\d+)"[^>]*>([\d,]+) contributions? on', html)
for week, value in cells:
    weeks[int(week)] += int(value.replace(',', ''))
if weeks.sum() != total:
    raise ValueError("Weekly totals do not match the public calendar")

W,H = 1200,470
S = 3
paper,ink,red = '#faf9f5','#201e1a','#b62f19'
sheet = Image.new('RGB',(W*S,H*S),paper)
g = ImageDraw.Draw(sheet)

def text(x,y,s,n,colour=ink,anchor='ls'):
    f=ImageFont.truetype('fonts/Newsreader-Regular.ttf',n*S)
    g.text((x*S,y*S),s,font=f,anchor=anchor,fill=colour)

def stroke(points,c,width=1):
    g.line([(round(x*S),round(y*S)) for x,y in points],fill=c,width=round(width*S),joint='curve')

text(48,112,'gemchanger',98)
text(1148,84,f'{total:,}',53,anchor='rs')
text(1148,117,'contributions over the past year',23,anchor='rs')

# The back edge shows weekly counts. Each row increases the smoothing scale.
t=np.linspace(0,52,1021)
u=np.minimum(t.astype(int),51)
f=t-u
weight=(1-np.cos(f*pi))/2
scale=143/max(1,np.sqrt(weeks.max()))
def surface(q):
    sigma=0.2+q*3.3
    delta=np.arange(53)[:,None]-np.arange(53)[None,:]
    w=np.exp(-.5*(delta/sigma)**2)
    z=np.sqrt((w@weeks)/w.sum(axis=1))*scale
    y=292+111*q-(z[u]*(1-weight)+z[u+1]*weight)*(1-.42*q)
    return np.column_stack((t*1020/52+126-76*q,y))
rows=[surface(i/21) for i in range(22)]
for i in range(0,1021,10):
    stroke([row[i] for row in rows],'#a79e90',.8)
for row in rows[1:]:
    stroke(row,ink,1.15)
stroke(rows[0],red,2.4)
for i,amount in enumerate(weeks):
    if amount:
        x,y=rows[0][round(i*1020/52)]
        r=3.6
        g.ellipse(((x-r)*S,(y-r)*S,(x+r)*S,(y+r)*S),fill=red)
for i in range(371):
    day=start+timedelta(days=i)
    if day.day==1 and day<=end and i<355:
        x=50+i/7*1020/52
        stroke([(x,411),(x,416)],'#968b7d')
        text(x,440,day.strftime('%b'),21,'#5f584f','ms')

base=sheet.resize((W,H),Image.Resampling.LANCZOS)
def flower(angle):
    tile=Image.new('RGB',(160,160),paper)
    pen=ImageDraw.Draw(tile)
    for n in range(12):
        a=angle+n*tau/12
        points=[]
        for j in range(36):
            p=j*tau/36
            x,y=69*(.67+.33*cos(p)),8*sin(p)
            points.append((80+x*cos(a)-y*sin(a),80+x*sin(a)+y*cos(a)))
        pen.polygon(points,fill=red)
    pen.ellipse((57,57,103,103),fill=ink)
    return tile.resize((80,80),Image.Resampling.LANCZOS)

def render(t):
    im=base.copy()
    im.paste(flower(t*tau/12),(565,16))
    # A moving nib follows the data without obscuring the curve.
    x,y=rows[0][round(1020*t)]
    r=round(10*min(1,t*18,(1-t)*18))
    if r:
        pen=ImageDraw.Draw(im)
        pen.ellipse((x-r,y-r,x+r,y+r),fill=paper,outline=red,width=2)
        pen.ellipse((x-4,y-4,x+4,y+4),fill=red)
    return im

render(0).save('activity.png')
frames=[render(i/144) for i in range(144)]
frames[0].save('activity.webp',save_all=True,append_images=frames[1:],duration=95,loop=0,lossless=True,method=2)
