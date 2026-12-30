"""The stills of the forty-sixth act: over the rug, to somebody who has looked after eleven socks.

She knows something now, and this time she tells him before he has to ask twice."""
from story_title import *
from story_rusk import _there_
import dustbunny, hopper, inspector, loosethread, oldfluff, scene_sock as KN

for m_ in (KN.low.SEA,): story_evenfield.MATS |= {k: v for k, v in m_.items() if k not in story_evenfield.MATS}


def rug_(kind='', b=0): KN.low.SCRIPT = 'scene_sock.py'; s = _there_('rug', kind); return soft(s, b) if b else s


def threads(s, y=352, h=70, step=13, seed=4, a='2c1848', b='7c54a0', x0=-20, x1=660):
    """Wool in front, as high as corn."""
    X, Y = XY(); r = np.random.default_rng(seed)
    for x in np.arange(x0, x1, step):
        l = h * r.uniform(.7, 1.2); t = clip((y - Y) / l); u = X - x - r.uniform(-5, 12) * t ** 2; w = step * .52 * (1 - .4 * t); m = (np.abs(u) < w) & (Y < y) & (Y > y - l); s.a[(np.abs(u) < w + 1.4) & (Y < y) & (Y > y - l - 1.4)] = hx('1c1230'); s.a[m] = ramp(t, [(0, a), (1, b)])[m] * r.uniform(.9, 1.12); s.a[m & (u > w * .3)] *= .76
    return f32(s)


def bag_(s, x, y, k=1.):
    """Dot's travelling bag: a purse with a clasp."""
    X, Y = XY(); u, v = (X - x) / k, (Y - y) / k; o = lambda g: (np.hypot(u / (30 + g), (v + 14) / (18 + g)) < 1) & (v < g) & (v > -26 - g); s.a[o(2.4)] = hx('241428'); s.a[o(0)] = ramp(clip(.8 + v / 60 - u / 100), [(0, '5c3c14'), (.6, 'a87c3c'), (1, 'f0cc84')])[o(0)]; rect(s, x - 25 * k, y - 29 * k, x + 25 * k, y - 23 * k, 'fce088'); [ell_(s, x + a * k, y - 30 * k, 3 * k, 3 * k, 'fff4c0') for a in (-3, 3)]; return f32(s)


def sock_over_the_rug():
    """A steppe of wool, and at its edge Dot sits on her bag."""
    s = rug_(); bag_(s, 440, 350, 1.15); pic(s, rider('dot', 0), 440, 317, 4); pic(s, sm('speck', 'points', 0), 560, 350, 3, True); return done(f32(two(s, 88, rider='bobbin')))


def sock_the_old_castle():
    """A single shoe stands in the wool like a castle."""
    s = rug_(b=4); w_ = np.linspace(0, 1, 140)[None, :, None]; s.a[:176, 264:404] = s.a[:176, 262:263] * (1 - w_) + s.a[:176, 404:405] * w_; X, Y = XY(); s.glow(420, 160, 240, 170, 'fce0b8', .3); f32(s); x, y, k = 408, 316, 3.0; u, v = (X - x) / k, (Y - y) / k
    o = lambda g: ((u > -44 - g) & (u < 6 + g) & (v > -74 - g + .10 * (u + 44)) & (v < g)) | (np.hypot((u - 14) / (50 + g), (v + 2) / (36 + g)) < 1) & (v < g) | (u > 0) & (u < 34 + g) & (v < 0) & (v > -72 - g + 1.02 * u); s.a[o(1.2)] = hx('1c1230'); m = o(0); n = noise(480, 640, 30, 3, 8) - .5; s.a[m] = ramp(clip(.96 + v / 90 - (u + 20) / 150 + .16 * n), [(0, '12303c'), (.5, '34707c'), (1, '90ccc0')])[m]
    s.a[m & (np.hypot((u - 36) / 28, (v + 2) / 28) < 1)] = hx('dcd0dc'); s.a[(np.abs(u + 19) < 27) & (np.abs(v + 70 - .10 * (u + 44)) < 3)] = hx('f0e0c4'); s.a[(np.abs(u - 8) < 57) & (np.abs(v + 3) < 3.4)] = hx('f4e8dc'); [s.a.__setitem__((np.abs(u - a) < .8) & (np.abs(v + 3) < 2.4), hx('a898ac')) for a in range(-44, 64, 7)]
    for a, b in ((2, 62), (11, 53), (20, 44), (29, 35)): s.a[(np.abs(v + b + .5 * (u - a)) < 2.4) & (np.abs(u - a) < 11)] = hx('241834'); s.a[(np.abs(v + b + .5 * (u - a)) < 1.6) & (np.abs(u - a) < 10)] = hx('fcf4f4')
    for a, b in ((-34, -52), (-20, -51), (-34, -30), (-20, -30)): s.a[(np.abs(u - a) < 3.8) & (v < b + 5) & ((v > b) | (np.hypot(u - a, v - b) < 3.8))] = hx('1c1230'); s.a[(np.abs(u - a) < 2.8) & (v < b + 4) & ((v > b) | (np.hypot(u - a, v - b) < 2.8))] = hx('fcd070')
    s.a[(np.abs(u + 37) < 1) & (v < -72) & (v > -104)] = hx('241834'); q = (u > -36) & (u < -10) & (v > -103 + .14 * (u + 36)) & (v < -88 - .10 * (u + 36)); s.a[q] = hx('e8bc54'); s.a[q & (v < -99)] = hx('fce494'); f32(s); s.glow(x - 80, y - 126, 90, 80, 'ffd078', .24); f32(s); threads(s, 346, 46, 13, 6); pic(s, sm('speck', 'points', 0), 288, 350, 2, True); pic(s, riva_s('rest', 1, nod=-8, rider='bobbin'), 74, 350, 2); pic(s, tau_s('rest', 1, nod=-8), 150, 351, 2); return done(f32(s))


def horse_(i=0): im = hopper.draw(hopper.frames('hopper')['idle'][i]); K = hopper.KINDS['hopper']['size']; return (im[0] if isinstance(im, tuple) else im), K[2], K[1] - K[3]


def sock_ride_on_that():
    """A Hopper as large as a horse."""
    s = rug_(); pic(s, horse_(), 470, 350, 4); return done(f32(two(s, 92, rider='bobbin')))


def sock_the_big_dog():
    """Old Fluff rolls aside. Behind him the rug ends."""
    s = rug_('edge'); pic(s, foe(oldfluff, 'hugs', 0), 510, 352, 2); return done(f32(two(s, 92, rider='bobbin')))


def sock_she_walks_ahead():
    """She walks ahead, and he is a bit behind her. The wool is high."""
    s = rug_(b=2); dim(s, .82); threads(s, 316, 96, 15, 9, '34205c', '8c64b0'); pic(s, tau_s('rest', 1, nod=6), 176, 346, 3); pic(s, riva_s('rest', 1, nod=12, rider='bobbin'), 452, 342, 3); threads(s, 372, 66, 17, 5); return done(f32(s))


def sock_soup_recipes():
    """He has caught up with her."""
    s = rug_(b=5); dim(s, .84); threads(s, 330, 110, 17, 12, '34205c', '8058a4'); pic(s, tau_s('rest', 1), 190, 408, 6); pic(s, riva_s('rest', 1, rider='bobbin', nod=6), 456, 406, 6, True); return done(f32(s))


def sock_logbook():
    """Eleven socks found."""
    s = paper_(Stage()); s.a = s.a * .95; X, Y = XY(); [s.a.__setitem__(np.abs(Y - y) < .8, hx('c4c0c8')) for y in range(84, 330, 44)]; s.a[np.abs(X - 70) < 1] = hx('e0b48c'); f32(s); write(s, 'Eleven socks found.', 96, 124, 13, '3c4c8c', 461, k=2.4); write(s, 'They are staying', 96, 212, 13, '3c4c8c', 462, k=2.4); write(s, 'where they are.', 96, 256, 13, '3c4c8c', 463, k=2.4)
    S = lambda x, y, k, a, b: ([s.a.__setitem__(np.minimum(seg(X, Y, (x, y), (x, y + 34 * k)) , seg(X, Y, (x, y + 34 * k), (x - 20 * k, y + 40 * k))) < (9 + g) * k, hx(c)) for g, c in ((1.6, '3c3450'), (0, a))], [rect(s, x - 9 * k, y + j * k, x + 9 * k, y + (j + 4) * k, b) for j in (4, 14)]); S(500, 236, 1.2, '34a098', 'fcf4e8'); S(546, 240, 1.2, 'dca840', '8c58b0'); return end_page(f32(s))


def sock_it_asks_for_a_reason():
    """Up in the galley. In front of the stove somebody holds a form against the light."""
    s = galley_(.52, 2); dim(s, .92); stove_(s, 330, 660, 96, .4); X, Y = XY(); pic(s, foe(inspector), 214, 352, 3, True); x, y = 356, 170
    s.glow(x, y, 110, 90, 'ffe4a8', .5); f32(s); u, v = X - x - (Y - y) * .12, Y - y + (X - x) * .08; q = (np.abs(u) < 35) & (np.abs(v) < 45); s.a[q] = hx('5c3c48'); q = (np.abs(u) < 32) & (np.abs(v) < 42); s.a[q] = hx('fff4d8'); [s.a.__setitem__(q & (np.abs(v - j) < 1.6) & (u > -24) & (u < e), hx('b0988c')) for j, e in ((-30, 10), (-18, 22), (-8, 16))]; s.a[q & (np.abs(u) < 25) & (np.abs(v - 16) < 15) & ~((np.abs(u) < 22.6) & (np.abs(v - 16) < 12.6))] = hx('8c58b0'); f32(s); return end_page(f32(s))


SCENES = dict(sock_over_the_rug='ueber-den-teppich', sock_the_old_castle='die-alte-burg', sock_ride_on_that='darauf-reiten', sock_the_big_dog='der-grosse-hund', sock_she_walks_ahead='sie-geht-voraus', sock_soup_recipes='suppenrezepte', sock_logbook='logbuch', sock_it_asks_for_a_reason='es-fragt-nach-einem-grund')
NAMES = {n: n for n in SCENES}


if __name__ == '__main__':
    import sys
    for n in sys.argv[1:] or SCENES: globals()[n]().save(NAMES[n])
