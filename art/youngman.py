"""A young man with a laurel leaf in his hair, and nothing else about him that one would notice."""
import numpy as np
import rig
from neighbor import STAND
from raster import hexc, rot, slab
from rig import OX, OY, H, W, R, V

BUILD = dict(leg=12, thigh=3.2, shin=2.7, foot=1.1, hip=3.1, torso=15, waist=(4.6, 5), chest=(5, 5.6), sho=5.8, sho_y=12.6, arm=9, upper=2.6, fore=2.3, fist=2.4, stance=1., lean=1, head_x=1.2, head_y=9.2)
MATS = dict(skin=(R('5c3424', '9c6040', 'd09468', 'ecc094', 'fce0bc'), .1, .3), hair=(R('3c2820', '6c4830', '9c6c44', 'c8985c'), .2, .10), shirt=(R('9ca0a4', 'ccd0cc', 'f0ece0', 'fffcf4'), .1, .06), trou=(R('343c50', '505c74', '788498', 'a4b0bc'), .1, .06), shoe=(R('2c2028', '50383c', '7c5c54'), .3), vest=(R('4c5444', '6c7860', '98a484', 'c4ccac'), .1, .08), leaf=(R('2c5c28', '54983c', '98cc5c', 'dcf49c'), .3, .0))
DOES = dict(stand={}, holds=dict(handR=(15, 20, 7), handL=(15, 20, -7), nod=6), folds=dict(handR=(13, 24, 3), handL=(13, 24, -3), nod=16, eyes='shut'), kneels=dict(handR=(18, 6, 5), handL=(14, 12, -5), lean=-26, nod=18, eyes='shut'), up=dict(handR=(8, 44, 9), elbowR=(0, -1, .3)))


def dress(s):
    c, p = s.c, s.p; w = s.b['chest'][0]; s.legs('trou', 'shoe'); s.trunk('shirt', belt='shoe', buckle=None); s.skirt('shirt', 'shirt', length=4, wide=6.4, tail=0)
    c.new(); [c.tube([s.at((w - .6 * i, 12 - 3 * i, 3.4 * k)), s.at((w + .4, 4, 3.6 * k))], [1.6], 'vest', new=i == 0) for i in range(2) for k in (-1, 1)]
    far = s.arm(-1, 'shirt', 'shirt', 'skin', 'shirt', roll=.6, wrap=.4); near = s.arm(1, 'shirt', 'shirt', 'skin', 'shirt', roll=.6, wrap=.4); s.hilt = s.tip = near; s.off = far
    h = s.skull(); Hd = s.Hd; c.tube([s.neck + V(-.4, -2, 0), s.neck + V(.4, 3, 0)], [2.4], 'skin', new=False); c.blob(h((1.2, 0, 0)), (7.4, 7.6, 7.2), 'skin', R=Hd); c.blob(h((3, -3.8, 0)), (4.8, 3.8, 5), 'skin', R=Hd, new=False); c.blob(h((8.8, -1.4, .4)), (1.4, 1.3, 1.4), 'skin', R=Hd, new=False)
    c.blob(h((-2.2, 2.6, 0)), (7.8, 7.2, 8.2), 'hair', R=Hd); [c.tube([h((-2 + 2 * i, 9 - .4 * i * i, z)), h((4.6 + i, 6.6 - i, z * 1.5))], [2.6, 1.2], 'hair', new=z > 0) for i in range(3) for z in (-3.6, 0, 3.6)]
    b = h((-1.4, 8.4, 6.2)); d = Hd @ np.array([-.55, .8, .2]); n = Hd @ np.array([.2, .1, 1.]); [c.blob(b + d * t, (3.4 * (1 - abs(t - 5) / 7), 2, 1.1), 'leaf', R=Hd @ rot('z', 34), new=t == 0) for t in range(0, 11)]; c.tube([b + d * -2, b + d * 9 + n], [.5], 'leaf')          # one leaf, as a cook would have it
    s.face(h((6.6, -.2, 4.2)), h((8.6, -.2, -2.4)), hexc('3c2c34'), hexc('b8b0b8'))


def draw(p): return rig.render(STAND | {k: v for k, v in p.items() if k != 'does'} | DOES[p['does']], BUILD, MATS, dress)


def frames(): return {a: [dict(does=a)] for a in DOES}
