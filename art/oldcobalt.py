"""Old Cobalt: a helmet that walks. She has left herself behind a hundred times and thinks kindly of all of them."""
from guffaw import *
from husk import HUSK, husk
from raster import mix

MATS = FAIR | HUSK | {'cobalt': (R('0c1440', '182c70', '28489c', '4870c0', '88b4ec'), .5, .06), 'shin': (R('24304c', '44587c', '6c88a8', 'a0b8c8', 'dce8e8'), .4, .05), 'wool1': (R('6c4a2c', 'a4783c', 'd8b05c', 'f4dc94', 'fffae0'), .02, .06), 'wool2': (R('2c5c54', '488c78', '78bc9c', 'b4e0c0', 'ecfce8'), .02, .06), 'drop': (R('1c4cb0', '2c84ec', '80d0ff', 'ecfcff'), .9, .15)}
SIZE = W, H, OX, OY = 224, 128, 100, 14
REST = BASE | dict(tip=9., step=0., sting=.1, show=0., drop=0., point=0., handN=(30, 13, 17), lean=0)


def draw(p):
    f = Figure(p, SIZE, 1.1, yaw=36, pitch=12); c = f.c; o = f.o; t = p['phase'] * 6.283; K = facing(c); V_ = lambda *v: np.array(v, float)
    S = 1.2; g = husk(c, o + (0, 13 + .8 * np.sin(t), 0), S, 'cobalt', turn=p['turn'] - 6, sting=p['sting'], empty=False, tip=p['tip'], tail=False)
    # the sting, long and good-natured: it points, it props her up, and somebody has knitted a warmer for its tip
    L = bezier([g(-30, 4), g(-46, 8 + 12 * p['sting']), g(-58, 16 + 26 * p['sting']), g(-66 + 12 * p['sting'], 22 + 44 * p['sting'])], 17); c.tube(L, [2.6, 2.2, 1.7, 1.1], 'cobalt'); e = L[-1]; d = (L[-1] - L[-3]) / np.linalg.norm(L[-1] - L[-3])
    [c.tube([e - d * (7 - 2.2 * i), e - d * (5.2 - 2.2 * i)], [2.7], ('wool1', 'wool2')[i % 2], new=True) for i in range(3)]; c.blob(e + d * 1.6, 2.8, 'wool1')
    # legs, five on each side, and a sock wherever it is cold
    for s in (-1, 1):
        for i in range(5):
            a = g(11 - 5.6 * i, 2, 10 * s); w = np.sin(t * 2 + i * 1.9 + (s > 0) * 3.1) * p['step']; lift = max(0, np.cos(t * 2 + i * 1.9 + (s > 0) * 3.1)) * p['step']; b = o + V_(24 - 12 * i + 6 * w, .8 + 5 * lift, (21 + 2 * (i % 2)) * s)
            if i == 0 and s > 0 and p['show'] > 0: b = lerp(b, o + V_(*p['handN']), p['show'])
            m = (a + b) / 2 + V_(1, 6.4, 6 * s); c.tube([a, m, b], [2.5, 2.3, 1.7], 'shin', new=True); c.blob(m, 2.6, 'shin')
            if i in (1, 3) and s > 0: d = (b - m) / np.linalg.norm(b - m); c.tube([b - d * 4.6, b], [2.6], ('wool1', 'wool2')[i // 2], new=True); c.blob(b + (1.2, .4, 0), (3.2, 2, 2.4), ('wool1', 'wool2')[i // 2]); c.tube([b - d * 5.4, b - d * 4.4], [3], 'cream')
            else: [c.tube([b, b + V_(3.4, -.6, z)], [1.2, .4], 'shin') for z in (-1.2, 1.2)]
            if i == 0 and s > 0 and p['drop'] > 0: q = lerp(m, b, .55); c.tube([q + (-2, 2.2, 1.6), q + (2.4, .4, 2)], [.8], 'hollow'); c.blob(q + V_(.6, -2.6 - 3 * p['drop'], 2.4), (1.9, 2.6, 1.9), 'drop'); c.tube([q + V_(.6, -p['drop'] * 3, 2.4), q + V_(.6, 1.6, 2)], [.5, 1], 'drop')
    # her face looks out from under the brim, and she has put on her reading glasses for it
    F = g(18.6, -1.2, 0); u = (g(1, 0) - g(0, 0)); u /= np.linalg.norm(u); z = (g(0, 0, 1) - g(0, 0)); z /= np.linalg.norm(z); y = np.cross(z, u); c.blob(F, (7, 6.4, 9.4), 'shin', R=np.array([u, y, z]).T)
    for s in (-1, 1):
        q = F + u * 5.6 + y * 1.4 + z * 4.4 * s; c.blob(q, (2.4, 3.2, 3), 'white'); rr = np.array([u, y, z]).T; c.tube([q + u * 2.4 + rr @ np.array([0, 3.9 * np.sin(a), 3.7 * np.cos(a)]) for a in np.linspace(0, 6.283, 17)], [.65], 'brass' if 'brass' in MATS else 'gold')
        if p['eyes'] == 'shut': c.tube([q + u * 2.6 + rr @ np.array([0, -abs(v) * .4, v]) for v in (2, 0, -2)], [.6], 'hollow')
        else: c.dot(q + u * 3 - y * .4, 2, 3, hexc('14182c')); c.dot(q + u * 3.2 + y * .6 + z * .5, 1, 1, hexc('ffffff'))
    c.tube([F + u * 6.6 + y * (-3.4 - .8 * (1 - abs(v) / 2.6)) + z * v for v in (-2.6, -1, 1, 2.6)], [.6 + .5 * p['mouth']], 'hollow'); c.tube([F + u * 8 + y * 1.6 - z, F + u * 8 + y * 1.6 + z], [.6], 'gold')
    # a doily lies on her back, for guests put their cups there
    for i in range(14): a = i / 14 * 6.283; c.blob(g(-1 + 7.6 * np.cos(a), 22.4 - .7 * np.cos(a) ** 2 - 1.5 * np.sin(a) ** 2, 7.6 * np.sin(a)), (1.9, .8, 1.9), 'cream')
    c.blob(g(-1, 22.8), (7.6 * S, 1., 7.4 * S), 'cream', R=rot('z', p['tip'])); q = g(-1, 25.4); c.hull(q, drum(2.8, 2.5, 14, 3.9), 'mint'); c.hull(q + (0, 2.8, 0), drum(.4, 3.3, 14), 'hollow'); c.tube(bezier([q + (-3, 1.6, 0), q + (-6.4, 1, 0), q + (-3, -1.6, 0)], 7), [.7], 'mint')
    if p['sleep'] >= 0: sleepy(c, g(8, 30), p['sleep'])
    h = o + V_(*p['handN']); return f.finish(MATS, h, h, h)


def frames():
    s = lambda t: np.sin(6.283 * t); I = [REST | dict(phase=i / 6, sting=.1 + .03 * s(i / 6)) for i in range(6)]; F = dict(idle=I)
    F['walk'] = [REST | dict(phase=i / 8, step=1., sting=.06 + .03 * s(i / 4), pos=(0, .8 * abs(s(i / 4)), 0)) for i in range(8)]
    a = REST | dict(sting=-.38, tip=15., mouth=.6); F['point'] = [mix(I[0], a, k) for k in (.5, 1)] + [a | dict(phase=.3)]              # over her own back at the row behind her
    b = REST | dict(show=1., drop=1., handN=(43, 20, 15), tip=13.); F['leg'] = [mix(I[0], b, .5) | dict(drop=0.), b | dict(drop=.3), b]; F['laugh'] = [REST | dict(eyes='shut', mouth=1., tip=12 + 3 * s(i / 2 + .25)) for i in range(2)]; return F
