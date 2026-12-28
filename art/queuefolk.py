"""Those who wait on The Smooth Road, in the size of the stills. They have waited for so long that they have made themselves at home.

first and second: the two with the beards. The beard of the first one goes through the open door ahead of him.
little: the girl of six years, on the suitcase that she was born beside. waits: anybody else from the line."""
import numpy as np
import townsfolk
from clock import R, drum
from evenfield import EVEN
from raster import Canvas, bezier, hexc, rot, slab
from story_low import MATS as LOW

MATS = LOW | townsfolk.MATS | EVEN | {'red': (R('3c2c68', '6c5498', '9c84c8', 'c8b4e4'), .1), 'sand': (R('6c5038', 'a88458', 'd8b880', 'f4dca8', 'fff8dc'), .1), 'plumcoat': (R('2c2048', '4c3870', '745898', 'a080bc'), .1), 'sage': (R('24504c', '3c7c70', '64a890', '9cd0b0'), .1), 'ochre': (R('6c4424', 'a87430', 'd8a848', 'f4d488'), .1), 'sky': (R('2c4470', '4c6c9c', '7c9cc8', 'b4cce4'), .1), 'milk': (R('9c8c98', 'd0c0b8', 'f4e8d8', 'fffcf4'), .1),
                                          'snowy': (R('8c8ca8', 'c0c0d0', 'e8e8f0', 'ffffff'), .1), 'fox': (R('6c3c24', 'a8683c', 'd89c5c', 'f4cc90'), .1), 'coal': (R('201c30', '383048', '585068', '80788c'), .2), 'case': (R('4c3024', '84583c', 'b88858', 'dcb888'), .15)}
townsfolk.HANDS |= dict(please=((13, 15, 9), (27, 33, 10)), after=((-27, 33, 10), (-13, 15, 9)), wide=((25, 30, 10), (-25, 30, 10)), gasp=((13, 38, 13), (-13, 38, 13)), scold=((22, 48, 12), (-13, 15, 9)))


def done(c, front=1): return c.finish(MATS, front=front)[0], c.ox, c.h - c.oy


def head(build, S=1.):
    """Where the face of a figure from townsfolk is."""
    b = townsfolk.BUILDS[build]; sh = b['leg'] + b['tall']; k = b['head']; z0 = b['lean'] * 1.33 + (2 if b['lean'] else 0); return (lambda x, y, z: np.array([x * k, sh + 12.6 + (y - 47) * k, z0 + z * k]) * S), k * S


def beard(c, pts, mat, wide, braid, seed=1):
    """A beard along some points. Loose it is broad and has strands, braided it is a rope with a bow at its end."""
    p = np.asarray(bezier([np.array(q, float) for q in pts], 40)); n = len(p)
    if braid:
        for j in range(0, n - 1): a = j * .72; o = np.array([.5, .3, .8]) * np.sin(a) * wide * .42; c.blob(p[j] + o, (wide * .66, wide * .60, wide * .62), mat, new=j % 2 == 0); c.blob(p[j] - o, (wide * .66, wide * .60, wide * .62), mat, new=False)
        e = p[-2]; c.hull(e, drum(1.6, wide * .8, 12), 'honey', R=rot('z', 90)); [c.blob(e + np.array([1, 1.5, s * 4.]), (1.8, 2.6, 3.4), 'mint') for s in (-1, 1)]; c.tube([p[-2], p[-1] + (4, 0, 0)], [wide * .6, wide * .2], mat)
        return
    c.tube(p, [wide * .8, wide * 1.1, wide * 1.15, wide * 1.05, wide * .85, wide * .3], mat)
    for s in (-1, 1): c.tube(p + np.array([0, 1.2, s * wide * .62]), [wide * .4, wide * .62, wide * .6, wide * .5, wide * .15], mat, new=True)


def face(c, h, k, look, hair):
    """Brows, a moustache and, where a beard is, the mouth in it."""
    for s in (-1, 1):
        c.tube([h(8.6 * s, 43, 8), h(4 * s, 43.4, 12.6), h(.6 * s, 44.4, 13)], [1.4 * k, 2.6 * k, 1.6 * k], hair)
        y = 56.5 if look == 'wow' else 52.6; c.tube([h(2.2 * s, y - (look == 'cross') * 1.6, 12), h(7.4 * s, y - (look == 'wow') * 1.2, 9.6)], [1.5 * k], hair)
        if look == 'wow': c.dot(h(4.4 * s, 48.4, 11.4), 4, 6, hexc('fffcf4')); c.dot(h(4.4 * s, 48.4, 11.8), 2, 3, hexc('241c2c'))
    if look in ('wow', 'open'): c.blob(h(0, 39.4, 13.4), (3.2 * k, (3.6 if look == 'wow' else 2.4) * k, 2 * k), 'inner')


MATS['inner'] = (R('3c1430', '5c2440'), 0.)


def first(prop=None, look='calm', braid=False, through=92, S=1., yaw=32, room=220):
    """First in line: tall, with a tall hat, and a white beard that has gone in ahead of him. through: how far."""
    c = townsfolk.folk('plumcoat', 'coal', prop, S=S, hair='snowy', build='tall', look='shut' if look == 'shut' else 'calm', trousers='coal', yaw=yaw, room=room); h, k = head('tall', S); c.hull(h(0, 71, 0), drum(9 * k, 10.4 * k, 18, 11.4 * k), 'coal', new=False)
    beard(c, [h(0, 40, 11), h(1, 28, 17), h(2, 12, 18), (4 * S, 7 * S, 19 * S), (12 * S, 3.4 * S, 22 * S), (through * .5 * S, 3 * S, 17 * S), (through * S, 3 * S, 9 * S)], 'snowy', 6.4 * S, braid); face(c, h, k, look, 'snowy'); return done(c)


def second(prop=None, look='calm', S=1., yaw=28, room=80):
    """Second in line: small and round, with a bowler, and a beard like a fox that lies on his shoes."""
    c = townsfolk.folk('sage', 'ochre', prop, S=S, hair='fox', build='round', look='shut' if look == 'shut' else 'calm', trousers='case', yaw=yaw, room=room); h, k = head('round', S)
    beard(c, [h(0, 41, 11), h(-1, 28, 20), h(-1, 14, 22), (-1 * S, 7 * S, 23 * S), (-3 * S, 3.4 * S, 26 * S), (-14 * S, 3 * S, 27 * S)], 'fox', 7.4 * S, False); face(c, h, k, look, 'fox'); return done(c)


def little(pose='sit', S=1., yaw=30, lamp=False):
    """The girl of six years. sit: on the suitcase, run, look: seen from behind with her lamp up."""
    c = Canvas(int(96 * S), int(92 * S), int(46 * S), int(8 * S), yaw=yaw, pitch=8); c.world = np.eye(3) * S; c.stretched = S != 1; f = lambda *v: np.array(v, float); y0 = 15 if pose == 'sit' else 11; back = pose == 'look'; z_ = -1 if back else 1
    if pose == 'sit':
        c.hull(f(0, 7, 0), slab(16, 7, 6.4, 1), 'case'); [c.hull(f(x, 7, 0), slab(1.2, 7.4, 6.8, .4), 'honey') for x in (-9, 9)]; c.tube([f(-4, 14, 0), f(-4, 16, 0), f(4, 16, 0), f(4, 14, 0)], [1], 'case')
        for x in (-3.6, 3.6): c.tube([f(x, 16, 2), f(x, 15.4, 9.6), f(x * 1.1, 6, 10.4)], [2.6], 'skin'); c.blob(f(x * 1.1, 4, 12), (2.7, 2, 4), 'sky')
    else:
        run = pose == 'run'
        for x, dx in ((-3.6, 9 if run else 0), (3.6, -8 if run else 0)): c.tube([f(x * .6, 12, 0), f(x * .6 + dx * .6, 8, 0), f(x * .6 + dx, 3 + (5 if dx < 0 else 0), 0)], [2.6], 'skin'); c.blob(f(x * .6 + dx + 1.4, 2 + (5 if dx < 0 else 0), 1.6 * z_), (3.6 if run else 2.7, 2, 3 if run else 4), 'sky')
    c.hull(f(0, y0 + 6, 0), drum(7.6, 9.6, 16, 5.8), 'ochre'); c.hull(f(0, y0 - .4, 0), drum(1, 10, 16), 'milk'); H_ = lambda *v: f(v[0], v[1] + y0 + 21, v[2] * z_)
    c.blob(H_(0, 0, 0), (10.2, 9.6, 9.8), 'skin'); c.blob(H_(0, 3.4, -2.6), (11.4, 8.8, 10), 'coal'); c.blob(H_(0, 7.2, 4), (9.6, 3.4, 6.4), 'coal')
    if back: c.blob(H_(0, -2, -5), (10.6, 7.6, 6), 'coal')
    [c.blob(H_(10.6 * s, -4, -1), (2.6, 6, 5), 'coal') for s in (-1, 1)]; [c.blob(H_(5.6 * s + 2, 13.2, 0), (4.8, 3.2, 2), 'mint') for s in (-1, 1)]; c.blob(H_(2, 12.6, .6), 2, 'bloom')
    if not back:
        for x in (-1, 1): c.dot(H_(4 * x, 0, 10), 2, 4, hexc('241c2c')); c.dot(H_(4 * x, 0, 10), 1, 1, hexc('ffffff'), dy=-1); c.blob(H_(6.4 * x, -4, 7.2), (2.3, 1.6, 1.6), 'blush', new=False)
        c.dot(H_(0, -5.6, 9.8), 4, 2 if pose == 'run' else 1, hexc('8c3444'))
    E_ = dict(sit=((8, y0 + 3, 9), (-8, y0 + 3, 9)), run=((12, y0 + 12, 8), (-12, y0 + 6, -4)), look=((13, y0 + 20, 8), (-9, y0 + 2, 3)))[pose]
    for x, e in zip((1, -1), E_): e = f(*e) * (1, 1, z_); c.tube([f(6 * x, y0 + 12, 0), f(10.4 * x, y0 + 8 + (4 if e[1] > y0 + 10 else 0), 3 * z_), e], [2.8, 2.3], 'ochre'); c.blob(e, 2.6, 'skin')
    if lamp or back: e = f(*E_[0]) * (1, 1, z_); c.tube([e, e + (0, -3, 0)], [.8], 'coal'); c.hull(e + (0, -4, 0), drum(1, 3.4, 10, 1.6), 'honey'); c.blob(e + (0, -8, 0), 3.4, 'pane'); c.hull(e + (0, -12, 0), drum(1, 3.4, 10), 'honey')
    return done(c)


LINE = (dict(coat='sky', hat='ochre', build='bent', hair='snowy', hatless=True, prop='cup'), dict(coat='milk', hat='sage', build='tall', hair='fox'), dict(coat='plumcoat', hat='sand', build='round', hair='coal', prop='cup'), dict(coat='sage', hat='milk', build='bent', hair='snowy'), dict(coat='ochre', hat='sky', build='tall', hair='coal', hatless=True), dict(coat='mint', hat='plumcoat', build='round', hair='snowy'), dict(coat='lilac', hat='coal', build='tall', hair='fox', hatless=True))


def waits(i, look='calm', prop=0, **kw):
    """Somebody from the line, i says who. look: calm, wow, cross or open."""
    d = dict(LINE[i % len(LINE)]) | dict(gear=None, trousers=('coal', 'case', 'denim')[i % 3]); d['prop'] = d.get('prop') if prop == 0 else prop; b = d['build']; c = townsfolk.folk(look='calm', **(d | kw)); h, k = head(b, kw.get('S', 1.))
    if look != 'calm':
        for s in (-1, 1):
            if look == 'wow': c.dot(h(4.4 * s, 48.4, 11.4), 4, 6, hexc('fffcf4')); c.dot(h(4.4 * s, 48.4, 11.8), 2, 3, hexc('241c2c'))
            y = 56.6 if look == 'wow' else 53; c.tube([h(2 * s, y - (look == 'cross') * 2, 11.8), h(7 * s, y, 10)], [1.3 * k], d['hair'])
        c.blob(h(0, 39.8, 10.4), ((3 if look == 'wow' else 3.8) * k, (3.8 if look == 'wow' else 2.4) * k, 1.8 * k), 'inner')
    return done(c)
