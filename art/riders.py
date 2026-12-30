"""The five Smalls who travel along in Riva's pocket. There one sees only a head, on their own they are as tall as a bean.

ember     a spark that lives in a hazelnut
dot       a very old lady with a scarf and a round pair of glasses
bobbin    a reel of cotton that is always wound up
old_tack  an old drawing pin with a rucksack
hush      Hush-Hush, a clump of soot with a white mask, he says little"""
from nest import *

W, H, OX, OY = SIZE = (64, 64, 32, 10)
NAMES = ('ember', 'dot', 'bobbin', 'old_tack', 'hush')
MATS = {k: v for k, v in NEST.items() if k in ('goldn', 'silvern', 'papern', 'billn', 'blush')} | {
    'emberc': (R('d86818', 'f89830', 'ffc454', 'ffe890', 'fffbd8'), .1, .0), 'nutc': (R('4c2818', '844c2c', 'b87c48', 'dca870', 'f4d4a0'), .3, .05), 'smallc': (R('7c5040', 'b88468', 'e4b890', 'fce0c0'), .1, .06), 'hairw': (R('8c8ca8', 'c4c4d8', 'ececf4', 'ffffff'), .1, .06), 'teac': (R('0c4450', '18747c', '34b0a8', '90ecd4', 'dcfcf0'), .2, .05), 'plumc': (R('34184c', '5c307c', '8c58b0', 'bc90d4', 'e4c4f0'), .1, .05), 'reelc': (R('6c4028', 'a06c40', 'd0a070', 'f4d4a4'), .2, .05), 'sootc': (R('0c0c1c', '1c1c34', '34344c', '5c5c78', '8c8ca4'), .1, .08), 'bagc': (R('3c3018', '6c5828', 'a08c48', 'd0c080'), .05, .06)}
NEST_ = NEST | MATS


def eyes(c, o, K, e='open', gap=2., w=1., h=1.6, col='14142c'):
    """Two eyes on the side that looks along x of K, x to the front."""
    for s in (-1, 1):
        for u in np.arange(-w, w + .1, .4):
            for v in ((0, .4) if e in ('shut', 'glad') else np.arange(-h, h + .1, .4)): c.mark(o + K @ np.array([0, v + (.7 * (1 - abs(u)) if e == 'glad' else 0), -gap * s + u]), hexc(col), 12)


def turned(c, side=-1, deg=26):
    """Axes of somebody who looks at us, and a little to one side."""
    F = facing(c); F = F / np.linalg.norm(F, axis=0); a = np.radians(deg) * side; x = F[:, 2] * np.cos(a) + F[:, 0] * np.sin(a); y = F[:, 1]; return np.stack([x, y, np.cross(x, y)], 1)


def head(c, o, K, who, k=1., e='open'):
    """Who looks out of the pocket. x of K is where he looks, the edge of the pocket is 3 below o."""
    q = lambda x, y, z=0.: o + K @ (np.array([x, y, z], float) * k); T = lambda P, r, m, **kw: c.tube([q(*v) for v in P], [i * k for i in r], m, **kw); B = lambda v, r, m, **kw: c.blob(q(*v), tuple(i * k for i in ((r,) * 3 if np.isscalar(r) else r)), m, R=K, **kw)
    if who == 'ember':
        B((0, 0, 0), (3.2, 3.6, 3.4), 'emberc'); T([(0, 2, -1), (-.4, 6, .4), (.6, 8.6, -.8)], [2.6, 1.7, .4], 'emberc', new=False); T([(0, 2, 1.8), (0, 5.4, 2.8)], [1.6, .4], 'emberc', new=False); eyes(c, q(3.6, .2), K, e, 1.5 * k, .6 * k, 1.1 * k, '5c1c10')
    elif who == 'dot':
        B((0, .4, 0), (3.4, 3.6, 3.6), 'smallc'); B((-.6, 2.4, 0), (3.8, 2.8, 4.2), 'hairw'); B((-1, 5.4, 0), 2, 'hairw'); T([(0, -3, 3.4), (1, -3.4, 0), (0, -3, -3.4)], [1.5], 'teac'); eyes(c, q(3.8, .2), K, e, 1.6 * k, .5 * k, .7 * k); [T([(3.6, .2 + 1.5 * np.sin(a), 1.7 * s + 1.4 * np.cos(a)) for a in np.linspace(0, 6.283, 11)], [.35], 'goldn') for s in (-1, 1)]
    elif who == 'bobbin':
        c.hull(q(0, 4), drum(.8 * k, 4.6 * k, 20), 'reelc', R=K); c.hull(q(0, .4), drum(3.2 * k, 3.7 * k, 20), 'teac', R=K); [c.hull(q(0, y), drum(.35 * k, 3.9 * k, 20), 'teac', R=K, new=True) for y in (-1.8, 2.6)]; c.hull(q(0, -3), drum(.8 * k, 4.6 * k, 20), 'reelc', R=K); eyes(c, q(4, .4), K, e, 1.5 * k, .6 * k, 1. * k)
    elif who == 'old_tack':
        B((0, -.4, 0), (2.9, 3.6, 2.9), 'silvern'); c.hull(q(0, 3), drum(.8 * k, 5 * k, 22), 'goldn', R=K); B((0, 3.6, 0), (4, 1.8, 4), 'goldn'); eyes(c, q(3.2, -.2), K, e, 1.4 * k, .5 * k, .9 * k); T([(3, -2, 1.8), (3.6, -1.6, 0), (3, -2, -1.8)], [.8], 'hairw')
    else:
        B((0, .4, 0), (4, 4, 4.2), 'sootc'); [B((1 * np.cos(a), 1 + 3.2 * np.sin(a), 3.6 * np.cos(a)), 1.6, 'sootc', new=False) for a in np.linspace(0, 6.283, 8)[:-1]]; B((1.6, .6, 0), (2.8, 2.6, 3.2), 'papern'); eyes(c, q(4.6, .8), K, e, 1.4 * k, .5 * k, .8 * k)


def draw(p):
    """On their own, for the equipment and for the stills. p: who, eyes, hop, wave (hand)."""
    who = p['who']
    f, c, T, g = stand(p, SIZE, 1., tip=-10); K = turned(c); o = g(0, 20 + p['hop'], 0); k = 2.3; q = lambda x, y, z=0.: o + K @ (np.array([x, y, z], float) * k); n = np.array([0, 1., 0])
    foot = {'ember': 'emberc', 'bobbin': 'reelc', 'old_tack': 'silvern', 'hush': 'sootc'}.get(who, 'nutc')
    if who == 'ember': c.blob(q(0, -4.6), (4.2 * k, 3.6 * k, 4.2 * k), 'nutc', R=K); c.hull(q(0, -2.4), drum(.5 * k, 4.3 * k, 22), 'reelc', R=K); o = q(0, .8); head(c, o, K, who, k, p['eyes'])
    elif who == 'dot': c.hull(q(0, -5), drum(3 * k, 4.4 * k, 22, 2.6 * k), 'plumc', R=K); head(c, q(0, .6), K, who, k, p['eyes']); c.tube([q(1, -3, 3), q(3.4, -4.4, 4.4)], [1.2 * k, .9 * k], 'plumc'); c.tube([q(3.4, -4.4, 4.6), q(3.6, -8, 5)], [.4 * k], 'reelc')
    elif who == 'old_tack': c.tube([q(0, -3), q(0, -8)], [1.2 * k, .5 * k], 'silvern'); c.hull(q(-4, -1.4, 0), slab(1.6 * k, 2.6 * k, 2.6 * k, 2), 'bagc', R=K); c.hull(q(-4, 1.6, 0), drum(.9 * k, 2.4 * k, 14), 'teac', R=K @ rot('z', 90)); head(c, o, K, who, k, p['eyes'])
    else: head(c, o, K, who, k, p['eyes']); [c.tube([q(0, -3, 1.6 * s), q(.4, -7.6, 1.8 * s)], [.8 * k, .7 * k], foot) for s in (-1, 1)]
    if who == 'bobbin': c.tube([q(3, 0, 3), q(5, -2, 5), q(3, -6, 7), q(5, -7.6, 9)], [.4 * k], 'teac')
    return f.finish(NEST_, g(-10, 14), g(10, 14), g(0, 22))


REST = BASE | dict(la=(0, 0), ra=(0, 0), step=0., hop=0., who='ember', lean=0)


def frames():
    """One animation for each of them, four pictures long."""
    return {w: [REST | dict(who=w, hop=h, eyes=e) for h, e in ((0, 'open'), (1, 'open'), (2, 'glad'), (1, 'open'))] for w in NAMES}
