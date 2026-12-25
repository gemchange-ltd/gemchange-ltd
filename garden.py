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
out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 202">',
       '<rect width="1200" height="202" fill="#faf9f5"/>',
       '<defs><g id="bloom">']
for n in range(10):
    out.append(f'<ellipse cy="-6" rx="1.3" ry="3.2" transform="rotate({36*n})"/>')
out.append('<circle r="3" fill="#1c1916"/></g></defs>')
for i in range(371):
    day = start + timedelta(days=i)
    if day not in days:
        continue
    x, y = 28+22*(i//7), 35+22*(i%7)
    level = days[day]
    if level:
        size = 0.55 + 0.12*level
        out.append(f'<use href="#bloom" transform="translate({x} {y}) scale({size})" fill="#af2a17"/>')
    else:
        out.append(f'<circle cx="{x}" cy="{y}" r="1.8" fill="#bfb6a8"/>')
out.append('</svg>')
Path('garden.svg').write_text('\n'.join(out)+'\n', encoding='utf-8')
