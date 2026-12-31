"""Prize Pea: a round pea on a cushion with a bow. She would like to go out, and take the cushion with her."""
from kitchenfolk import *

W, H, OX, OY = SIZE = (164, 122, 88, 12)
MATS = FOOD
REST = BASE | dict(lean=0, la=(-28, 38), ra=(28, 38), step=0., roll=0.)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-14); D = T @ rot('z', p['lean']); q = p['squash']; k = lambda x, y, z=0.: g(0, p['hop']) + D @ np.array([x, y * q, z], float)
    c.blob(k(0, 10), (30, 8.4, 24), 'velv'); [c.blob(k(29 * s, 10, z), (3.4, 3, 3.4), 'gold_') for s in (-1, 1) for z in (-14, 14)]; c.tube([k(-28, 11, 17), k(0, 10, 25), k(28, 11, 17)], [1.1], 'gold_'); bow(c, k(13, 12, 24), D, 'gold_', .8)
    o = 34 + p['roll'] * 6; c.blob(k(0, o), (19.6, 19 * q, 18.6), 'pead'); c.tube([k(2, o + 18), k(4, o + 23), k(9, o + 24)], [1.6, 1.2, .6], 'herb'); c.blob(k(-8, o + 9, 14), (3.4, 2.2, 1.6), 'crea', R=D @ rot('z', 36))
    h = lambda x, y: k(-2 + x, o + y, 19 - .018 * x * x); look(c, h, p, 0, 3, 3.2, 8, .3); lips(c, h, p, -1, -5, 2.8, .05); H_ = arms(c, k, g, p, 'pead', 17, o - 2, 6, (2.3, 2.1, 1.9), rh=4)
    p['sleep'] >= 0 and sleepy(c, k(14, 58, 4), p['sleep']); return f.finish(MATS, H_[0], H_[1], h(0, 0))


def frames():
    """naps: on its cushion."""
    F = moves(REST, 48, 70, 34, sway=lambda t: dict(roll=.3 * np.sin(6.283 * t))); F['naps'] = [REST | dict(eyes='shut', la=(-20, 24), ra=(20, 24), sleep=i / 6) for i in range(6)]; return F
