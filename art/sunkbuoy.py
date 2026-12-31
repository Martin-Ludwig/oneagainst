"""Sunk Buoy: a buoy at the bottom of the harbour. It says that it is only having a rest down there."""
from kitchenfolk import *

W, H, OX, OY = SIZE = (164, 158, 86, 12)
MATS = FOOD | {'orng': (R('7c3c1c', 'cc6c28', 'f8a044', 'fcd48c', 'fff4d4'), .5, .03), 'weed': (R('1c4c40', '34806c', '6cb898', 'b4e8c8'), .3, .04)}
REST = BASE | dict(lean=9, la=(-34, 22), ra=(34, 24), step=0., wag=0., lit=0)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-8); D = T @ rot('z', p['lean']); q = p['squash']; k = lambda x, y, z=0.: g(0, p['hop']) + D @ np.array([x, y * q, z], float)
    feet(c, k, g, p, 'weed', 10, 12); c.blob(k(0, 32), (27, 23 * q, 23), 'orng'); c.hull(k(0, 33), drum(3.6, 27.6, 30), 'whitew', R=D); c.hull(k(0, 66), drum(15, 10, 22, 5.6), 'orng', R=D); c.hull(k(0, 66), drum(3, 9.6, 22, 8.4), 'whitew', R=D); [c.tube([k(4.6 * np.cos(a), 80, 4.6 * np.sin(a)), k(6 * np.cos(a), 94, 6 * np.sin(a))], [.9], 'silv') for a in (.4, 1.9, 3.5, 5)]; c.blob(k(0, 87), (4, 5, 4), 'gold_' if p['lit'] else 'silv'); c.hull(k(0, 95), drum(1.6, 8, 20, 4), 'orng', R=D)
    for x, z, l in ((-20, 10, 0), (15, 16, 5), (22, 2, 2)): w = p['wag'] * 2; c.tube([k(x, 42 - l, z), k(x * 1.1 + w, 30 - l, z + 3), k(x * 1.05 - w, 18 - l, z + 3)], [2.6, 3, 1.2], 'weed')
    h = lambda x, y: k(-3 + x, 43 + y, 21 - .014 * x * x); look(c, h, p, 0, 1, 4, 8, .4); h2 = lambda x, y: k(-3 + x, 24 + y, 21 - .012 * x * x); lips(c, h2, p, 0, 0, 3.6, -.2); H_ = arms(c, k, g, p, 'orng', 24, 34); p['sleep'] >= 0 and sleepy(c, k(16, 90, 4), p['sleep']); return f.finish(MATS, H_[0], H_[1], h(0, 0))


def frames():
    """rests: that is all it is doing down here. swims: its lamp burns again."""
    F = moves(REST, 56, 80, 30, sway=lambda t: dict(wag=np.sin(6.283 * t), lean=9 + 2 * np.sin(6.283 * t))); F['guard'] = [REST | dict(la=(-20, 44), ra=(8, 44), eyes='shut')]; F['shield'] = [REST | dict(la=(-22, 48), ra=(6, 48), eyes='fierce')]; F['rests'] = [REST | dict(lean=26, eyes='shut', la=(-16, 60), ra=(14, 62)), REST | dict(lean=26, eyes='open', la=(-16, 60), ra=(14, 62))]; F['swims'] = [REST | dict(lean=0, lit=1, eyes='glad', hop=4, la=(-34, 40), ra=(34, 40))]; return F
