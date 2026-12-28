"""The Mooring Rope: a figure eight that lies on its side and is never still. Both ends of it belong to somebody else.

tight 1: a straight line, the loops pressed flat. tight 0: a deep arc, and the eight hangs at the bottom of it with wide loops."""
from gangway import *

W, H, OX, OY = SIZE = (244, 136, 128, 12)
MATS = GANG
#        x, y: where the knot is; l, r: where the two ends are; wig: how much it wriggles; wide: how large the loops are, spin: how the knot is turned
REST = BASE | dict(lean=0, tight=1., x=0., y=0., lx=-54., ly=0., rx=54., ry=0., wig=1., wide=0., spin=0., hold=0., knot=1.)


def line(a, b, sag, wig, ph, n=17, side=1):
    """From an end to the knot. sag: how far it hangs below the straight line, wig: a wave that runs along it."""
    t = np.linspace(0, 1, n)[:, None]; a, b = np.array(a, float), np.array(b, float); p = a * (1 - t) + b * t; u = t[:, 0]; p[:, 1] += -sag * u * (1 - u) * 4 * .5 + wig * np.sin(u * 9.4 - ph * 6.283 * side) * np.sin(np.pi * u); return p


def look(c, F, kind, mouth):
    """Its face sits on a patch of pale twine, so that one sees it on the brown rope. The eyes are tall and always a little tired."""
    F0 = lambda x, y, t: c.mark(F(x, y), t, 9)
    for s in (-1, 1):
        for x in np.arange(-2.5, 2.6, .5):
            if kind in ('shut', 'glad'): y = (x * x * .28 - 1) * (1 if kind == 'shut' else -1); [F0(4.4 * s + x, y + u, INK) for u in (0, .8)]; continue
            for y in np.arange(-3.5, 3.6, .5): (x / 2.1) ** 2 + (y / (3.6 if kind == 'wide' else 3.1)) ** 2 <= 1 and F0(4.4 * s + x, y, WHITE if x < -.4 and y > .6 else INK)
        if kind == 'fierce': [F0(4.4 * s + x, 3.6 + x * s * .5 + u, INK) for x in np.arange(-3.4, 3.5, .5) for u in (0, .8)]
        elif kind != 'glad': [F0(4.4 * s + x, 5.4 - x * s * .4, INK) for x in np.arange(-2.4, 2.5, .5)]
    if mouth > .3: [F0(x, -6 + y, INK) for x in np.arange(-2, 2.1, .5) for y in np.arange(-1.6, 1.7, .5) if (x / 2.2) ** 2 + (y / 1.8) ** 2 <= 1]
    else: [F0(x, -5.6 + (.16 if kind == 'glad' else -.12) * x * x, INK) for x in np.arange(-3, 3.1, .5)]


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=0); k = float(np.clip(p['tight'], 0, 1)); ph = p['phase']; w = p['wig']; base = 40.
    end = 40 + 26 * (1 - k); kx, ky = p['x'], 40 - 18 * (1 - k) + p['y'] + 1.2 * w * np.sin(6.283 * ph); G = lambda q: g(*q)
    a, b = (p['lx'], end + p['ly'], 0), (p['rx'], end + p['ry'], 0); m = (kx, ky, 0); sp = np.radians(p['spin'] + 3 * w * np.sin(6.283 * ph)); r = 3.1 + .7 * (1 - k)
    for s, e in ((-1, a), (1, b)):
        q = line(e, (kx + s * 8 * np.cos(sp), ky + s * 8 * np.sin(sp) + 3, -3), 15 * (1 - k), w * (1.1 + 1.6 * (1 - k)), ph, side=s); rope(c, [G(v) for v in q], r); o = np.array(e, float)     # and at each end an eye for a hand
        rope(c, [G(o + (s * (5.6 - 5.6 * np.cos(t)), 5 * np.sin(t), 0)) for t in np.linspace(0, 6.283, 15)], 2.1, lay=3.4); c.tube([G(o + (-s * 1, 0, 0)), G(o + (-s * 5, 0, 0) * np.array([1, 1, 1]))], [r + 1.1], 'hemp2')
    A, B = 12.5 + 5.5 * (1 - k) + 6 * p['wide'], 5.4 + 7.6 * (1 - k) + 5 * p['wide']                                                        # the two loops: flat when it is taut and wide when it hangs
    for s in (-1, 1):
        P = []
        for t in np.linspace(-np.pi, np.pi, 25):
            x = s * (8 + A * (1 + np.cos(t))); y = B * np.sin(t) * (1 + .25 * np.cos(t)) - (1 - k) * 3.4 * (1 + np.cos(t)) + w * .9 * np.sin(6.283 * ph + s + t) * (1 + np.cos(t)); P.append(G((kx + x * np.cos(sp) - y * np.sin(sp), ky + x * np.sin(sp) + y * np.cos(sp), 4 + 1.6 * np.sin(t))))
        rope(c, P, r + .3)
    # the knot in the middle: a ball of turns that lie across each other, and it looks out of them
    D = T @ rot('z', np.degrees(sp)); o = G((kx, ky + 1, 6)); R0 = 14.6; c.blob(o, (R0, R0 * .96, R0 * .9), 'hemp2', R=D)
    for z in (-10.2, 10.2): rope(c, [o + D @ np.array([z * (1 - .10 * np.cos(t) ** 2), R0 * 1.0 * np.sin(t) * .93, R0 * .92 * np.cos(t)]) for t in np.linspace(-1.75, 1.75, 17)], 2.5, new=True)
    for y in (11.4, -11.6): rope(c, [o + D @ np.array([R0 * np.sin(t) * .84, y, R0 * .86 * np.cos(t)]) for t in np.linspace(-1.4, 1.4, 13)], 2.3)
    c.blob(o + D @ np.array([0, 0, 3.4]), (10.4, 10.2, 10.6), 'twine', R=D); look(c, lambda x, y: o + D @ np.array([x, y + 1.6, 14.6]), p['eyes'], p['mouth'])
    if p['sleep'] >= 0: sleepy(c, o + D @ np.array([10, 14, 4]), p['sleep'])
    return f.finish(MATS, G(a), G(a), G(b))


def frames():
    s = lambda t: np.sin(6.283 * t); S = dict(tight=0.)
    F = acts(REST, dict(x=12, lx=-44, spin=-8, eyes='fierce', wig=1.6), dict(x=-26, lx=-86, spin=5, wig=.4, eyes='fierce', mouth=1.), dict(tight=0., y=-7, x=6, lx=-42, rx=42, ly=10, ry=10, wide=.25, wig=1.8, eyes='fierce'), dict(tight=1., x=-32, lx=-104, rx=54, y=4, ly=2, spin=6, wig=.2, eyes='fierce', mouth=1.),
        dict(x=9, y=9, spin=16, wide=.4, tight=.75, eyes='shut', mouth=1.), (dict(tight=.6, wide=.3, eyes='glad'), dict(tight=.9, eyes='glad')), dict(tight=1., y=-29, lx=-48, ly=-37, rx=48, ry=-37, wide=.5, wig=0., eyes='shut'))
    P = lambda **k: REST | k
    F['slack'] = [P(tight=0., phase=i / 6, eyes='open') for i in range(6)]; F['slackwind'] = [P(tight=.1, x=10, lx=-46, spin=-14, wig=2., eyes='fierce', phase=i / 6) for i in range(3)]
    F['tense'] = [P(tight=.5, phase=.2, wig=2.2), P(tight=.85, phase=.6, wig=2.6)]                                                       # from one to the other, and back again
    F['left'] = [P(tight=.8, phase=i / 6, x=-4, eyes='wide', wig=.8) for i in range(6)]; F['right'] = [P(tight=.8, phase=i / 6, x=4, eyes='wide', wig=.8) for i in range(6)]
    F['calm'] = [P(tight=.55, phase=0., wig=0., wide=.12, eyes='glad', y=.6 * np.sin(6.283 * i / 6)) for i in range(6)]; return F
