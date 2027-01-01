"""The Lighthouse Painter: a stork that has painted the same tower for so long that it stands bent like its own ladder. Bucket in the beak, brush in the wing.

wet, 0 to 1: how much of the paint on it still shines. It dries from the top down, so the edge of the shine is a clock.
stroke, 0 to 1: it paints itself, from the head to the feet."""
import raster
from bay import BAY
from snow import *

MATS = WINTER | BAY | {'plume': (R('8c7c84', 'c8bcb4', 'f4ecdc', 'fffcf2'), .1, .1), 'quill': (R('241c2c', '3c3444', '5c5464', '847c88'), .2), 'beak': (R('8c4820', 'd08038', 'f4b458', 'ffdc94'), .3, .05), 'shank': (R('8c4c30', 'c87c48', 'eca868'), .1), 'cap': (R('a89c8c', 'dcd0bc', 'f8f0e0'), .1, .1), 'bristle': (R('5c4430', '94744c', 'ccac74', 'f0dca4'), .1, .05)}
COATED = MATS | {'plume': (R('58425a', '806a82', '98869a', 'ae9eac', 'c2ccb8'), .8, -.02), 'quill': (R('30243a', '4c3a50', '6a586c', '9ca494'), .9), 'cap': (R('58425a', '806a82', '98869a', 'b8bcb0'), .8)}
SIZE = W, H, OX, OY = 264, 204, 132, 12
REST = BASE | dict(handN=(-3, 34, 28), handF=(-12, 40, -22), aimN=96., lean=16, wet=0., stroke=-1., hop=0.)


def body(p, mats):
    f = Figure(p | dict(lean=p['lean'] * .5), SIZE, 1.24); c, o = f.c, f.o; t = p['phase'] * 6.283; br = 1 + .02 * np.sin(t); B = rot('z', -p['lean']) @ rot('y', p['twist'] * .6); hip = np.array([-6, 40, 0]) + o; at = lambda *v: hip + B @ (np.array(v, float) * (f.w, f.q, f.w))
    knee = np.array([-13, 21, 5]) + o * (.5, .5, 1); foot = np.array([1, 2, 5]) + o * (.2, 1 if o[1] > 0 else 0, 1); c.tube([at(0, -8, 5), knee, foot], [2.4, 1.9, 1.6], 'shank'); c.blob(knee, 2.7, 'shank', new=False); [c.tube([foot, foot + (9 * np.cos(a), -1, 9 * np.sin(a))], [1.5, 1], 'shank', new=a == 0) for a in (0, .7, -.7, 3.1)]          # one leg does all the work
    c.tube([at(2, -7, -6), at(14, -13, -7), at(4, -18, -7)], [2.4, 1.8, 1.4], 'shank'); [c.tube([at(4, -18, -7), at(-2 - 2 * k, -21 + 2 * k, -7 + 2 * k)], [1], 'shank', new=False) for k in (-1, 0, 1)]                                       # and the other one holds a rest
    K = B @ rot('z', 28)                                                                                 # the ladder lies across its back
    L = lambda u, z: at(-13, 17, -9) + K @ np.array([u, z * .85, z * .5], float)
    for z in (-7, 7): c.tube([L(-36, z), L(34, z)], [1.5], 'timber')
    for u in range(-32, 34, 8): c.tube([L(u, -7), L(u, 7)], [1.1], 'timber', new=False)
    c.tube([at(8, 13, 11), at(-4, 19, 12), at(-14, 13, 9)], [1.1], 'rope')
    for k in range(5): c.tube([at(-15, -1 + k, (k - 2) * 3), at(-31 - 2 * (k % 2), -8 + 2 * abs(k - 2), (k - 2) * 4)], [3, 1.4], 'quill')
    c.blob(at(-2, 0, 0), (19 * br, 13.6 * br, 14), 'plume', R=B @ rot('z', 10)); c.blob(at(9, 4, 0), (11, 11.4, 11.4), 'plume', R=B, new=False); [c.tube([at(17, 5 - 3 * i, 3.6 * (i % 3 - 1)), at(18, -1 - 3 * i, 4 * (i % 3 - 1))], [2.4, .8], 'plume', new=True) for i in range(4)]
    def wing(s):
        a = at(3, 6, 11 * s); hand = np.array(p['handN' if s > 0 else 'handF'], float) + o; el, hand = ik(a, hand, 17, 16, (-.8, .2, .7 * s)); c.tube([a, el, hand], [5, 4.4, 3], 'plume')
        for i in range(6): u = i / 5; q = lerp(el, hand, u); c.tube([q, q + B @ np.array([-7 - 4 * (1 - u), -7 - 5 * (1 - u), 2 * s])], [2.5, 1], 'quill', new=i == 0)
        return hand
    far = wing(-1); n0 = at(14, 9, 0); hd = at(21, 27, 0) + V(2 * np.sin(t), .6 * np.sin(t), 0); c.tube(bezier([n0, at(28, 10, 0), at(8, 20, 0), hd], 11), [6, 5, 4.4, 4.2], 'plume'); F = rot('y', -30 + p['turn']) @ rot('z', -p['nod'] - 4); h = lambda *v: hd + F @ np.array(v, float)
    c.blob(h(1, 1, 0), (8.4, 7.4, 7.4), 'plume', R=F); [c.tube([h(-5, 3 - k, 2 * k), h(-13, 5 - 3 * k, 3 * k)], [1.8, .7], 'quill') for k in (-1, 0, 1)]
    c.tube([h(7, -.4, 0), h(20, -3, 0), h(33, -5.6, 0)], [3.2, 2.2, .8], 'beak'); gap = 2 + 3 * p['mouth']; c.tube([h(7, -3, 0), h(18, -5 - gap * .5, 0), h(31, -6 - gap, 0)], [2.4, 1.7, .7], 'beak')
    K = F @ rot('z', 8); c.hull(h(-.4, 7.6, 0), slab(9, 1.6, 8.6, 2.4), 'cap', R=K); c.hull(h(-1.6, 11, 0), slab(6.8, 3.4, 6.6, 2.4), 'cap', R=K); [c.mark(h(6 + .2 * i, 9 + .6 * i, 6 - 3 * i), -2) for i in range(4)]                                   # a hat folded from paper
    for s in (-1, 1): eye(c, h(6.4, 2, 4.8 * s), p['eyes'], 4, 5); c.tube([h(7.4, 5.2 - (1.6 if p['eyes'] == 'fierce' else 0), 2 * s), h(5, 5.8 + (1 if p['eyes'] == 'fierce' else -1), 7.4 * s)], [1], 'quill')
    g = h(20, -5, 0); sw = 3 * p['sway'] + 1.4 * np.sin(t); b = g + V(sw, -19, 0); c.tube([b + V(0, 7, 7.4), g + V(0, 0, 1), b + V(0, 7, -7.4)], [.7], 'ink'); c.hull(b, drum(7, 6, 14, 7.6), 'tin'); c.hull(b + V(0, 7.2, 0), drum(.8, 8.2, 16), 'tin'); c.hull(b + V(0, 7.8, 0), drum(.5, 6.8, 14), 'almost'); [c.tube([b + V(7.4 * np.cos(a), 7, 7.4 * np.sin(a)), b + V(7.2 * np.cos(a), 7 - l, 7.2 * np.sin(a))], [1.3, .9], 'wet') for a, l in ((1.2, 7), (.5, 4), (2., 10), (2.6, 5))]
    near = wing(1); D = rot('z', p['aimN']); w = lambda *v: near + D @ np.array(v, float); c.tube([w(-12, 0, 0), w(16, 0, 0)], [1.4], 'timber'); c.hull(w(19, 0, 0), slab(3, 1.9, 6.4, .7), 'tin', R=D); [c.tube([w(22, 0, z), w(28, .4, z * 1.1)], [1.8, 1.6], 'bristle', new=z == -5.6) for z in (-5.6, -2.8, 0, 2.8, 5.6)]; [c.tube([w(28, .4, z * 1.1), w(34, .6, z)], [2, 1], 'wet', new=z == -5.6) for z in (-5.6, -2.8, 0, 2.8, 5.6)]; c.blob(near, 3.2, 'plume')
    if p['glow'] > 0: [c.blob(at(28 * np.cos(i * .8 + 2 * p['glow']), 6 + 16 * np.sin(i * 1.9), 26 * np.sin(i * .8 + 2 * p['glow'])), 1.2 + p['glow'], 'wet') for i in range(9)]
    if p['sleep'] >= 0: sleepy(c, h(0, 18, 8), p['sleep'])
    return f.finish(mats, near, w(33, 0, 0), far, ember=hexc('cce0b8'))


def draw(p):
    dry = body(p, MATS)
    if p['wet'] <= 0 and p['stroke'] < 0: return dry
    wet = body(p, COATED); im = dry[0].copy(); ys, xs = np.nonzero(im[..., 3]); top, low = H - OY - 112, H - OY - 26; F = raster.FINE; x = np.arange(W * F) / F
    line_ = (low - (low - top) * p['wet'] if p['stroke'] < 0 else top + (low - top) * p['stroke']) + 2.4 * np.sin(x / 3.3) + 1.6 * np.sin(x / 1.7 + 1); Y = np.arange(H * F)[:, None] / F; m = (Y > line_) if p['stroke'] < 0 else (Y < line_); im[m] = wet[0][m]
    if p['stroke'] < 0:                                                                                 # the shine: glints in the coat, and drops under it
        r = np.random.default_rng(int(p['phase'] * 6)); same = (wet[0] != dry[0]).any(-1) & m; e = same & ~np.roll(same, 1, 0); im[e] = (*hexc('f4ffe8'), 255); py, px = np.nonzero(same)
        for i in r.integers(0, max(len(py), 1), int(16 * p['wet'])) if len(py) else (): im[max(py[i] - F, 0):py[i] + F, px[i]:px[i] + F] = (*hexc('ffffff'), 255)
        for i in range(int(7 * p['wet'])): q = np.sort(px)[int(len(px) * (i + .5) / 7)] if len(px) else 0; b = (py[px == q].max() + 3 * F + int((p['phase'] * 6 + i * 2) % 6) * 2 * F) if len(px) else 0; b < (H - 3) * F and im.__setitem__((slice(b, b + 3 * F), slice(q, q + 2 * F)), (*hexc('a08c9c'), 255))
    return im, wet[1] if p['wet'] > .5 else dry[1], dry[2]


def V(*v): return np.array(v, float)


def frames(wet=0.):
    F = moves(REST | dict(wet=wet), reach=30, top=66, low=20, step=9, jump=10, heavy=.9, down=dict(handN=(6, 20, 24), aimN=10)); F['coat'] = [REST | dict(stroke=k, handN=(12 - 6 * k, 66 - 46 * k, 26), aimN=70 + 70 * k, eyes='shut', nod=-10, wet=0.) for k in (0., .25, .5, .75, 1.)]; return F
