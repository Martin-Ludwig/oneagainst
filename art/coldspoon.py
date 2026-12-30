"""Cold Spoon: a spoon covered with mist, and it wears a scarf. It has always wanted to stick to a nose."""
from kitchenfolk import *

W, H, OX, OY = SIZE = (156, 150, 80, 12)
MATS = FOOD | {'mist': (R('3c5c80', '7098b8', 'a8c8dc', 'dcf0f8', 'ffffff'), .35, .05), 'knit': (R('8c5c14', 'd8a034', 'fcd868', 'fff4bc'), .1, .08)}
REST = BASE | dict(lean=0, la=(-28, 34), ra=(28, 34), step=0., wag=0.)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-8); D = T @ rot('z', p['lean']); q = p['squash']; k = lambda x, y, z=0.: g(0, p['hop']) + D @ np.array([x, y * q, z], float); w = 2 * p['wag']
    feet(c, k, g, p, 'mist', 6, 12); c.tube([k(0, 10), k(0, 30), k(0, 48)], [4., 3.4, 4], 'mist'); c.blob(k(0, 73), (20, 24 * q, 9), 'mist'); c.blob(k(0, 73, 4), (16.4, 20 * q, 7), 'pale'); [c.blob(k(x, y, 10), (4.4, 2, 1.2), 'whitew', new=False) for x, y in ((-9, 88), (9, 60))]
    ring_(c, D, k(0, 48), 8, 'knit', w=3.8); c.tube([k(6, 46, 6), k(12 + w, 36, 8), k(16 + 2 * w, 25, 8)], [3.4, 3.4, 3.8], 'knit'); [c.tube([k(16 + 2 * w + x, 24, 9), k(17 + 2 * w + x, 18, 9)], [1], 'knit') for x in (-3, 0, 3)]
    h = lambda x, y: k(-1 + x, 75 + y, 11.4 - .016 * x * x); look(c, h, p, 0, 2, 3.8, 9, .35); lips(c, h, p, 0, -8, 3.2, .1); H_ = arms(c, k, g, p, 'mist', 4, 38); p['sleep'] >= 0 and sleepy(c, k(18, 90, 4), p['sleep']); return f.finish(MATS, H_[0], H_[1], h(0, 0))


def frames():
    """shivers: until it rattles."""
    F = moves(REST, sway=lambda t: dict(wag=np.sin(6.283 * t))); F['shivers'] = [REST | dict(lean=x, la=(-12, 50), ra=(12, 50), eyes='shut') for x in (-3, 3)]; return F
