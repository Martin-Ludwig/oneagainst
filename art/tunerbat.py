"""Tuner Bat: only sleeps when every crystal is in tune, so it has been awake for years. It hangs head down from a cord and its ears are a tuning fork.

The cord goes up out of the picture; whoever is made of wire and patience does not fall down."""
from cavern import *

MATS = CAVE | {'pelt': (R('382048', '644070', '987098', 'ccA0bc'.lower(), 'f0d0dc'), .1, .05), 'pale': (R('8c7088', 'c4a8b8', 'f0dce0', 'ffffff'), .1, .1), 'skinw': (R('241c40', '40305c', '685084', '9c80b0', 'd4b8dc'), .15, .04), 'forky': (R('5c6c84', '9cb0c0', 'dcecf0', 'ffffff'), .9, .15), 'vest': (R('14505c', '1c8088', '44b8b4', '94e8dc'), .2, .05), 'inner': (R('b86c8c', 'f0a4b8', 'ffd4dc'), .1, .1)}
SIZE = W, H, OX, OY = 170, 172, 86, 12
REST = BASE | dict(handN=(9, 56, 21), handF=(19, 58, -15), aimN=100., lean=0, eyes='tired', open=.15, swing=0., down_=0.)
TOP = 82.


def draw(p):
    f = Figure(p | dict(lean=0), SIZE, 1.2); c = f.c; t = p['phase'] * 6.283; low = p['down_']; sw = p['swing'] - p['lean'] * .5; A = rot('z', sw); hook = np.array([0, TOP + 34, 0]) + f.o * (1, .4, 1) - np.array([0, 34 * low, 0]); at = lambda *v: hook + A @ (np.array([v[0], (v[1] - TOP - 34), v[2]], float))
    T = A; c.tube([at(0, TOP - 2, 0), hook, hook + (0, 60, 0)], [.9], 'cream'); c.tube([at(0, TOP - 4, -8), at(0, TOP - 4, 8)], [1.6], 'brass'); [c.tube([at(0, TOP + 3, 0), at(0, TOP - 4, 7 * s)], [.8], 'cream') for s in (-1, 1)]; [c.blob(at(0, TOP - 4, 8.4 * s), 2.2, 'brass') for s in (-1, 1)]
    for s in (-1, 1): c.tube([at(0, 72, 3.4 * s), at(1, TOP - 5, 4 * s)], [2.2, 1.6], 'pelt'); [c.tube([at(-1.6, TOP - 2.4, (4 + k) * s), at(1.8, TOP - 3, (4 + k) * s)], [.9], 'pale') for k in (-1.4, .6)]
    c.blob(at(0, 63, 0), (9.6, 12.4, 10), 'pelt', R=T); c.blob(at(3, 61, 0), (7.6, 10, 7.8), 'vest', R=T); [c.blob(at(10.4, 56 + 5 * i, 0), .9, 'brass') for i in range(3)]
    def wing(s):
        hand = np.array(p['handN' if s > 0 else 'handF'], float) * (1, 1, 1); h0 = at(0, 56, 8 * s); o = p['open']; reach = hand + f.o * (1, .4, 1) + (0, 6, 0); el = lerp(h0, reach, .5) + np.array([-6 - 8 * o, 6, 6 * s]); far = el + np.array([-10 - 10 * o, 20 + 3 * np.sin(t), 6 * s * (1 + o)]); mid = at(-8, 72, 5 * s)
        c.poly([h0, el, far, mid], 'skinw', normal=(.2, .1, s)); c.poly([el, reach, lerp(reach, far, .5) + np.array([0, -4, 0]), far], 'skinw', normal=(.4, .1, s), new=False)
        for a, b in ((h0, el), (el, reach), (el, far), (el, mid)): c.tube([a, b], [1.5, .9], 'pelt', new=False)
        return reach
    far = wing(-1); c.blob(far, 2.4, 'pelt')
    # head: below, and everything in it upside down
    F = T @ rot('y', -26 + p['turn']) @ rot('z', p['nod']); o = at(2, 40, 0); h = lambda *v: o + F @ np.array(v, float)
    c.blob(o, (13, 12, 13.6), 'pelt', R=F); c.blob(h(5.6, 1, 0), (9.2, 8.8, 10.6), 'pale', R=F); [c.tube([h(1 + 9 * np.cos(a), 9 + 3 * abs(np.sin(3 * a)), 9 * np.sin(a)), h(1 + 11 * np.cos(a), 13, 11 * np.sin(a))], [2, .6], 'pelt') for a in np.arange(9) * .7]
    c.blob(h(14.6, 3, 0), (2, 2, 2.8), 'inner', R=F)
    for s in (-1, 1): eye(c, h(14.6, -2.2, 5.6 * s), p['eyes'], 4, 6); c.tube([h(13.6, -8, 2.4 * s), h(12, -8.4 + (2 if p['eyes'] == 'fierce' else -.4), 8 * s)], [1], 'pelt'); c.tube([h(14.6, 2, 4 * s), h(13.4, 2.4, 8 * s)], [.8], 'inner')            # rings under the eyes, that means above them
    c.dot(h(13.8, 7, 0), 5, 1 + int(3 * p['mouth']), (72, 32, 60)); [c.dot(h(13.8, 7, 2 * s), 1, 2, (255, 255, 255), dy=-1) for s in (-1, 1)]
    c.tube([h(-1, -10, 0), h(-1, -14, 0)], [2.6, 2.2], 'forky'); b = 1.2 * p['glow'] * np.sin(9 * t + 1)                    # the ears: two prongs on one stem, and they hum
    for s in (-1, 1): c.tube([h(-1, -14, 0), h(-1, -16, 6 * s), h(-1, -20, 8.6 * s), h(-1, -36, (8.6 + b) * s)], [2.2, 2.2, 2.4, 2.4], 'forky', new=False); c.blob(h(.8, -27, 8.7 * s), (1.4, 5.6, 1.4), 'inner', R=F)
    if p['glow'] > 0 or p['mouth'] > .5: [c.tube([h(1, -30 + (14 + 6 * k) * np.sin(a) * .5, (8.6 + 6 + 4.4 * k) * s * np.cos(a)) for a in np.linspace(-.8, .8, 9)], [.3, 1, .3], 'ringing') for s in (-1, 1) for k in range(2)]
    near = wing(1); D = rot('z', p['aimN']); g = lambda *v: near + D @ np.array(v, float); c.tube([g(-4, 0, 0), g(13, 0, 0)], [1.1], 'wood'); c.tube([g(13, -4, 0), g(13, 4, 0)], [2.8], 'cream'); [c.tube([g(13, y, 0), g(13, y + .6 * np.sign(y), 0)], [3.1], 'brass') for y in (-3.6, 3.6)]; c.blob(near, 2.6, 'pelt')      # a small mallet
    if p['sleep'] >= 0: sleepy(c, h(10, 16, 12), p['sleep'])
    return f.finish(MATS, near, g(15, 0, 0), far, ember=GLOW)


def frames():
    F = moves(REST, reach=30, top=66, low=20, step=12, jump=4, heavy=1.6, sink=0, down=dict(handN=(8, 50, 10), handF=(8, 50, -10), open=0.), idle=lambda t: dict(swing=3 * np.sin(6.283 * t), eyes='tired' if t < .8 else 'shut', open=.15 + .06 * np.sin(6.283 * t)))
    for k in ('slash', 'stab', 'cast', 'final'): F[k] = [q | dict(open=.8, swing=14) for q in F[k]]
    for k in ('raise', 'wind'): F[k] = [q | dict(open=.5, swing=-10) for q in F[k]]
    return F
