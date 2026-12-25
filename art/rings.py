"""Paints the rings, their chain, the gems and the material into
assets/rings.png. Run from anywhere: python3 art/rings.py

The sheet: two rows of rings (gold for the attack, silver for the rest), one
column for each gem in the order of core.Gems, then an empty socket, a ring
without one and the white edges of a selected ring with and without a socket. Below them the chain, the
loop a ring hangs on, the cut gems, the raw ones and scrap. The places are
repeated in workshop.go.
"""
import os
import numpy as np
from PIL import Image
import hero
from raster import Canvas, hexc

HERE = os.path.dirname(os.path.abspath(__file__))
ramp = lambda *c: [hexc(x) for x in c]
GEMS = {'amber': ramp('7a3208', 'c8641a', 'ffa437', 'ffd070', 'fff3c4'), 'ruby': ramp('5a0c1c', 'a81a28', 'f03a30', 'ff7a62', 'ffd8c4'),
        'tiger': ramp('3a1c10', '6a3a1c', '9a6228', 'c98a3a', 'e8b860'), 'moon': ramp('17504e', '35938a', '7fe0c3', 'b8f5de', 'f4fffa'),
        'sapphire': ramp('101c5c', '2444b0', '4a80f0', '90c0ff', 'e8f6ff'),
        'opal': ramp('4c2a78', '9a5cc8', 'f08cc8', '9cf0e4', 'ffffff'),
        'none': ramp('1c1626', '282036', '342a46', '443858', '5a4c70')}
MATS = dict(hero.MATS, silver=(ramp('3c3a54', '6a6a8a', 'a4a6c0', 'd8dae6', 'ffffff'), .6))
MATS |= {name: (colors, .7) for name, colors in GEMS.items()}
circle = lambda n: np.linspace(0, 2 * np.pi, n)

def stone(c, gem, cy, z, w, h):
    """A cut gem: eight facets around a flat top."""
    ts = np.arange(8) * np.pi / 4 + np.pi / 8
    o = [(w * np.cos(t), cy + h * np.sin(t), z) for t in ts]
    i = [(w * .55 * np.cos(t), cy + h * .55 * np.sin(t), z + 3) for t in ts]
    c.new()
    for k in range(8):
        t, j = (k + 1) * np.pi / 4, (k + 1) % 8
        c.poly([o[k], o[j], i[j], i[k]], gem, normal=(np.cos(t) * .9, np.sin(t) * .9, .35), new=False)
    c.poly(i, gem, normal=(.35, .55, .75), new=False)
    if gem == 'tiger':  # the slit of an eye, or it looks like an amber
        for y in range(-5, 6): c.dot((0, cy + y, z + 5), 2 if abs(y) < 4 else 1, 1, hexc('2a100c'))

def ring(gem, attack):
    """A ring as it hangs: the stone is heavy and points down. The hole holds the picture of the skill."""
    c, r, metal = Canvas(80, 84, 40, 48, yaw=0, pitch=0), 27, 'trim' if attack else 'silver'
    c.tube([(r * np.cos(t), r * np.sin(t), 0) for t in circle(60)], [4.6 if attack else 3.4] * 2, metal)
    if attack:  # wings like the guard of a sword
        for s in (-1, 1): c.tube([(s * (r + 1), -2, 1), (s * (r + 6), 1, 1), (s * (r + 8), 8, 1)], [3.8, 2.8, 1], metal)
    c.blob((0, -r - 2, 2), (12, 5.5, 5), metal)
    if gem is None:  # a plain plate, nothing to set a gem in
        c.blob((0, -r - 5, 4), (9, 6, 5), metal)
        return c.finish(MATS, 1)[0]
    for s in (-1, 1): c.tube([(s * 8.5, -r - 2, 6), (s * 9, -r - 9, 6)], [1.9, 1.3], metal)
    stone(c, gem, -r - 8, 9, 9, 8)
    return c.finish(MATS, 1)[0]

def edge(img):
    """The white line around a ring."""
    a = img[..., 3] > 0
    grown = np.zeros_like(a)
    for dx in range(-2, 3):
        for dy in range(-2, 3): grown |= np.roll(a, (dy, dx), (0, 1))
    yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]
    out = np.zeros(a.shape + (4,), np.uint8)
    out[grown & ~a & ((xx - 40) ** 2 + (yy - 36) ** 2 >= 27 ** 2)] = 255
    return out

def sag(x): return 62 + 26 * (1 - ((x - 320) / 320) ** 2)

def chain():
    c = Canvas(320, 100, 0, 0, yaw=0, pitch=0)
    for k, x in enumerate(np.linspace(-6, 646, 40)):
        a = np.arctan2(sag(x - .1) - sag(x + .1), .2)
        at = lambda u, v, w: (x / 2 + u * np.cos(a) - v * np.sin(a), 100 - sag(x) / 2 + u * np.sin(a) + v * np.cos(a), w)
        if k % 2: c.tube([at(-5, 0, 3), at(5, 0, 3)], [1.7, 1.7], 'trim')  # a link from its side
        else: c.tube([at(6 * np.cos(t), 3.6 * np.sin(t), 0) for t in circle(24)], [1.4, 1.4], 'trim')
    return c.finish(MATS, 1)[0]

def loop():
    c = Canvas(20, 39, 10, 4, yaw=0, pitch=0)
    c.tube([(4.2 * np.cos(t), 15.5 + 15.5 * np.sin(t), 0) for t in circle(24)], [1.7, 1.7], 'trim')
    return c.finish(MATS, 1)[0]

def cut(gem):
    c = Canvas(24, 24, 12, 12, yaw=0, pitch=0)
    stone(c, gem, 0, 0, 10, 9)
    return c.finish(MATS, 1)[0]

def raw(gem):
    """Uncut splinters."""
    c = Canvas(24, 24, 12, 4, yaw=0, pitch=0)
    for x, h, lean in ((-5, 8, -3), (5, 10, 3), (0, 15, 0)):
        c.new()
        c.poly([(x - 3, 0, h), (x, -2, h + 1), (x + lean, h, h)], gem, normal=(-.7, .3, .6), new=False)
        c.poly([(x, -2, h + 1), (x + 3.5, 0, h), (x + lean, h, h)], gem, normal=(.8, -.2, .4), new=False)
    return c.finish(MATS, 1)[0]

def scrap():
    c = Canvas(24, 24, 12, 6, yaw=0, pitch=0)
    c.tube([(-8, 0, 0), (7, 3, 0)], [2.6, 2.6], 'silver')
    c.tube([(-5, 8, 3), (6, -1, 3)], [2.2, 2.2], 'silver')
    c.tube([(3 + 4 * np.cos(t), 8 + 4 * np.sin(t), 5) for t in circle(16)], [1.6, 1.6], 'silver')
    return c.finish(MATS, 1)[0]

sheet = np.zeros((220, 800, 4), np.uint8)
def put(img, x, y): sheet[y:y + img.shape[0], x:x + img.shape[1]] = img
for row, attack in enumerate((True, False)):
    for col, gem in enumerate([*GEMS, None]): put(ring(gem, attack), col * 80, row * 84)
    put(edge(ring('none', attack)), 640, row * 84)
    put(edge(ring(None, attack)), 720, row * 84)
put(chain()[25:52], 0, 168)
put(loop(), 320, 168)
for i, gem in enumerate(list(GEMS)[:-1]):
    put(cut(gem), 344 + i * 24, 168)
    put(raw(gem), 344 + i * 24, 192)
put(scrap(), 488, 168)
Image.fromarray(sheet, 'RGBA').save(os.path.join(HERE, '..', 'assets', 'rings.png'), optimize=True)
