"""Nana Flake: the oldest snow woman, a ball with the shoulders of a wrestler. Always stands in front of somebody, and she goes on knitting while
she wins. knit, 0 to 4, is what hangs from her needles: three stitches, and then it is a scarf."""
from snow import *

MATS = WINTER
SIZE = W, H, OX, OY = 216, 172, 112, 12
REST = BASE | dict(handN=(35, 42, 20), handF=(36, 42, -15), aimN=24., lean=0, knit=1., needles=1., scarf=0.)


def draw(p):
    f = Figure(p, SIZE, .98, yaw=42, pitch=9); c, at, T = f.c, f.at, f.T; t = p['phase'] * 6.283; br = 1 + .015 * np.sin(t)
    for s in (-1, 1): c.blob(np.array(p['footN' if s > 0 else 'footF'], float) * (1, 1, 2) + f.o * (1, 0, 1) + (8, 3, 0), (10, 4, 7), 'walnut')
    def limb(s):
        a = at((0, 57, 27 * s)); hand = np.array(p['handN' if s > 0 else 'handF'], float) + f.o; el, hand = ik(a, hand, 21, 21, (-.4, -.8, .8 * s)); c.blob(a, (12, 11.4, 11.4), 'snow'); c.tube([a, el], [9.6, 9], 'snow', new=False); c.tube([lerp(a, el, .55), lerp(a, el, .98)], [10.6, 11], 'shawl'); c.tube([lerp(a, el, .96), lerp(a, el, 1.12)], [12], 'shawl')     # sleeves rolled up
        c.tube([el, hand], [9, 7.6], 'snow'); c.blob(hand, (8, 7.4, 7.4), 'snow', new=False); [c.mark(hand + c.toward(7.6) + (3, k, 0), -1) for k in (-2, 1)]; return hand, el
    far, _ = limb(-1)
    c.blob(at((-2, 27, 0)), (31 * br, 27, 31 * br), 'snow'); c.blob(at((-1, 56, 0)), (20, 13, 25), 'shawl', R=T); c.hull(at((0, 61, 0)), drum(4, 24, 16, 12), 'shawl', R=T)      # shoulders under a shawl
    for a in np.linspace(-1.7, 1.7, 13): c.tube([at((21 * np.cos(a), 50, 26 * np.sin(a))), at((22 * np.cos(a), 44.6, 27 * np.sin(a)))], [1.6, .8], 'shawl', new=True)
    n = 9                                                                                                                       # her apron follows the ball
    for i in range(n):
        a = lerp(-.74, .74, i / (n - 1)); c.tube([at((-2 + 31.4 * np.cos(a) * np.cos(b) * 1.02, 27 + 27.6 * np.sin(b), 31.6 * np.sin(a) * np.cos(b))) for b in np.linspace(.42, -.72, 8)], [3.2], 'apron', new=i == 0)
    c.tube([at((-2 + 32.6 * np.cos(a) * .93, 38.6, 32.6 * np.sin(a) * .93)) for a in np.linspace(-1.9, 1.9, 21)], [1.7], 'aqua')
    K = T @ rot('y', -30); b = at((26.6, 22, 14)); c.hull(b, slab(1.6, 6, 7, 1), 'apron', R=K); line(c, b + K @ np.array([2, 5.4, -6]), b + K @ np.array([2, 5.4, 6]), -1); mitten(c, b + K @ np.array([1.2, 9.4, 0]), K @ rot('x', 14), 1.35)      # one small mitten waits in the pocket
    hd, F, h = f.head((4, 80, 0), -24); c.blob(h((0, 0, 0)), (16, 15, 15.6), 'snow', R=F)
    c.blob(h((-4, 2.6, 0)), (16.6, 16.4, 17), 'candy', R=F)                                                                      # a headscarf with a knot under the chin
    face = 13.4; c.blob(h((4.4, -.4, 0)), (13.6, 13.4, 13.8), 'snow', R=F); c.tube([h((3.4 + 2.2 * np.cos(a), 14.6 * np.sin(a) + 0, 14.8 * np.cos(a))) for a in np.linspace(-.9, np.pi + .9, 25)], [2.5], 'candy')
    for a in np.linspace(-.3, np.pi + .3, 8): c.blob(h((5, 15.2 * np.sin(a), 15.4 * np.cos(a))), 1.3, 'cream')
    c.blob(h((8.6, -14, 0)), 3.4, 'candy'); [c.poly([h((8.8, -14, 0)), h((11, -21, 9 * s)), h((10, -24, 3 * s))], 'candy', normal=F @ np.array([.8, .3, .4 * s])) for s in (-1, 1)]
    for s in (-1, 1): e = h((16.4, 3.6, 5.6 * s)); (c.blob(e + F @ np.array([.4, 0, 0]), (1.6, 3.4, 3.4), 'soot', R=F), c.mark(e + F @ np.array([2.6, 1, 1 - .4 * s]), hexc('ffffff'))) if p['eyes'] != 'shut' else eye(c, e, 'shut', 5, 3); c.tube([h((16, 9.6 - (3.4 if p['eyes'] == 'fierce' else 0), 2.4 * s)), h((13.6, 9.8 + (1 if p['eyes'] == 'fierce' else -1), 9 * s))], [1.5], 'snow')      # button eyes
    carrot(c, h((16, -1.4, 0)), h((31, -3.4, 1)), 3.4, False); [c.blob(h((16.4 - .06 * z * z, -8.6 + .10 * z * z - 1.6 * p['mouth'], z)), 1.3, 'soot') for z in (-5, -2.5, 0, 2.5, 5)]
    for s in (-1, 1): c.blob(h((13.8, -3.6, 9 * s)), (2, 2.4, 2.8), 'candy')
    near, _ = limb(1); D = rot('z', p['aimN']); g = lambda *v: near + D @ np.array(v, float); tip = g(24, 0, 0)
    if p['needles']:                                                                                                            # two needles, crossed, and what grows on them
        for hand, s in ((near, 1), (far, -1)): d = np.array([.62, .62, -.55 * s]); d /= np.linalg.norm(d); c.tube([hand - d * 10, hand + d * 26], [1.5, 1.1], 'wood'); c.blob(hand - d * 11, 2.6, 'sun')
        m = lerp(near, far, .5) + (13, 7, 0); k = p['knit']; w = 10
        for i in range(int(np.ceil(k * 3))):
            y = -3.1 * i; z = 1.1 * np.sin(i * .7 + t); [c.tube([m + (z * .4, y + .9, u - 1.4), m + (z * .4 + .7, y - .9, u), m + (z * .4, y + .9, u + 1.4)], [1.35], 'red' if i == 4 and u == 2 else 'wool' if i // 3 % 2 == 0 else 'apron', new=u == -w) for u in np.arange(-w, w + .1, 4)]
        a = np.array([12, 5, 34]) + f.o * (1, 0, 1); c.blob(a, 6.6, 'wool'); [line(c, a + (6.8 * np.cos(q0), 6.8 * np.sin(q0), 1), a + (6.8 * np.cos(q0 + 1.4), 6.8 * np.sin(q0 + 1.4), 4), -1) for q0 in (0, 1.6, 3.2)]; c.tube(bezier([a, a + (12, 2, -8), m + (4, -24, 8), m + (0, 0, w)], 14), [.7], 'wool')
    if p['scarf'] > 0:                                                                                                          # finished: it catches the next blow
        for y, r in ((66, 25), (71, 22)): c.tube([at((r * np.cos(a), y, (r + 3) * np.sin(a))) for a in np.linspace(0, 6.283, 29)], [4], 'wool')
        for i in range(8): c.tube([at((26, 64 - 5 * i, 6)), at((27, 64 - 5 * i, 14))], [3], 'wool' if i % 2 else 'apron')
    if p['sleep'] >= 0: sleepy(c, h((6, 24, 12)), p['sleep'])
    return f.finish(MATS, near, tip, far, ember=GLOW)


def frames():
    F = moves(REST, reach=44, top=88, low=30, step=10, jump=4, heavy=.6, sink=0, down=dict(handN=(34, 34, 18), handF=(34, 34, -16), lean=6))
    for k, v in F.items():
        if k in ('raise', 'final', 'stab', 'draw'): [f_.update(needles=0) for f_ in v]
    F['knit'] = [REST | dict(knit=k, phase=k * .4, handN=(35, 42 + 3 * (i % 2), 20), handF=(36, 45 - 3 * (i % 2), -15)) for i, k in enumerate((1, 1.6, 2, 2.6, 3, 3.6, 4))]; F['wrapped'] = [REST | dict(needles=0, scarf=1., handN=(30, 40, 30), handF=(30, 42, -28), eyes='fierce')]
    F['push'] = [REST | dict(needles=0, lean=16, handN=(46, 44 - 5 * i, 16), handF=(46, 46 - 5 * i, -12), eyes='fierce', mouth=.6) for i in range(3)]
    return F
