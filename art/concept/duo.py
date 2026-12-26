"""Two heroes instead of one, on the rig of champions.py: a gunman with a cloud of hair and a tinkerer with a machine for an arm.

python3 art/concept/duo.py <out.png> [scale] shows both in all their poses.
"""
from champions import *
from hero import pose

GUN, WORK = 'gun', 'work'
SKIN_M = (R('30141c', '56282c', '84463a', 'b06c4c', 'dc9c70'), .35, .2)
SKIN_W = (R('6c3638', 'a86048', 'd89468', 'f2c090', 'ffe4bc'), .2, .14)
IRON = (R('2c3048', '505a78', '8490a8', 'bcc8d4', 'f4fafc'), .7)
BUILDS = {
    GUN: dict(leg=11, thigh=3.7, shin=3.1, hip=3.0, foot=1.25, torso=16.4, waist=(4.4, 4.4), chest=(5.6, 6.2), sho=7.0, sho_y=13.6, arm=8.6, upper=3.1, fore=2.5, fist=2.6, stance=1.05, lean=-3, head_x=1.0, head_y=9.0),
    WORK: dict(leg=8.0, thigh=4.7, shin=3.9, hip=3.9, foot=1.35, torso=14.6, waist=(5.4, 5.4), chest=(5.8, 6.2), sho=7.4, sho_y=12.2, arm=8.4, upper=3.3, fore=2.7, fist=2.7, stance=1.15, lean=3, head_x=1.6, head_y=8.2),
}
MATS = {
    GUN: {'skin': SKIN_M, 'hair': (R('140c1c', '2a1828', '482a38', '6c4448', '9c6c5c'), .2), 'flash': (R('a89cac', 'd8d0d4', 'f4f0ec', 'ffffff'), .3, .1),
          'coat': (R('1a2454', '28458c', '3a74c4', '62a8e4', 'b4e0f8'), .2), 'shirt': (R('6c5c60', 'a89890', 'dccfb8', 'f8f0dc', 'ffffff'), .1), 'pants': (R('4c4050', '7c7078', 'b4a698', 'dcd0b8', 'f8f0dc'), .1), 'iron': IRON, 'lamp': (R('a82c18', 'f06430', 'ffa858', 'fff0c0'), .6, .2)},
    WORK: {'skin': SKIN_W, 'hair': (R('1a1030', '342048', '50305f', '7c4c80', 'bc88b0'), .5), 'shirt': (R('6c5c60', 'a89890', 'dccfb8', 'f8f0dc', 'ffffff'), .1), 'pants': (R('5c3010', '94581c', 'd08c2c', 'f0bc4c', 'fce89c'), .15),
           'iron': IRON, 'teal': (R('0f4650', '1c7478', '3cb0a4', '9cecd0'), .3), 'dark': (R('141424', '24283c', '3c445c', '64708c'), .4), 'lamp': (R('1c8c90', '3cd0c0', '9cf8e0', 'f4fffc'), 'glow'), 'glass': (R('0f4650', '1c8c90', '5cd8cc', 'e4fff8'), .8, .1),
           'link': (R('54586c', '9ca4b4', 'dce4ec', 'ffffff'), .6, .1)},
}


def direction(deg): return rot('z', deg)


def pistol(s, hand, deg):
    B = direction(deg); q = lambda *v: hand + B @ V(*v); c = s.c
    c.tube([q(-2.6, -3.0, 0), q(-.2, 1.6, 0)], [2.0, 1.8], 'grip'); c.tube([q(-2.4, 4.0, 0), q(8.5, 4.0, 0)], [2.7, 2.3], 'iron')
    c.tube([q(8.4, 4.0, 0), q(11.0, 4.0, 0)], [2.7, 3.3], 'trim'); c.blob(q(1.6, 4.2, 1.4), (2.6, 2.6, 2.0), 'lamp', R=B)
    return q(13, 4.0, 0)


def dagger(s, hand, deg, back=False):
    B = direction(deg); q = lambda x, y, z=0: hand + B @ V(x, y, z); c = s.c
    c.tube([q(-3, 0), q(2, 0)], [1.1], 'grip'); c.tube([q(2.4, 2.8), q(2.4, -2.8)], [1.0], 'trim')
    for side, n in ((1, (.35, .75, .5)), (-1, (.1, .1, .9))):
        c.new()
        for (x0, r0), (x1, r1) in (((3, 1.7), (11, 2.1)), ((11, 2.1), (17, 0))): c.poly([q(x0, 0, .5), q(x1, 0, .5), q(x1, side * r1), q(x0, side * r0)], 'steel', normal=V(*n), new=False)


def chain(c, pts, size=1.35):
    """Links along a line, one flat, the next on edge."""
    pts = [V(*p) for p in pts]; L = np.cumsum([0] + [np.linalg.norm(b - a) for a, b in zip(pts, pts[1:])])
    for i, x in enumerate(np.arange(0, L[-1], 2.6)):
        at = V(*[np.interp(x, L, [q[k] for q in pts]) for k in range(3)]); c.blob(at, size if i % 2 else size * .66, 'link' if i % 2 else 'dark')


def gunman(s):
    c, p = s.c, s.p
    s.tails(((30, -4, 2, 0, [2.0, 2.8, 3.4, 3.2, 2.4, 1.0]), (21, -14, -3, 1.7, [2.0, 2.6, 3.0, 2.4, 1.0])), s.at((-4.4, 15, 2.4)))
    s.legs('pants', 'boot', 'grip', high=.42)
    s.skirt('coat', 'trim', length=10, wide=6.8, inner='pants', tail=3)
    s.trunk('coat'); c.poly([s.at(v) for v in ((5.2, 4.2, 2.6), (7.0, 12.8, 3.6), (7.0, 12.8, -2.2), (5.2, 4.2, -1.6))], 'shirt', normal=(.5, .3, .6))
    c.tube([s.pel + V(-3, 1, 5.4), s.pel + V(-5.4, -7.5, 6.4)], [1.7, 1.1], 'grip')                                     # sheath
    if p.get('sheathed'): c.tube([s.pel + V(-3, 1, 5.4), s.pel + V(-1.8, 4.6, 5.2)], [1.2], 'trim')
    left = s.arm(-1, 'coat', 'skin', 'skin', 'trim', roll=.3, wrap=.4); right = s.arm(1, 'coat', 'skin', 'skin', 'trim', roll=.3, wrap=.4)
    s.muzzle = pistol(s, right, p.get('aim', 0))
    if not p.get('sheathed'): dagger(s, left, p.get('knife', 60))
    c.blob(s.neck + s.T @ V(.2, .2, 0), (6.4, 2.7, 6.6), 'scarf', R=s.T); c.blob(s.neck + s.T @ V(.8, 2.2, 0), (5.2, 2.0, 5.4), 'scarf', R=s.T)
    h = s.skull(); Hd = s.Hd
    c.blob(h((1.0, .6, 0)), (7.0, 7.2, 6.8), 'skin', R=Hd); c.blob(h((2.8, -3.6, 0)), (5.2, 3.8, 5.2), 'skin', R=Hd, new=False)
    c.blob(h((8.2, -1.2, .4)), (1.6, 1.5, 1.8), 'skin', R=Hd)
    s.lock(h, ((-1.0, -3.0, 6.0), (2.6, -6.6, 5.0), (6.6, -6.6, 2.0)), [1.0, 1.5, 1.6])                                   # beard along the jaw
    w = np.sin(p['wind'] * 2 * np.pi) * .5
    for i, (x, y, z, r) in enumerate([(-3.4, 5.6, 0, 11.0), (3.2, 10.2, 1.0, 5.8), (-3, 13.0, 1, 6.6), (-10, 11.0, 1, 6.8), (-14.6, 5.0, 1, 6.4), (-12.6, -2.4, 1.6, 6.0), (-7.0, -.6, 4.4, 5.8), (4.0, 8.2, -4, 5.0)]):
        c.blob(h((x - w * (y > 8), y, z)), r, 'hair', new=i in (0, 1, 3, 5, 6))
    s.lock(h, ((6.4, 8.6, 5.6), (1.6, 12.8, 7.4), (-3.0, 9.6, 10.4), (-8.0, 12.4, 8.8), (-11.6, 7.0, 9.4), (-18.0, 8.0, 6.0)), [1.2, 1.8, 1.7, 1.7, 1.4, .5], 'flash')
    c.blob(h((-1.6, -2.4, 6.0)), (1.5, 2.0, 1.1), 'skin', R=Hd); c.blob(h((-1.6, -5.0, 6.6)), 1.0, 'trim')
    s.eyes(h((7.0, .8, 3.6)), h((8.0, .8, -2.4)), hexc('2a1828'), tall=4)


def shield(s, at, turn=0, back=False):
    """A round one, made of a hatch of the ship: iron, a brass rim, rivets and a window."""
    c = s.c; B = s.T @ rot('y', turn)
    c.blob(at, (2.4, 12.0, 12.0), 'trim', R=B); f = B @ V(1.0 if not back else -1.0, 0, 0)
    c.blob(at + f, (2.6, 10.2, 10.2), 'iron', R=B); c.blob(at + f * 2.6, (1.6, 4.6, 4.6), 'trim', R=B); c.blob(at + f * 3.2, (1.6, 3.2, 3.2), 'glass', R=B)
    for a in np.arange(6) * np.pi / 3 + .3: c.blob(at + f * 2.5 + B @ V(0, 7.6 * np.sin(a), 7.6 * np.cos(a)), .9, 'trim')


def machine_arm(s):
    """Larger than the rest of her: shoulder drum, piston, a forearm that opens at the front."""
    c, p = s.c, s.p; sh = s.sh[1]; el, hand = ik(sh, s.hands[1], 9.4, 9.6, p['elbowR']); s.hands[1] = hand
    d = (hand - el) / np.linalg.norm(hand - el)
    c.blob(sh + s.Tw @ V(0, .8, 1.4), (5.8, 5.6, 4.6), 'iron', R=s.Tw); c.blob(sh + s.Tw @ V(0, .8, 5.0), (2.6, 2.6, 1.8), 'trim', R=s.Tw)
    c.tube([sh, el], [3.0], 'dark'); c.tube([sh + V(-1.6, 0, 2.4), el + V(-1.6, 0, 2.0)], [1.1], 'trim')
    c.blob(el, 3.9, 'trim')
    c.tube([el + d * 2.0, el + d * 9.4], [4.4, 6.4], 'iron'); c.tube([el + d * 9.2, el + d * 10.0], [6.7], 'teal')
    if p.get('open'):                                               # the hand folds away, a barrel or an eye comes out
        c.tube([el + d * 10, el + d * 15.5], [4.2], 'dark'); c.tube([el + d * 15, el + d * 16.6], [4.8], 'trim'); c.blob(el + d * 18.4, 4.0, 'lamp')
        s.muzzle = el + d * 22
    else:
        c.blob(el + d * 11.4, 4.6, 'dark'); up = np.cross(d, V(0, 0, 1))
        for z in (-2.4, 0, 2.4): c.tube([el + d * 12.5 + V(0, 0, z * 1.2), el + d * 16.6 + V(0, 0, z * 1.2) + up * 1.2, el + d * 17.2 + V(0, 0, z * 1.2) + up * 4.0], [2.0, 1.9, 1.5], 'iron')
        s.muzzle = el + d * 15
    s.el, s.fore = el, d


def cape(s):
    """Her red cloth: a short cape that falls from the shoulders and swings."""
    c, p = s.c, s.p; w = p['wind'] * 2 * np.pi; fl = p['flare']; top = s.at((-3.4, 13.6, 0))
    for i, z in enumerate(np.linspace(-8.4, 8.0, 7)):
        pts = [top + V(-(21 + 4 * fl) * t - 1.3 * np.sin(w - 4 * t + z * .3) * t, -(15 - 4 * fl) * t ** 1.5 + 1.8 * np.sin(w - 5 * t) * t - .5 * abs(z) * (1 - t), z * (.62 + .45 * t)) for t in np.linspace(0, 1, 9)]
        c.tube(pts, [3.0, 2.9, 2.8, 2.4], 'scarf', new=i % 2 == 0)


def tinkerer(s):
    c, p = s.c, s.p; worn = p.get('worn')
    cape(s)
    if worn: shield(s, s.at((-7.6, 8.6, .5)), 8, back=True)
    s.legs('pants', 'boot', None, high=.5)
    s.trunk('shirt', belt='grip', buckle='trim')
    for y in (4.0, 6.4, 8.6): c.blob(s.at((.7, y, 0)), (s.b['chest'][0] + .1, 1.8, 4.6), 'pants', R=s.Tw, new=y == 4.0)      # bib of the overalls
    for z in (3.4, -3.4): c.tube([s.at((5.4, 9, z)), s.at((4.6, 13, z * 1.1)), s.at((-1, 14.6, z * 1.2))], [1.1], 'pants')
    for x, z in ((-1, 6.0), (3.0, 5.4)): c.hull(s.at((x, .4, z)), [(V(*n), d) for n, d in (((1, 0, 0), 1.7), ((-1, 0, 0), 1.7), ((0, 1, 0), 2.2), ((0, -1, 0), 2.2), ((0, 0, 1), 1.3), ((0, 0, -1), 1.3))], 'grip', R=s.Tw)
    left = s.arm(-1, 'shirt', 'skin', 'grip', None, roll=.1, wrap=.16)
    if not worn: shield(s, left + s.T @ V(2.4, 0, 1.0), -14)
    if p.get('tool'):
        q = left + V(1, 1, 1); c.tube([q + V(-1, -2, 0), q + V(3, 6, 0)], [1.0], 'steel')
        for z in (-1, 1): c.tube([q + V(3, 6, 0), q + V(3.4 + 1.6 * z, 8.4 - .8 * z, 0)], [1.3], 'steel')
    if worn:                                                         # across the chest and over the shoulder
        for k in (0, 2.6): chain(c, [s.at((8.2 * np.cos(a) + .8, 8.6 - k - 7.4 * np.sin(a + .5), 9.4 * np.sin(a) - 1)) for a in np.linspace(-1.5, 1.7, 30)], 1.7)
    machine_arm(s)
    if not worn and not p.get('whip'):                               # wound round the forearm, one end swings
        d, el = s.fore, s.el; side = np.cross(d, V(0, 0, 1))
        chain(c, [el + d * (3.2 + 1.5 * a / np.pi) + 6.3 * (side * np.cos(a) + V(0, 0, 1) * np.sin(a)) for a in np.linspace(.2, 3.8 * np.pi, 60)], 1.5)
        e = el + d * 4 + V(0, -5, 3); sw = np.sin(p['wind'] * 2 * np.pi)
        chain(c, [e, e + V(-1 + sw * .5, -5, 3), e + V(-2.4 + sw * 1.6, -10, 3)]); c.blob(e + V(-2.6 + sw * 1.8, -12, 3), 2.0, 'trim')
    if p.get('whip'):
        a = s.muzzle; pts = [a + V(38 * t, 7 * np.sin(t * 7) * (1 - t) + 3 * t, 0) for t in np.linspace(0, 1, 30)]; chain(c, pts, 1.6); c.tube([pts[-1], pts[-1] + V(4, 3, 0), pts[-1] + V(7, 0, 0), pts[-1] + V(5, -3, 0)], [1.5, 1.4, .6], 'steel')
    c.blob(s.neck + s.T @ V(-.4, -1.2, 0), (6.4, 2.5, 7.6), 'scarf', R=s.T); c.blob(s.neck + s.T @ V(.5, .8, 0), (5.2, 1.8, 5.6), 'scarf', R=s.T); c.blob(s.neck + s.T @ V(5.2, -1.6, 2.4), 1.7, 'trim')
    h = s.skull(); Hd = s.Hd
    c.blob(h((.6, .2, 0)), (7.4, 7.2, 7.2), 'skin', R=Hd); c.blob(h((2.4, -3.0, 0)), (5.0, 3.8, 5.0), 'skin', R=Hd, new=False); c.blob(h((8.0, -1.4, .4)), (1.2, 1.1, 1.2), 'skin', R=Hd)
    c.blob(h((-2.2, 3.4, 0)), (7.6, 6.8, 8.0), 'hair', R=Hd); c.blob(h((-4.6, -1.6, 0)), (4.6, 6.4, 7.0), 'hair', R=Hd, new=False)
    s.lock(h, ((3.0, 6.6, 6.0), (4.4, 1.0, 7.0), (2.6, -5.8, 6.8)), [2.0, 2.4, .6])                                       # one long strand in front of the ear
    c.blob(h((-11.0, 7.6, 0)), (6.2, 6.0, 6.0), 'hair', R=Hd); c.tube([h((-5.0, 5.0, 6)), h((-15.0, 11.6, 5))], [.9], 'steel'); c.tube([h((-15.0, 11.6, 5)), h((-20.5, 15.4, 5))], [1.5, 1.9], 'trim')   # bun with a screwdriver
    for z in (3.2, -3.0): c.blob(h((7.0, 6.8, z)), (1.8, 2.5, 2.8), 'dark', R=Hd); c.blob(h((8.4, 7.0, z)), (1.4, 1.8, 2.0), 'glass', R=Hd)
    s.eyes(h((7.4, .4, 3.8)), h((8.2, .4, -2.6)), hexc('3a2050'), tall=4)


def frames(kind):
    if kind == GUN:
        idle = pose(handR=(8, 25, 9), handL=(10, 30, -7), aim=-24, knife=38, footR=(-7, 0, 4.5), footL=(7, 0, -4))
        return dict(
            idle=[idle | dict(wind=i / 6, bob=.7 * np.sin(i / 3 * np.pi)) for i in range(6)],
            shoot=[pose(pelvis=(1, 18.5, 0), lean=4, twist=20, handR=(17, 34, 6), handL=(-3, 28, -9), aim=2, knife=200, footR=(-10, 0, 4.5), footL=(10, 0, -4), eyes='fierce', wind=.4, elbowR=(0, -1, .3), flare=.4)],
            stab=[pose(pelvis=(8, 15, 0), lean=24, twist=-36, handL=(24, 27, -3), handR=(-9, 24, 9), aim=200, knife=2, footR=(-15, 0, 4), footL=(15, 0, -4), toeR=-35, eyes='fierce', flare=1.1, wind=.6)],
            rest=[pose(lean=0, pelvis=(0, 19.8, 0), handR=(3, 18.5, 10), handL=(5, 21, -9), aim=-72, sheathed=True, footR=(-4, 0, 4.5), footL=(4, 0, -4), wind=.15)])
    idle = pose(handR=(4, 21, 11), handL=(14, 28, -5), footR=(-7, 0, 4.5), footL=(7, 0, -4), elbowR=(-1, -.3, .5))
    return dict(
        idle=[idle | dict(wind=i / 6, bob=.6 * np.sin(i / 3 * np.pi)) for i in range(6)],
        shoot=[pose(pelvis=(-1, 18, 0), lean=0, twist=24, handR=(27, 30, 8), handL=(4, 26, -9), open=True, footR=(-10, 0, 4.5), footL=(9, 0, -4), eyes='fierce', wind=.4, elbowR=(0, -1, .3))],
        scan=[pose(handR=(25, 27, 9), handL=(2, 23, -9), open=True, wind=.7, elbowR=(-.2, -1, .3), nod=4)],
        block=[pose(pelvis=(-1, 15.5, 0), lean=12, twist=-20, handL=(16, 30, 0), handR=(-4, 20, 11), footR=(-11, 0, 4.5), footL=(9, 0, -4), eyes='fierce', wind=.5)],
        whip=[pose(pelvis=(4, 17, 0), lean=14, twist=30, handR=(26, 28, 8), handL=(-4, 26, -8), whip=True, footR=(-12, 0, 4.5), footL=(12, 0, -4), eyes='fierce', wind=.3, elbowR=(0, -1, .4))],
        rest=[pose(lean=0, pelvis=(0, 19.6, 0), handR=(-3, 18.5, 11), handL=(13, 28, -4), worn=True, tool=True, nod=10, footR=(-4.5, 0, 4.5), footL=(4.5, 0, -4), wind=.15)])


def draw(p, kind):
    c = Canvas(W, H, OX, OY, yaw=30, pitch=8); s = Rig(c, p, BUILD | BUILDS[kind]); (gunman if kind == GUN else tinkerer)(s)
    img, twin = c.finish(dict(scarf=RED, steel=STEEL, trim=BRASS, grip=GRIP, boot=BOOT) | MATS[kind], front=1)
    x, y = c.project(s.muzzle); return img, twin, (x - OX, y - (H - OY))


if __name__ == '__main__':
    from concurrent.futures import ProcessPoolExecutor
    from PIL import Image
    k = int((sys.argv + ['3'])[2]); rows = [(n, [f[0] for f in frames(n).values()]) for n in (GUN, WORK)]
    S = Image.new('RGBA', (6 * 130 * k, 2 * 100 * k), (92, 78, 88, 255))
    for y, (n, ps) in enumerate(rows):
        for x, p in enumerate(ps): S.alpha_composite(Image.fromarray(draw(p, n)[0][24:124, 34:164]).resize((130 * k, 100 * k), 0), (x * 130 * k, y * 100 * k))
    S.save(sys.argv[1])
