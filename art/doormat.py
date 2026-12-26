"""Doormat: a mat of coir that has stood up to greet people. It means it a little too seriously and does not let go of anybody's hand."""
import numpy as np
from guffaw import *
from raster import mix

MATS = FAIR | {'coir': (R('84582c', 'b88440', 'e0b05c', 'f4d488', 'fff0bc'), 0, .14), 'coir2': (R('744c28', 'a07038', 'cc9850', 'e8c078', 'fce4ac'), 0, .12), 'hem': (R('245464', '40847c', '68b4a0', '8cccb0', 'd8f4dc'), .05, .05), 'under': (R('3c2c34', '5c4844', '80685c'), 0)}
SIZE = W, H, OX, OY = 178, 128, 88, 12
REST = BASE | dict(handN=(15, 27, 29), handF=(15, 29, -27), footN=(3, 0, 9), footF=(2, 0, -9), lean=2, smile=1., wide=1., big=0.)
WORD = ['# # ### #   ### ### # # ###', '# # #   #   #   # # ### #  ', '### ##  #   #   # # ### ## ', '### #   #   #   # # # # #  ', '# # ### ### ### ### # # ###']


def draw(p):
    f = Figure(p, SIZE, 1.12 + .22 * p['big'], yaw=56, pitch=9); c = f.c; K = facing(c); t = p['phase'] * 6.283; q = f.q; hw = 21. * p['wide']
    # its path: a fringe on the floor behind, then up, and the upper edge nods forward
    a = p['lean'] * .03; path = bezier([(-27, 1.5, 0), (-14, 1.5, 0), (-6, 3, 0), (-3 - 8 * a, 24 * q, 0), (-1 + 14 * a, 44 * q, 0), (3 + 22 * a, 60 * q - 6 * abs(a), 0)], 44); path = [f.o * (1, 1, 1) + np.array(v) for v in path]; g = np.random.default_rng(2)
    n = len(path); side = f.T @ np.array([0, 0, 1.]); side = side / np.linalg.norm(side); bow = lambda k, z: np.array([-.006 * z * z * (k / n), 0, 0])
    for k, v in enumerate(path):                                                                       # rows of coir, and a woven hem all around
        edge = k > n - 5 or k < 3; w = hw - (2.5 if k > n - 3 else 0); m = 'hem' if edge else 'coir' if (k // 2) % 2 else 'coir2'
        c.tube([v + side * z + bow(k, z) for z in np.linspace(-w, w, 9)], [2.3], m, new=k in (0, 3, n - 4), step=1.2)
    c.new()
    for k, v in enumerate(path):
        for s in (-1, 1): c.blob(v + side * s * (hw - .6) + bow(k, hw), 2.7, 'hem', new=False)
    for s in np.arange(-hw + 1, hw, 3.): c.tube([path[0] + side * s, path[0] + side * s + (-6, -.6, 1.4 * np.sin(s * 2 + t))], [.9, .5], 'white', new=False)
    N = lambda k: (lambda d: np.array([d[1], -d[0], 0]) / (np.hypot(d[0], d[1]) + 1e-6))(path[min(k + 1, n - 1)] - path[max(k - 1, 0)]); on = lambda k, z, out=2.4: path[k] + side * z + bow(k, z) + N(k) * out
    for _ in range(150): k = int(g.integers(14, n - 5)); z = g.uniform(-hw + 3, hw - 3); c.mark(on(k, z), (1, -1, -1, 2)[int(g.integers(0, 4))], 1.6)
    F = n - 10; stamp(c, on(F - 15, 0, 3), WORD, 9, tones={'#': hexc('54301c')})
    # two coat buttons for eyes, both a little too wide open
    e = p['eyes']
    for s in (-1, 1):
        w = on(F, 8.4 * s, 3.); u = on(F + 1, 8.4 * s, 4.6)
        if e == 'shut': stamp(c, w, ['#     #', '##   ##', ' ##### '], 5)
        else: c.blob(w, (2.2, 5.2, 5.0), 'white'); c.blob(w + N(F) * 1.5 + side * (-1.2 * s), (1.6, 2.7, 2.6), 'black'); c.blob(w + N(F) * 3 + (0, 1.3, 0) + side * .4, .9, 'white')
        lift = 1.4 if e == 'fierce' else 0; c.tube([on(F + 5, 4.6 * s, 3.2) + (0, 1.6 - 2.4 * lift, 0), on(F + 5, 12.4 * s, 3.2) + (0, .4 + lift, 0)], [1.3, 1.], 'hem')
    big = p['smile'] > .5; stamp(c, on(F - 8, 0, 3.4), ['#              #', '##oooooooooooo##', ' #oooooooooooo# ', '  #oo~~~~~~oo#  ', '   ##******##   ', '     ######     '] if big else ['  ########  ', ' #oooooooo# ', '  ########  '], 5)
    [c.blob(on(F - 5, 13.6 * s, 2.6), (1.2, 1.8, 2.6), 'custard') for s in (-1, 1)]
    hands = []
    for s in (-1, 1):
        hnd, el, d = f.arm(s, (1, 34, (hw - 1) * s), 13, 13, [2.6, 2.3, 2.3], 'coir', bend=(-.4, -.7, 1.)); c.blob(hnd, (4, 4.2, 4), 'hem'); c.blob(hnd + (0, 2.4, 0) + K[:, 0] * 2.6, 1.7, 'hem', new=False); hands.append(hnd)
        foot = np.array(p['footN' if s > 0 else 'footF'], float) + f.o; c.tube([path[12] + side * 8 * s, foot + (0, 3, 0)], [3, 2.4], 'coir2'); c.blob(foot + (3, 2.3, 0), (5.6, 2.5, 3.5), 'black'); c.mark(foot + (6, 3.4, 2.6), 3, 4)
    if p['big']: r = path[-1]; [c.blob(r + side * z + (0, 3 + 1.4 * np.cos(z * .3), 0), (1.8, 2.4, 1.8), 'gold') for z in (-14, -7, 0, 7, 14)]             # the leader has polished tacks for a crown
    if p['glow'] > 0: [c.blob(f.at((30 * np.cos(a_), 36 + 8 * np.sin(2 * a_), 30 * np.sin(a_))), 1.4, 'spark') for a_ in np.arange(7) * .8976 + p['glow']]
    if p['sleep'] >= 0: sleepy(c, path[-1] + (4, 6, 8), p['sleep'])
    return f.finish(MATS, hands[0], hands[0] + (4, 0, 0), hands[1])


def frames():
    s = lambda t: np.sin(6.283 * t); F = moves(REST, reach=30, top=52, low=16, step=10, jump=8, heavy=.7, idle=lambda t: dict(lean=3 + 2 * s(t), handN=(17, 28 + 2 * s(2 * t), 29 + 2 * s(t)), handF=(17, 30 - 2 * s(2 * t), -27 - 2 * s(t))))
    F['hug'] = [mix(F['idle'][0], REST | dict(handN=(22, 36, 38), handF=(22, 38, -36), lean=-6, wide=1.12, eyes='shut', phase=0.), k) | dict(eyes='shut') for k in (.5, 1.)] + [REST | dict(handN=(34, 28, 6), handF=(34, 27, -6), lean=13, wide=.9, eyes='shut', pos=(8, 0, 0))] * 2      # its big move: a welcome that nobody gets out of
    for k in ('hurt', 'down'): F[k] = [q | dict(smile=0.) for q in F[k]]
    return F
