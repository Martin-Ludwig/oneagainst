"""The people of The Rounds, built on the rig of the heroes: two bakers who are married, and two old people who have waited for an answer.

who: him and her (the bakers), woman and man (from the bridge and from the hill), girl (the woman on the bridge, many years ago: same dress, same scarf, same bun)."""
import numpy as np
import rig
from rig import OX, OY, H, R, V, pose
from raster import hexc, rot, slab

BUILD = dict(leg=10, thigh=3.6, shin=3.0, foot=1.2, hip=3.2, torso=16, waist=(5.4, 5.4), chest=(5.6, 5.8), sho=6.3, sho_y=13.0, arm=8.4, upper=3.3, fore=2.7, fist=2.7, stance=1., lean=1, head_x=1.2, head_y=9.4)
DARK, LIGHT, TAN = R('3c1c1c', '6c3828', '9c5c3c', 'c88858', 'ecb884'), R('7c4840', 'b87860', 'e8ac88', 'fcd8b8', 'fff0dc'), R('5c2c24', '8c4c34', 'c07c50', 'e4ac78', 'fcd8a8')
GREY = R('6c6880', '9c98ac', 'ccc8d4', 'f4f0f4')
MATS = dict(flour=(R('a89cb0', 'dcd0d4', 'fff6e8', 'ffffff'), .1, .12), apron=(R('2c5c6c', '3c8c94', '74c4bc', 'c4f0e0'), .1, .08), apron2=(R('8c5430', 'cc8840', 'f4c068', 'ffe8b0'), .1, .08), trousers=(R('3c3454', '58507c', '7c74a0', 'a8a0c4'), .1, .06), shoe=(R('2c1c24', '543038', '84504c', 'b07c68'), .2), bread=(R('6c3420', 'a85c2c', 'e09c4c', 'f8cc80', 'fff0c0'), .1, .08), crumb=(R('b89868', 'ecd4a0', 'fff4d4'), 0, .2), gold=(R('a86c18', 'fcc840', 'fff8c0'), .5, .3),
            dress=(R('34406c', '4c6498', '7494c0', 'a8c8e0', 'dcf0f8'), .1, .06), scarf=(R('6c4878', '9c6ca4', 'cc9ccc', 'f0d0e8'), .1, .1), vest=(R('4c3c30', '7c6040', 'a88858', 'd8bc88'), .1, .06), shirt=(R('a89880', 'd8c8a8', 'f4e8cc', 'fffaec'), .1, .12), cap=(R('3c4438', '5c6c50', '88987 0'.replace(' ', ''), 'b4c49c'), .1, .06), wood=(R('4c3024', '7c5038', 'ac7850', 'd8a878'), .1))
WHO = dict(him=(TAN, R('181424', '30283c', '504460', '7c7090')), her=(DARK, R('3c1c18', '6c3424', '9c5434', 'c88050')), woman=(LIGHT, GREY), man=(DARK, GREY), girl=(LIGHT, R('5c3018', '94582c', 'cc8c48', 'f0c880')))


def dress(s):
    c, p = s.c, s.p; who = p['who']; w = s.b['chest'][0]; bake = who in ('him', 'her'); gown = who in ('woman', 'girl')
    s.legs('trousers', 'shoe')
    s.trunk('flour' if bake else 'dress' if gown else 'shirt', belt=None if gown else 'trousers', buckle=None)
    if gown: s.skirt('dress', 'dress', length=15, wide=9.4, tail=2); [s.line(s.pel + V(9.2 * np.cos(a), -12.4, 9.2 * np.sin(a)), s.pel + V(9.4 * np.cos(a + .3), -12.4, 9.4 * np.sin(a + .3)), hexc('f0d0e8')) for a in np.linspace(.1, 1.8, 6)]
    if bake:                                                                                              # an apron, with flour on it
        m = 'apron' if who == 'him' else 'apron2'; c.new(); [c.tube([s.at((w + .6, 10.4, z * .72)), s.at((w + 1.2, 5, z)), s.pel + V(6.8 - abs(z) * .2, -1, z * 1.15), s.pel + V(7.2 - abs(z) * .2, -10.6, z * 1.3)], [1.5], m, new=False) for z in np.linspace(-4.4, 5.2, 7)]
        c.tube([s.pel + V(7.8, 0, -5), s.pel + V(7.6, .4, 3), s.pel + V(4, .8, 7), s.pel + V(-3, 1, 7)], [1], 'flour'); [c.blob(s.pel + V(7.8, y, z), (.6, 1.3, 1.1), 'flour', new=False) for y, z in ((-5, 2), (-7.4, 4), (-4, 5))]
        c.tube([s.at((3.4, 13.8, 4.2)), s.at((-3, 15, 5)), s.at((-4.6, 15, 0)), s.at((-3, 15, -5)), s.at((3.4, 13.8, -4.2))], [1.6], m)
    if who == 'man': c.blob(s.at((-.6, 7, .4)), (6.2, 7.4, 6.6), 'vest', R=s.Tw); [c.blob(s.at((5.6, y, 2)), .8, 'gold') for y in (4, 7.4, 10.8)]
    if gown: c.tube([s.at((4.6, 11, 2)), s.at((1, 13.6, 6.6)), s.at((-4.6, 13.6, 5)), s.at((-6, 13, 0)), s.at((-4, 13, -6)), s.at((4, 11, -4))], [3], 'scarf'); c.tube([s.at((5.4, 10.4, 2)), s.at((6.2, 6, 2.6)), s.at((5.6, 2, 3))], [2, 1.7, .8], 'scarf')
    sl = 'flour' if bake else 'dress' if gown else 'shirt'; far = s.arm(-1, sl, sl, 'skin', sl, roll=.7, wrap=.6); near = s.arm(1, sl, sl, 'skin', sl, roll=.7, wrap=.6)
    if bake: c.blob(near, (3.3, 3.1, 3.3), 'skin'); c.tube([near + V(1.9, 2, 1.9), near + V(2.6, 0, 2.9), near + V(1.6, -1.8, 2.4)], [.8], 'gold')        # a ring, and flour round it
    if p.get('open'):                                                                                         # fingers spread, nothing in them any more
        for q in (near, far): c.blob(q, (3.2, 3, 3.2), 'skin'); [c.tube([q + V(1, 1, z), q + V(4.6, 3 + .6 * z, z * 1.6)], [1.3, 1], 'skin', new=True) for z in (-2, .2, 2.4)]
    if p.get('call'): [c.tube([q + V(0, -1, 0), q + V(1.2, 2.2, k), q + V(.2, 4.6, k * 1.4)], [2, 1.7, 1.2], 'skin', new=False) for q, k in ((near, .6), (far, -.6))]                        # both hands make a funnel round the mouth
    if p.get('loaf'): o = near + V(2, 2.4, 1.6); K = rot('z', 58); c.blob(o, (8.6, 3.6, 3.6), 'bread', R=K); [c.tube([o + K @ V(x - 1, 1.6, 3), o + K @ V(x + 1, -1.6, 3.4)], [.8], 'crumb') for x in (-4.6, -1.4, 1.8, 5)]
    if p.get('stick'): c.tube([near + V(.4, 4, .6), V(near[0] + 2, 0, near[2] + 1)], [1.2], 'wood'); c.tube([near + V(.4, 4, .6), near + V(-1, 6.2, .6), near + V(-3.4, 5.4, .6)], [1.4], 'wood', new=False)
    s.hilt = s.tip = near; s.off = far
    h = s.skull(); Hd = s.Hd; c.tube([s.neck + V(-.4, -2, 0), s.neck + V(.4, 3, 0)], [2.8], 'skin', new=False)
    c.blob(h((1.2, 0, 0)), (8, 7.8, 7.8), 'skin', R=Hd); c.blob(h((3, -3.6, 0)), (5.4, 4.2, 5.6), 'skin', R=Hd, new=False); c.blob(h((9.2, -1.8, .4)), (1.5, 1.4, 1.5), 'skin', R=Hd, new=False)
    c.blob(h((-1.8, 3.6, 0)), (8.6, 6.8, 8.4), 'hair', R=Hd); c.blob(h((-4.4, -.4, 0)), (4.6, 5.6, 7.4), 'hair', R=Hd, new=False)
    if gown: c.blob(h((-9.4, 4.6, 0)), 4.8, 'hair'); c.tube([h((-6, 5.6, 4.4)), h((-6.6, 8, 0)), h((-6, 5.6, -4.4))], [1.3], 'scarf'); c.tube([h((-3, 9.8, 2)), h((4.6, 8.8, 4)), h((7.4, 4.2, 6.2)), h((3.4, .4, 7.8))], [2, 2.6, 2, .7], 'hair', new=False); c.tube([h((-3, 9.8, -2)), h((6, 8.6, -2)), h((9.4, 4.4, -4))], [2, 2.4, .7], 'hair', new=False)
    if bake:                                                                                                  # tall and straight on him, fallen to one side on her
        lean = 0 if who == 'him' else -5; c.hull(h((-.6, 8, 0)), [((0, 1, 0), 2.4), ((0, -1, 0), 2.4)] + [((np.cos(a), 0, np.sin(a)), 8) for a in np.arange(14) * 6.283 / 14], 'flour', R=Hd); [c.blob(h((-.6 + lean * .7 + 5 * np.cos(a), 14 - abs(lean) * .3 + 1.4 * np.sin(2 * a), 5 * np.sin(a))), (4.8, 5.4, 4.8), 'flour', new=i % 2 == 0) for i, a in enumerate(np.linspace(.4, 6.2, 6))]
    if who == 'him': c.tube([h((9.6, -3.6, -3)), h((10.4, -2.9, .6)), h((8.6, -3.6, 5))], [.8, 1.8, .8], 'hair')
    if who == 'her': c.tube([h((-3, -1, 7.4)), h((-4, -7, 7)), h((-2.6, -12, 6.6))], [2.6, 2.4, 1.2], 'hair'); c.tube([h((-4.4, -8.4, 7.2)), h((-2.4, -8.4, 8))], [2.7], 'apron2')
    if who == 'man':
        c.blob(h((5.6, -6.4, .6)), (5.2, 4.8, 6), 'hair', R=Hd); c.tube([h((1, -1, 7)), h((3.4, -5, 6.4))], [2, 2.6], 'hair', new=False); c.blob(h((9, -9, .6)), (2.8, 3.2, 3.4), 'hair', new=False); c.blob(h((-.6, 7.4, 0)), (9.6, 3.8, 9.2), 'cap', R=Hd); c.blob(h((7.6, 5.6, 0)), (5, 1.2, 6.4), 'cap', R=Hd)
    s.face(h((6.6, -.2, 4.8)), h((8.8, -.2, -2.8)), hexc('3c2c34'), hexc('4c2c28') if who in ('him', 'her') else hexc('9c98ac') if who != 'girl' else hexc('94582c'))
    if who in ('woman', 'man'): [s.line(h((7.6, -1.8 + k, 7 - k)), h((8.6, -2.6 + k, 6.6 - k)), hexc('a86c5c' if who == 'woman' else '4c2820')) for k in (0,)]
    if who != 'man':
        if p.get('mouth'): c.blob(h((9, -5.2, 2)), (1.2, 1.9, 1.9), 'shoe', R=Hd)
        else: m = [h(v) for v in ((9, -4.0, 5), (9.8, -5.4, 3.4), (10.2, -5.6, 1.4), (10, -4.6, -.6))]; [s.line(a, b, hexc('84302c')) for a, b in zip(m, m[1:])]


STAND = pose(lean=0, pelvis=(0, 20, 0), handR=(5, 19, 12), handL=(6, 20, -8), footR=(-4, 0, 4.5), footL=(4.5, 0, -4), elbowR=(-1, -.2, .6), nod=0, wind=.2)
POSES = dict(stand={}, cross=dict(handR=(11, 26, 3), handL=(9, 27, 8), elbowR=(0, -.8, 1), elbowL=(0, -.8, -1), nod=-5), loaf=dict(loaf=True, handR=(14, 26, 10)), show=dict(handR=(18, 34, 8), elbowR=(.2, -1, .4), lean=3), drop=dict(open=True, handR=(15, 30, 10), handL=(17, 31, -4), lean=-4, nod=7, mouth=True, eyes='wide'), heart=dict(handR=(8, 30, 5), handL=(9, 27, 4), lean=-3, nod=6, mouth=True), call=dict(call=True, handR=(18, 40.5, 6), handL=(19, 41, -4), elbowR=(-.2, -1, .5), elbowL=(-.2, -1, -.5), lean=3, nod=5, mouth=True), hush=dict(handR=(17, 39.5, 4), elbowR=(-.1, -1, .5), handL=(8, 24, -8), lean=-3, nod=4, eyes='wide'), stick=dict(stick=True, handR=(14, 21, 8), lean=6, nod=-4))


def draw(who='him', does='stand', **kw):
    skin, hair = WHO[who]; return rig.render(STAND | POSES[does] | dict(who=who) | kw, BUILD, MATS | dict(skin=(skin, .1, .34), hair=(hair, .3, .05)), dress)[0], OX, H - OY
