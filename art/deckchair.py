"""Deck Chair: whoever says that he only sits down for a moment, hears it snap."""
from guffaw import *
from raster import mix

MATS = FAIR | {'lath': (R('4c2c20', '885434', 'c48c50', 'ecc484', 'fff0c4'), .2, .06), 'cloth': (R('145058', '20848c', '3cbcb8', '90ecdc', 'e0fff4'), .05, .06), 'line': (R('8c84a0', 'c8c0c8', 'f4ecdc', 'fffcf0', 'ffffff'), .05, .08), 'puff': (R('d0c8b8', 'f0ecdc', 'ffffff'), 0, .3)}
SIZE = W, H, OX, OY = 190, 132, 98, 12
REST = BASE | dict(shut=0., big=0., handN=(20, 20, 15), handF=(20, 21, -15), lean=0, hopup=0.)


def draw(p):
    """shut: 0 open and inviting, 1 flat as a board."""
    f = Figure(p, SIZE, 1.2, yaw=40, pitch=11); c = f.c; K = facing(c); t = p['phase'] * 6.283; u = p['shut']; B = f.B; at = lambda x, y, z=0.: f.o + B @ np.array([x, y, z], float); Z = 13.
    # two frames that cross. Closed, they lie side by side
    a, b = np.radians(lerp(128, 97, u)), np.radians(lerp(38, 84, u)); hub = np.array([-1, lerp(15, 25, u)]); L1, L2 = 38., 26.
    back = lambda v: hub + np.array([np.cos(a), np.sin(a)]) * v; seat = lambda v: hub + np.array([np.cos(b), np.sin(b)]) * v
    up, dn = back(L1), back(-hub[1] / np.sin(a) + 1); fr, hd = seat(L2 * lerp(.95, .8, u)), seat(-hub[1] / np.sin(b) + 1)
    for s in (-1, 1):
        c.tube([at(*dn, Z * s), at(*up, Z * s)], [2], 'lath'); c.tube([at(*hd, (Z - 3.4) * s), at(*fr, (Z - 3.4) * s)], [1.9], 'lath'); c.blob(at(*hub, (Z + .8) * s), 2.2, 'brass' if 'brass' in MATS else 'gold')
        c.blob(at(*dn, Z * s), (2.8, 2, 2.4), 'tin'); c.blob(at(*hd, (Z - 3.4) * s), (2.8, 2, 2.4), 'tin')
    for v in (up, dn + (0, 3)): c.tube([at(*v, -Z), at(*v, Z)], [2], 'lath')
    c.tube([at(*fr, -Z + 3), at(*fr, Z - 3)], [2], 'lath')
    # the cloth hangs between the two bars and has a face, the way a hammock has a belly
    sag = lerp(1., .12, u) * (1 + .1 * np.sin(t)); mid = (hub + (fr + up) / 2 * .0) + np.array([lerp(1.5, 2.4, u), lerp(-2, 6, u)]) * 1.; P = bezier([np.append(up, 0), np.append(lerp(up, mid, .62) + np.array([-3.4 * sag, -3 * sag]), 0), np.append(mid + np.array([2, -4 * sag]), 0), np.append(fr, 0)], 15); W2 = 10.4; N = 7
    S = lambda i, z: at(P[i][0], P[i][1], z * W2 * (1 - .10 * np.sin(np.pi * i / 14)))
    for j in range(N):
        c.new()
        for i in range(14): z0, z1 = -1 + 2 * j / N, -1 + 2 * (j + 1) / N; q = [S(i, z0), S(i + 1, z0), S(i + 1, z1), S(i, z1)]; [c.poly([q[x] for x in y], 'line' if j % 2 else 'cloth', new=False) for y in ((0, 1, 2), (0, 2, 3))]
    [c.mark(S(i, z) + K[:, 2] * .6, hexc('8cb4b0')) for i in (1, 13) for z in np.linspace(-.9, .9, 14)]
    if p['big']: v = S(2, 0) + K[:, 2] * 2; c.hull(v, slab(4.5, 5, 9, 2), 'mustard', R=B @ rot('z', 128 - 90)); c.tube([v + (0, 5, -8), up[0] * np.array([1, 0, 0]) + v + (0, 8, 0), v + (0, 5, 8)], [.8], 'cream')
    n = B @ np.array([np.sin(a), -np.cos(a), 0]) ; n = n if n[0] > 0 else -n; e = lambda i, z: S(i, z) + n * 1.8
    for s in (-1, 1):
        w = e(3, .44 * s)
        if p['eyes'] == 'shut': stamp(c, w + K[:, 2], ['#   #', ' ### '], 6)
        else: c.blob(w, (2.2, 4.2, 3.4), 'white', R=B); stamp(c, w + n * 2 + K[:, 2] + (0, .4 * np.sin(t), 0), ['##', '##', '##'] if p['eyes'] != 'fierce' else ['##', '##'], 6); c.tube([w + n * 1.6 + B @ np.array([0, 5.4 if p['eyes'] != 'fierce' else 5.6, 3.2 * s]), w + n * 1.8 + B @ np.array([0, 6 if p['eyes'] != 'fierce' else 3, -3.2 * s])], [1.1], 'lath')
    m = .3 + p['mouth']; c.blob(e(5, 0), (1.8, 1 + 2.6 * m * (1 - .6 * u), 4.6), 'void', R=B); m > .8 and u < .6 and [c.blob(e(5, z) + (0, 2.4 * m, 0) + n, (1, 1.3, 1.1), 'white') for z in (-.24, 0, .24)]
    # its arms are arm rests, and they are padded, so that one feels safe
    hands = []
    for s in (-1, 1):
        o = at(*back(13), (Z + 2.4) * s); h = np.array(p['handN' if s > 0 else 'handF'], float) + f.o; h = lerp(h, at(4, 20, (Z + 3) * s), u); c.tube([o, lerp(o, h, .5) + (0, -1.6, 1 * s), h], [1.7, 1.6], 'lath'); d = (h - o) / np.linalg.norm(h - o); c.tube([lerp(o, h, .45) + (0, 1.6, 0), h + (0, 1.2, 0) + d * 2], [2.3, 2.9], 'cloth'); c.blob(h + d * 3.6, 2.9, 'line'); hands.append(h)
    if .25 < u and p['mouth'] > .6:                                 # snap
        for i in range(7): v = i * .9; w = at(8, 26, 0) + K @ np.array([20 * np.cos(v), 22 * np.sin(v), 4]); c.tube([w, w + K @ np.array([5 * np.cos(v), 5 * np.sin(v), 0])], [1.1, .5], 'spark')
    if p['glow'] > 0: [c.blob(at(27 * np.cos(v), 30 + 9 * np.sin(2 * v), 27 * np.sin(v)), 1.3, 'spark') for v in np.arange(7) * .8976 + p['glow']]
    if p['sleep'] >= 0: sleepy(c, at(*up) + (6, 4, 6), p['sleep'])
    return f.finish(MATS, hands[1], hands[1] + (4, 0, 0), hands[0])


def frames():
    F = moves(REST, reach=20, top=46, low=17, step=11, jump=9, heavy=.8); s = lambda t: np.sin(6.283 * t); F['idle'] = [REST | dict(phase=i / 6, handN=(20, 20 + s(i / 6), 15), handF=(20, 21 - s(i / 6), -15), squash=1) for i in range(6)]; I = F['idle'][0]
    a = REST | dict(pos=(-7, 0, 0), lean=-8, eyes='fierce', mouth=.7, handN=(12, 30, 22), handF=(12, 31, -22)); b = REST | dict(pos=(13, 4, 0), lean=16, shut=.8, eyes='fierce', mouth=1.); F['wind'] = [mix(I, a, k) for k in (.4, .8, 1)]; F['slash'] = [b, b | dict(shut=.95), mix(b, I, .5), mix(b, I, .85)]
    g = REST | dict(shut=1., eyes='fierce', lean=-3); F['guard'] = [mix(I, g, k) for k in (.5, 1)] + [g, g | dict(lean=-6)]; F['shield'] = [g, g | dict(lean=-8)]
    d = REST | dict(shut=.96, lean=-4, eyes='shut', mouth=-.2); h = F['hurt'][0]; F['down'] = [mix(h, d, .6) | dict(eyes='shut', mouth=0.), d, d | dict(sleep=.1), d | dict(sleep=.5)]; return F
