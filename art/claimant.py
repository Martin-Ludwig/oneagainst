"""The Claimant: a giant of drawers, taller than the shelves, friendly and patient. With every empty drawer he gets
smaller, and the smaller he is the warmer his wood becomes. In the lowest drawer, the only one that was ever his own,
somebody sits. size: 5 whole to 1 only that drawer. out: how far the three great drawers are open. gone: which are empty."""
from depot import *

MATS = STORE
SIZE = W, H, OX, OY = 250, 176, 130, 13
REST = BASE | dict(handN=(43, 38, 13), handF=(43, 38, -13), aimN=0., lean=3, footN=(3, 0, 20), footF=(0, 0, -20), a=0., e=0., l=0., peep=0.)
KIND = ('heat', 'tone', 'mirth')
# per size: half width, half depth and height of the trunk, rows and columns of drawers, half size of the head, length and width of an arm, height of the legs
BUILDS = {5: (40, 22, 70, 5, 5, 17, 33, 10.4, 11), 4: (33, 20, 62, 5, 4, 15.4, 29, 9.4, 10), 3: (25, 18, 52, 4, 3, 13.6, 25, 8.2, 9), 2: (17, 14, 38, 4, 2, 11.4, 18, 6.4, 8)}
WOOD = {5: ('shelf', 'dim'), 4: ('shelf', 'dim'), 3: ('core', 'edge'), 2: ('crate', 'edge'), 1: ('crate', 'edge')}


def front(c, q, K, w, h, mat, seed=0, knob='brass', depth=1.6):
    """The front of one drawer: a panel, a knob, a label in fine lettering. q: a place on it, x is out of it."""
    o = q((depth, 0, 0)); c.hull(o, slab(depth, h, w, .5), mat, R=K)
    if min(w, h) > 3.4: a, b = h - 1.7, w - 1.7; [line(c, q((2 * depth + .2, y0, z0)), q((2 * depth + .2, y1, z1)), -1) for y0, z0, y1, z1 in ((-a, -b, -a, b), (a, -b, a, b), (-a, -b, a, -b), (-a, b, a, b))]
    if h > 3.4: c.hull(q((2 * depth + .3, h * .30, 0)), slab(.4, min(h * .26, 2.2), min(w * .5, 5), .1), 'paper', R=K); line(c, q((2 * depth + 1, h * .30, -min(w * .3, 3))), q((2 * depth + 1, h * .30, min(w * .3, 3))), PEN)
    c.blob(q((2 * depth + 1, -h * .38, 0)), max(1.3, min(w, h) * .20), knob)


def draw(p, size=5, gone=()):
    f = Figure(p, SIZE, 1., yaw=44, pitch=8); c, at, T = f.c, f.at, f.T; t = p['phase'] * 6.283
    if size == 1: return alone(f, p)
    Z, X, tall, rows, cols, hs, al, aw, leg = BUILDS[size]; body, dark = WOOD[size]; r = np.random.default_rng(size)
    for s in (-1, 1):                                                                                                          # legs: two chests on lion's feet
        o = np.array(p['footN' if s > 0 else 'footF'], float) * (1, 1, Z / 40) + f.o * (1, 0, 1); c.hull(o + (0, leg * .55 + 3, 0), slab(X * .52, leg * .55, Z * .34, 1.2), dark)
        for x in (-1, 1): c.blob(o + (x * X * .44, 2.6, Z * .26), (3.6, 2.8, 3.4), 'brass'); c.blob(o + (x * X * .44, 2.6, -Z * .26), (3.6, 2.8, 3.4), 'brass')
        K = np.eye(3); front(c, lambda v: o + np.array([X * .52, leg * .6 + 3, 0]) + np.array(v, float), K, Z * .28, leg * .42, body)
    y0 = leg + 4; T0 = T

    def arm(s):
        """Boxes on a joint of brass; the hand is a drawer that takes hold."""
        a = at((2, y0 + tall * .86, s * (Z + aw * .55))); hand = np.array(p['handN' if s > 0 else 'handF'], float) * (al / 33, (y0 + tall) / 85, Z / 40 * 1.02) + f.o; el, hand = ik(a, hand, al, al, (-.4, -.8, .5 * s))
        for u, v, w0 in ((a, el, aw), (el, hand, aw * .84)):
            d = (v - u) / (np.linalg.norm(v - u) + 1e-6); z = np.array([0, 0, 1.]) - d * d[2]; z /= np.linalg.norm(z); D = np.stack([np.cross(d, z), d, z], 1); L = np.linalg.norm(v - u) * .5; c.hull(lerp(u, v, .5), slab(w0 * .72, L * .86, w0 * .8, 1.2), body, R=D)
            n = 3 if size > 3 else 2
            for i in range(n):
                k = lambda e, i=i, D=D, m=lerp(u, v, (i + .5) / n): m + D @ (np.array([0, 0, w0 * .8]) + np.array([e[2], e[1], e[0]])); K = D @ np.array([[0, 0, 1.], [0, 1, 0], [1, 0, 0]]); front(c, k, K, w0 * .6, L * .8 / n, dark if i % 2 else body)
        c.blob(a, aw * .9, 'brass'); c.blob(el, aw * .74, 'brass')
        D = rot('z', np.degrees(np.arctan2(*(hand - el)[1::-1])) if np.linalg.norm((hand - el)[:2]) > 1 else 0); g = lambda v: hand + D @ (np.array(v, float) * aw / 13)
        c.hull(g((6, 0, 0)), slab(7 * aw / 13, 8.6 * aw / 13, 9 * aw / 13, 1), dark, R=D)
        for z in (-6.4, 0, 6.4): c.tube([g((11, 5, z)), g((19, 5, z)), g((22, 0, z))], [2.6 * aw / 13, 2.2 * aw / 13], 'brass')
        c.tube([g((11, -5, 0)), g((18, -6, 0)), g((21, -3, 0))], [2.8 * aw / 13, 2.2 * aw / 13], 'brass'); return g((18, 0, 0))
    far = arm(-1)
    c.hull(at((0, y0 + tall / 2, 0)), slab(X, tall / 2, Z, 1.6), dark, R=T); c.hull(at((0, y0 + tall + 1.6, 0)), slab(X + 3, 2.4, Z + 3, .8), body, R=T); c.hull(at((0, y0 - .6, 0)), slab(X + 2.4, 2.2, Z + 2.4, .8), body, R=T)
    K = T; great = {}                                                                                                          # three great drawers in the middle
    rh = tall / rows; cw = 2 * Z / cols; gy = [rows - 2, rows - 3, rows - 4] if rows > 4 else [rows - 1, rows - 2, rows - 3]
    for j in range(rows):
        for i in range(cols):
            y, z = y0 + rh * (j + .5), -Z + cw * (i + .5); mid = abs(z) < cw * (.6 if cols % 2 else 1.1)
            if j in gy and mid:
                great[gy.index(j)] = y; continue
            if j == 0 and mid: continue
            o = 5 if r.random() < .13 else 0; q = lambda v, y=y, z=z, o=o: at((X + o + v[0], y + v[1], z + v[2])); front(c, q, K, cw * .44, rh * .42, body if (i + j) % 2 else 'shelf' if size > 3 else body, depth=1.2 + o * .5)
            if o: c.hull(q((-1, rh * .30, 0)), slab(3, 1.4, cw * .3, .3), ('old', 'plum', 'teal')[(i + j) % 3], R=K)
    for k, y in great.items():
        w = cw * (.47 if cols % 2 else .92); o = 20 * p['ael'[k]]; empty = k in gone; q = lambda v, y=y, o=o: at((X + o + v[0], y + v[1], v[2]))
        if empty: c.hull(at((X + .4, y, 0)), slab(.5, rh * .44, w, .2), 'void', R=K); continue                                 # nothing in it any more, and light can get out
        if o > 1:
            c.hull(q((-o / 2, -rh * .1, 0)), slab(o / 2, rh * .30, w * .9, .4), dark, R=K)
            e = p['ael'[k]]; m = q((-o * .4, rh * .3 + 11 * e, 0)); U, V = (np.linalg.inv(c.V @ c.world) @ np.array(v, float) for v in ((1, 0, 0), (0, 1, 0))); near_ = c.toward(8); m = m + near_      # what is in it, and one can tell the three apart by their shapes
            if k == 0:                                                                                                         # a whole August
                c.blob(m, 6.4 * e, 'heat')
                for a in np.arange(9) * .698 + t * .2: d = U * np.cos(a) + V * np.sin(a); c.tube([m + d * 8.6 * e, m + d * (12 if int(a * 10) % 2 else 14) * e], [1.7, .7], 'heat')
            if k == 1: c.blob(m, 2.4 * e, 'tone'); [ring(c, m, U, V, r0 * e + .8 * np.sin(t + r0), 1.1, 'tone', 25) for r0 in (6, 10, 14)]       # what somebody called, and it comes back
            if k == 2:                                                                                                         # how a whole town laughed: open mouths and paper streamers
                for x, y, r0 in ((-10, 13, 11.5), (13, 23, 9)):
                    b = m + near_ * 2 + (U * x + V * (y + np.sin(t * 2 + x))) * e; bow = [b + (U * np.cos(a) + V * np.sin(a) * .95) * r0 * e for a in np.linspace(np.pi, 2 * np.pi, 11)]; front_ = near_ * .06
                    c.poly(bow, 'maw'); c.poly([b + front_ + U * u * r0 * e + V * v * r0 * e for u, v in ((-.86, -.04), (.86, -.04), (.74, -.30), (-.74, -.30))], 'white')
                    c.poly([b + front_ + (U * np.cos(a) * .52 + V * (np.sin(a) * .26 - .66)) * r0 * e for a in np.linspace(0, 2 * np.pi, 9)], 'rose'); c.tube(bow + [bow[0]], [1.7], 'mirth')
                for i in range(8): a = i * .8 + t * .3; b = m + near_ * 2 + (U * np.cos(a) * 20 + V * (np.sin(a) * 16 + 12)) * e; c.hull(b, slab(1.6, 1.1, .4, .1), ('yellow', 'teal', 'rose', 'white')[i % 4], R=rot('z', i * 50))
        front(c, q, K, w, rh * .44, 'plum' if size > 3 else 'edge', depth=2)
        for z in (-w * .55, w * .55): c.blob(q((4.6, rh * .1, z)), 1.4, KIND[k])
    side = lambda y, x: at((x, y, Z))                                                                                          # his sides are shelves with crates in them, his back was an aisle
    for j in range(rows):
        y = y0 + rh * j; c.hull(side(y + rh * .5, 0) + T @ np.array([0, 0, .3]), slab(X * .9, rh * .40, .4, .2), 'void', R=T); n = max(int(X / 5.4), 3)
        for i in range(n):
            x = -X * .82 + 1.64 * X * (i + .5) / n; h = rh * r.uniform(.2, .36)
            if r.random() < .18: continue
            c.hull(side(y + rh * .12 + h, x) + T @ np.array([0, 0, 1.6]), slab(X * .74 / n, h, 2.4, .4), ('dim', 'shelf', 'core', 'shelf')[int(r.integers(0, 4))] if size > 3 else ('core', 'edge')[i % 2], R=T); c.mark(side(y + rh * .12 + h, x) + T @ np.array([0, 0, 4.2]), hexc('fffcf0'))
    q = lambda v: at((X + v[0], y0 + rh * .46 + v[1], v[2])); w = 9 if size > 2 else 7                                         # the lowest drawer: small, warm, older than everything else
    c.hull(q((-1, 0, 0)), slab(2, rh * .44, w + 2, .4), 'void', R=K); front(c, lambda v: q((v[0] + 1 + 3 * p['peep'], v[1] - .6, v[2])), K, w, rh * .36, 'crate', depth=1.8)
    c.tube([q((1.4, rh * .38, -w * .7)), q((1.4, rh * .38, w * .7))], [.7], 'heat')                                             # light in the gap
    if p['peep'] > .3: [c.blob(q((2.4, rh * .34 + 3 * p['peep'], 4 * s)), (1.4, 2.6, 2.4), 'rose') or c.blob(q((1.6, rh * .34 + 3.4 * p['peep'], 4 * s)), (1.6, 3.6, 3.4), 'dorm') for s in (-1, 1)]
    if size > 3:                                                                                                               # what does not fit any more stands on his shoulders
        for s in (-1, 1):
            for i in range(3 if size == 5 else 2): b = at((-8 + 9 * (i % 2), y0 + tall + 7 + 7 * i, s * (Z - 9 + 2 * i))); D = T @ rot('y', 14 * i * s - 8); c.hull(b, slab(6.4 - i, 4.2, 6.4 - i, .6), ('dim', 'shelf', 'core')[i], R=D); label(c, b + D @ np.array([6.8 - i, 0, 0]), D, 3, 1.7, 1)
    _, F, h = f.head((X * .2, y0 + tall + hs * .9 + 5, 0), -8); c.tube([at((2, y0 + tall, 0)), h((0, -hs * .5, 0))], [hs * .4], 'brass')
    c.hull(h((0, 0, 0)), slab(hs * .84, hs * .8, hs, 1.6), body, R=F); c.hull(h((0, hs * .86, 0)), slab(hs * 1.0, 2.4, hs * 1.16, .8), dark, R=F)       # a chest with two round windows and a drawer that speaks
    for s in (-1, 1):
        e = lambda x, y=0, z=0: h((hs * .84 + x, hs * .24 + y, s * hs * .46 + z)); c.hull(e(.4), disc(1, hs * .36, 16), 'brass', R=F); c.hull(e(1), disc(.8, hs * .27, 14), 'void', R=F)
        if p['eyes'] == 'shut': c.tube([e(2.4, 0, -hs * .22), e(2.6, -hs * .10, 0), e(2.4, 0, hs * .22)], [1.1], 'heat')
        else: c.blob(e(1.6, -hs * .02, 0), (1.6, hs * (.20 if p['eyes'] != 'fierce' else .13), hs * .17), 'heat', R=F)
        c.tube([h((hs * .9, hs * (.66 if p['eyes'] != 'fierce' else .56), s * hs * .2)), h((hs * .9, hs * (.62 if p['eyes'] != 'fierce' else .72), s * hs * .78))], [1.6], 'core')
    o = 3 + hs * .5 * p['mouth']; m = lambda v: h((hs * .84 + o + v[0], -hs * .46 + v[1], v[2])); c.hull(m((-o / 2, 0, 0)), slab(o / 2, hs * .18, hs * .6, .3), 'void', R=F); front(c, m, F, hs * .66, hs * .24, dark, depth=1.4)
    c.poly([m((3.4, -hs * .14, -hs * .4)), m((3.4, -hs * .14, hs * .4)), m((4.4, -hs * .62, hs * .34)), m((4.4, -hs * .62, -hs * .34))], 'paper'); line(c, m((4.6, -hs * .34, -hs * .24)), m((4.6, -hs * .34, hs * .24)), PEN)       # "Thank you for asking."
    for s in (-1, 1): c.tube([h((hs * .8, hs * (.92 + u), s * hs * v)) for u, v in ((.02, 1.1), (.06, .8), (.3, .5), (.52, .3), (.5, .18), (.38, .2))], [hs * .11, hs * .13, hs * .10], body)      # scrolls, like on a good old cupboard
    b = h((hs * .76, hs * .92 + 2, 0)); c.hull(b, drum(1, hs * .2, 14), dark, R=F); c.blob(b + F @ np.array([0, 1.4, 0]), (hs * .19, hs * .19, hs * .19), 'brass'); c.blob(b + F @ np.array([0, hs * .19 + 2, 0]), 1.2, 'steel')           # a bell on a counter that nobody ever rang
    near = arm(1)
    if p['glow'] > 0: [c.hull(at((20 * np.cos(a * 2), y0 + tall * .6 + (tall * .62) * np.sin(a), (Z + 26) * np.cos(a))), slab(.5, 4, 6, .1), 'paper', R=T @ rot('x', i * 40)) for i, a in enumerate(np.arange(10) * .628 + p['glow'])]
    if p['sleep'] >= 0: sleepy(c, h((4, hs + 10, 10)), p['sleep'])
    return f.finish(MATS, near, near, far, ember=GLOW)


def alone(f, p):
    """What is left: one drawer on four small feet, and it opens from inside."""
    import emil
    c, at, T = f.c, f.at, f.T; q = lambda v: at(np.array(v, float) + (0, 6, 0)); o = 16 * p['peep']
    for x in (-13, 13):
        for z in (-15, 15): c.blob(q((x, -3, z)), (3, 3, 3), 'brass')
    c.hull(q((0, 11, 0)), slab(17, 11, 20, 1.4), 'edge', R=T); c.hull(q((0, 22.6, 0)), slab(18.6, 1.6, 21.6, .6), 'crate', R=T); c.hull(q((17, 10.6, 0)), slab(.6, 8.4, 17, .2), 'void', R=T)
    if o > 1: c.hull(q((17 + o / 2, 5, 0)), slab(o / 2, 3.6, 15.4, .3), 'edge', R=T); c.hull(q((17 + o / 2, 8.8, 0)), slab(o / 2, .6, 14.6, .2), 'gown', R=T)
    front(c, lambda v: q((17 + o + v[0], 9.6 + v[1], v[2])), T, 16.4, 7.6, 'crate', depth=2)
    for x, y in ((-9, 15), (4, 8), (-2, 4)): line(c, q((x, y, 20.4)), q((x + 8, y + 1, 20.4)), -1)
    if o > 4: emil.body(c, q((17 + o * .6, 11.5, 0)), T, p | dict(handN=(8, 25, 9), handF=(8, 25, -9)) if p['eyes'] == 'shut' else p | dict(handN=(9, 11, 5), handF=(9, 12, -5)), .9)
    if p['sleep'] >= 0: sleepy(c, q((4, 30, 8)), p['sleep'])
    tip = q((22 + o, 10, 0)); return f.finish(MATS, tip, tip, tip, ember=GLOW)


def frames(size=5):
    if size == 1:                                                                                                              # it stays shut while one fights it; what it hits with is the drawer itself
        at = lambda e, i=0, **kw: REST | dict(peep=e, eyes='open', phase=i / 6) | kw; push = lambda *e: [at(v) for v in e]
        return dict(idle=[at(.10 + .08 * np.sin(i * 1.05), i) for i in range(6)], home=[at(1, i) for i in range(6)], opens=push(0, .3, .7, 1), wind=push(.1, .04, 0, 0), slash=push(.24, .20, .12, .1), hurt=push(.2, .02), nap=[at(.1, i, sleep=i / 6) for i in range(6)],
                    down=[at(1, i, eyes='shut') for i in range(4)])
    F = moves(REST, reach=44, top=94, low=24, step=6, jump=0, heavy=.4, sink=2, wide=1.1, down=dict(handN=(42, 18, 38), handF=(40, 20, -36), lean=8, peep=.6))
    for k in 'ael': F[f'pull_{k}'] = [F['idle'][0] | {k: v} | dict(handN=(50, 25 + 11 * ('lea'.index(k)), 26), eyes='open' if v < 1 else 'fierce', mouth=v * .6, phase=v / 6) for v in (.25, .6, .9, 1.)]    # he pulls one of the three
    for f in F['hurt']: f['peep'] = .5
    F['nap'] = [f | dict(eyes='shut', sleep=i / 6) for i, f in enumerate(F['idle'])]
    return F
