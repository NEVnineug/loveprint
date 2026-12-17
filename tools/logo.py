"""Rebuild the LovePrint logo as crisp SVG: low-poly heart (brand crimsons) + 'LOVE / PRINT IS' wordmark
outlined from a Gotham-like geometric face (Montserrat ExtraBold), in the logo grey #5B5B5B."""
import math, random, sys
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
FONT, OUT = sys.argv[1], sys.argv[2]
random.seed(7)
# ---------- low-poly heart ----------
def heart(t):
    x = 16*math.sin(t)**3
    y = 13*math.cos(t) - 5*math.cos(2*t) - 2*math.cos(3*t) - math.cos(4*t)
    return (x, -y)
N = 26
bound = [heart(2*math.pi*i/N) for i in range(N)]
POLY = [heart(2*math.pi*i/400) for i in range(400)]
def inside(p):
    poly = POLY
    x, y = p; c = False
    for i in range(len(poly)):
        x1, y1 = poly[i]; x2, y2 = poly[i-1]
        if (y1 > y) != (y2 > y) and x < (x2-x1)*(y-y1)/(y2-y1+1e-12)+x1: c = not c
    return c
pts = list(bound)
tries = 0
while len(pts) < N+16 and tries < 20000:
    tries += 1
    p = (random.uniform(-15, 15), random.uniform(-12, 17))
    if inside(p) and all(math.dist(p, q) > 3.6 for q in pts): pts.append(p)
# Bowyer-Watson
def circ(a, b, c):
    ax, ay = a; bx, by = b; cx, cy = c
    d = 2*(ax*(by-cy)+bx*(cy-ay)+cx*(ay-by))
    if abs(d) < 1e-12: return (0, 0, 1e18)
    ux = ((ax*ax+ay*ay)*(by-cy)+(bx*bx+by*by)*(cy-ay)+(cx*cx+cy*cy)*(ay-by))/d
    uy = ((ax*ax+ay*ay)*(cx-bx)+(bx*bx+by*by)*(ax-cx)+(cx*cx+cy*cy)*(bx-ax))/d
    return (ux, uy, (ax-ux)**2+(ay-uy)**2)
P = pts + [(-1000, -1000), (1000, -1000), (0, 1000)]
S = len(pts); tris = [(S, S+1, S+2)]
for i in range(S):
    p = P[i]; bad = []
    for t in tris:
        ux, uy, r = circ(P[t[0]], P[t[1]], P[t[2]])
        if (p[0]-ux)**2+(p[1]-uy)**2 < r: bad.append(t)
    edges = {}
    for t in bad:
        for e in ((t[0], t[1]), (t[1], t[2]), (t[2], t[0])):
            k = tuple(sorted(e)); edges[k] = edges.get(k, 0)+1
    tris = [t for t in tris if t not in bad] + [(a, b, i) for (a, b), n in edges.items() if n == 1]
tris = [t for t in tris if max(t) < S]
tris = [t for t in tris if inside(((P[t[0]][0]+P[t[1]][0]+P[t[2]][0])/3, (P[t[0]][1]+P[t[1]][1]+P[t[2]][1])/3))]
pal = ['#EE113B', '#D60E2C', '#C11621', '#A41824', '#881523']
polys = []
for t in tris:
    cx = sum(P[i][0] for i in t)/3; cy = sum(P[i][1] for i in t)/3
    shade = (cx+16)/32*0.55 + (cy+12)/30*0.45 + random.uniform(-0.28, 0.28)
    col = pal[max(0, min(4, int(shade*5)))]
    pts_s = ' '.join(f'{(P[i][0]+17)*1.0:.2f},{(P[i][1]+13.5)*1.0:.2f}' for i in t)
    polys.append(f'<polygon points="{pts_s}" fill="{col}" stroke="{col}" stroke-width=".15" stroke-linejoin="round"/>')
heart_g = ''.join(polys)   # occupies ~ (1..33, 0..31)
HW, HH = 34, 31.5
# ---------- wordmark ----------
f = TTFont(FONT)
if 'fvar' in f:
    from fontTools.varLib.instancer import instantiateVariableFont
    f = instantiateVariableFont(f, {'wght': 800})
gs = f.getGlyphSet(); cmap = f.getBestCmap(); upm = f['head'].unitsPerEm
hm = f['hmtx']
def word(text, size, x0, y0, track=0.0):
    out = []; x = x0; sc = size/upm
    for ch in text:
        g = cmap[ord(ch)]
        pen = SVGPathPen(gs)
        tp = TransformPen(pen, (sc, 0, 0, -sc, x, y0))
        gs[g].draw(tp)
        d = pen.getCommands()
        if d: out.append(d)
        x += hm[g][0]*sc + track*size
    return ' '.join(out), x
grey = '#5B5B5B'
X0 = HW+4.5
_, wp = word('PRINT IS', 11.6, X0, 0, 0.012)
_, wl = word('LOVE', 10, X0, 0, 0.0)
lsize = 10*(wp-X0)/(wl-X0)
d1, w1 = word('LOVE', lsize, X0-0.4, 15.6, 0.0)
d2, w2 = word('PRINT IS', 11.6, X0, 29.6, 0.012)
W = max(w1, w2) + 1
full = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:.1f} {HH}" role="img" aria-label="LovePrint"><title>LovePrint</title><g>{heart_g}</g><path fill="{grey}" d="{d1} {d2}"/></svg>'''
open(f'{OUT}/logo.svg', 'w').write(full)
# white wordmark variant for dark backgrounds
open(f'{OUT}/logo-light.svg', 'w').write(full.replace(f'fill="{grey}"', 'fill="#FFFFFF"'))
mark = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {HW} {HH}">{heart_g}</svg>'
open(f'{OUT}/heart.svg', 'w').write(mark)
open(f'{OUT}/favicon.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-1 -2 36 36">{heart_g}</svg>')
print('ok', W, len(tris))
