"""The Old Oven: cast iron, broad, on four short legs, and its door is its mouth. It has looked forward to home for 399 cases and is not angry but offended.

heat, 0 to 1, climbs through its five plates from below: black, brown, orange, yellow, and nearly white. It never turns red, for red is the cloth.
door, 0 to 1: shut or folded down. The glass at its side has twelve lines and shows the heat without a number."""
import numpy as np
from clock import R, drum, pose, sheet
from raster import crag, hexc, lerp, mix, rot, slab
from depot import line
from snow import WINTER
from tide import BASE, Figure, eye, sleepy

MATS = WINTER | {
    'cast':   (R('1c2030', '363c50', '5c6478', '8c94a4', 'c8d0d8'), .35, .03),
    'cast1':  (R('2c2028', '54382c', '885834', 'b88048', 'ecc080'), .35, .04),
    'cast2':  (R('6c3814', 'a85c1c', 'e08c2c', 'fcb850', 'ffe49c'), .3, .1),
    'cast3':  (R('c87418', 'f4a028', 'ffc850', 'ffe890', 'fffcd8'), .2, .3),
    'cast4':  (R('ffc850', 'ffe078', 'fff0b0', 'fffce4', 'ffffff'), 'glow'),
    'trimc':  (R('201c2c', '40404c', '70706c', 'a8a48c', 'e4dcb8'), .4, .04),
    'glass':  (R('4c6070', '8ca4b0', 'c8dce0', 'f4ffff'), .6, .1),
    'embers': (R('f08020', 'ffb038', 'ffe078', 'fffcd0'), 'glow'),
    'cloth':  (R('5c4438', '94705c', 'd4b48c', 'f4e4c0'), .1, .08),
    'burnt':  (R('241418', '40242c', '644438'), .05),
    'crust':  (R('5c2c14', '945020', 'cc8434', 'f0b860', 'ffe4a4'), .2, .06),
    'steam':  (R('a8b8cc', 'd0dcec', 'f0f8ff', 'ffffff'), 0, .4),
    'cavity': (R('0c0c18', '1c1824'), 0, 0),
}
SIZE = W, H, OX, OY = 240, 212, 130, 14
REST = BASE | dict(lean=0, heat=0., door=0., hop=0., loaf=0., steam=0., rock=0., eyes='tired')
PLATES = 5


def heated(heat, i): return 'cast' + ('', '1', '2', '3', '4')[int(np.clip(heat * 5.6 - i * .75 + .2, 0, 4))]


def draw(p):
    f = Figure(p, SIZE, 1.3, yaw=52, pitch=12); c, T = f.c, f.T; t = p['phase'] * 6.283; hot = p['heat']; q = f.q; at = lambda *v: f.o + T @ (np.array(v, float) * (f.w, q, f.w)); L = lambda a, b, tone: line(c, at(*a), at(*b), tone)
    for x in (-14, 15):                                                                          # four bent legs with paws of brass
        for z in (-21, 21): a = at(x, 11, z); g = np.array([x * 1.2, 0, z * 1.1]) + f.o * (1, .55 if f.o[1] > 0 else 0, 1); c.tube([a, lerp(a, g, .45) + (np.sign(x) * 2.4, 1, 1.4 * np.sign(z)), g + (0, 3, 0)], [4.6, 3.4, 2.6], 'cast' if hot < .5 else heated(hot * .6, 0)); c.blob(g + (.8, 2, 0), (4.4, 2.4, 3.8), 'brass')
    y = 13
    for i in range(PLATES):                                                                      # the body, one plate on the other, and every plate glows for itself
        m = heated(hot, i); w = (1.05, 1, 1, 1, 1.03)[i]; c.hull(at(0, y + 4.6, 0), slab(18 * w, 4.5, 26 * w, 2.2), m, R=T)
        for z in np.linspace(-23, 23, 7): c.mark(at(18.6 * w, y + 1.8, z), 1 if hot < .4 else -1)
        for x in (-13, 0, 13): c.mark(at(x, y + 1.8, 26.6 * w), 1 if hot < .4 else -1)
        y += 9.1
    top = y; c.hull(at(0, top + 1.2, 0), slab(20.6, 1.8, 28.4, .8), 'trimc', R=T)
    for x, z, r in ((3, 12, 8), (3, -10, 7)): c.hull(at(x, top + 3.2, z), drum(.6, r, 18), 'cast', R=T); [c.hull(at(x, top + 3.7, z), drum(.4, r * k, 18), m, R=T) for k, m in ((.72, 'trimc'), (.4, heated(hot, 4) if hot > .3 else 'cast'))]    # rings for the pots
    c.tube([at(-12, top + 2, -14), at(-12, top + 13, -14)], [5.2], 'cast' if hot < .75 else 'cast1'); [c.hull(at(-12, top + k, -14), drum(1, 6.4, 14), 'trimc', R=T) for k in (4, 12)]; c.tube([at(-12, top + 13, -14), at(-12, top + 21, -14), at(-9, top + 25, -14)], [5.2, 5], 'cast' if hot < .85 else 'cast1'); c.hull(at(-9.6, top + 29.6 + 1.6 * p['steam'] * abs(np.sin(t)) + 12 * p['loaf'] * (1.5 - p['loaf']), -14), drum(1.1, 8.2, 14), 'trimc', R=T @ rot('z', -8 + 6 * p['steam'] * np.sin(t))); c.hull(at(-9.8, top + 32 + 1.6 * p['steam'] * abs(np.sin(t)) + 12 * p['loaf'] * (1.5 - p['loaf']), -14), drum(1.4, 4.6, 14), 'trimc', R=T @ rot('z', -8)); c.tube([at(-9.4, top + 25, -14), at(-9.6, top + 29, -14)], [1.3], 'cast')                                                  # a crooked pipe with a hat
    # its face: two draught wheels for eyes, with lids of iron
    X = 18.6; lid = {'tired': .52, 'open': .16, 'fierce': .40, 'shut': 1.}[p['eyes']]
    for s in (-1, 1):
        e = np.array([X + .6, 47.6, 11.4 * s]); K = T @ rot('z', 90); c.hull(at(*e), drum(1.4, 6.8, 16), 'brass', R=K); c.hull(at(*(e + (1.2, 0, 0))), drum(.7, 5.2, 16), 'embers' if hot > .35 else 'cream', R=K)
        if p['eyes'] != 'shut': c.dot(at(*(e + (2.4, -1, .6 * -s))), 4, 5, (36, 20, 28)); c.dot(at(*(e + (2.4, -1, .6 * -s))), 1, 2, (255, 252, 236), dx=-1, dy=-1)
        tilt = {'fierce': 20, 'tired': -30, 'open': -6, 'shut': 0}[p['eyes']]; c.hull(at(*(e + (2, 5.6 - 5.2 * lid, 0))), slab(1.6, 5.4 * lid, 6.8, .8), 'cast' if hot < .8 else 'cast1', R=T @ rot('x', -tilt * s))
        for k in range(8): c.mark(at(X + 2.4, 47.6 + 6.2 * np.sin(k * .785), 11.4 * s + 6.2 * np.cos(k * .785)), -2)
    # the door
    metal = 'brass' if hot < .45 else 'cast1'
    d = p['door']; yb, hh, ww = 17.4, 10.4, 17.; D = T @ rot('z', -104 * d)
    c.hull(at(X - .4, yb + hh, 0), slab(1.6, hh + 2.6, ww + 2.8, 1.2), 'trimc', R=T)
    if d > .05:
        c.hull(at(X + .9, yb + hh, 0), slab(.7, hh, ww, 2), 'cavity' if hot < .12 else 'embers', R=T)
        for k in (.36, .72): c.tube([at(X + 2, yb + 2 * hh * k, -ww + 1), at(X + 2, yb + 2 * hh * k, ww - 1)], [.8], 'trimc')                                                                # two racks
        [c.blob(at(X + 1.6, yb + 1.8 + 1.5 * (i % 2), -13 + 4.4 * i), (1.2, 2.4 + (i % 3), 2.8), 'burnt' if hot < .12 else 'air') for i in range(7)]
    hinge = at(X + 1.4, yb - .4, 0); dq = lambda *v: hinge + D @ np.array(v, float); m = heated(hot * (.86 if d < .4 else .7), 1); c.hull(dq(1.2, hh, 0), slab(1.5, hh, ww, 1.6), m, R=D)
    face = 2.9; [c.mark(dq(face, 1.6 + (2 * hh - 3.2) * j, z), -2) for j in (0, 1) for z in np.linspace(-ww + 1.6, ww - 1.6, 44)]; [c.mark(dq(face, v, z), -2) for z in (-ww + 1.6, ww - 1.6) for v in np.linspace(1.6, 2 * hh - 1.6, 26)]
    [c.tube([dq(face, 4 + 2.1 * i, 0), dq(face + .5, 5.8 + 2.1 * i, 3.6 * s)], [1.1, .7], metal, new=True) for i in range(4) for s in (-1, 1)]; c.tube([dq(face, 2.6, 0), dq(face + .3, 13.4, 0)], [.7], metal)                                          # an ear of wheat, cast long ago
    sad = -3.2 if p['eyes'] in ('tired', 'fierce') else 1.6; c.tube([dq(face + 1.4 - .3 * abs(z) / 6, 2 * hh - 3.2 + sad * (z / 11) ** 2, z) for z in np.linspace(-11, 11, 13)], [1.6], metal); [c.tube([dq(1.6, 2 * hh - 3.2 + sad, z), dq(face + 1.4, 2 * hh - 3.2 + sad, z)], [1.3], metal) for z in (-11, 11)]                                          # the handle is a mouth with its corners down
    for z in (-12, 12): c.hull(at(X + 2.2, yb - .6, z), slab(1.6, 1.8, 3, .5), 'brass', R=T)
    # a rail, and on it the pot holder that somebody made for it
    c.tube([at(X + 1, 41.4 - .2, 30), at(X - 30, 41, 30)], [1.2], 'brass'); [c.tube([at(X - k, 41, 26), at(X - k, 41, 30)], [1], 'brass') for k in (2, 28)]; P = T @ rot('x', 5 + 4 * np.sin(t)); g = at(X - 21, 41, 31.4); c.tube([g, g + P @ np.array([0, -4, 0])], [.8], 'cloth'); c.hull(g + P @ np.array([0, -9, .4]), slab(5.6, 5.6, 1.2, .8), 'cloth', R=P @ rot('z', 45 * 0)); [c.mark(g + P @ np.array([a, b, 1.8]), hexc('70a8a0')) for a in np.linspace(-4.4, 4.4, 14) for b in (-5, -13)]; c.hull(g + P @ np.array([3.4, -12.4, .8]), crag(3, 3, 3, 1.4, 14, .1), 'burnt', R=P)
    # the glass with its twelve lines
    a, b = at(X - 6, 17, 28.4), at(X - 6, 44 - 6, 28.4); c.hull(lerp(a, b, .5), slab(3.4, 12.6, 1.4, .6), 'brass', R=T); up = lambda k, o=0: lerp(a, b, .02 + .96 * k) + T @ np.array([o, 0, 1.6]); c.tube([up(0), up(1)], [1.3], 'glass'); c.blob(up(0), 2.4, 'embers' if hot > .02 else 'glass'); hot > .02 and c.tube([up(0, 0) + T @ np.array([0, 0, .5]), up(hot) + T @ np.array([0, 0, .5])], [1.4], 'embers'); [c.mark(up((k + .5) / 12, 2.4) + T @ np.array([0, 0, .2]), -2) for k in range(12)]
    if p['loaf'] > 0: k = p['loaf']; g = at(-8 + 52 * k, top + 34 + 30 * np.sin(2.4 * k), -14 + 14 * k); V = T @ rot('z', -30 * k); c.blob(g, (8.4, 5.6, 6), 'crust', R=V); [c.tube([g + V @ np.array([x - 1.6, 5.2, -3]), g + V @ np.array([x + 1.6, 5.2, 3])], [.9], 'cream', new=True) for x in (-4, 0, 4)]
    puff = p['steam'] + (.55 if hot > .55 else 0)
    if puff > 0:                                                                                 # rain that never reaches it
        g = np.random.default_rng(5)
        for i in range(int(5 + 9 * puff)): k = (g.random() + p['phase']) % 1; x, z = g.uniform(-14, 14), g.uniform(-22, 22); c.blob(at(x + 5 * k, top + 6 + 26 * k, z + 3 * np.sin(6 * k)), (1.6 + 4.4 * k * (1 - .4 * k)) * (.6 + .4 * puff), 'steam', new=i == 0)
        if p['steam'] > .5: [c.blob(at(X + 8 + 8 * i, 30 + 3 * i + 5 * np.sin(i * 2 + t), 7 * np.sin(i * 1.7)), 5 + 1.6 * i, 'steam', new=i == 0) for i in range(4)]
    if p['sleep'] >= 0: sleepy(c, at(8, top + 14, 10), p['sleep'])
    mouth = at(X + 6, yb + hh, 0); return f.finish(MATS, mouth, at(X + 10, yb + hh, 0), mouth, ember=(255, 170, 70) if hot > .3 else hexc('90a8c8'))


def frames(heat=0.):
    P = lambda **kw: pose(REST, **(dict(heat=heat) | kw)); idle = [P(phase=i / 6, squash=1 + .012 * np.sin(i * 1.047), eyes='shut' if i == 5 else 'tired') for i in range(6)]; first = idle[0]; go, back = sheet(first, mix)
    A = dict(footN=(0, 0, 0)); F = dict(idle=idle); lean = lambda v, x=0, y=0, **kw: P(lean=v, pos=(x, y, 0), eyes='fierce', **kw)
    F['wind'] = go(lean(-9, -6, 1)); hit = lean(11, 14, -1); F['slash'] = [hit, hit | dict(squash=.96)] + back(hit)
    F['gather'] = go(lean(-5, -3, squash=1.05, steam=.4)); F['steam'] = [lean(0, 2 * (-1) ** i, squash=1.04 + .02 * (i % 2), steam=.5 + .1 * i, phase=i / 6) for i in range(5)]
    F['open'] = [P(door=1., eyes='open', phase=i / 6, steam=1. if i < 1 else .3) for i in range(6)]; F['loaf'] = [P(eyes='fierce', loaf=k, lean=4, steam=.4) for k in (.2, .6, 1.)]
    hurt = P(lean=-9, pos=(-8, 2, 0), eyes='shut', door=.3); F['hurt'] = [hurt, mix(hurt, first, .5) | dict(eyes='shut')]; d = P(eyes='shut', door=.18, lean=3, squash=.97, heat=min(heat, .1)); F['down'] = [mix(hurt, d, .6) | dict(eyes='shut'), d, d | dict(sleep=.1), d | dict(sleep=.5)]; return F
