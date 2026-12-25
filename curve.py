"""Draw the profile's harmonic curve. Run with Python 3 to write curve.svg."""
from math import cos, sin, tau


def traces(phase=0):
    for j in range(31):
        b = j / 30
        points = []
        for k in range(721):
            a = k * tau / 720
            x = 174*cos(2*a + 0.84*b + 0.12*sin(phase)) + 61*cos(3*a + 1.7*b)
            y = 112*sin(3*a + 1.28*b + 0.15*cos(phase)) + 37*sin(2*a + 1.3)
            points.append((x, y))
        yield ('#b22b19' if j < 3 else '#342f29'), points


if __name__ == '__main__':
    with open('curve.svg', 'w', encoding='utf-8') as out:
        print('<svg xmlns="http://www.w3.org/2000/svg" viewBox="-260 -175 520 350">', file=out)
        print('<rect x="-260" y="-175" width="520" height="350" fill="#faf9f5"/>', file=out)
        for color, points in traces():
            path = ' '.join(f'{x:.2f},{y:.2f}' for x, y in points)
            print(f'<polyline fill="none" stroke="{color}" stroke-width=".65" points="{path}"/>', file=out)
        print('</svg>', file=out)
