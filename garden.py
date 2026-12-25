"""Draw a rolling calendar from the public GitHub profile only."""
from html.parser import HTMLParser
from urllib.request import urlopen
from datetime import date, timedelta
from pathlib import Path
import random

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
out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 260">',
       '<rect width="1200" height="260" fill="#faf9f5"/>']
draw = out.append
def horizon(x):
    return round(80+65*((x-600)/550)**2)
rng = random.Random(42)
for i in range(82):
    x,y = rng.randrange(28,1172),rng.randrange(10,128)
    if y < horizon(x)-25:
        r = rng.choice([1,1,2,3])
        draw(f'<path stroke="#9e9484" stroke-width="1.5" d="M{x-r} {y}h{2*r}m-{r} -{r}v{2*r}"/>')
draw('<circle cx="1020" cy="48" r="21" fill="#b22b19"/><circle cx="1028" cy="41" r="18" fill="#faf9f5"/>')
trees=[]
for i in range(371):
    day=start+timedelta(days=i)
    x=54+21*(i//7)
    y=horizon(x)+14*(i%7)
    level=days.get(day,0)
    color=['#ded9cf','#e1a28b','#d67757','#b22b19','#762414'][level]
    if day in days:
        draw(f'<rect x="{x-6}" y="{y}" width="12" height="10" rx="2" fill="{color}"/>')
    if level:
        h=8+level*4
        trees.append(f'<g transform="translate({x} {y+5})"><path d="M0 1v-8" stroke="#292622" stroke-width="3"/><path fill="{color}" stroke="#faf9f5" d="M0 -{h}l8 {h-5}h-16Z"/></g>')
out.extend(trees)
path='M'+' L'.join(f'{x} {horizon(x)-12}' for x in range(-160,1380,10))
for i in reversed(range(10)):
    fill='#b22b19' if i==0 else '#26231e'
    draw(f'<g><animateMotion dur="16s" begin="{-6+i*.135}s" repeatCount="indefinite" path="{path}"/><rect x="-6" y="-6" width="12" height="12" rx="3" fill="{fill}"/>')
    if not i:
        draw('<circle cx="3" cy="-2" r="1.6" fill="white"/>')
    draw('</g>')
draw('<text x="600" y="232" text-anchor="middle" font-family="monospace" font-size="16" letter-spacing="2" fill="#554f46">PUBLIC ACTIVITY  /  52 WEEKS + CURRENT WEEK</text></svg>')
Path('garden.svg').write_text('\n'.join(out)+'\n',encoding='utf-8')
