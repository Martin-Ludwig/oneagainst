"""Sleepwalker: a nightcap that has lost its owner and simply goes on walking, with the sleeves stretched out, so that it does not bump into anything. It is fast asleep."""
import numpy as np
from guffaw import *
from raster import mix

MATS = FAIR | {'night': (R('40406c', '68689c', '9c9ccc', 'ccccec', 'f8f8ff'), .05, .06), 'stripe': (R('a0702c', 'd4a040', 'f8d070', 'fff0b0', 'fffce0'), .05, .06), 'fur': (R('8c84ac', 'c0b8d4', 'eceaf0', 'ffffff', 'ffffff'), 0, .14), 'cuff': (R('64709c', '9caccc', 'd4e0f0', 'ffffff', 'ffffff'), .05, .1), 'void': (R('14102c', '201c40', '30285c'), 0), 'slip': (R('2c5454', '488884', '80c4b0', 'c4f0d8', 'f4fff4'), .05, .08)}
SIZE = W, H, OX, OY = 170, 132, 88, 12
REST = BASE | dict(handN=(33, 25, 13), handF=(33, 28, -12), footN=(5, 0, 7), footF=(-3, 0, -7), lean=-2, droop=0., big=0., snore=.4)


def draw(p):
    f = Figure(p, SIZE, 1.12 + .24 * p['big'], yaw=34, pitch=8); c = f.c; K = facing(c); t = p['phase'] * 6.283; q = f.q; at = f.at
    # empty slippers: nobody is in them
    for s in (-1, 1): foot = np.array(p['footN' if s > 0 else 'footF'], float) + f.o; c.hull(foot + (2, 1, 0), slab(7, 1, 3.4, .8), 'bake'); c.blob(foot + (5, 2.8, 0), (4.6, 2.8, 3.7), 'slip'); c.blob(foot + (-1.4, 2.4, 0), (2.4, .9, 2.4), 'void'); c.blob(foot + (8, 5, 0), 1.7, 'fur')
    # the rim of fur, and below it the dark
    base = 13; c.hull(at((0, base - 3, 0)), drum(1.6, 14.6 * f.w, 22), 'void', R=f.T); c.new()
    for k in range(26): a = k * 6.2832 / 26; c.blob(at((16 * np.cos(a), base + .9 * np.sin(k * 2.4 + t), 16 * np.sin(a))), (4.4, 4.2 + .5 * np.sin(k * 1.7), 4.4), 'fur', new=False)
    # a long cap in rings, whose tip falls over to the back and swings
    sw = 4 * np.sin(t) + 10 * p['sway']; spine = bezier([(0, base, 0), (0, base + 21, 0), (2, base + 46, 0), (-13, base + 61, 0), (-30 - sw * .4, base + 48, 3), (-34 - sw, base + 22 + abs(sw) * .5, 5)], 58); n = len(spine)
    for k, v in enumerate(spine):
        u = k / (n - 1); r = 16.5 * (1 - u) ** .72 + 2.2 * u; r = r * (1 + .03 * np.sin(k * .9)); m = 'stripe' if (k // 5) % 2 else 'night'; v = np.array(v, float) + (0, 0, .8 * np.sin(u * 9 + t)); c.blob(at(v), (r, max(r * .55, 2.4), r) if k < n * .55 else r * .92, m, new=k % 5 == 0)
    tip = at(np.array(spine[-1]) + (-1, -5, 0)); c.new(); g = np.random.default_rng(1); c.blob(tip, 5.6, 'fur', new=False); [c.blob(tip + g.normal(0, 1, 3) * 3, 2.4, 'fur', new=False) for _ in range(16)]
    # a face that somebody has sewn: shut eyes with lashes, and a mouth that snores
    R_ = 16.4 * f.w; F = f.T @ rot('y', -34 + p['turn']); on = lambda a, y, k=1.: at((0, y, 0)) + F @ np.array([np.cos(a) * R_ * k, 0, np.sin(a) * R_ * k]); woke = p['eyes'] == 'fierce'
    for s in (-1, 1): e = on(.42 * s, base + 22, .93); stamp(c, e, ['#     #', ' ##### ', '# # # #'] if not woke else ['##   ##', ' ##### ', '  # #  '], 6, flip=s > 0); c.blob(on(.74 * s, base + 16.6, .90), (1.6, 1.7, 2.4), 'custard')
    r = p['snore'] + p['mouth']; stamp(c, on(0, base + 14.6, .97), [' ## ', '#~~#', '#~~#', ' ## '] if r > .5 else ['###'], 6)
    if r > .5: b = on(.12, base + 14, 1.) + K[:, 0] * 7 * r + (0, 1, 0); c.blob(b, 2.6 + 3.2 * r, 'glass'); c.blob(b + (0, 1.6, 0) + K[:, 2] * 4, 1, 'white')                      # a bubble
    # sleeves without arms
    hands = []
    for s in (-1, 1):
        a = at((3, base + 5, 14 * s)); h = np.array(p['handN' if s > 0 else 'handF'], float) + f.o; m = lerp(a, h, .55) + (0, -3.4, 1.4 * s); d = (h - m) / (np.linalg.norm(h - m) + 1e-6)
        c.tube(bezier([a, m, h], 15), [3.6, 4.2, 5.2], 'cuff'); c.tube([h - d * 2.2, h - d * 1.8], [5.7], 'slip'); c.blob(h + d * 3.4 + K[:, 2] * 1.6 - (0, .6, 0), 3.7, 'void'); c.poly([h + (0, -4, -2), h + (0, -4, 2), h + (-5, -12 - np.sin(t), 1.6)], 'cuff', normal=(.2, .2, 1)); hands.append(h)
    if p['big']: k = at((0, base + 40, 0)); c.tube([at((14, base + 27, 6)), at((14, base + 34, 6))], [1.6], 'white'); ring(c, at((0, base + 24, 0)), f.T @ (1, 0, 0), f.T @ (0, 0, 1), 14.5, 2., 'gold', 31); c.blob(at((14, base + 37, 6)), (1.6, 2.8, 1.6), 'spark')               # the leader wears a candle, and it is lit
    if p['glow'] > 0: [c.blob(at((29 * np.cos(a), 40 + 9 * np.sin(2 * a), 29 * np.sin(a))), 1.5, 'spark') for a in np.arange(7) * .8976 + p['glow']]
    sleepy(c, at((8, base + 50, 8)), p['sleep'] if p['sleep'] >= 0 else p['phase'])
    return f.finish(MATS, hands[0], hands[0] + (4, 0, 0), hands[1])


def frames():
    s = lambda t: np.sin(6.283 * t); F = moves(REST, reach=34, top=50, low=18, step=10, jump=8, heavy=.6, idle=lambda t: dict(footN=(5 * s(t), max(0, 3 * np.cos(6.283 * t)), 7), footF=(-5 * s(t), max(0, -3 * np.cos(6.283 * t)), -7), lean=-2 + 2 * s(t), snore=.35 + .5 * max(0, s(t))))
    return F
