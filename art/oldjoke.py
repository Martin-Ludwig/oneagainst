"""Old Joke: everybody knows it. Its beard is so long that it goes round its neck, over the ground and back, and in its hand is the slapstick of all slapsticks."""
import numpy as np
from guffaw import *

SIZE = W, H, OX, OY = 200, 150, 100, 12
REST = BASE | dict(handN=(9, 15, 17), handF=(8, 14, -11), aimN=-24., footN=(4, 0, 6), footF=(0, 0, -6), lean=10, nod=-6, mood='calm', big=0., clap=0., roll=0.)


def strand(c, pts, r, mat='beard', flat=1., comb=True):
    """Hair: one soft mass that gets thinner, with combed lines in it that are darker."""
    pts = bezier(pts, 61); L = len(pts); K = facing(c); c.new()
    for i, a in enumerate(pts): t = i / (L - 1); w = r * (1 - .72 * t ** 1.4) * (1 + .10 * np.sin(11 * t)); c.blob(a, (w, w * flat, w), mat, new=False)
    for j in (-.62, -.2, .24, .66) if comb else ():
        for i in range(2, L - 1):
            t = i / (L - 1); d = np.array(pts[i]) - pts[i - 1]; d = K.T @ d; n = np.array([-d[1], d[0], 0]) / (np.hypot(d[0], d[1]) + 1e-6); w = r * (1 - .72 * t ** 1.4) * flat ** abs(n[1]); (i * 7 + int(j * 50)) % 11 > 2 and c.mark(np.array(pts[i]) + K @ (n * (j + .1 * np.sin(9 * t + j * 5)) * w + (0, 0, w * .8)), -1, 1.4)


def draw(p):
    f = Figure(p, SIZE, 1.3, yaw=34, pitch=9); c, at = f.c, f.at; k = 1 + .14 * p['big']; m = p['mood']; e = 'shut' if p['eyes'] == 'shut' else ''; K = facing(c); lo = max(f.o[1], 0)
    # soft shoes with turned up tips, and a bell that lost its clapper
    for s in (-1, 1): q = f.leg(s, (-3, 11, 4 * s), 5.4, 5.4, [2.2, 2], 'faded'); c.tube(bezier([q + (-2, -.4, 0), q + (4, -1.4, 0), q + (10, -.6, 0), q + (10, 4.6, 0)], 11), [2.7, 2.3, 1.2], 'brocade' if s > 0 else 'mint'); c.blob(q + (10, 5.4, 0), 1.6, 'gold')
    far, _, _ = f.arm(-1, (0, 25, -6), 9, 9, [2.4, 2.2, 1.8], 'faded'); c.blob(far, 2.4, 'face')
    c.blob(at((-1.4, 14, 0)), (7.4, 7.4, 7), 'faded', R=f.T); c.blob(at((-1, 21.4, 0)), (6.4, 7.8, 6.6), 'faded', R=f.T, new=False)
    for i in range(3): c.hull(at((-1.6 + 1.6 * i, 12 + 4.6 * i, 6.7 - .1 * i)), slab(1.9, 1.9, .5), ('brocade', 'mint', 'brocade')[i], R=f.T @ rot('z', 45))          # patches that were bright once
    # the beard's long way: over the shoulder, round the neck, down, and along the ground behind the feet
    hd, F, h = f.head((4.4, 34.4, 0), -34); g = np.array([0, -lo * .0, 0]); w = p['sway']; floor = lambda x, z: np.array([f.o[0] + x, 1.8, z])
    strand(c, [at((1, 24, -8)), at((-12, 25 + 2 * w, -7)), floor(-14, -6), floor(-24, -2)], 3.8); strand(c, [floor(-22, -2), floor(-33, 1), floor(-34, 9), floor(-22, 11)], 3.4, flat=.7); q = floor(-23, 11); c.hull(q + (0, .6, 0), slab(1.2, 2.6, 2.6, .6), 'mustard'); [c.hull(q + (0, 2.4, 3 * z), slab(1.2, 1.8, 2.4, .8), 'mustard', R=rot('x', 24 * z)) for z in (-1, 1)]; c.blob(floor(-19.6, 11), (2.8, 1.8, 2), 'beard')
    c.tube([at((1 + 7.2 * np.cos(a), 25.6 + 1.4 * np.cos(a), 7.6 * np.sin(a))) for a in np.linspace(0, 6.283, 25)], [3.], 'beard')
    # head: small, a nose that arrives first
    c.blob(hd, (7.6, 7.2, 7.4), 'face', R=F)
    for z in (-1, 1): stamp(c, h((7.2, 1.2, 3.4 * z)), dict(calm=['####', ' ## ', ' ## '], glad=[' ### ', '#   #'], sour=['##  ', ' ###', '  ##'], shut=['#   #', ' ### '])[e or dict(half='calm').get(m, m)], 5, flip=z > 0); c.tube([h((6.6, 4 - (z * 0) + (m == 'glad') * 1.4, 1 * z)), h((5.6, 4.2 + (1.6 if m == 'sour' else -.6) + (m == 'glad') * 1.4, 6.2 * z))], [1.5, .9], 'beard')
    c.blob(h((9.4, -1.6, 0)), (4, 2.7, 2.7), 'face', R=F)
    lip = h((7.4, -5.2, 0)); b = [lip + (0, 1, 0), lip + (5, -7, 1), at((9 + 2 * w, 13, 3)), np.array([f.o[0] + 9, 2.2, 6.])]
    if p['roll']: q = at((14, 15, 2)); strand(c, [lip, lip + (4, -4, 0), q + (5, 8, 0), q], 5); [ring(c, q, (1, 0, 0), (0, 1, 0), r, 2.4, 'beard', 25) for r in (11.4, 6.8, 2.4)]                    # rolled up, it is a shield
    else: strand(c, [b[2], b[3] + (0, 3, 0), b[3] + (12, 0, 3), b[3] + (15, -.4, 9)], 5 * k, flat=.8); strand(c, [lip + (0, 1, 0), lip + (6, -6, 0), b[2] + (0, 2, 0), b[3] + (1, 1, 0)], 6 * k)
    for s in (-1, 1): c.tube(bezier([h((8, -3.6, .6 * s)), h((8.4, -5, 4 * s)), h((5, -7 + 3 * (m == 'glad'), 8 * s))], 9), [2.2, 1.9, .8], 'beard')
    m != 'calm' and stamp(c, h((8.6, -6.6, 0)) + K[:, 2] * 3, dict(glad=['#######', '#~~~~~#', ' ##### '], half=['     #', '##### '], sour=['  ##  ', '##  ##'])[m], 7)
    # a jester's cap whose colours have gone to sleep
    c.blob(h((-1.8, 5.4, 0)), (7.6, 4.8, 7.6), 'faded', R=F); up = {'glad': 9, 'sour': -2}.get(m, 2)
    for i, (x, y, z, t) in enumerate(((7, 7, 9, 'mint'), (-13, 8, 3, 'brocade'), (-3, 9, -11, 'mint'))): q = h((x, y + up + 2 * w * (-1) ** i, z)); c.tube(bezier([h((-1.4 + .2 * x, 7, .3 * z)), h((.6 * x, 13 + up * .4, .7 * z)), q + (0, 4, 0), q], 11), [4, 3.2, 1.2], t); c.blob(q - (0, 1.4, 0), 1.9, 'gold')
    # two boards and a hinge: it is loud, and it hardly hurts
    near, _, _ = f.arm(1, (1, 25, 6.6), 9, 9, [2.4, 2.2, 1.8], 'faded'); a = p['aimN']; gap = 9 + 16 * p['clap']
    for s in (0, 1): D = rot('z', a + gap * s); c.hull(near + D @ np.array([11, .8 * (2 * s - 1), 0]), slab(12.4, .9, 3, .4), 'wood' if s else 'brocade', R=D); [c.mark(near + D @ np.array([x, .8 * (2 * s - 1), 3.2]), -1, 3) for x in (5, 9, 14, 18)]
    c.blob(near, 2.6, 'face'); tip = near + rot('z', a) @ np.array([23, 0, 0])
    if m == 'glad': haha(c, hd + (0, 4, 0), p['phase'], .8, 23)
    if m == 'sour': puff(c, h((-2, 17, 0)), p['phase'], 1.)
    if p['glow'] > 0: [c.blob(at((20 * np.cos(a), 26 + 7 * np.sin(2 * a), 20 * np.sin(a))), 1.3, 'spark') for a in np.arange(6) * 1.047 + p['glow']]
    if p['sleep'] >= 0: sleepy(c, h((8, 16, 8)), p['sleep'])
    return f.finish(FAIR, near, tip, far)


def frames():
    F = moves(REST, reach=22, top=42, low=10, step=8, jump=3, heavy=.8); s = lambda t: np.sin(6.283 * t)
    in_moods(F, lambda m, t: dict(calm={}, glad=dict(lean=2 + 5 * s(2 * t), nod=-10, handN=(-2, 34, 20), aimN=110, clap=.5 + .5 * s(2 * t), handF=(5, 15, -10)), sour=dict(lean=17, squash=.94, nod=2, handN=(3, 14, 17), aimN=-60, handF=(3, 13, -10)))[m]); F['idle'] = F['calm']
    F['raise'] = [q | dict(clap=1.) for q in F['raise']]; F['guard'] = [REST | dict(roll=1., lean=8 - 3 * i, handF=(14, 12 + i, -6)) for i in range(3)]; return F
