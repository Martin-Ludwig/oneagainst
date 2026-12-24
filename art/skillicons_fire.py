"""Icons of the Fire set."""
from skillparts import *

PAINT = {}


def icon(skill, stage=0):
    def reg(f): PAINT[skill, stage] = f; return f
    return reg


GLOVE = ramp('3a1322 6e2a2a a04a30 d0743c f0a052 ffd08a')
KNUCK = ramp('5a1a20 98382a d0602f f7923c ffc766 fff0b8')
STICK = ramp('1f0e12 3c1a18 64301f 8f4f2b bd7a3c e8b064')


def sticks(c, y=37, burnt=0):
    for x0, x1, s in ((7, 41, 1), (41, 7, 2)):
        c.put(line([(x0, y - 7), (x1, y + 6)], 6), STICK, 3, v=-burnt, tex=.12, seed=s)


@icon('fire_gloves', 0)
def f(c):
    c.bg(B_FIRE, 26, 12, 32, .75, seed=1)
    for x, y, h, l in ((11, 20, 13, -2), (19, 17, 16, 0), (27, 17, 15, 2), (35, 20, 12, 3)):
        with at(x, y): c.fire(tongue(9, h, l), E_FIRE[1:], 1.1, up=.15, halo='ff5a1f', hk=.4)
    with at(23, 29, 0, 1.12): fist(c, GLOVE, KNUCK)


@icon('fire_gloves', 1)
def f(c):
    c.bg(B_FIRE, 24, 20, 38, 1.1, rays=8, seed=2)
    with at(24, 50): c.fire(flames(60, 52, 7, 4), ramp('b0281a e8481c ff7a22 ffa52e ffcf4a'), 1.9, halo='ff5a1f', hk=.5)
    for s in (1, -1): # both forearms cross below, the fists stand above
        with at(24, 0, 0, sx=s):
            c.put(line([(-19, 52), (0, 37), (10, 23)], [15, 14, 12]), GLOVE, 6, v=.03 * s)
            with at(11.5, 16, 22, .70): fist(c, GLOVE, KNUCK, arm=False)
            with at(6.6, 29, 34): c.put(rect(-7.4, -2, 7.4, 2.6, 1.4), GOLD, 1.8)
    for x, y, h, l in ((4, 26, 17, 1), (44, 26, 17, -1), (13, 9, 9, -2), (35, 9, 9, 2), (24, 12, 13, 0), (24, 49, 13, 0)):
        with at(x, y): c.fire(tongue(9, h, l), E_FIRE[1:], 1.1, up=.12)
    c.motes(10, 'ffcf4a fff3a6', 5, (3, 3, 45, 16))


@icon('fire_sear')
def f(c):
    c.bg(B_FIRE, 20, 30, 30, .8, seed=3)
    c.put(blob((-4, 34), (10, 30), (26, 31), (52, 26), (52, 52), (-4, 52)), SKIN, 7, v=-.05)
    c.flat(line([(3, 41), (14, 38), (28, 40), (45, 36)], [.8, 2.6, 2.6, .8]), '8f1428', .4)
    for x, y in ((31, 40), (36, 39), (41, 37.6)): c.flat(line([(x - .8, y - 3), (x + 1, y + 2.4)], 1.1), '5a1020', .36)
    for p in ([(13, 32), (6, 25), (13, 18), (7, 9), (12, 2)], [(24, 28), (19, 21), (26, 14), (21, 6)]):
        s = line(p, [4.6, 4.4, 3.6, 1.2]); c.halo(s, 'ffffff', 3, .35); c.flat(s, 'efe6e2', .45)
    c.put(line([(46, 4), (34, 19)], 5), IRON, 2.6)
    c.fire(line([(35, 18), (17, 38)], 6.4, False), ramp('dc3a1a ff6a1f ffb52e fff3a6'), .95, out=INK, halo='ff5a1f', hr=6)
    c.motes(7, 'ffcf4a ff6a1f', 2, (8, 30, 30, 46), behind=False)


@icon('fire_kindling', 0)
def f(c):
    c.bg(B_FIRE, 24, 24, 24, .55, seed=4)
    sticks(c, 34)
    c.glow(24, 21, 14, 'ff8f24', .8)
    c.flat(star(24, 21, 10, 2, 4), 'ffcf4a'); c.flat(star(24, 21, 6, 1.8, 4, -45), 'ffcf4a'); c.flat(ell(24, 21, 2.6), 'ffffff')
    for x, y in ((15, 11), (34, 13), (31, 8), (13, 18)): c.px(x, y, 'ffee9a')


@icon('fire_kindling', 1)
def f(c):
    c.bg(B_FIRE, 24, 24, 30, .9, seed=5)
    sticks(c, 38)
    with at(24, 39): c.fire(flames(32, 37, 3, 2, 2), E_FIRE, 1.6, up=.16, halo='ff5a1f', hr=6)
    c.put(line([(9, 32.6), (19, 36)], 5), STICK, 2.4, v=.08, out=None); c.motes(6, 'ffcf4a fff3a6', 8, (6, 4, 42, 24))


@icon('fire_kindling', 2)
def f(c):
    c.bg(B_FIRE, 24, 28, 40, 1.35, rays=10, seed=6)
    with at(24, 50): c.fire(flames(58, 50, 7, 11), ramp('b0281a e8481c ff7a22 ffa52e'), 1.9, up=.1)
    sticks(c, 41, .12)
    with at(24, 46): c.fire(flames(34, 42, 5, 3), E_FIRE[2:], 1.8, up=.1, halo='ffb52e')
    c.motes(16, 'fff3a6 ffcf4a ffffff', 9, (3, 3, 45, 26), behind=False)


@icon('fire_flash')
def f(c):
    c.bg(B_FIRE, 24, 24, 34, .85, seed=7)
    R = 15; m = ring(24, 24, R, 4.2)
    for i in range(16):
        with at(24, 24, i * 22.5):
            with at(0, -R + .5): m |= tongue(6.4, 8.6 if i % 2 else 6, 2.4)
    c.fire(m, E_FIRE[1:], .8, halo='ff5a1f', hr=5, th=.45)
    c.glow(24, 24, 12, 'ffb52e', .9)
    rays(c, 24, 24, 2, 11, 8, 2.4, 'fff3a6'); c.flat(ell(24, 24, 3.8), 'ffffff')


@icon('fire_haze')
def f(c):
    c.bg(ramp('1a0d16 30121a 521a1c 802a1c b0481f dc702a f7a049'), 24, 24, 34, .9, seed=8)
    with at(24, 24): eye(c, 19, ramp('5a1410 a8300f ff6a1f ffb52e ffe48a'), lid=ramp('3a1518 6a2a20 9a4a2c c47440'))
    for x, s, a, b in ((8, 1, 3, 46), (24, -1, 2, 16), (24, 1, 33, 47), (40, -1, 3, 46)):
        p = [(x + s * 3 * math.sin((b - y) * .21), y) for y in np.linspace(b, a, 9)]
        w = line(p, [1, 3.8, 4.2, 3.6, 1]); c.fire(w, ramp('c9401a ff8f24 ffcf4a'), .85, halo='ff8f24', hr=3, hk=.3, out='3a1014')


@icon('fire_sunfall')
def f(c):
    c.bg(ramp('140f22 24142a 401a2c 6a2428 a03a22 d8601f ff9430'), 20, 30, 36, .85, seed=9)
    for a, b, w in (((46, 0), (22, 29), 20), ((34, -2), (14, 24), 9), ((50, 12), (27, 36), 9)):
        c.fire(line([a, b], [0, w * .5, w]), E_FIRE[:5], 1.7, halo='ff5a1f', hk=.3)
    for i in range(12):
        with at(18, 31, i * 30 + 10):
            with at(0, -10.6): c.fire(tongue(6, 6, 1.5), E_FIRE[1:5], 1)
    c.put(ell(18, 31, 11.4), ramp('d0401a ff7a22 ffa52e ffcf4a ffee9a ffffff'), 9, out='7a1e12', tex=.14, seed=4, v=.06)
    c.motes(8, 'ffcf4a ff8f24', 3)


@icon('fire_ash')
def f(c):
    c.bg(B_FIRE, 24, 40, 34, .85, seed=10)
    G = ramp('1b1820 322d36 504a52 757077 9d989a c9c3bd')
    c.put(blob((24, 2), (33, 6), (37, 16), (36, 22), (42, 32), (45, 46), (24, 43), (3, 46), (6, 32), (12, 22), (11, 16), (15, 6)), G, 8, tex=.08)
    for p in ([(12, 25), (11, 34), (9, 44)], [(36, 25), (37, 34), (39, 44)], [(19, 31), (18, 38), (17, 44)], [(29, 31), (30, 38), (31, 44)]): c.flat(line(p, [.8, 1.6, 2]), G[1], .4)
    c.put(blob((24, 7), (31, 11), (32, 20), (24, 28), (16, 20), (17, 11)), G, 2, v=.1)
    c.flat(blob((24, 9.6), (29.4, 13), (29.6, 20), (24, 26), (18.4, 20), (18.6, 13)), '0d0910')
    for x in (21, 26): c.flat(rect(x, 16.6, x + 2, 18.6), 'ffb52e')
    hem = line([(2, 45), (8, 43.4), (16, 45), (24, 42.6), (32, 45), (40, 43.4), (46, 45)], 3.4)
    c.fire(hem, ramp('ff5a1f ffb52e fff3a6'), .8, halo='ff6a1f', hr=8, hk=.7)
    c.motes(10, 'ffb52e ff6a1f', 7, (4, 24, 44, 42), big=0, behind=False)
