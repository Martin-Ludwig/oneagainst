"""Paints the signs of the maps into assets/map_signs.png and writes signart.go.

python3 art/signs.py && gofmt -w signart.go

All of them are built alike: a dark edge of two pixels, a pale ring of two, a face that is lit from
above, and on it a pale thing with an edge of its own. Every size is painted, nothing is scaled.
"""
import math, os
import numpy as np
import menu
from build import save
from raster import hexc

INK, PALE = hexc('120d1a'), hexc('fbefd5')
AMBER, BLUE, GOLD = (('ffc66a', 'ffa53a', 'd97a24'), ('6cacf8', '3e84ec', '2a5cb8'), ('ffe690', 'ffd04c', 'd99a2c'))
STEEL, WOOD = ('ffffff', 'd4dcec', '8c98b8'), ('ffd27a', 'c8803c', '7c4424')
FINE = 4                                                        # points in a pixel, for the shapes


def grown(m, n=1):
    for _ in range(n): p = np.pad(m, 1); m = (p[1:-1, 1:-1] | p[:-2, 1:-1] | p[2:, 1:-1] | p[1:-1, :-2] | p[1:-1, 2:])
    return m


class Sign:
    def __init__(s, w, h): s.w, s.h = w, h; s.a = np.zeros((h, w, 4), np.uint8); y, x = np.mgrid[0:h * FINE, 0:w * FINE]; s.x, s.y = (x + .5) / FINE - w / 2, (y + .5) / FINE - h / 2

    def mask(s, m): return m.reshape(s.h, FINE, s.w, FINE).mean((1, 3)) > .5

    def fill(s, m, c): s.a[m] = (*c, 255)

    def lit(s, m, tones):
        """In the middle tone, with a light row above and a dark one below."""
        light, mid, dark = map(hexc, tones); up, down = np.zeros_like(m), np.zeros_like(m); up[1:], down[:-1] = m[:-1], m[1:]
        s.fill(m, mid); s.fill(m & ~down, dark); s.fill(m & ~up, light)

    def plate(s, m, tones, far=6):
        """The face inside of its ring and its edge, m is the face."""
        s.fill(grown(m, 4), INK); s.fill(grown(m, 2), PALE); s.lit(m, tones); low = m & (np.mgrid[0:s.h, 0:s.w][0] > s.h / 2 + far); s.fill(low, hexc(tones[2]))
        y = np.mgrid[0:s.h, 0:s.w][0]; s.fill(m & (y > s.h / 2 + far - 3) & (y <= s.h / 2 + far) & ((np.mgrid[0:s.h, 0:s.w].sum(0)) % 2 == 0), hexc(tones[2]))

    def thing(s, *parts):
        """Parts of (shape, tones) with one dark edge around all of them."""
        ms = [(s.mask(m), t) for m, t in parts]; every = np.any([m for m, _ in ms], 0); s.fill(grown(every), INK)
        for m, t in ms: s.lit(m, t)


def rounded(s, r, corner): x, y = np.maximum(abs(s.x) - r + corner, 0), np.maximum(abs(s.y) - r + corner, 0); return np.hypot(x, y) < corner
def bar(s, a, b, r0, r1=None):
    a, b = np.array(a, float), np.array(b, float); d = b - a; t = np.clip(((s.x - a[0]) * d[0] + (s.y - a[1]) * d[1]) / (d @ d), 0, 1)
    return np.hypot(s.x - a[0] - t * d[0], s.y - a[1] - t * d[1]) < r0 + ((r0 if r1 is None else r1) - r0) * t


def swords(s, k):
    out = []
    for m in (-1, 1):
        p = lambda x, y: (m * x * k, y * k)
        out += [(bar(s, p(-4, 4), p(11.5, -11.5), 1.9 * k, 1.1 * k), STEEL), (bar(s, p(-11, 11), p(-5, 5), 1.5 * k), WOOD), (bar(s, p(-8.5, 2), p(-2, 8.5), 1.4 * k), GOLD)]
    for i in (0, 3): s.thing(*out[i:i + 3])


def fight(r, k): s = Sign(2 * r + 8, 2 * r + 8); s.plate(s.mask(rounded(s, r, max(3, r // 5))), AMBER, r * .45); swords(s, k); return s


def quiet(r, what, k):
    s = Sign(2 * r + 8, 2 * r + 8); s.plate(s.mask(np.hypot(s.x, s.y) < r), BLUE, r * .45); x, y = s.x / k, s.y / k; pale = ('ffffff', 'fbefd5', 'd8c4a0')
    if what == 'house': s.thing(((abs(x) < 7) & (y > -1) & (y < 9) & ~((abs(x) < 2.2) & (y > 3)), pale), ((y > -9) & (y < 0) & (abs(x) < y + 10.5), ('ff9c78', 'e06848', 'a83c34')))
    else:
        hull = (np.hypot((x - .5) / 11.5, (y - 2) / 5.6) < 1); s.thing((hull, pale), ((x < -6) & (x > -11.5) & (y > -8 - (x + 11.5) * -.9) & (y < 1), ('ff9c78', 'e06848', 'a83c34')), (np.hypot((x + 1) / 4.6, (y + 3.2) / 3.6) < 1, pale))
        for at in (-4, 0): s.fill(s.mask(np.hypot(x - at, y - 2) < 1.5), hexc('2a5cb8'))
        s.fill(s.mask(hull & (x > 6) & (y < 4)), hexc('58c8e0'))
    return s


def pin():
    """The point of a round sign, it lies below."""
    s = Sign(28, 16); s.fill(s.mask((abs(s.x) < 5.5 - s.y) & (s.y > -8)), INK); s.fill(s.mask((abs(s.x) < 2.8 - s.y) & (s.y > -8)), PALE); return s


def check():
    s = Sign(34, 28); tones = ('fff6b0', 'ffd452', 'd99a2c'); s.fill(grown(s.mask(bar(s, (-10, 1), (-3, 8), 2.6) | bar(s, (-3, 8), (11, -8), 2.6)), 2), INK)
    s.lit(s.mask(bar(s, (-10, 1), (-3, 8), 2.6) | bar(s, (-3, 8), (11, -8), 2.6)), tones); return s


def wanted():
    s = Sign(30, 30); m = s.mask(np.hypot(s.x, s.y) < 9); s.plate(m, GOLD, 4); s.fill(s.mask((abs(s.x) < 1.9) & (s.y > -6.5) & (s.y < 1.5) | (np.hypot(s.x, s.y - 4.8) < 1.9)), INK); return s


def ready():
    s = Sign(30, 30); s.plate(s.mask(np.hypot(s.x, s.y) < 10), AMBER, 4); turn = np.arctan2(s.x, -s.y) % (2 * math.pi / 5); near = np.minimum(turn, 2 * math.pi / 5 - turn)
    s.fill(s.mask(np.hypot(s.x, s.y) < 7.6 - 5.2 * near / (math.pi / 5) ** 1.), INK); return s


def lock():
    s = Sign(36, 42); x, y = s.x, s.y; ring = (abs(np.hypot(x, np.minimum(y + 6, 0)) - 7.5) < 2.2) & (y < 2); body = (abs(x) < 11.5) & (y > 0) & (y < 16)
    both = s.mask(ring | body); s.fill(grown(both, 2), INK); s.lit(s.mask(ring), STEEL); s.lit(s.mask(body), ('f4f0ff', 'c0bcd8', '807c9c')); s.fill(s.mask(body & (y > 13)), hexc('807c9c'))
    s.fill(s.mask((np.hypot(x, y - 6) < 2.6) | (abs(x) < 1.4) & (y > 6) & (y < 12)), INK); return s


def pointer():
    s = Sign(38, 38); shape = (abs(s.x) < 5.5) & (s.y > -14) & (s.y < 2) | (s.y > 0) & (abs(s.x) < 14 - s.y) & (abs(s.x) < 13); m = s.mask(shape); s.fill(grown(m, 4), INK); s.fill(grown(m, 2), PALE); s.lit(m, AMBER); return s


def model(img):
    """A large sign of the menus, cut out, with the same dark edge."""
    m = img[..., 3] > 110; y, x = np.where(m); s = Sign(int(x.max() - x.min()) + 3, int(y.max() - y.min()) + 3); cut = np.pad(img[y.min():y.max() + 1, x.min():x.max() + 1], ((1, 1), (1, 1), (0, 0))); m = cut[..., 3] > 110
    s.fill(grown(m), INK); s.a[m] = cut[m]; return s


def stop(r): s = Sign(2 * r + 9, 2 * r + 9); m = s.mask(abs(s.x) + abs(s.y) < r); s.fill(grown(m, 2), INK); s.lit(m, ('ffffff', 'fbefd5', 'd8c4a0')); return s


if __name__ == '__main__':
    signs = dict(fight=fight(20, 1.25), fight_guide=fight(16, 1.), fight_bar=fight(12, .75), ship=quiet(17, 'ship', 1.05), ship_bar=quiet(12, 'ship', .75), house=quiet(17, 'house', 1.05), house_bar=quiet(12, 'house', .75),
                 pin=pin(), check=check(), wanted=wanted(), ready=ready(), lock=lock(), pointer=pointer(), stop=stop(8), stop_large=stop(9)) | {'menu_' + n: model(f()) for n, f in menu.MODELS.items()}
    w = sum(s.w + 1 for s in signs.values()); sheet = np.zeros((max(s.h for s in signs.values()), w, 4), np.uint8); x, rows = 0, []
    for n, s in signs.items(): sheet[:s.h, x:x + s.w] = s.a; rows.append(f'\t"{n}": {{X: {x}, Width: {s.w}, Height: {s.h}}},'); x += s.w + 1
    save(sheet, 'map_signs')
    open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'signart.go'), 'w').write('\n'.join(['// Code generated by art/signs.py. DO NOT EDIT.', '', 'package main', '', 'import rl "github.com/gen2brain/raylib-go/raylib"', '', '// mapSigns is where the signs lie in map_signs.png.', 'var mapSigns = map[string]rl.Rectangle{'] + rows + ['}', '']))
