"""The Millstone: an old millstone with a face, who turns and turns. He has never got to the end of his round.

roll: how far he has turned, in degrees; his face stays upright. dizzy: he has met the wall."""
from smallstuff import *

W, H, OX, OY = SIZE = (264, 186, 140, 12)
MATS = STOVE | {'mill': (R('3c3448', '685c70', '9c8c98', 'd0c0bc', 'f4e8dc'), .1, .10), 'milg': (R('241c30', '443850', '6c5c74'), .0, .05), 'flour': (R('b0a4b8', 'e4dcdc', 'fffcf4', 'ffffff'), .0, .05)}
REST = BASE | dict(lean=0, la=(-62, 44), ra=(56, 44), step=0., hop=0., roll=0., dust=0., dizzy=False, crack=False)


def draw(p):
    f, c, T, g = stand(p, SIZE, .94, tip=-8); D = T @ rot('z', p['lean']); q = p['squash']; o = g(0, 10 + p['hop'] + 58 * q); k = lambda x, y, z=0.: o + D @ np.array([x, y * q, z], float)
    for s in (-1, 1): b = g(24 * s + 10 * p['step'] * s, 5 + p['hop'] * .7, 14); c.tube([k(22 * s, -46, 6), b], [5.4], 'milg'); c.blob(b + T @ np.array([-4, 0, 1]), (12, 6, 8), 'walnut')
    F = D @ rot('x', 90); c.hull(o, drum(15, 57, 44), 'mill', R=F); c.hull(k(0, 0, 15), drum(1.6, 52, 44), 'mill', R=F)
    # furrows turn with him, flour lies in them
    a0 = np.radians(p['roll'])
    for i in range(10): a = a0 + i * .6283; u = np.array([np.cos(a), np.sin(a)]); w = np.array([-u[1], u[0]]); c.tube([k(*(u * 27), 17), k(*(u * 48 + w * 9), 17)], [2.2], 'milg'); c.tube([k(*(u * 34 + w * 8), 17.4), k(*(u * 47 + w * 15), 17.4)], [1.5], 'flour' if i % 3 == 0 else 'milg')
    c.tube([k(56 * np.cos(a), 56 * np.sin(a), 0) for a in np.linspace(0, 6.283, 45)], [3.4], 'tinm'); [c.blob(k(56 * np.cos(a0 + i * 1.0472), 56 * np.sin(a0 + i * 1.0472), 3), 3, 'goldn') for i in range(6)]
    c.hull(k(-3, 0, 17), drum(2.4, 26, 32), 'mill', R=F); n = D @ rot('z', p['nod']); h = lambda x, y: k(-3, 0, 20) + n @ np.array([x, y, 0.])
    if p['dizzy']:
        for s in (-1, 1): c.tube([h(9 * s + (1 + 4.4 * t) * np.cos(t * 12), 4 + (1 + 4.4 * t) * np.sin(t * 12)) for t in np.linspace(0, 1, 21)], [1.1], 'inkn')
    else:
        look(c, h, p, 0, 4, 4, 9.4, .5)
    for s in (-1, 1): t = 0 if p['eyes'] != 'fierce' else -4; c.tube([h(3.4 * s, 13 + t), h(10 * s, 16 + t * .3), h(18 * s, 12)], [2.6, 3.4, 1.6], 'flour')
    lips(c, h, p, 0, -11, 5); [c.tube([h(1 * s, -6), h(8 * s, -8), h(17 * s, -5)], [2.6, 3.2, 1.2], 'flour') for s in (-1, 1)]
    for i in range(int(p['dust'] * 9)): u = i * 2.4; c.blob(g(-44 - 10 * (i % 4) + 7 * np.cos(u), 10 + 12 * (i % 3), 26), 7 + 2.4 * (i % 3), 'flour')
    H_ = []
    for s, e in ((-1, p['la']), (1, p['ra'])): b = g(e[0], e[1] + p['hop'], 26); ends(c, k(50 * s, -4, 6), b, 'milg', (5.4, 5, 4.6), 'mill', 7.6); H_.append(b)
    if p['sleep'] >= 0: sleepy(c, k(48, 50, 4), p['sleep'])
    return f.finish(MATS, H_[0], H_[1], h(0, 4))


def frames():
    """rolls: a whole turn in eight pictures, faster with every notch. wall: he stands against it and sees stars. stops: he has thought about it. talk."""
    s = lambda t: np.sin(6.283 * t); P = lambda **k: REST | k; F = acts(REST, dict(lean=-9, la=(-40, 74), eyes='fierce', pos=(10, 0, 0), roll=-20.), dict(lean=12, la=(-84, 50), eyes='fierce', pos=(-16, 0, 0), step=1., mouth=.4, roll=40.), dict(la=(-52, 118), ra=(50, 116), eyes='fierce', mouth=.8, roll=-36.), dict(lean=14, hop=4., la=(-78, 30), ra=(30, 80), eyes='shut', mouth=1., pos=(-18, 0, 0), step=1., dust=1., roll=90.), dict(lean=-8, eyes='shut', mouth=.3), (dict(la=(-26, 54), ra=(18, 54), eyes='shut'), dict(la=(-16, 58), ra=(10, 58), eyes='glad')), dict(lean=-5, squash=.86, eyes='shut', la=(-60, 14), ra=(56, 14)), lambda t: dict(roll=36 * t))
    F['rolls'] = [P(roll=45. * i, lean=6, eyes='fierce', la=(-54, 30), ra=(50, 56), hop=2. * (i % 2)) for i in range(8)]; F['wall'] = [P(dizzy=True, lean=-9, la=(-50, 26), ra=(48, 26), nod=n, dust=.5, mouth=.4) for n in (-5, 0, 5, 0)]; F['stops'] = [P(eyes='glad', la=(-34, 40), ra=(28, 40)), P(eyes='shut', la=(-34, 40), ra=(28, 40))]; F['talk'] = [P(mouth=.6, la=(-58, 56)), P()]; return F
