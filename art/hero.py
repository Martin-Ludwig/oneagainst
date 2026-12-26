"""The hero: tall and slim, a round cloud of hair with a white streak, a red scarf, a pistol and a dagger."""
import numpy as np
import champion, rig
from rig import OX, OY, SIZE, W, H, R, V, mix, pose
from raster import hexc, rot, slab

BUILD = dict(leg=10.4, thigh=3.7, shin=3.2, hip=2.9, foot=1.2, torso=15, waist=(4.2, 4.2), chest=(5.4, 6.2), sho=7.0, sho_y=12.6, arm=8.6, upper=3.0, fore=2.6, fist=3.0, stance=1.05, lean=-3, head_x=1.0, head_y=9.4)
MATS = {
    'skin': (R('241018', '42201f', '663427', '8a4e32', 'bc7a4c'), .3, .26), 'hair': (R('100a18', '1e1622', '30242e', '48363e', '685056'), .1, .0), 'flash': (R('b0a4b4', 'e4dce0', 'ffffff'), .1, .2),
    'coat': (R('182454', '24488c', '3478c8', '58a4ec', 'a8dcff'), .15, .04), 'shirt': (R('78686c', 'b4a49c', 'e8dcc4', 'fffaec'), .1, .1), 'pants': (R('1c1a30', '302e4c', '484868', '686a88', '9498b0'), .1),
    'gun': (R('20243c', '3c4460', '64708c', '98a8bc', 'dce8f0'), .5, .04), 'lamp': (R('d05020', 'ff9838', 'ffd878', 'fff8d8'), 'glow'),
}


def pistol(s, hand, deg):
    """Short and heavy: a slanted grip, a thick barrel above the hand, and a light that shows it is loaded."""
    c, B = s.c, rot('z', deg); q = lambda *v: hand + B @ V(*v)
    c.tube([q(-3.4, -5.2, 0), q(-.6, 1.4, 0)], [2.0, 2.2], 'grip')
    c.hull(q(4.2, 4.6, 0), slab(8.2, 2.7, 2.5, 1.2), 'gun', R=B)
    c.hull(q(12.6, 4.6, 0), slab(1.7, 3.6, 3.2, 1.2), 'trim', R=B)
    c.blob(q(1.4, 4.8, 2.4), (3.2, 1.5, 1.2), 'lamp', R=B)
    return q(15, 4.6, 0)


def dagger(s, hand, deg):
    c, B = s.c, rot('z', deg); q = lambda x, y, z=0: hand + B @ V(x, y, z)
    c.tube([q(-4.4, 0), q(2.4, 0)], [1.5, 1.4], 'grip'); c.blob(q(-5, 0), 1.7, 'trim'); c.tube([q(3, 4.2), q(3, -4.2)], [1.4], 'trim')
    prof = [(3.6, 2.4), (14, 2.8), (22, 0)]
    for side, n in ((1, (.35, .75, .5)), (-1, (.1, .1, .9))):
        c.new()
        for (x0, r0), (x1, r1) in zip(prof, prof[1:]): c.poly([q(x0, 0, .5), q(x1, 0, .5), q(x1, side * r1), q(x0, side * r0)], 'steel', normal=V(*n), new=False)
    return q(4, 0), q(22, 0)


def dress(s):
    c, p = s.c, s.p
    s.tails(((31, -3, 2, 0, [2.6, 3.4, 4.0, 4.0, 3.2, 1.4]), (21, -14, -3, 1.7, [2.4, 3.0, 3.4, 2.8, 1.2])), s.at((-4.2, 13.6, 2.4)))
    s.legs('pants', 'boot', 'trim', high=.36)
    s.skirt('coat', 'coat', length=8, wide=6.6, tail=3)
    s.trunk('coat', belt='grip', buckle='trim')
    c.new()                                                                              # the shirt between the open sides of the coat
    for y0, y1, w in ((4, 8, 2.0), (8, 12.6, 2.9)): c.poly([s.at(v) for v in ((5.6, y0, w + .6), (6.9, y1, w + 1), (6.9, y1, -w), (5.6, y0, -w + .4))], 'shirt', normal=(.5, .4, .6), new=False)
    left = s.arm(-1, 'coat', 'skin', 'skin', None, roll=.5, wrap=.6); right = s.arm(1, 'coat', 'skin', 'skin', None, roll=.5, wrap=.6)
    s.off = pistol(s, left, p['aim']); s.hilt = s.tip = right
    if not p.get('sheathed'): s.hilt, s.tip = dagger(s, right, p['blade'][1])
    c.blob(s.neck + s.T @ V(.2, -.4, 0), (6.8, 3.0, 7.2), 'scarf', R=s.T); c.blob(s.neck + s.T @ V(1.0, 1.8, 0), (5.8, 2.2, 6.0), 'scarf', R=s.T, new=False)
    h = s.skull(); Hd = s.Hd; w = np.sin(p['wind'] * 2 * np.pi) * .4
    c.blob(h((1.6, .2, 0)), (7.6, 7.4, 7.4), 'skin', R=Hd); c.blob(h((3.4, -3.6, 0)), (5.6, 4.0, 5.8), 'skin', R=Hd, new=False)
    c.blob(h((9.4, -1.6, .6)), (1.6, 1.7, 1.9), 'skin', R=Hd, new=False)
    c.tube([h((4.6, -7.0, 3.6)), h((8.2, -6.6, 1.4)), h((8.0, -6.8, -1.6))], [1.5, 1.7, 1.2], 'hair')                 # a short beard on the chin
    o = V(-4.6 - w, 7.2, 0); c.blob(h(o), (12.6, 12.0, 12.2), 'hair', R=Hd)                                           # one round cloud, all of it small curls
    for i in range(80):
        y = 1 - 2 * (i + .5) / 80; a = i * 2.399963; n = V(np.sqrt(1 - y * y) * np.cos(a), y, np.sqrt(1 - y * y) * np.sin(a))
        if n[0] < .5 or y > .1: c.blob(h(o + n * (11.8, 11.4, 11.4)), 3.0, 'hair', new=False)
    c.tube([h(o + V(*v)) for v in ((11.4, 6.0, 7.0), (7.0, 10.0, 8.2), (3.0, 8.6, 11.2), (-1.4, 12.0, 8.6), (-6.4, 10.4, 8.6))], [1.6, 2.0, 1.8, 1.6, .5], 'flash')
    c.blob(h((-1.4, -2.2, 7.0)), (1.8, 2.4, 1.4), 'skin', R=Hd); c.blob(h((-1.4, -5.4, 7.8)), 1.3, 'trim')
    s.face(h((6.6, .2, 4.6)), h((9.2, .2, -2.8)), hexc('2c1420'), hexc('1c1018'))


def draw(p): return rig.render(p, BUILD, MATS, dress)


# Where the pistol points while the dagger does the work, from the first picture of a move to its last.
AIMS = {'wind': (-10, 30), 'slash': (-60, -70), 'draw': (-10, 10), 'stab': (-120, -80), 'raise': (6, -16), 'final': (-60, -30), 'gather': (-10, 40), 'cast': (4, 0), 'kick': (-40, -40), 'hurt': (30, 0), 'down': (-60, -80)}


def frames():
    """The moves of the training with a pistol in the other hand, and two for the pistol alone."""
    F = champion.frames(); out = {}
    idle = pose(footR=(-7.5, 0, 4.5), footL=(7, 0, -4), handR=(-5, 18.5, 11), blade=(0, -32, 0), handL=(15, 28, -6), aim=10, elbowR=(-1, .1, .4))
    out['idle'] = [idle | dict(wind=i / 6, bob=.7 * np.sin(i / 3 * np.pi)) for i in range(6)]
    for name, fs in F.items():
        if name == 'idle': continue
        a, b = AIMS[name]; out[name] = [f | dict(aim=a + (b - a) * i / max(len(fs) - 1, 1)) for i, f in enumerate(fs)]
    for name, hand in (('raise', (12, 27, -8)), ('final', (-5, 25, -10))):                                             # one hand is enough for a dagger
        for i, f in enumerate(out[name]): f['handL'] = tuple(np.array(idle['handL']) + (np.array(hand) - idle['handL']) * min(1, (i + 1) / 2))
    low = pose(pelvis=(-2, 18, 0), lean=-2, twist=-24, handL=(17, 32, -4), aim=14, handR=(-9, 24, 10), blade=(0, -150, 0), footR=(-10, 0, 4.5), footL=(9, 0, -4), eyes='fierce', elbowL=(0, -1, -.4))
    out['aim'] = [mix(idle, low, t) | dict(wind=.1 + t * .8) for t in (.35, .65, .85, 1)]
    shot = low | dict(pelvis=(-3, 18, 0), handL=(20, 33, -3), aim=4, flare=.5, wind=.3)
    out['shoot'] = [shot, shot | dict(handL=(16, 37, -3), aim=30, lean=-7, wind=.5), mix(shot, idle, .5) | dict(wind=.7)]
    out['rest'] = [pose(lean=0, pelvis=(0, 19.8, 0), handR=(-2, 18.5, 11), handL=(9, 22, -8), aim=-58, sheathed=True, footR=(-4, 0, 4.5), footL=(4, 0, -4), wind=i / 6, bob=.5 * np.sin(i / 3 * np.pi)) for i in range(6)]
    return out
