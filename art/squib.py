"""Squib: a jumping cracker that has never gone off, and is a little ashamed of it. Folded paper with a string around it, frog's legs and a cold fuse."""
import numpy as np
from guffaw import *

SIZE = W, H, OX, OY = 168, 150, 84, 12
REST = BASE | dict(handN=(12, 13, 5), handF=(13, 12.4, -3), footN=(4, 0, 9), footF=(2, 0, -9), lean=2, mood='calm', fuse=0., bang=0.)


def draw(p):
    f = Figure(p, SIZE, 1.42, yaw=38, pitch=8); c, at = f.c, f.at; mood = p['mood']; K = facing(c)
    if p['bang']: return bang(f, p)
    # frog's legs of folded paper: a zigzag each
    for s in (-1, 1):
        a = at((-3, 8.6, 7 * s)); foot = np.array(p['footN' if s > 0 else 'footF'], float) + f.o * (1, 1, 1) + (0, 1.2, 0); k = np.array([a[0] - 9, max(a[1] + 3.4, foot[1] + 7), a[2] + 5 * s]); c.tube([a, k], [2.8, 2.2], 'paper'); c.tube([k, foot + (-3, 0, 0)], [2.2, 1.7], 'paper', new=False); c.blob(foot + (2, -.2, 0), (6, 1.5, 3), 'mustard'); [c.blob(foot + (7, -.3, z), (2, 1.2, 1.3), 'mustard', new=False) for z in (-2, 0, 2)]
    # the body: one strip of paper folded to and fro, tied up with string, and a cartridge of powder in every fold
    n = 4; X = lambda i: 3.4 if i % 2 else -3.4
    for i in range(n):
        y = 5.8 + 4.6 * i; l = 9.4 - .5 * i; m = 'mustard' if i % 2 else 'paper'; c.tube([at((X(i), y, -l)), at((X(i), y, l))], [3], m); [c.mark(at((X(i) + 2.4, y + 1.6, z)), 1, 2) for z in np.arange(-l + 1, l, 2.6)]
        c.blob(at((X(i), y, l + 1.2)), (2.3, 2.3, 1.4), 'cream'); c.mark(at((X(i), y, l + 2.8)), INK, 2)
        c.poly([at((X(i) - 3, y + 1, l)), at((X(i) + 3, y + 1, l)), at((X(i + 1) + 3, y + 3.8, l - .5)), at((X(i + 1) - 3, y + 3.8, l - .5))], m, normal=f.T @ (0, -.2, 1))
    ring(c, at((0, 12.8, .5)), f.T @ (1, .1, 0), f.T @ (0, 0, 1), 9.4, 1, 'cream', 25)
    # the head is the last fold: a mouth as wide as the paper, and two frog's eyes on top
    hd, F, h = f.head((1.6, 27, 0), -30); m = dict(glad='glad', sour='sour').get(mood, 'calm'); eyes = 'shut' if p['eyes'] == 'shut' else ''
    c.blob(hd, (8.4, 6.4, 11.4), 'paper', R=F); c.blob(h((1.6, -2.4, 0)), (7.6, 4.2, 10), 'cream', R=F, new=False)
    for z in (-1, 1): q = h((1.6, 6, 6.2 * z)); c.blob(q, (5, 5.2, 4.8), 'paper', R=F); e = h((5.6, 6.6, 5.6 * z)); (m != 'glad' and not eyes) and c.blob(h((3.2, 6.6, 6 * z)), (3.6, 3.9, 3.7), 'white', R=F); stamp(c, e, EYES[eyes or m], 5, flip=z > 0)
    stamp(c, h((9, -.8 - (m == 'glad') * .8, 0)), MOUTHS['half' if mood == 'half' else m], 5); m == 'calm' and [stamp(c, h((7, -1, 7.6 * z)), ['bbb', 'bbb'], 4) for z in (-1, 1)]                       # he blushes
    # the fuse: it hangs while he is calm, stands while he laughs, and is bent when he is annoyed
    b = h((-3, 5, 0)); w = p['sway'] * 2; P = dict(calm=[(-3, 9, 2), (-12, 13, 4), (-19, 6, 6), (-18, -4, 7)], half=[(-3, 9, 2), (-12, 16, 4), (-20, 12, 6), (-20, 4, 7)], glad=[(0, 6, 0), (-3, 11, 0), (2, 16, 0), (0, 22, 0)], sour=[(-1, 5, 0), (-8, 6, 0), (-3, 12, 0), (-11, 14, 0)])[mood]; pts = [b] + [b + F @ (np.array(v, float) + (w * (i + 1) * .3, 0, 0)) for i, v in enumerate(P)]
    line = pts if mood == 'sour' else bezier(pts, 17); c.tube(line, [1.1], 'cream'); [c.mark(line[i] + K[:, 2] * 1.4, -2, 3) for i in range(1, len(line), 2)]; c.blob(line[-1], 1.7, 'black')
    if p['fuse']: [c.blob(line[-1] + K @ np.array([4 * np.cos(a), 4 * np.sin(a), 1]), 1, 'spark') for a in np.arange(5) * 1.257 + p['phase'] * 6]; c.blob(line[-1], 2.2, 'spark')
    # his arms are thinner strips, and he does not know where to put his hands
    far, hand = [f.arm(s, (1, 18.4, 9.6 * s), 9, 9, [1.8, 1.6, 1.5], 'paper')[0] for s in (-1, 1)]; [c.blob(q, 2.5, 'mustard') for q in (far, hand)]
    if mood == 'glad': haha(c, hd + (0, 2, 0), p['phase'], .8, 23)
    if mood == 'sour': puff(c, h((0, 12, 0)), p['phase'], 1.)
    if p['glow'] > 0: [c.blob(at((16 * np.cos(a), 24 + 7 * np.sin(2 * a), 16 * np.sin(a))), 1.3, 'spark') for a in np.arange(6) * 1.047 + p['glow']]
    if p['sleep'] >= 0: sleepy(c, at((8, 40, 8)), p['sleep'])
    return f.finish(FAIR, hand, hand + (6, 0, 0), far)


def bang(f, p):
    """The one time that he goes off. All the paper that was folded for years flies away, and he is in the middle and beams."""
    c = f.c; K = facing(c); t = p['bang']; o = np.array([0, 40., 0]) * min(1, .5 + t * .5); r = np.random.default_rng(5)
    for ring_, mat, l0, l1 in ((14, 'spark', 13, 25 + 20 * t), (11, 'custard', 10, 18 + 13 * t)):
        for i in range(ring_): a = i * 2 * np.pi / ring_ + (.2 if mat == 'custard' else 0); l = l1 * r.uniform(.8, 1.1); v = np.array([np.cos(a), np.sin(a), -.2]); w = np.array([-np.sin(a), np.cos(a), 0]); c.poly([o + K @ (v * l0 + w * 3.6), o + K @ (v * l), o + K @ (v * l0 - w * 3.6)], mat, normal=K @ (v * .5 + (0, 0, 1)), new=i == 0)
    for i in range(34): a = r.uniform(0, 6.283); d = r.uniform(18, 40) * (.5 + .6 * t); q = o + K @ np.array([np.cos(a) * d, np.sin(a) * d - 5 * t, r.uniform(0, 6)]); T = K @ rot('z', r.uniform(0, 180)) @ rot('y', r.uniform(-50, 50)); c.hull(q, slab(2.6, 1.7, .4), ('paper', 'mustard', 'mint', 'cream')[i % 4], R=T)
    c.blob(o, (12, 11, 11), 'paper'); c.tube([o + K @ np.array([-11, -5, 6]), o + K @ np.array([0, -8, 10]), o + K @ np.array([11, -5, 6])], [1.6], 'mustard')
    for s in (-1, 1): c.blob(o + K @ np.array([6 * s, 9, 2]), 5, 'paper', new=True); stamp(c, o + K @ np.array([6 * s, 9.6, 7]), EYES['glad'], 6); c.tube([o + K @ np.array([10 * s, 0, 2]), o + K @ np.array([18 * s, 7, 3]), o + K @ np.array([20 * s, 16, 3])], [2, 1.6], 'paper'); c.blob(o + K @ np.array([20 * s, 17, 3]), 2.8, 'mustard'); c.tube([o + K @ np.array([6 * s, -8, 0]), o + K @ np.array([14 * s, -13, 0]), o + K @ np.array([12 * s, -21, 0])], [2.4, 2], 'paper'); c.blob(o + K @ np.array([14 * s, -22, 0]), (4.6, 2, 3), 'mustard')
    stamp(c, o + K @ np.array([0, .6, 10]), ['##########', '#~~~~~~~~#', '#~~~~~~~~#', ' #~~**~~# ', '  ######  '], 6)
    return f.finish(FAIR, o, o + (0, 10, 0), o)


def frames():
    F = moves(REST, reach=18, top=34, low=10, step=9, jump=12, heavy=.8, idle=lambda t: dict(footN=REST['footN'], footF=REST['footF'])); s = lambda t: np.sin(6.283 * t)
    in_moods(F, lambda m, t: dict(calm=dict(handN=(11, 11.6, 3), handF=(11.4, 11, -1), nod=4),
        glad=dict(pos=(0, 5 * abs(s(t)), 0), squash=1.08 - .1 * (abs(s(t)) < .3), handN=(4, 33 + 3 * s(t), 17), handF=(6, 33 - 3 * s(t), -17), lean=-6),
        sour=dict(lean=9, squash=.86, handN=(-2, 10, 11), handF=(-2, 10, -11), pos=(.6 * (int(t * 6) % 2), 0, 0)))[m]); F['idle'] = F['calm']
    F['bang'] = [REST | dict(bang=t) for t in (.35, .7, 1.)]; F['lit'] = [q | dict(mood='glad', fuse=1.) for q in F['idle']]
    for k in ('raise', 'cast'): F[k] = [q | dict(fuse=0.) for q in F[k]]
    return F
