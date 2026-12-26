"""The Old Laugh: a big round belly in a waistcoat of long ago. It was in a crate for years, so it is dusty, and it laughs in the wrong places and pretends that it meant to."""
import numpy as np
from guffaw import *

SIZE = W, H, OX, OY = 220, 176, 110, 14
REST = BASE | dict(handN=(6, 22, 26), handF=(18, 21, -19), footN=(4, 0, 9), footF=(2, 0, -9), lean=0, mood='calm', false=0., tear=0., cloud=0., dusty=1.)


def tuft(c, at, n, r, mat, seed, R):
    """Fluff around something round: short curls that all fall the same way."""
    c.new()
    for i in range(n): h = 1 - 2 * (i + .5) / n; a = i * 2.4 + seed; v = np.array([np.sqrt(1 - h * h) * np.cos(a), h, np.sqrt(1 - h * h) * np.sin(a)]); c.blob(at + R @ (v * r * .93), np.array(r) * (.13, .11, .13) * (1 + .25 * np.sin(i * 1.7)), mat, new=False)


def draw(p):
    f = Figure(p, SIZE, 1.22, yaw=34, pitch=8); c, at = f.c, f.at; K = facing(c); m = p['mood']; q = p['squash']
    if p['cloud']: return drift(f, p)
    R = f.T @ rot('y', -34); r = np.array([22 * f.w, 24.5 * q, 23 * f.w]); mid = at((0, 31, 0)); on = lambda x, y, z, k=1.: mid + R @ (np.array([x, y, z], float) / np.linalg.norm((x, y, z)) * r * k)
    for s in (-1, 1):                                                                                                          # small feet in spats
        a = at((-1, 12, 9 * s)); foot = np.array(p['footN' if s > 0 else 'footF'], float) + f.o * (1, 1, 1) + (0, 2.2, 0); c.tube([a, foot + (0, 3, 0)], [4.2, 3.4], 'suit'); c.blob(foot + (2.6, 0, 0), (6.4, 2.5, 3.7), 'black'); c.blob(foot + (0, 1.7, 0), (3.6, 2.4, 3.5), 'white')
    c.blob(mid, r, 'dust', R=R); tuft(c, mid, 150, r, 'dust', 1, R); c.blob(mid + R @ np.array([5.5 * f.w, 7.4 * q, 0]), (r[0] * .84, r[1] * .56, r[2] * .74), 'dust2', R=R)
    # the waistcoat: striped, cut low in front, with lapels, two points below, and one button that has given up
    neck = lambda a: min(.22, -.34 + .60 * abs(a) ** .8); hem = lambda a: -.86 - .1 * np.exp(-((abs(a) - .3) / .22) ** 2) + .1 * (abs(a) > .9)
    vest = lambda a, h, k=1.05: mid + R @ (np.array([np.sqrt(1 - h * h) * np.cos(a), h, np.sqrt(1 - h * h) * np.sin(a)]) * r * k)
    c.new()
    for a in np.arange(-156, 156.1, 4.) / 57.3:
        if abs(a) > .12: [c.blob(vest(a, h, .965), (3.4, 3.2, 3.4), 'brocade', new=False) for h in np.arange(hem(a) + .03, neck(a) - .03, .035)]
    for a in np.arange(-150, 150.1, 12.) / 57.3: [c.mark(vest(a, h, 1.1), 1.2, 4) for h in np.arange(hem(a) + .05, neck(a), .02) if abs(a) > .12]
    c.new(); [c.blob(vest(a, neck(a), 1.07), (1.7, 1.7, 1.7), 'mint', new=False) for a in np.arange(-150, 150.1, 3.) / 57.3 if abs(a) > .06]
    for s in (-1, 1): c.new(); [c.blob(vest(s * (.10 + .5 * t), -.36 + .42 * t - .16 * np.sin(3.14 * t), 1.08), (1.8, 2.4 * np.sin(3.14 * min(1, t * .9 + .1)) + .6, 2.2), 'mint', new=False) for t in np.linspace(0, 1, 14)]
    for s in (-1, 1): c.tube([vest(.62 * s + d, -.52, 1.12) for d in (-.14, 0, .14)], [1.1], 'bake')                             # pockets
    for h in (-.76, -.42): c.blob(vest(.02, h, 1.12), 1.9, 'gold')
    w = vest(.02, -.59, 1.1); c.tube([w, w + (1.4, -3.4, 1)], [.5], 'cream')                                                      # only its thread is left
    c.tube(bezier([vest(.02, -.45, 1.14), vest(.4, -.95, 1.2), vest(.62, -.5, 1.16)], 13), [.8], 'gold')
    # the face is as wide as the belly
    laugh = m == 'glad' or p['false']; hd = lambda x, y, z=0.: on(x, y, z, 1.02); e = 'shut' if p['eyes'] == 'shut' and not p['false'] else ''
    for s in (-1, 1):
        w = hd(1, .56, .30 * s)
        if not (m == 'glad' or e): c.blob(w - R[:, 0] * 1.2, (2.4, 4.4, 3.9), 'white', R=R)
        look = dict(calm=['### ', '### ', '### ', '### '], glad=['  ###  ', ' #   # ', '#     #'], sour=['###   ', '#####', ' ####', '  ###'])
        stamp(c, w + R[:, 0] * 2, ['#     #', ' ## ## ', '  ###  '] if e else ['ooooo', 'oo##o', 'oo##o', 'ooooo'] if p['false'] else look.get(m, look['calm']), 5, flip=(s > 0) and not p['false'])
        up = 3 if m == 'glad' else 5 * s if p['false'] else 0; c.tube([hd(1, .80 + (.06 if m != 'sour' else -.02), .16 * s) + (0, up * .3, 0), hd(1, .84 - (.0 if m == 'sour' else .06), .5 * s) + (0, up * .3 + (3 if m == 'sour' else 0), 0)], [1.9, 1.2], 'beard')
    big = ['  ##############  ', ' #oooooo#ooooooo# ', '#~oooooo~oooooo~~#', '#~~~~~~~~~~~~~~~~#', '#~~~~~~~~~~~~~~~~#', ' #~~~~~****~~~~~# ', '  #~~********~~#  ', '   ##******###    ', '     #####        ']; small = ['############', '#ooo#oooooo#', '#~~~~~~~~~~#', '#~~~****~~~#', ' ##########  ']
    if laugh: stamp(c, hd(1, .09 if m == 'glad' else .13), big if m == 'glad' else small, 8)
    else: stamp(c, hd(1, -.06 if m == 'sour' else .06), dict(calm=['##########', '          '], half=['          #', '         # ', '#########  '], sour=['    ####    ', '####    ##  ', '          ##'])[m], 6)
    k = R[:, 2]                                                                                                              # a moustache that was in fashion once
    for s in (-1, 1): lift = 4 if laugh else -9 if m == 'sour' else 1; a = hd(1, .33, .02 * s) + R[:, 0] * 2.4; c.tube(bezier([a, a + k * 7 * s + (0, -2.4, 0), a + k * 13 * s - R[:, 0] * 2 + (0, -1, 0), a + k * 16.5 * s - R[:, 0] * 4 + (0, lift + 2, 0)], 13), [2.5, 2.6, 1.8, .8], 'beard')
    c.blob(hd(1, .38) + R[:, 0] * 2, (3, 2.8, 3.2), 'dust2')
    if m == 'sour': [c.blob(hd(.9, .16, .52 * s), (5, 5.4, 6), 'dust2', R=R) for s in (-1, 1)]                              # puffed cheeks
    # a bowler that has become too small
    h = mid + R @ np.array([-1.5, r[1] * .98 + (4 * abs(np.sin(p['phase'] * 6.283)) if m == 'glad' else -1.6 if m == 'sour' else 2.4), 2.]); T = R @ rot('z', 8) @ rot('x', 8); c.hull(h, drum(1, 13, 22), 'suit', R=T); c.blob(h + T @ np.array([0, .6, 0]), (8.4, 10, 8.4), 'suit', R=T, new=True); ring(c, h + T @ np.array([0, 1.8, 0]), T @ (1, 0, 0), T @ (0, 0, 1), 8.5, 1.3, 'mint', 27)
    # arms hold the sides, whatever happens
    hands = []
    for s in (-1, 1): hnd, el, _ = f.arm(s, (0, 40, 20 * s), 13, 13, [3.6, 3.6, 3], 'dust', bend=(1.3, -.1, 1.) if s < 0 else (-1.5, -.1, .7)); c.blob(hnd, 3.9, 'cream'); [c.blob(hnd + K @ np.array([x, -2.6 + .3 * abs(x), 1.6]), 1.6, 'cream', new=False) for x in (-2.4, 0, 2.4)]; hands.append(hnd)
    if m == 'glad': haha(c, mid + (0, 6, 0), p['phase'], 1.1, 32); [c.blob(hd(.9, .5 - .3 * ((p['phase'] * 2) % 1), .62 * s) + K[:, 0] * s * 2, (1.5, 2.1, 1.5), 'glass') for s in (-1, 1)]
    if m == 'sour': puff(c, h + (0, 7, 0), p['phase'], 1.4)
    if p['false']: w = on(.5, .8, .62, 1.12); c.blob(w, (1.9, 2.6, 1.6), 'glass'); c.tube([w, w + (0, 4.4, 0)], [1.3, .4], 'glass', new=False)                     # one drop of sweat
    if p['dusty']: g = np.random.default_rng(3); [c.mark(on(*(lambda v: v if v @ (R.T @ K[:, 2]) > 0 else -v)(g.normal(0, 1, 3)), 1.1), 1.4, 5) for _ in range(46)]
    if p['glow'] > 0: [c.blob(at((29 * np.cos(a), 36 + 9 * np.sin(2 * a), 29 * np.sin(a))), 1.5, 'spark') for a in np.arange(7) * .8976 + p['glow']]
    if p['sleep'] >= 0: sleepy(c, h + (8, 6, 8), p['sleep'])
    return f.finish(FAIR, hands[1], hands[1] + (4, 0, 0), hands[0])


def drift(f, p):
    """The same laugh without its waistcoat: a cloud that giggles over the roofs, and the hat still sits on it."""
    c = f.c; K = facing(c); t = p['phase'] * 6.283; o = np.array([0, 46 + 1.6 * np.sin(t), 0.])
    for i, (x, y, r) in enumerate(((-33, -6, 8), (-20, 0, 13), (-3, 4, 18), (17, 1, 14), (31, -5, 9), (42, -8, 5), (7, -9, 13), (-13, -9, 11))): c.blob(o + K @ np.array([x, y + .8 * np.sin(t + i), 0]), (r, r * .92, r * .8), 'dust', new=i == 0)
    for i, (x, y, r) in enumerate(((-24, 6, 6), (-9, 15, 8), (6, 15, 7), (22, 9, 6))): c.blob(o + K @ np.array([x, y, 5]), (r, r * .8, r * .7), 'dust2', new=i == 0)
    for s in (-1, 1): stamp(c, o + K @ np.array([-5 + 7.4 * s, 5, 17]), ['  ###  ', ' #   # ', '#     #'], 7); a = o + K @ np.array([-5, -.4, 17]); c.tube(bezier([a, a + K @ np.array([5 * s, -2, 0]), a + K @ np.array([12 * s, 0, -1]), a + K @ np.array([14 * s, 5, -3])], 11), [2, 1.9, .7], 'beard')
    stamp(c, o + K @ np.array([-5, -5.4, 16]), ['##########', '#~~~oo~~~#', ' #~~~~~~# ', '  ##**##  ', '    ##    '], 8); h = o + K @ np.array([-6, 20.6, 0]); T = rot('x', 14) @ rot('z', 10); c.hull(h, drum(.8, 9, 20), 'suit', R=T); c.blob(h + (0, .6, 0), (6.2, 6.4, 6.2), 'suit'); ring(c, h + (0, 1.5, 0), T @ (1, 0, 0), T @ (0, 0, 1), 6.3, .9, 'mint', 21)
    return f.finish(FAIR, o, o + (0, 10, 0), o)


def frames():
    F = moves(REST, reach=33, top=52, low=16, step=9, jump=7, heavy=.6, idle=lambda t: dict(nod=0)); s = lambda t: np.sin(6.283 * t)
    in_moods(F, lambda m, t: dict(calm={}, glad=dict(lean=-9 + 3 * s(2 * t), squash=1.03 + .05 * s(2 * t), handN=(13, 24, 24), handF=(14, 24, -24)), sour=dict(lean=7, squash=.90, handN=(27, 15, 7), handF=(28, 18, -5), nod=0, turn=8))[m]); F['idle'] = F['calm']
    F['fake'] = [F['calm'][i] | dict(false=1., squash=1 + .05 * s(2 * i / 6), handN=(2, 58, 17), lean=-3) for i in range(6)]
    F['cloud'] = [REST | dict(cloud=1., phase=i / 6) for i in range(6)]; F['cast'] = [q | dict(mood='glad', eyes='') for q in F['cast']]; F['final'] = [q | dict(false=1.) for q in F['final']]
    return F
