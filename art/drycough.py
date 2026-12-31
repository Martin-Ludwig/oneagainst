"""Dry Cough: a small cloud of dust with a handkerchief. It begs your pardon after every blow."""
from kitchenfolk import *

W, H, OX, OY = SIZE = (190, 130, 104, 12)
MATS = FOOD | {'dust': (R('70687c', 'a49cac', 'd0c8d0', 'f0ece8'), .05, .10), 'hank': (R('34607c', '6c9cbc', 'b0d4e4', 'f0fcff'), .1, .03)}
REST = BASE | dict(lean=0, la=(-28, 40), ra=(32, 28), step=0., puff=0., wag=0., hank=1)


def draw(p):
    """puff: how far the cough flies."""
    f, c, T, g = stand(p, SIZE, 1., tip=-8); D = T @ rot('z', p['lean']); q = p['squash']; k = lambda x, y, z=0.: g(0, p['hop']) + D @ np.array([x, y * q, z], float); w = p['wag']
    feet(c, k, g, p, 'dust', 9, 14); c.blob(k(0, 38), (22, 19 * q, 17), 'dust')
    for i, (x, y, r) in enumerate(((-19, 32, 11), (-14, 50, 11), (4, 56, 12), (19, 48, 11), (22, 32, 11), (8, 24, 12), (-9, 23, 11))): c.blob(k(x + w * (1 if i % 2 else -1), y, 1), (r, r * q, 11), 'dust', new=False)
    h = lambda x, y: k(-3 + x, 42 + y, 17.6 - .01 * x * x); look(c, h, p, 0, 2, 4, 8, .35); lips(c, h, p, 0, -7, 3, -.1); H_ = arms(c, k, g, p, 'dust', 22, 38)
    if p['hank']: o = H_[0]; c.hull(o + np.array([-1, -4, 3]), slab(6.4, 7, .8, .4), 'hank', R=rot('z', 14 + 4 * w)); c.hull(o + np.array([-1, -4, 4.4]), slab(4, 4.4, .4, .2), 'crea', R=rot('z', 14 + 4 * w))
    for i in range(int(6 * p['puff'])): c.blob(k(-34 - 9 * i, 38 + 7 * np.sin(i * 2.1), 12), (7 - .7 * i,) * 3, 'dust')
    if p['sleep'] >= 0: sleepy(c, k(20, 66, 4), p['sleep'])
    return f.finish(MATS, H_[0], H_[1], h(0, 0))


def frames():
    """coughs: and it is sorry at once."""
    F = moves(REST, 52, 74, 34, sway=lambda t: dict(wag=1.4 * np.sin(6.283 * t))); F['coughs'] = [REST | dict(lean=-8, eyes='shut', la=(-22, 34)), REST | dict(lean=12, eyes='shut', mouth=1., puff=.6, la=(-24, 22)), REST | dict(lean=10, eyes='shut', mouth=.8, puff=1., la=(-24, 22)), REST | dict(eyes='wide', la=(-12, 34))]; return F
