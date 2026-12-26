"""The visitors: the children of a long July, grown up and glad, with swimming trunks under their coats. They are built on the rig of the heroes.

who picks skin, hair, coat and trunks. reach holds out a bare hand: the cord of a mitten hangs from the sleeve, and there is no mitten on it."""
import numpy as np
import rig
from rig import INK, OX, OY, H, R, V, pose
from raster import hexc, rot, slab

BUILD = dict(leg=10, thigh=3.5, shin=2.9, foot=1.1, hip=3.2, torso=16, waist=(4.8, 4.8), chest=(5.2, 5.4), sho=6.2, sho_y=13.0, arm=8.4, upper=3.2, fore=2.6, fist=2.7, stance=1., lean=1, head_x=1.2, head_y=9.4)
SKIN = [R('743c3c', 'b06850', 'e09c70', 'fccca0', 'ffecc8'), R('3c1c1c', '6c3828', '9c5c3c', 'c88858', 'ecb884'), R('5c2c24', '8c4c34', 'c07c50', 'e4ac78', 'fcd8a8'), R('7c4840', 'b87860', 'e8ac88', 'fcd8b8', 'fff0dc')]
HAIR = [R('3c1c18', '6c3424', '9c5434', 'c88050'), R('5c5870', '8c889c', 'bcbcc8', 'ececf0'), R('181424', '30283c', '504460', '7c7090'), R('7c3818', 'b05c24', 'd88c3c', 'f4bc68')]
COAT = [R('38305c', '544c88', '7c74b4', 'a8a4d8', 'd4d4f4'), R('5c4030', '886448', 'b48c64', 'd8b88c', 'f4e0b8'), R('1c4450', '2c6c74', '4c989c', '84c4c0', 'c0ecdc'), R('3c4468', '5c6c98', '8898c4', 'b4c4e0', 'e0ecfc')]
TRUNK = [R('a86c18', 'e0a030', 'fcd058', 'fff0a0'), R('1c6c78', '34a4a8', '70d4cc', 'c0f8ec'), R('a04c84', 'd878ac', 'f8a8cc', 'ffd8e8'), R('3c7c3c', '64ac50', '9cd470', 'd4f4a8')]
STYLE = ['bun', 'straw', 'curls', 'bob', 'short']


def mats(who): return dict(skin=(SKIN[who % 4], .1, .34), hair=(HAIR[(who * 3 + who // 4) % 4], .3, .05), coat=(COAT[who % 4], .1, .06), lining=(R('a89880', 'd8c8a8', 'f4e8cc', 'fffaec'), .1, .12), trunk=(TRUNK[(who + who // 3) % 4], .1, .1), sandal=(R('4c3024', '7c5038', 'ac7850', 'd8a878'), .1), cord=(R('9478b4', 'c4a4dc', 'e8d0f4', 'fcf0ff'), .1, .2), ring=(R('1c6c78', '34a4a8', '70d4cc', 'c8fcf0'), .3, .08), white=(R('a8a0b0', 'dcd4d8', 'fffaf0', 'ffffff'), .2, .12), straw=(R('946020', 'c89038', 'ecc060', 'fff0a8'), .1, .1), card=(R('b8a890', 'f0e0c0', 'fffaec', 'ffffff'), 0, .2))


def dress(s):
    c, p = s.c, s.p; who = p['who']; style = STYLE[who % 5]; w = s.b['chest'][0]
    s.legs('skin', 'skin'); [c.tube([V(*f) + V(-2.6, .9, 0), V(*f) + V(4.6, .9, 0)], [1.7], 'sandal') for f in (p['footL'], p['footR'])]
    for z in (-1, 1): c.tube([s.pel + V(0, 0, 3 * z), s.pel + V(.8, -5.4, 3.5 * z)], [4.7, 4.5], 'trunk')
    s.trunk('trunk' if style in ('bun', 'bob') else 'skin', belt='trunk', buckle=None)
    c.new()
    for a in np.linspace(66, 322, 19):                                                                                      # an open coat, down to the knees
        q = np.radians(a); at = lambda y, r: s.at((r * np.cos(q) - .4, y, (r + .6) * np.sin(q))); f = lambda y, r: s.pel + V(r * np.cos(q) - 1.2, y, (r + .4) * np.sin(q)); edge = a < 76 or a > 312
        c.tube([at(13, w - .6), at(7, w + 1), at(1, w + 1.4), f(-5, w + 2.4), f(-12, w + 3.6)], [2, 2, 2, 2, 1.7], 'lining' if edge else 'coat', new=a in (66, 322) or 66 < a < 82)
    c.tube([s.at((3.6, 13.6, 4.4)), s.at((-3.6, 14.8, 5)), s.at((-5, 15, 0)), s.at((-3.6, 14.8, -5)), s.at((3.6, 13.6, -4.4))], [2], 'lining')
    if p.get('ring'):                                                                                                       # a swimming ring round the waist, the coat stands open over it
        for i in range(10): c.tube([s.pel + s.T @ V(12.5 * np.cos(a), 1.6, 12.5 * np.sin(a)) for a in np.linspace(i * .6283, i * .6283 + .64, 6)], [4], 'ring' if i % 2 else 'white', new=True)
    far = s.arm(-1, 'coat', 'coat', 'skin', 'lining', roll=.8, wrap=.7); near = s.arm(1, 'coat', 'coat', 'skin', 'lining', roll=.72, wrap=.7)
    if p.get('card'): c.hull(far + V(1.5, 3.4, 0), slab(.5, 3.4, 4.8, .2), 'card', R=rot('y', -40) @ rot('z', 12)); c.hull(far + V(2.2, 4.2, 1.6), slab(.4, 1.2, 1.2, .1), 'trunk', R=rot('y', -40) @ rot('z', 12))
    if p.get('reach'):                                                                                                      # a bare hand, palm up, all five fingers to be seen
        c.blob(near + V(1.4, 0, 0), (4, 2.6, 4), 'skin', new=False)
        for z, y, n in ((3.4, -1.4, 6.6), (1.4, .4, 7.8), (-1, 2.2, 7.4), (-3.2, 3.8, 6)): c.tube([near + V(3.6, y * .5, z), near + V(3.6 + n * .55, y, z * 1.2), near + V(3.6 + n, y * 1.35 + .6, z * 1.3)], [1.45, 1.35, 1.1], 'skin', new=True)
        c.tube([near + V(-.4, 1.4, 2), near + V(1.4, 5, 2.6), near + V(3.4, 7, 2.6)], [1.5, 1.4, 1.1], 'skin', new=True)
        a = near + V(1.6, -2.6, 3); c.tube([a, a + V(-.6, -4, .4)], [.9], 'cord'); c.tube([a + V(-.6 + 2.6 * np.sin(q), -7.4 + 3.4 * np.cos(q), .6) for q in np.linspace(0, 6.283, 17)], [.9], 'cord')         # and it ends in an empty loop
    s.hilt = s.tip = near; s.off = far
    h = s.skull(); Hd = s.Hd; c.tube([s.neck + V(-.4, -2, 0), s.neck + V(.4, 3, 0)], [2.8], 'skin', new=False)
    c.blob(h((1.2, 0, 0)), (8, 7.8, 7.8), 'skin', R=Hd); c.blob(h((3, -3.6, 0)), (5.4, 4.2, 5.6), 'skin', R=Hd, new=False); c.blob(h((9.2, -1.8, .4)), (1.3, 1.3, 1.4), 'skin', R=Hd, new=False)
    c.blob(h((-1.8, 3.8, 0)), (8.7, 7.2, 8.6), 'hair', R=Hd); c.blob(h((-4.4, -.4, 0)), (4.6, 5.6, 7.4), 'hair', R=Hd, new=False)
    if style == 'bun': c.blob(h((-7, 10, 0)), 4.6, 'hair'); c.tube([h((-3, 10.6, 2)), h((4.4, 9.6, 4)), h((7.6, 4.4, 6.4)), h((4, .6, 7.6))], [2, 2.7, 2.2, .6], 'hair', new=False); c.tube([h((-3, 10.6, -2)), h((6, 9.2, -2)), h((9.6, 4.6, -4))], [2, 2.5, .7], 'hair', new=False)
    if style == 'curls': [c.blob(h((9 * np.cos(a) * np.cos(b) - 2, 9 * np.sin(b) + 3, 9 * np.sin(a) * np.cos(b))), 3, 'hair') for a in np.linspace(.75, 5.5, 9) for b in (.1, .8, 1.4)]
    if style == 'bob': c.tube([h((-2, 6, 7)), h((-1, -1, 8.4)), h((1, -6, 7.6))], [4, 4, 2.6], 'hair', new=False); c.tube([h((-2, 10.4, 0)), h((6, 9.4, 0)), h((9.8, 5.2, 0))], [3, 3.4, 1.6], 'hair', new=False)
    if style == 'short': c.tube([h((-4, 10, 0)), h((4, 10.6, 1)), h((9, 7, 2))], [3, 3, 1.4], 'hair', new=False)
    if style == 'straw':
        K = Hd @ rot('z', 8); c.blob(h((-.6, 7.4, 0)), (14.4, 1.4, 14.4), 'straw', R=K); c.blob(h((-1, 10.4, 0)), (8, 5, 8), 'straw', R=K); c.tube([h((-1 + 8.3 * np.cos(a), 8.8 - .6 * np.cos(a), 8.3 * np.sin(a))) for a in np.linspace(0, 6.283, 25)], [1.1], 'trunk')
    s.face(h((6.6, -.2, 4.8)), h((8.8, -.2, -2.8)), hexc('3c2c34'), hexc('4c2c28') if style != 'straw' else hexc('7c5038'))
    m = [h(v) for v in ((9, -3.7, 5.2), (9.8, -5.4, 3.4), (10.2, -5.7, 1.4), (10, -4.3, -.6))]; [s.line(a, b, hexc('84302c')) for a, b in zip(m, m[1:])]; a = h((7.4, -2.7, 7)); s.line(a, a + V(.9, 0, .3), hexc('f08070'))         # they are glad to be back


STAND = pose(lean=0, pelvis=(0, 20, 0), handR=(4, 18, 12), handL=(5, 19, -8), footR=(-4, 0, 4.5), footL=(4.5, 0, -4), elbowR=(-1, -.2, .6), nod=0, wind=.2)
POSES = dict(stand={}, reach=dict(reach=True, lean=6, twist=14, handR=(29, 31, 8), elbowR=(0, -1, .3), footR=(-6, 0, 4.5), footL=(6, 0, -4)), wave=dict(handR=(15, 45, 14), elbowR=(1, -.6, .3)), ring=dict(ring=True, handR=(9, 24, 15), handL=(12, 24, -13)), card=dict(card=True, handL=(14, 30, -4)))


def draw(who=0, does='stand', **kw):
    """who also picks the hair: 0 bun, 1 straw hat, 2 curls, 3 bob, 4 short, and so on."""
    return rig.render(STAND | POSES[does] | dict(who=who) | kw, BUILD, mats(who), dress)[0], OX, H - OY
