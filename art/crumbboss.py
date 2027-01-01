"""Countess Crumb on the hob: she stands on a chair that stands on a chair, a candle in front of her, the crank as a sceptre.

form: '' with the candle, dark_ after she blew it out, tiny_ without the thimble, on the hob itself. She is painted by smalls.py, here are only the chairs and the crank."""
import raster
import smalls
from smallstuff import *

W, H, OX, OY = SIZE = (184, 184, 100, 12)
MATS = STOVE | {'brs': (R('4c2c0c', '94601c', 'd8a038', 'fcd878', 'fffce0'), 1.3, .03)}
REST = smalls.REST | dict(who='countess', hold='candle', la=(-25, 32), ra=(22, 38), up=46., crank=0., tilt=0.)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-14); D = T @ rot('z', p['tilt']); k = lambda x, y, z=0.: g(0, 0) + D @ np.array([x, y, z], float)
    if p['up']:
        for y, s, m in ((0, 1., 'walnut'), (24, .8, 'tealw')):
            [c.tube([k(x * s, y, z), k(x * s * .92, y + 20, z * .92)], [2.4], m) for x in (-21, 21) for z in (-12, 12)]; c.hull(k(0, y + 21), slab(25 * s, 2.4, 15 * s, 1), m, R=D); c.tube([k(-20 * s, y + 9, 12), k(20 * s, y + 9, 12)], [1.6], m)
        [c.tube([k(18, y, z), k(23, y + 26, z)], [2], 'walnut') for y in (22,) for z in (-9, 9)]; c.hull(k(23, 46), slab(1.6, 3, 11, .8), 'walnut', R=D)
    # the crank as a sceptre: it stands behind her hand
    a = p['crank']; F = T @ rot('z', -4 + a); o = g(29 + a * .3, p['up'] * .52 + 2, -16) if p['up'] else g(31, 2, -14); v = lambda x, y, z=0.: o + F @ np.array([x, y, z], float); L = 92 if p['up'] else 78
    c.tube([v(0, 4), v(0, L - 10)], [4.2], 'brs'); c.hull(v(0, L), drum(4, 9.4, 24), 'brs', R=F @ rot('x', 80)); c.hull(v(0, L, 4.6), drum(1, 4, 16), 'inkn', R=F @ rot('x', 80)); c.tube([v(0, 6), v(13, 6)], [3.8], 'brs'); c.hull(v(21, 6), drum(8, 5.4, 20, 4.4), 'walnut', R=F @ rot('z', 90))
    back = f.finish(MATS, g(0, 40), g(20, 40), g(0, 90)); q = {n: p[n] for n in smalls.REST}; top = smalls.draw(q); dy = int(round(p['up'])); X, Y = OX - smalls.OX, (H - OY) - (smalls.H - smalls.OY) - dy; F = raster.FINE; X *= F; Y *= F; out = []; on = np.asarray(top[0])[max(0, -Y):, :, 3] > 128
    for a, b in zip(back, top):
        if np.ndim(a) == 3: a = np.array(a); d = a[max(0, Y):max(0, Y) + on.shape[0], X:X + on.shape[1]]; d[on] = np.asarray(b)[max(0, -Y):][on]; out.append(a)
        else: out.append({n: [x, y - dy] for n, (x, y) in b.items()})
    return tuple(out)


def frames():
    """talk. blows, lights: her candle. dresses: she climbs out of the thimble. steps_off: at the end, small, without the crank in her hand."""
    s = lambda t: np.sin(6.283 * t); F = acts(REST, dict(lean=-6, la=(-14, 46), eyes='fierce', pos=(5, 0, 0)), dict(lean=11, la=(-34, 30), eyes='fierce', pos=(-7, 0, 0), mouth=.6, tilt=2.), dict(la=(-20, 54), ra=(22, 56), eyes='fierce', mouth=1.1, crank=-8.), dict(lean=13, la=(-35, 24), ra=(18, 44), eyes='shut', mouth=1.3, pos=(-8, 0, 0), tilt=3., crank=16.), dict(lean=-8, eyes='shut', mouth=.4, tilt=-2.), (dict(la=(-14, 32), ra=(10, 32), eyes='shut', hold=''), dict(la=(-9, 34), ra=(7, 34), eyes='glad', hold='')), dict(lean=-4, eyes='shut', nod=12, la=(-20, 18)), lambda t: dict(nod=2 * s(t)))
    K = ('idle', 'wind', 'slash', 'raise', 'final', 'hurt'); F |= {f'dark_{a}': [q | dict(hold='snuffed') for q in F[a]] for a in K}; F |= {f'tiny_{a}': [q | dict(hold='', tiny=True, up=0., tilt=0., la=(q['la'][0] * .84, q['la'][1] - 4)) for q in F[a]] for a in (*K, 'down')}
    P = lambda **k: REST | k; Q = lambda **k: P(hold='', tiny=True, up=0., la=(-18, 27), ra=(18, 30)) | k; F['talk'] = [P(mouth=.8), P()]; F['blows'] = [P(eyes='shut', la=(-20, 42)), P(eyes='shut', la=(-20, 42), mouth=1., lean=5), P(hold='snuffed', eyes='glad', la=(-22, 38))]; F['tiny_talk'] = [Q(mouth=.8, eyes='fierce'), Q()]; F['tiny_shy'] = [Q(la=(-7, 27), ra=(7, 26), eyes='wide'), Q(la=(-7, 27), ra=(7, 26), eyes='shut')]; return F
