"""Old Tusk: a walrus at a small table with two cups. He never gets up. The other chair is taken, and he leans in front of it when somebody comes too near."""
from harbour import *

W, H, OX, OY = SIZE = (330, 205, 196, 14)
MATS = HARBOUR
REST = BASE | dict(lean=0, tilt=0., la=(-30, 40), lb=(41, 44), chair=1., table=1., shake=0., snowy=0., steam=0., laugh=0., cup=0.)
CHAIR, TABLE = -100, -58


def seat_(c, n, G, x, z=0., k=1.):
    """His chair: a slender one with a round back and a cushion. The cushion has been sat on for forty years."""
    q = lambda a, b, d=0.: n(x + a * k, b * k, z + d * k); [c.tube([q(a, 0, d), q(a * .86, 26, d * .86)], [2 * k], 'seat') for a in (-13, 13) for d in (-10, 10)]; c.hull(q(0, 27), slab(15 * k, 2 * k, 12 * k, 2 * k), 'seat', R=G); c.blob(q(0, 30, 1), (13.4 * k, 3.2 * k, 11 * k), 'mustard', R=G)
    c.tube(bezier([q(-13, 28, -10), q(-15, 78, -14), q(15, 78, -14), q(13, 28, -10)], 17), [2.2 * k], 'seat'); [c.tube([q(a, 29, -10), q(a * 1.05, 62 - abs(a) * .5, -13)], [1.4 * k], 'seat') for a in (-5, 0, 5)]


def cup_(c, n, G, x, y, z, k=1., mat='creamw', tea=True): c.tube([n(x + 5 * k + 3 * k * np.sin(a), y + 4 * k + 2.6 * k * np.cos(a), z) for a in np.linspace(0, 3.14, 9)], [1.1 * k], mat); c.hull(n(x, y + 4 * k, z), drum(4 * k, 4 * k, 18, 5.6 * k), mat, R=G); tea and c.hull(n(x, y + 7.96 * k, z), drum(.12 * k, 4.6 * k, 18), 'marm', R=G); c.hull(n(x, y, z), drum(.6 * k, 7.6 * k, 20), 'teal', R=G)


def table_(c, n, G, x, z=4., cups=2):
    c.tube([n(x, 0, z), n(x, 31, z)], [2.8], 'seat'); [c.tube([n(x, 7, z), n(x + a, 1, z + d)], [2, 1.6], 'seat') for a, d in ((-11, 6), (11, 6), (0, -11))]; c.hull(n(x, 33, z), drum(1.8, 21, 28), 'seat', R=G); cup_(c, n, G, x - 11, 35.6, z + 5, 1.15)
    if cups > 1: cup_(c, n, G, x + 9, 35.6, z + 7, 1.15, 'knit')


def draw(p):
    f, c, T, g = stand(p, SIZE, .94, tip=-14); G, n = still(c, p, -14); ph = p['phase'] * 6.283; sh = 2.6 * p['shake'] * np.sin(p['phase'] * 25); lau = p['laugh'] * abs(np.sin(ph)) * 3; h = lambda x, y, z=0.: g(x + sh * min(1, y / 60), y + lau * min(1, y / 70), z); F_ = facing(c)
    if p['chair']: seat_(c, n, G, CHAIR, -8)
    if p['table']: table_(c, n, G, TABLE)
    # he sits on a chest, and one sees little of it
    c.hull(n(16, 12, -4), slab(37, 12, 20, 2), 'planks', R=G); [c.hull(n(16 + x, 12, 16.4), slab(2.4, 12.4, .8, .4), 'tar', R=G) for x in (-25, 25)]
    for s in (-1, 1): c.blob(h(8 + 22 * s, 7, 25), (17, 6.4, 12), 'walrus', R=T @ rot('y', 14 * s)); [c.tube([h(8 + 22 * s + 6 * i, 6, 34), h(8 + 22 * s + 7.6 * i, 5, 38)], [2.4, 1.4], 'walrus', new=False) for i in (-1, 0, 1)]
    c.new(); [c.blob(h(6, y, 0), (r, 14, r * .74), 'knit', R=T, new=False) for y in np.arange(30, 82, 2.5) for r in [np.interp(y, (30, 42, 55, 68, 80), (42, 43, 40, 35, 29))]]                                                                                    # a jersey that somebody has knitted for him
    R_ = lambda y: np.interp(y, (20, 30, 42, 55, 68, 80, 92), (38, 42, 43, 40, 35, 29, 20)); zf = lambda x, y: .74 * R_(y) * np.sqrt(max(0, 1 - (x / R_(y)) ** 2))
    for y in np.arange(22, 88, 6.4):                                          # rows of stitches, and one broad pattern across his chest
        for x in np.arange(-R_(y) * .92, R_(y) * .92, 3.2): c.mark(h(6 + x, y + (1.2 if int(x // 3.2) % 2 else 0), zf(x, y)), hexc('f0e4c8') if 44 < y < 66 and (int(x // 3.2) + int(y // 6.4)) % 2 else -1, 5)
    c.tube([h(6 + 41 * np.sin(a), 21, 30 * np.cos(a)) for a in np.linspace(-1.5, 1.5, 19)], [3.6], 'creamw')
    # a broad head on hardly any neck: bristles like a doormat, two tusks, one of them shorter
    D = T @ rot('z', p['tilt']); o = h(1, 98, 9); k = lambda x, y, z=0.: o + D @ np.array([x, y, z], float)
    c.tube([h(4 + 25 * np.sin(a), 84 - 3 * np.cos(a), 19 * np.cos(a) + 3) for a in np.linspace(-1.8, 1.8, 19)], [6], 'creamw'); c.blob(k(0, 4), (25, 21, 20), 'walrus', R=D); c.blob(k(0, 14, -1), (20, 15, 17), 'walrus', R=D, new=False)
    c.hull(k(1, 25, -1), drum(4.4, 17.4, 26, 16), 'knit', R=D @ rot('z', -4)); c.blob(k(1, 30, -1), (16.6, 9, 15), 'knit', R=D, new=False); c.tube([k(1 + 17.6 * np.sin(a), 23.4, -1 + 17.6 * np.cos(a)) for a in np.linspace(-1.9, 1.9, 19)], [3.6], 'creamw'); c.blob(k(3, 41, -1), 4.6, 'creamw')
    mo = p['mouth']
    for s, l in ((-1, 25), (1, 18)): c.tube(bezier([k(8.4 * s, -7, 17), k(9.4 * s, -16, 21), k(8.4 * s, -10 - l, 19)], 9), [3.6, 3, 1.4], 'ivoryt')
    if mo > .25: c.blob(k(0, -13 - 3 * mo, 14), (8, 4 + 4.4 * mo, 6), 'nose', R=D); c.blob(k(0, -16 - 5 * mo, 16.4), (5, 2 + mo, 4), 'plum', R=D)
    for s in (-1, 1): c.blob(k(9.4 * s, -4.4 + mo, 16), (11.4, 8.4, 8.4), 'whisk', R=D); [c.tube([k(9.4 * s + 3.4 * i, -5 + mo, 22), k(10 * s + 5.4 * i, -13 - (i % 2) + mo, 23)], [1.3, .5], 'whisk', new=False) for i in (-2, -1, 0, 1, 2)]; [c.mark(k(9.4 * s + x, -3 + y + mo, 25), INK, 5) for x, y in ((-4, 0), (0, 2), (4, 0), (0, -2))]
    c.blob(k(0, 2.4, 22), (5.4, 3.4, 3), 'nose', R=D); look(c, lambda x, y: k(x, 9 + y, 18), 10.4, p['eyes'], (2.2, 2.9), brow=1., worry=.8 if p['eyes'] == 'open' else 0, lid=.2)
    [c.tube([k(10.4 * s - 5, 15.4 + s * 1.2, 18.6), k(10.4 * s + 5, 15.4 - s * 1.2, 18.6)], [1.7], 'whisk') for s in (-1, 1) if p['eyes'] != 'fierce']
    def arm(e, s, z):
        a = h(6 + 31 * s, 72, 6); b = g(e[0], e[1], z); m = lerp(a, b, .5) + F_ @ np.array([8 * s, -7, 6]); c.tube(bezier([a, m, m, b], 11), [12, 11.4, 9.4], 'knit'); d = b - m; d = d / (np.linalg.norm(d) + 1e-6); c.tube([b - d, b + d * 1.6], [10.4], 'creamw'); u = np.cross(F_[:, 2], d); u = u / (np.linalg.norm(u) + 1e-6)
        c.tube([b + d * 4, b + d * 13], [8.4, 9.4], 'walrus'); [c.tube([b + d * 12 + u * 4.6 * i, b + d * (22 - abs(i)) + u * 6 * i], [3.8, 2.4], 'walrus', new=False) for i in (-1, 0, 1)]; return b + d * 14
    B = arm(p['lb'], 1, 24); A = arm(p['la'], -1, 30)
    if p['cup']: M = F_; c_ = lambda x, y, z=0.: A + M @ np.array([x, y, z], float); cup_(c, c_, M, -4, 2, 8, 1.3, 'knit')
    if p['steam'] > 0: [c.blob(n(TABLE - 11 + 2.6 * np.sin(2.1 * i + ph), 50 + 6 * i, 9), (3.2 - .5 * i,) * 3, 'steamy') for i in range(4)]
    if 0 < p['snowy'] < .3: [c.blob(h(6 + 28 * s, 84, 4), (14, 5, 12), 'snowm') for s in (-1, 1)]; cap(c, k(1, 39), D, (14, 4.6, 12), 5)
    if p['snowy'] >= .3: flakes(c, lambda x, y, z: g(x, y + 60, z + 16), 28, 62, p['snowy'], 5, 2.6)
    if p['sleep'] >= 0: pass                                                   # he never lies down, and nothing of him shall look like it
    return f.finish(MATS, A, A, B)


def frames():
    s = lambda t: np.sin(6.283 * t)
    F = acts(REST, dict(lean=-6, la=(-46, 76), eyes='fierce'), dict(lean=13, la=(-68, 66), eyes='fierce', mouth=.3), dict(lean=-7, la=(-40, 96), lb=(44, 90), eyes='fierce', mouth=.8), dict(lean=17, la=(-72, 72), lb=(-40, 66), eyes='fierce', mouth=.7),
             dict(lean=-8, la=(-36, 60), lb=(48, 56), eyes='shut', tilt=-6), (dict(la=(-16, 52), lb=(20, 52), eyes='glad'), dict(la=(-30, 54), lb=(34, 54), eyes='glad')), dict(), lambda t: dict(tilt=1.6 * s(t), la=(-30, 40 + 1.6 * s(t)), lb=(41, 44 + 1.2 * s(t))))
    F['down'] = [REST | dict(tilt=7, eyes='open', la=(-30, 38), lb=(38, 40), sleep=-1.) for _ in range(4)]                                                                     # not beaten: he sits there and looks across
    F['table'] = [REST | dict(lean=5 + 2 * i, la=(-50, 50), tilt=5, eyes='open') for i in range(2)]                                                                            # a second before he leans over
    F['before'] = [REST | dict(lean=24, tilt=-9, la=(-76 + s(i / 4), 86), lb=(-8, 52), eyes='fierce', phase=i / 4) for i in range(4)]
    F['shaken'] = [REST | dict(snowy=u, shake=float(u > .2), phase=u * .7, eyes='shut', tilt=9 * (-1) ** i * (u > .2), la=(-42, 52), lb=(50, 52)) for i, u in enumerate((.1, .32, .55, .85))]
    F['straight'] = [dict(p, phase=i / 4) for i, p in enumerate(F['down'])]                                                                                                   # so he stays after the fight
    F['laugh'] = [REST | dict(laugh=1., phase=i / 4, mouth=1. - .3 * (i % 2), eyes='glad', tilt=-6 + 4 * (i % 2), la=(-20, 50), lb=(46, 58 + 5 * (i % 2))) for i in range(4)]
    F['tells'] = [REST | dict(la=(-52, 74 + 8 * s(i / 4)), lb=(56, 74 - 8 * s(i / 4)), eyes='glad' if i < 2 else 'open', mouth=.5 * (i % 2), tilt=3 * s(i / 4)) for i in range(4)]
    F['sips'] = [REST | dict(cup=1., la=(-22, 70 + 2 * i), tilt=4, eyes='shut') for i in range(2)]; return F
