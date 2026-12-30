"""The Critic: a long gentleman with a very long nose, a scarf and a notebook. The kindest word he has ever used is "possible"."""
from kitchenfolk import *

W, H, OX, OY = SIZE = (300, 236, 168, 12)
MATS = FOOD | {'coat': (R('1c1c34', '343454', '505478', '787ca0', 'a8accc'), .1, .05), 'coal': (R('2c2844', '4c4868', '747094', 'a09cb8'), .1, .05), 'skne': (R('8c5044', 'cc8c74', 'f0bca0', 'fce4d0'), .15, .02), 'nosy': (R('9c4c48', 'dc8c78', 'f8b8a0', 'fce4d4'), .3, .02), 'grhr': (R('5c5c70', '8c8c9c', 'bcbcc8', 'ecece8'), .1, .06), 'must': (R('7c4c14', 'bc8424', 'e8b84c', 'fce89c'), .1, .08), 'book': (R('143c44', '246870', '4c9c9c', '9cd8cc'), .3, .03), 'bowt': (R('3c5c8c', '6890c0', 'a4c4e4', 'ecf8fc'), .8, .02)}
REST = BASE | dict(lean=0, la=(-34, 78), ra=(20, 84), step=0., nose=0., book=1, bowl=0, wag=0., seat=0)


def draw(p):
    """nose: how high he carries it (degrees). book: 0 without, 1 in his hand, 2 on the floor. bowl: he holds one instead."""
    f, c, T, g = stand(p, SIZE, .86, tip=-10); D = T @ rot('z', p['lean']); q = p['squash']; k = lambda x, y, z=0.: g(0, p['hop']) + D @ np.array([x, y * q, z], float); w = p['wag']
    for s in (-1, 1): b = g(9 * s + 12 * p['step'] * s, 3 + p['hop'] * .6, 5) if not p['seat'] else g(-27 + 9 * s, 3, 16); c.tube([k(6 * s, 52), k(7 * s + 4 * p['step'] * s, 28) if not p['seat'] else k(-27 + 8 * s, 57, 14), b], [4., 3.4, 3.], 'coal'); c.blob(b + np.array([-4, 0, 1.]), (9, 3.8, 4.8), 'coat')
    # a long coat, narrow at the shoulders, with two tails
    c.hull(k(0, 74), drum(27, 13, 24, 19), 'coat', R=D); c.blob(k(0, 101), (14, 9 * q, 11), 'coat'); [c.tube([k(9 * s, 56, -8), k(12 * s + w, 34, -9), k(10 * s + 2 * w, 25 if p['seat'] else 20, -8)], [6, 5.4, 2.4], 'coat') for s in (-1, 1) if not p['seat']]; c.tube([k(-3, 104, 11), k(-3.6, 52, 17)], [.8], 'coal'); [c.blob(k(-1, y, 13.6 + .06 * (96 - y)), (1.8, 1.8, 1.2), 'gold_') for y in (90, 78, 66)]
    ring_(c, D, k(0, 110), 10, 'must', w=4.4); c.tube([k(6, 108, 10), k(9 + w, 92, 14), k(10 + 2 * w, 76, 15)], [4., 4., 3.6], 'must'); [c.tube([k(10 + 2 * w + x, 76, 15), k(10 + 2 * w + x, 70, 15)], [1.1], 'must') for x in (-3, 0, 3)]
    # his head is long as well
    c.blob(k(0, 132), (13.4, 19 * q, 13), 'skne'); c.blob(k(5, 144, -3), (13, 10, 13), 'grhr'); c.blob(k(12, 130, -2), (4, 9, 8), 'grhr'); h = lambda x, y: k(-3 + x, 135 + y, 13.4 - .03 * x * x); look(c, h, p, 0, 2, 3.4, 7, -.3 if p['eyes'] == 'open' else 0); [c.tube([h(a, 8.4), h(b, 9.8)], [1.3], 'grhr') for a, b in ((-7.4, -2), (2, 6.6))]; lips(c, h, p, -1, -14, 3.2, -.25)
    n = D @ rot('z', -p['nose']); o = h(-1, -6); N = lambda x, y: o + n @ np.array([x, y, 4.], float); c.tube([o, N(-14, -2), N(-32, -4), N(-44, -7)], [3.6, 4., 3.4, 3.], 'nosy'); c.blob(N(-45, -7), (4.4, 4., 4.2), 'nosy')
    c.hull(k(2, 153), drum(1.6, 18, 26), 'coat', R=D @ rot('z', -6)); c.hull(k(2.6, 161), drum(8, 11, 24), 'coat', R=D @ rot('z', -6)); c.hull(k(2.2, 156), drum(2.2, 11.6, 24), 'must', R=D @ rot('z', -6))
    H_ = arms(c, k, g, p, 'coat', 13, 98, 5, (4., 3.4, 3.), 'skne', 4.4, 24); lh, rh = H_
    if p['bowl']: c.hull(lh + np.array([-3, 3, 4.]), drum(5.4, 7, 24, 12), 'bowt'); c.hull(lh + np.array([-3, 8.6, 4.]), drum(.6, 11, 24), 'must')
    elif p['book']:
        o = lh + np.array([-2, 6, 2.]) if p['book'] == 1 else g(-46, 4, 26); A = D @ rot('y', -26) @ rot('x', -16 if p['book'] == 1 else -82); c.hull(o, slab(9, 12, 1.4, .8), 'book', R=A); c.hull(o + A @ np.array([0, 0, 1.4]), slab(7.6, 10.6, .8, .4), 'papk', R=A); [c.tube([o + A @ np.array([-5, y, 2.6]), o + A @ np.array([5 - (y < -3) * 4, y, 2.6])], [.5], 'coal', new=False) for y in (6, 2, -2, -6)]
    if not p['bowl']: v = np.array([-10, -8, 2.]); c.tube([rh - v * .7, rh + v], [1.3], 'must'); c.tube([rh + v, rh + v * 1.3], [1.1, .3], 'coat')
    else: v = np.array([-9, 6, 2.]); c.tube([rh - v * .6, rh + v], [.9], 'silv'); c.blob(rh + v * 1.3, (4, 3, 1.6), 'silv', R=rot('z', -34))
    if p['sleep'] >= 0: sleepy(c, k(20, 150, 4), p['sleep'])
    return f.finish(MATS, H_[0], H_[1], h(0, 0))


def frames():
    """writes, drops: five stars, and the notebook lies on the floor, sniffs: at the pot, asks: with a bowl of his own, b_idle: stands in line with it, reads: his oldest notebook."""
    f = lambda **k: REST | k; F = moves(REST, 70, 128, 72, sway=lambda t: dict(wag=1.2 * np.sin(6.283 * t), nose=3 * np.sin(6.283 * t)))
    F['writes'] = [f(ra=(-22, 88), lean=2, nose=-8, wag=i) for i in (0, 1)]; F['drops'] = [f(book=2, la=(-46, 60), ra=(36, 60), eyes='wide', mouth=.8, nose=10), f(book=2, la=(-48, 48), ra=(20, 56), eyes='wide', mouth=.3, lean=8)]; F['sniffs'] = [f(lean=16, nose=-16, ra=(30, 70)), f(lean=18, nose=-20, ra=(30, 70), eyes='shut')]
    F['asks'] = [f(bowl=1, la=(-40, 80), ra=(24, 70), mouth=.4), f(bowl=1, la=(-40, 80), ra=(24, 70))]; F['b_idle'] = [q | dict(bowl=1, la=(-32, 74), ra=(24, 66)) for q in F['idle']]; F['reads'] = [f(seat=1, hop=-24, la=(-34, 92), ra=(26, 88), nose=-10, eyes=e) for e in ('open', 'shut')]; F['talk'] = [f(mouth=.5), REST]; return F
