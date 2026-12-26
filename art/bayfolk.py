"""The Mayor of Marrow Bay, on the rig of the heroes: friendly, a little round, and painted by accident almost every day.

The coat has the color of the town, the chain of office is made of lids of paint tins, and the hat has once fallen into a bucket."""
import numpy as np
import rig
from bay import BAY
from neighbor import STAND
from raster import hexc, rot, slab
from rig import OX, OY, H, R, V

BUILD = dict(leg=9, thigh=3.8, shin=3.1, foot=1.2, hip=3.6, torso=16, waist=(7, 7), chest=(6.2, 6.4), sho=6.6, sho_y=13.0, arm=8.6, upper=3.3, fore=2.8, fist=2.7, stance=1., lean=1, head_x=1.2, head_y=9.4)
MATS = {k: BAY[k] for k in ('almost', 'deep', 'pale', 'wet', 'tin', 'timber')} | dict(skin=(R('5c2c24', '94503c', 'cc885c', 'ecb888', 'fcdcb4'), .1, .3), hair=(R('8c8494', 'c0b8c0', 'e8e0e0', 'fffaf4'), .2, .05), shirt=(R('a89c98', 'd4ccc0', 'f4eee0', 'fffcf4'), .1, .1), shoe=(R('201824', '3c3040', '64546a'), .3), coat=(R('4c3850', '6c566c', '8c788a', 'aa9ea4', 'c4c4b8'), .1, .06))
DOES = dict(stand={}, open=dict(handR=(17, 28, 13), handL=(18, 27, -8), elbowR=(0, -1, .5), nod=4), no=dict(handR=(17, 32, 7), elbowR=(.1, -1, .4), handL=(6, 21, -9), palm=True, nod=2, eyes='shut'), hold=dict(handR=(19, 38, 5), handL=(18, 30, -2), elbowR=(0, -1, .3), lean=-15, nod=8, eyes='wide', mouth=True))


def dress(s):
    c, p = s.c, s.p; w = s.b['chest'][0]
    s.legs('deep', 'shoe'); s.trunk('coat', belt=None, buckle=None); s.skirt('coat', 'deep', length=11, wide=9, tail=3)
    c.new(); [c.tube([s.at((w + .2, 12.6, z)), s.at((w + 1.9, 5, z * .8)), s.pel + V(7.6, 0, z * .7)], [1.2], 'shirt', new=False) for z in (-1.4, 0, 1.4)]; [c.blob(s.at((w + 2.2, y, .2)), .7, 'timber') for y in (3, 6, 9)]
    for k in (-1, 1): c.tube([s.at((w - 1, 13.6, 3.4 * k)), s.at((w + 1.6, 8.4, 3 * k)), s.pel + V(7.4, 0, 3.2 * k)], [1.7, 1.5, 1.2], 'deep')
    for a in np.linspace(-1.25, 1.25, 7): q = s.at((w + 2.5 - 3.4 * abs(np.sin(a)) ** 2, 13 - 7.4 * np.cos(a), 5.6 * np.sin(a))); c.blob(q, (1, 1.8, 1.8), 'tin', new=True); c.blob(q + V(.7, 0, .2), (.5, 1.1, 1.1), 'wet' if int(a * 3) % 2 else 'pale', new=True)        # lids of tins, each with the paint of its day
    far = s.arm(-1, 'coat', 'coat', 'skin', 'shirt', roll=.7, wrap=.5); near = s.arm(1, 'coat', 'coat', 'skin', 'shirt', roll=.7, wrap=.5)
    if p.get('palm'): c.blob(near, (2.4, 3.2, 3), 'skin'); [c.tube([near + V(0, 1.6, z), near + V(.4, 6 - .5 * abs(z), z * 1.35)], [1.15, .9], 'skin', new=True) for z in (-2.2, -.7, .8, 2.2)]; c.tube([near + V(0, 0, 2.4), near + V(1, 2.4, 4.6)], [1.1, .9], 'skin', new=True)          # a friendly no, with the whole hand
    c.blob(s.at((-4, 14, 3)), (2, .8, 2.4), 'wet')
    s.hilt = s.tip = near; s.off = far; h = s.skull(); Hd = s.Hd; c.tube([s.neck + V(-.4, -2, 0), s.neck + V(.4, 3, 0)], [2.8], 'skin', new=False)
    c.blob(h((1.2, 0, 0)), (8.2, 7.8, 8), 'skin', R=Hd); c.blob(h((3, -3.8, 0)), (5.8, 4.4, 6.2), 'skin', R=Hd, new=False); c.blob(h((9.6, -1.6, .4)), (1.8, 1.6, 1.8), 'skin', R=Hd, new=False)
    c.blob(h((-3, 1.4, 0)), (7.4, 6.4, 8.6), 'hair', R=Hd); [c.blob(h((-1.4 - i, -1.4 - 1.6 * i, 7.8 - .5 * i)), 2.4, 'hair', new=False) for i in range(3)]
    for k in (-1, 1): c.tube([h((9.6, -3.8, .8 * k)), h((9.4, -4.4, 3.4 * k)), h((7.8, -2.8, 6 * k))], [1.5, 1.4, .5], 'hair', new=k < 0)
    c.hull(h((-.6, 6.4, 0)), [((0, 1, 0), .8), ((0, -1, 0), .8)] + [((np.cos(a), 0, np.sin(a)), 11.4) for a in np.arange(16) * .3927], 'deep', R=Hd); K = Hd @ rot('z', 7); c.hull(h((-1.2, 11, 0)), [((0, 1, 0), 4.6), ((0, -1, 0), 4.6)] + [((np.cos(a), -.06, np.sin(a)), 7.2) for a in np.arange(16) * .3927], 'coat', R=K); c.hull(h((-1.7, 15, 0)), [((0, 1, 0), 1), ((0, -1, 0), 2)] + [((np.cos(a), -.06, np.sin(a)), 7.6) for a in np.arange(16) * .3927], 'wet', R=K)
    for a, l in ((.2, 5), (1.0, 3), (1.7, 6), (2.5, 3.4)): c.tube([h((-1.4 + 7.7 * np.cos(a), 14, 7.7 * np.sin(a))), h((-1.2 + 7.7 * np.cos(a), 14 - l, 7.8 * np.sin(a)))], [1.1, .8], 'wet', new=False)
    s.face(h((7, -.2, 4.8)), h((9.2, -.2, -2.8)), hexc('3c2c34'), hexc('b8b0b8'))
    if p.get('mouth'): c.blob(h((9, -6.6, 1.4)), (1.1, 1.8, 1.8), 'shoe', R=Hd)


def draw(does='stand', **kw): return rig.render(STAND | DOES[does] | kw, BUILD, MATS, dress)[0], OX, H - OY
