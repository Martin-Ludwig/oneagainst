"""Another: the other champion of the ship. The same training, the same coat, the same blade, and always a mask.

All poses are those of the hero, so every skill the player wears can be fought back with the same movement. The face
stays hidden, and so does everything that would tell who is behind the mask.
"""
import numpy as np
import hero
from hero import OX, OY, W, H, mix, pose
from raster import hexc, rot

R = lambda *c: [hexc(x) for x in c]
MATS = hero.MATS | {
    'scarf': (R('08262e', '0f4650', '1c7478', '3cb0a4', '9cecd0'), .2),               # hood and its ends
    'inner': (R('04101a', '081c28', '0e2c38', '164450'), .1),
    'coat':  (R('1c1830', '342e4c', '54506e', '848298', 'c8c8d4'), .2),               # the hero's coat without its blue
    'trim':  (R('30384c', '5c6c80', '94a8b4', 'd0e0e4', 'ffffff'), .5),
    'mask':  (R('6c5c74', 'a898a0', 'e0d2c8', 'fbf4e4', 'ffffff'), .3, .26),
    'skin':  (R('1c1424', '32263a', '4c3c50', '6c586c'), .1),                          # gloves on both hands
}
SIZE = (W, H, W - OX, OY)


def tails(c, p, s0):
    """Two narrow ends of the hood, calmer than the scarf of the hero."""
    w = p['wind']
    for ln, dr, zz, ph in ((24, -9, 2.5, .6), (20, -16, -3, 2.1)):
        pts = []
        for t in np.linspace(0, 1, 12):
            wave = np.sin(ph + w * 2 * np.pi - t * 4.2) * 2.0 * t
            pts.append(s0 + np.array([-ln * t, dr * t ** 1.4 + wave, zz * t]))
        c.tube(pts, [2.2, 2.0, 1.8, 1.7, 1.6, .7], 'scarf')


def wrap(c, neck, T):
    """The hood lies on the shoulders like a short cape."""
    at = lambda v: neck + T @ np.array(v, float)
    c.blob(at((-.4, -1.6, 0)), (6.8, 3.2, 8.4), 'scarf', R=T)
    c.blob(at((.2, 1.2, 0)), (5.6, 2.6, 6.0), 'scarf', R=T)


def head(c, p, neck):
    Hd = rot('z', -p['lean'] * .35 - p['nod']) @ rot('y', -24)      # a little towards the viewer, so that the mask shows
    hc = neck + np.array([p['head'][0] + 1.0, 9.6 + p['head'][1], 0])
    h = lambda v: hc + Hd @ np.array(v, float)
    c.blob(h((-2.6, .4, 0)), (8.4, 9.4, 9.2), 'scarf', R=Hd)
    c.tube([h((-1, 7.0, 0)), h((-6.5, 9.0, 0)), h((-13, 6.0, 0))], [4.6, 3.6, .9], 'scarf', new=False)   # the point of the hood
    c.blob(h((2.6, -.4, 0)), (6.0, 8.0, 7.9), 'inner', R=Hd)
    c.tube([h((4.0, 8.3 * np.cos(a) - .2, 8.3 * np.sin(a))) for a in np.linspace(-2.5, 2.5, 15)], [1.5], 'scarf')   # its seam
    c.blob(h((4.6, -.9, 0)), (5.6, 7.2, 6.8), 'mask', R=Hd)
    ink, line, light = hexc('1a1026'), hexc('3cb0a4'), hexc('9cecd0')
    e1, e2 = h((9.2, -.6, 3.3)), h((9.4, -.6, -3.1))
    if p['eyes'] == 'shut':
        for e in (e1, e2): c.dot(e, 3, 1, ink, dy=1)
    else:
        for e in (e1, e2): c.dot(e, 2, 4 if p['eyes'] == 'open' else 3, ink)
        if p['eyes'] == 'fierce':
            for e in (e1, e2): c.dot(e, 1, 1, light)
    m = h((10.2, -.6, 0))                                    # one line through the mask, over the brow and the chin
    c.dot(m, 1, 3, line, dy=-5); c.dot(m, 1, 3, line, dy=5)


def draw(p):
    return hero.draw(p, MATS, tails, wrap, head, left=True)


def frames():
    """What the hero does, and what only Another does."""
    F = hero.frames(); idle = F['idle'][0]
    F['wait'] = [pose(pelvis=(0, 19.8, 0), lean=0, handR=(2, 18.5, 10), blade=(0, -34, 0), handL=(-1, 17, -8), footR=(-3.4, 0, 4.5), footL=(3.4, 0, -4), wind=i / 6, bob=.5 * np.sin(i / 3 * np.pi)) for i in range(6)]
    low = pose(pelvis=(-1, 19.4, 0), lean=2, handR=(1, 19, 10), blade=(0, -40, 0), handL=(4, 20, -9), nod=12, eyes='shut', footR=(-5, 0, 4.5), footL=(5, 0, -4), wind=.4)
    F['lower'] = [mix(idle, low, t) for t in (.35, .7)] + [low, low | dict(wind=.7)]
    leap = pose(pelvis=(-4, 30, 0), lean=-24, twist=-14, handR=(-12, 38, 12), blade=(0, 150, 0), handL=(13, 40, -9), footR=(-3, 11, 5), footL=(11, 17, -4), toeR=-30, toeL=20,
                flare=1.5, wind=.2, eyes='open', nod=-8)
    F['leap'] = [mix(idle, pose(pelvis=(-3, 12, 0), lean=18, footR=(-8, 0, 5), footL=(6, 0, -4), handR=(-6, 16, 10), blade=(0, -160, 0), flare=.8), .9), leap, leap | dict(wind=.6)]
    F['carry'] = [pose(pelvis=(-1, 19.2, 0), lean=-7, handR=(14, 25, 9), handL=(15, 25, -7), footR=(-6, 0, 4.5), footL=(7, 0, -4), wind=.3, nod=8) | dict(unarmed=True)]
    return F
