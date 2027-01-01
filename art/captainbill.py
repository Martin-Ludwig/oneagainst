"""Captain Bill: a huge pelican with a captain's cap. He picks things up because he likes them, and then he forgets where he is.

full: how full the pouch is, 0 to 1. open: how far the beak stands open. who: 'tau' or 'riva' looks out of it."""
import raster
from nest import *

W, H, OX, OY = SIZE = (200, 182, 110, 12)
MATS = NEST | {'peli': (R('6c84ac', 'a4b8d4', 'dce8f4', 'fcfeff', 'ffffff'), .1, .05), 'peld': (R('28385c', '40588c', '6c8cb8', 'a4c4dc'), .12, .05), 'beaku': (R('8c4c14', 'd08c28', 'f8c850', 'fcec9c', 'fffce0'), .6, .03), 'pouch': (R('94501c', 'cc8038', 'f0b064', 'fcd89c', 'fff0cc'), .35, .03), 'webb': (R('8c4818', 'cc7c28', 'f4b450', 'fce09c'), .2, .03), 'capb': (R('141c44', '243870', '3c5ca4', '7ca0d4', 'c4dcf4'), .2, .03), 'mouthp': (R('4c1c3c', '843c5c', 'b8687c'), .05, .02)}
REST = BASE | dict(lean=0, full=.75, open=0., la=(-6, 44), ra=(66, 40), step=0., tilt=0., who='', only=False, feather=0.)


def bird(p, only=False):
    f, c, T, g = stand(p, SIZE, .84, tip=-14); st, fu, op = p['step'], p['full'], p['open']; D = T @ rot('z', p['lean']); k = lambda x, y, z=0.: g(0, 0) + D @ np.array([x, y * p['squash'], z], float); n = D @ rot('z', p['nod']); h0 = k(10, 124, 0); v = lambda x, y, z=0.: h0 + n @ np.array([x, y, z], float)
    if not only:
        for s in (-1, 1): b = g(32 + 12 * s + 8 * st * s, 4 + 5 * max(0, st * s), 7 * s); c.tube([k(32 + 11 * s, 24, 7 * s), b + T @ np.array([2, 4, 0])], [4, 3.4], 'webb'); [c.tube([b + T @ np.array([3, 1, 0]), b + T @ np.array([-15, -1.4, z])], [3, 2.4], 'webb') for z in (-6, 0, 6)]; c.blob(b + T @ np.array([-6, -1, 0]), (9, 2, 8), 'webb')
        c.blob(k(34, 48, 0), (40, 34, 30), 'peli', R=D @ rot('z', -16)); [c.tube([k(62, 52, z), k(88, 44 + 3 * z / 6, z)], [8, 3], 'peld') for z in (-7, 0, 7)]
        c.tube(bezier([k(12, 60), k(-14, 84), k(26, 100), k(12, 122)], 14), [21, 15, 12, 13], 'peli'); c.blob(v(0, 2), (18, 16, 16), 'peli', R=n); [c.tube([v(12, 8, 0), v(26, 10 + d, 0)], [3, 1.4], 'peli') for d in (-3, 4)]
    # the beak: the upper half is a long lid, the lower one a bag
    U, L = n @ rot('z', -20 * op), n @ rot('z', 24 * op); u = lambda x, y, z=0.: v(-10, 0) + U @ np.array([x, y, z], float); l = lambda x, y, z=0.: v(-10, -4) + L @ np.array([x, y, z], float)
    rim = [l(0, 0, 9), l(-34, 0, 13), l(-66, 0, 8), l(-80, 1, 0), l(-66, 0, -8), l(-34, 0, -13), l(0, 0, -9)]; r = 7 + 23 * fu; c.blob(l(-38, -.62 * r, 0), (38 + 3 * fu, r, 11 + 7 * fu), 'pouch', R=L @ rot('z', 4)); c.tube(rim, [3], 'beaku')
    if only: return f.finish(MATS, v(0, 0), v(0, 0), v(0, 0))
    if op > .2: c.blob(l(-36, -1, 0), (34, 2.4, 10), 'mouthp', R=L)
    c.tube([u(0, 3), u(-30, 6), u(-62, 4), u(-83, 0)], [9, 8.4, 6.4, 4], 'beaku'); c.tube([u(-80, 0), u(-87, -3), u(-86, -10)], [4, 3.4, 2], 'webb'); [c.blob(u(-16, 7, 8 * s), (2.4, 1.2, 1.2), 'golds') for s in (-1, 1)]
    e = lambda x, y: v(-6 + x, 6 + y, 14.4); look(c, e, p, 0, 1, 3.2, 10, .3)
    Q = n @ rot('z', p['tilt'] - 8); o = v(3, 14); q = lambda x, y, z=0.: o + Q @ np.array([x, y, z], float); c.hull(q(0, 3), drum(5, 16, 24), 'capb', R=Q); c.hull(q(0, 11), drum(4.4, 22, 26, 16.4), 'peli', R=Q); c.hull(q(0, 15.6), drum(1.4, 22, 26), 'peli', R=Q); c.hull(q(0, 1), drum(1.8, 16.8, 26), 'goldn', R=Q); c.hull(q(-12, -1, 4), slab(11, 1.6, 12, 4), 'inkn', R=Q @ rot('z', 12)); c.blob(q(-6, 8, 16), (4.4, 4.4, 2), 'goldn')
    # wings: each ends in three feathers
    for s, w, z in ((-1, g(*p['la'], 26), 24), (1, g(*p['ra'], 20), 16)):
        a = k(16 if s < 0 else 58, 66, z); m = lerp(a, w, .5) + T @ np.array([6, 4, 6]); c.tube(bezier([a, m, w], 9), [11, 10, 7], 'peli'); d = (w - m) / (np.linalg.norm(w - m) + 1e-6); up = T @ np.array([-d[1], d[0], 0.]); [c.tube([w, w + d * 15 + up * t], [5, 2.6], 'peld') for t in (-8, 0, 8)]
    if p['feather'] > 0: [c.tube([v(-90 - x, -8 + y), v(-104 - x * 1.3, -8 + y * 1.4)], [1.6], 'gem') for x, y in ((0, 14), (6, 2), (2, -12), (18, 10), (20, -6))]
    if p['sleep'] >= 0: sleepy(c, v(20, 30, 4), p['sleep'])
    return f.finish(MATS, v(-60, -10), g(*p['ra'], 20), e(0, 0))


def draw(p):
    out = bird(p)
    if not p['who']: return out
    # somebody looks out of the beak: first the bird, then the head, then the bag before it
    import hero, partner
    im = np.array(out[0]); front = np.asarray(bird(p, True)[0]); F = hero.frames()['idle'][0] | dict(sheathed=True, bare=True, flip=False) if p['who'] == 'tau' else partner.frames()['idle'][0] | dict(tool=False)
    a = np.asarray((hero.draw_bigbow if p['who'] == 'tau' else partner.draw_sash)(F)[0]); ys, xs = np.nonzero(a[..., 3] > 40); F = raster.FINE; top = ys.min(); a = a[top:top + 52 * F, ::-1]; ox = a.shape[1] - 1 - (hero.OX if p['who'] == 'tau' else partner.OX) * F; m = front[..., 3] > 40; ay, ax = np.nonzero(m); cx = int(ax.min() + (ax.max() - ax.min()) * .50); col = np.nonzero(m[:, cx])[0]; y0 = int(col.min()) - 36 * F + int(4 * p['full']) * F; x0 = cx - ox
    for y in range(a.shape[0]):
        for x in range(a.shape[1]):
            Y, X = y0 + y, x0 + x
            if a[y, x, 3] > 40 and 0 <= Y < im.shape[0] and 0 <= X < im.shape[1] and abs(X - cx) < 34 * F:
                below = np.nonzero(m[:, X])[0]
                if len(below) and Y <= below.max() and not m[Y, X]: im[Y, X] = a[y, x]
                elif not len(below) and Y < y0 + 30 * F: im[Y, X] = a[y, x]
    im[m] = front[m]; return (type(out[0]).fromarray(im) if hasattr(out[0], 'save') else im, *out[1:])


def frames():
    s = lambda t: np.sin(6.283 * t); I = lambda who: [REST | dict(who=who, open=.78, full=.8, eyes=e, nod=3 * s(i / 4)) for i, e in enumerate(('wide', 'wide', 'open', 'open'))]
    F = acts(REST, dict(lean=-7, nod=-10, eyes='fierce', pos=(8, 0, 0), la=(-2, 70)), dict(lean=9, nod=10, eyes='fierce', pos=(-14, 0, 0), step=1., la=(-34, 50)), dict(lean=-8, nod=-16, eyes='fierce', open=.9, la=(-12, 100), ra=(84, 92)), dict(lean=11, nod=12, eyes='shut', open=1.1, pos=(-16, 0, 0), step=1., la=(-30, 34), ra=(84, 70)), dict(lean=-9, nod=-8, eyes='shut', tilt=-10, full=.85), (dict(la=(-20, 60), ra=(20, 56), eyes='shut'), dict(la=(-12, 66), ra=(10, 62), eyes='glad')), dict(lean=-6, squash=.84, nod=16, eyes='shut', la=(0, 24), ra=(66, 22), tilt=-14), lambda t: dict(nod=2 * s(t), full=.75 + .05 * s(t), lean=.8 * s(t)))
    F['empty'] = [REST | dict(full=0., nod=2 * s(i / 4)) for i in range(4)]; F['empty_glad'] = [REST | dict(full=0., eyes='glad', la=(-10, 64))]; F['opens'] = [REST | dict(open=o, full=.8, eyes='wide') for o in (.4, .9)]; F['tau_in'] = I('tau'); F['riva_in'] = I('riva')
    for w in ('tau', 'riva'): F.update({f'{w}_in_{k}': [q | dict(who=w, open=.78, full=.8) for q in F[k]] for k in ('wind', 'slash', 'hurt') if k in F})
    F['sneeze'] = [REST | dict(nod=-22, lean=-9, eyes='shut', open=.3, full=1., tilt=-6), REST | dict(nod=-26, lean=-11, eyes='shut', open=.5, full=1., tilt=-8), REST | dict(nod=16, lean=13, eyes='shut', open=1.3, full=.2, pos=(-10, 0, 0), tilt=22, feather=1., la=(-30, 40), ra=(86, 74))]; F['write'] = [REST | dict(full=0., nod=-30, eyes='open')]; return F
