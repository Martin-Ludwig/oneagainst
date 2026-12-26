"""The Old Gavel: the hammer of an auctioneer that went on without him. It walks on two thin legs of a bird, wears its handle like
a hat and nods all the time, because somebody might have bid."""
import numpy as np
from dusk import GLOW, INK, R, SOFT, axes, drum, eye, pose as make, sheet, sleepy
from raster import Canvas, hexc, ik, mix, rot

MATS = SOFT | {
    'oak':   (R('3c1820', '6c3428', 'a45c38', 'd08c54', 'f0bc80'), .35, .02), 'end': (R('6c3c2c', 'a87048', 'dca870', 'f8d8a0'), .2, .06), 'ring': (R('8c5438', 'c08858', 'e8bc84'), .1),
    'band':  (R('6c3818', 'b8742c', 'f0b848', 'ffe898', 'fffbe0'), .9, .04), 'stick': (R('2c141c', '54282c', '844838', 'b47048', 'dca068'), .4), 'leg': (R('8c4818', 'd08028', 'f8b848', 'ffe090'), .3, .04),
    'mouth': (R('30101c', '54182c'), .1), 'tag': (R('a89484', 'e8dcc4', 'fffaec'), .1, .1), 'dust': (R('c8a878', 'f0dcb0', 'fff8e0'), .1, .3)}
W, H, OX, OY = 190, 150, 96, 14
SIZE = (W, H, OX, OY)
BASE = dict(pos=(0, 0, 0), lean=0, turn=0, nod=0, footN=(-5, 0, 10), footF=(7, 0, -8), eyes='open', mouth=.25, sway=0.0, dust=0.0, sleep=-1.0, lie=0.0)


def pose(**kw): return make(BASE, **kw)


def draw(p):
    c = Canvas(W, H, OX, OY, yaw=30 - p['turn'], pitch=8); o = np.array(p['pos'], float) + (0, 41, 0)
    T = rot('z', -p['lean'] + p['nod']); at = lambda x, y, z=0: o + T @ np.array([x, y, z], float)
    for foot, s in ((p['footF'], -1), (p['footN'], 1)):           # knees that bend backwards, long toes
        a = np.array(foot, float) + (0, 2.4, 0); hip = at(1, -15, 7 * s); knee, a = ik(hip, a, 13, 14.5, (1, .1, 0))
        c.blob(hip, (5, 4.4, 4.6), 'stick'); c.tube([hip, knee], [2.5, 1.9], 'leg'); c.blob(knee, 2.7, 'leg', new=False); c.tube([knee, a], [1.8, 1.7], 'leg')
        for dz in (-5, 0, 5): c.tube([a, a + (-9.5 + abs(dz) * .5, -1.6, dz)], [1.9, 1.1], 'leg', new=dz == -5)
        c.tube([a, a + (6, -1.6, 0)], [1.7, 1], 'leg', new=False)
    # the head of the hammer lies across, one end is the face
    B = T; lying = lambda r, half: drum(half, r, 14)
    turn = B @ rot('z', 90)
    c.hull(at(0, 0), drum(24, 17.5, 16), 'oak', R=turn); c.hull(at(-24.5, 0), drum(3.4, 20, 16), 'oak', R=turn); c.hull(at(24.5, 0), drum(3.4, 20, 16), 'oak', R=turn)
    for x in (-15.5, 15.5): c.hull(at(x, 0), drum(2.6, 19.2, 16), 'band', R=turn)
    c.hull(at(-28.3, 0), drum(.8, 18, 16), 'end', R=turn)
    for r in (12.5, 7): c.tube([at(-29.4, r * np.sin(a) + 1, r * np.cos(a)) for a in np.linspace(0, 6.283, 19)], [.55], 'ring')
    # the handle stands up like a hat, and a tag with a number hangs from it
    sw = p['sway']; h = lambda t: at(3 * sw * t * t * 3, 16 + 40 * t, 0)
    c.tube([h(0), h(.3)], [5.4, 4], 'band'); c.tube([h(t) for t in (.1, .35, .6, .85, 1)], [3.4, 3.1, 3.4, 4.2, 3.8], 'stick'); c.blob(h(1.04), (5, 4, 5), 'band', R=T)
    k = h(.62); c.tube([k + (0, 0, 4), k + (4 + 3 * sw, -5, 7), k + (6 + 5 * sw, -9, 8)], [.7], 'tag'); g = k + (7 + 6 * sw, -15, 8); G = rot('z', 14 + 18 * sw)
    c.poly([g + G @ np.array(v, float) for v in ((-5, 6, 0), (5, 6, 0), (5, -7, 0), (-5, -7, 0))], 'tag', normal=(0, .3, 1)); c.dot(g + (0, 0, 2), 1, 4, INK, dx=-1); c.dot(g + (0, 0, 2), 1, 4, INK, dx=2)
    # the face sits on the side that the hero sees
    f = lambda x, y, z=0: at(x, y, np.sqrt(max(17.9 ** 2 - y * y, 0)) + z)
    kind = p['eyes']
    for x in (-9, 5):
        if kind != 'shut': c.blob(f(x, 5, -.6), (5.2, 5.6, 1.6), 'tag', R=T)
        eye(c, f(x - 1.4, 4.4, 2.2), 'shut' if kind == 'shut' else kind, 3, 5)
        up = 2.6 if kind == 'wide' else 0; s = 1 if x > 0 else -1; low = 3.4 if kind == 'fierce' else 0
        c.tube([f(x - 5, 12.4 + up - (low if s > 0 else 0), 1.6), f(x + 5, 12.4 + up - (low if s < 0 else 0), 1.6)], [1.7], 'stick')
    m = p['mouth']; c.blob(f(-2, -7.5, -.4), (7, 1.1 + 5 * m, 1.6), 'mouth', R=T)
    if m > .5: c.blob(f(-2, -9.6, .6), (4, 1.6, 1.2), 'fluff', R=T)
    if p['dust'] > 0:
        r = np.random.default_rng(5)
        for i in range(12): a = r.uniform(-1, 1); u = p['dust']; c.blob((-34 + a * 30 * u, 3 + 12 * u * r.uniform(0, 1), 14 * r.uniform(-1, 1)), 3.4 * (1.3 - u) + 1, 'dust')
    if p['sleep'] >= 0: sleepy(c, at(10, 24, 12), p['sleep'])
    img, twin = c.finish(MATS, front=-1, ember=GLOW); ax = axes(c, W, H, OX, OY); tip = at(-29, 0)
    return img, twin, dict(hilt=ax(at(-10, 0, 17)), tip=ax(tip), off=ax(h(1)))


def frames():
    F = {'idle': []}
    for i in range(6):                                            # it nods as if somebody had just bid
        t = i / 6; s, k = np.sin(2 * np.pi * t), np.cos(2 * np.pi * t); n = max(0, np.sin(4 * np.pi * t))
        F['idle'].append(pose(pos=(0, .8 * s, 0), nod=9 * n * (t < .5), sway=.25 * k, mouth=.25))
    idle = F['idle'][0]; go, back = sheet(idle, mix)
    a = pose(pos=(6, 1, 0), lean=20, eyes='fierce', sway=.5, mouth=.1); F['wind'] = go(a)
    b = pose(pos=(-9, -5, 0), lean=-40, eyes='fierce', sway=-.6, mouth=.8, footN=(-12, 0, 10)); F['slash'] = [b | dict(dust=.4), b | dict(dust=.9)] + back(b, dust=0)
    d = pose(pos=(5, -3, 0), lean=12, eyes='fierce', turn=-14, sway=.4); F['draw'] = go(d)
    e = pose(pos=(-14, 1, 0), lean=-8, eyes='fierce', mouth=.6, sway=.9, footN=(-18, 0, 10)); F['stab'] = [e, e | dict(sway=.4)] + back(e)
    # it calls an auction: once, twice
    g = pose(pos=(1, 3, 0), lean=9, eyes='wide', mouth=.9, sway=.3); F['gather'] = [mix(idle, g, t) | dict(eyes='wide') for t in (.4, .7, .9, 1)]
    v = pose(pos=(-4, 0, 0), lean=-14, eyes='wide', mouth=1.0, sway=-.4); F['cast'] = [v, v | dict(mouth=.5)] + back(v)
    r = pose(pos=(7, 19, 0), lean=34, eyes='fierce', mouth=1.0, sway=.8, footN=(0, 15, 10), footF=(9, 12, -8)); F['raise'] = [mix(idle, r, t) | dict(eyes='fierce') for t in (.25, .55, .85, 1)]
    x = pose(pos=(-13, -13, 0), lean=-72, eyes='shut', mouth=1.0, sway=-.9, footN=(-2, 0, 11), footF=(9, 0, -8)); F['final'] = [mix(r, x, .6), x | dict(dust=.5), x | dict(dust=1.1)] + back(x, dust=0)
    hurt = pose(pos=(9, 1, 0), lean=22, eyes='shut', mouth=.7, sway=1); F['hurt'] = [hurt, mix(hurt, idle, .5) | dict(eyes='shut')]
    z = pose(pos=(4, -20, 0), lean=9, eyes='shut', mouth=.1, sway=.6, footN=(-19, 0, 13), footF=(-13, 0, -10))
    F['down'] = [mix(hurt, z, .5) | dict(eyes='shut'), z | dict(dust=.7), z | dict(sleep=.1), z | dict(sleep=.5)]
    return F
