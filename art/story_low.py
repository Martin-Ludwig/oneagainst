"""The stills of Low Tide, painted by art/story.py, and its town, painted by art/town.py.

Here the light comes from two sides again, but it is the evening on the left and the lamp of a
lighthouse on the right. There is no water in any of them, until the plug goes pop."""
import numpy as np
import hero, map as chart, scene_low, ship, tide, townsfolk
from clock import R, disc, drum
from raster import Canvas, bezier, crag, hexc, rot, slab
from scene import noise, ramp
from stage import *
from story import big, dark, place, riva
from tide import leaf

MATS = scene_low.SEA | townsfolk.MATS | {'hide': (R('2c4c40', '4c7c54', '80a868', 'b4cc88', 'e0e8b0'), .05), 'hide2': (R('1c342c', '2c4c40', '4c7c54', '6c9860', '80a868'), 0), 'plate7': (R('4c3430', '7c5440', 'a87c54', 'd0a870', 'f0d498'), .1), 'plate8': (R('6c4838', '9c7048', 'c89860', 'e8c484', 'fce8b0'), .1), 'moss': (R('1c4034', '2c5c3c', '4c8444', '80ac50', 'b4d068'), .05),
        'cloth': (R('5c1028', '8c1c30', 'b82c38', 'dc4c44', 'f47c60'), 0), 'hem': (R('701828', '9c2834', 'cc4440', 'f07858', 'ffb088'), 0), 'plate': (R('4c4c68', '8488a4', 'c0c8d8', 'f0f4f8', 'ffffff'), .6), 'steel': (R('343450', '5c6480', '949cb4', 'd0d8e4'), .5), 'joint': (R('28283c', '44465c', '6c7088', 'a0a8bc'), .3),
        'face': (R('b06c5c', 'e0a080', 'f8d0a8', 'ffe8c8'), .1), 'blush': (R('d87870', 'f09888', 'f8b0a0'), .1), 'silver': (R('5c5474', '9490ac', 'ccc8d8', 'ffffff'), .1),
                       'scarf': (R('5c1428', '94202c', 'c8303a', 'e04c44', 'f47c60'), 0), 'brown': (R('3c1c1c', '6c3a2c', '9c5c40', 'c88860'), .1), 'turq': (R('0f4650', '1c7478', '3cb0a4', '9cecd0'), .1), 'brass': (R('4c2838', '8c5834', 'd09840', 'f8d470', 'fff8d0'), .6), 'pane': (R('ffe07c', 'fff6c8', 'ffffff'), 'glow')}
HF = hero.frames(); EVE = np.array([1., .93, .95])


def done(c): return c.finish(MATS, front=1)[0], c.ox, c.h - c.oy


def stand(s, thing, x, y, k=2, flip=False, **kw): s.sprite(*thing, x, y, k, flip, **kw)


def tau(pose='rest', i=1, draw=hero.draw_low): p = hero.stills()['sit'] if pose == 'sit' else HF[pose][i]; return draw(p)[0], hero.OX, hero.H - hero.OY


def soften(s, blur): a = np.stack([gf(s.a[..., i], blur) for i in range(3)], -1); s.a = (np.round(a * 26) / 26).astype(np.float32); return s


def grid(): yy, xx = np.mgrid[0:480, 0:640].astype(float); return yy // 2 * 2, xx // 2 * 2


def sky(dy=0, rays=.5, name='bath'):
    s = Stage(); s.a[:] = 0; far = np.asarray(Image.open(f'{ASSETS}/{name}_far.png').convert('RGBA')).astype(np.float32) / 255; far = np.concatenate([far[60:20:-1], far[20:]]); s.paint(np.kron(far, np.ones((2, 2, 1), np.float32)), -40, -70 + dy); s.layer(name + '_rays', -10, 340, add=True, alpha=rays); return s


def grass(s, y0, near=1.):
    """A lawn where a sea was: the waves are still in it."""
    yy, xx = grid(); d = np.clip((yy - y0) / (400 - y0), 0, 1.3); n, f = noise(480, 640, 70, 4, 12), noise(480, 640, 8, 2, 13)
    v = np.clip(.42 + .22 * np.sin(yy / (1.6 + 6 * d * near) + 2.2 * np.sin(xx / 70 + d * 5)) + (n - .5) * .7 + (f - .5) * .4 + .1 * (1 - d), 0, 1); g = ramp(v, [(0, '30584c'), (.45, '5c8c60'), (.75, '9cb878'), (1, 'f0d49c')]); m = yy >= y0; s.a[m] = g[m]
    haze = (np.clip(1 - d * 3, 0, 1) * .55 * m)[..., None]; s.a = (s.a * (1 - haze) + hx('e0a090') * haze).astype(np.float32); return s


def folk(*a, **kw): return done(townsfolk.folk(*a, **kw))


# who stands in a row, so that nobody looks like the one beside
KINDS = (('round', 'pail'), ('tall', 'net'), ('bent', 'rope'), ('round', 'buoy'), ('tall', 'rope'), ('bent', 'net'), ('round', 'scarf'), ('tall', 'pail'))


def kind(i): b, g = KINDS[i % len(KINDS)]; return dict(build=b, gear=g)


def child(prop='bucket', k=1., wet=False):
    """The best swimmer of her school. She has never been in the water, but she wears her armbands."""
    c = Canvas(80, 76, 40, 6, yaw=30, pitch=8); f = lambda *v: np.array(v, float)
    for x in (-4, 4): c.tube([f(x, 11, 0), f(x, 3, 1)], [2.6], 'skin'); c.blob(f(x, 2, 2.4), (2.8, 2, 4), 'coral')
    c.hull(f(0, 15, 0), drum(8, 8.6, 14, 7), 'navy'); c.hull(f(0, 13, 0), drum(1, 8.8, 14), 'white'); c.hull(f(0, 18, 0), drum(1, 8.2, 14), 'white')
    c.blob(f(0, 33, 0), (10.6, 10, 10), 'skin'); c.blob(f(0, 37, -3), (11, 8, 9.6), 'bark')
    for x in (-1, 1): c.blob(f(12 * x, 34, -4), (3.4, 5, 3.4), 'bark'); c.dot(f(4 * x, 34, 10), 2, 4, hexc('241c2c')); c.dot(f(4 * x, 34, 10), 1, 1, hexc('ffffff'), dy=-1); c.blob(f(6.4 * x, 29.6, 7.4), (2.4, 1.7, 1.7), 'blush', new=False)
    c.dot(f(0, 27.4, 10), 6, 2, hexc('8c3444')); c.tube([f(-8, 41, 5), f(0, 42.4, 9), f(8, 41, 5)], [1.8], 'cream'); c.blob(f(-3.6, 43, 8.4), (3.2, 2.4, 1.6), 'ice'); c.blob(f(3.6, 43, 8.4), (3.2, 2.4, 1.6), 'ice')          # goggles
    end = {'bucket': (6, 13, 12), 'up': (16, 38, 2), 'cup': (8, 18, 13)}[prop]
    for x in (-1, 1): h = f(end[0] * x if prop != 'cup' else end[0] - (x < 0) * 5, end[1], end[2]); e = f(12 * x, 20 if prop != 'up' else 26, 5); c.tube([f(7 * x, 22, 0), e, h], [2.6, 2.4], 'skin'); c.blob((f(7 * x, 22, 0) + e) / 2 + (x * 1.4, 0, 1), (4.4, 4.2, 4.4), 'coral'); c.blob(h, 2.6, 'skin')
    if prop == 'bucket': c.hull(f(0, 9, 15), drum(4.6, 4.8, 12, 6.2), 'gold'); c.hull(f(0, 14, 15), drum(.6, 5.8, 12), 'ice')
    if prop == 'cup': c.hull(f(6, 21, 15), drum(3, 2.6, 12, 3.6), 'white'); c.hull(f(6, 24, 15), drum(.5, 3.2, 12), 'ice')
    return done(c)


def keeper(prop='lamp', look='calm', **kw): return folk('oil', 'gold', prop, look=look, hair='silver', build='tall', gear=None if prop == 'lamp' else 'lamp', **kw)


def boathouse(k=0, yaw=26):
    """A boat on stilts with lit windows and a ladder."""
    c = Canvas(130, 120, 62, 6, yaw=yaw, pitch=9); col = (('navy', 'white', 'red'), ('turq', 'cream', 'turq'), ('coral', 'white', 'navy'))[k]
    for x in (-32, -10, 14, 34):
        for z in (-9, 9): c.tube([(x, 0, z), (x * .94, 34, z)], [2.2], 'wood')
    for i in range(8):
        t = i / 7; y = 30 + 20 * t; q = .45 + .55 * t
        for s in (-1, 1): c.tube([(-36 - 3 * t, y + 2, 11 * s * q), (0, y, 15 * s * q), (28, y + 2 * t, 11 * s * q), (43 + 5 * t, y + 7 * t, 0)], [2.3], col[min(i // 3, 2)], new=i % 3 == 0)
    c.hull((-12, 60, 0), slab(17, 10, 9, 1), 'cream'); c.hull((-12, 71.4, 0), slab(20, 1.8, 11, 1), col[2])
    for x in (-21, -4): c.hull((x, 61, 9.4), slab(3.6, 4, .5, 1), 'pane'); c.hull((x, 61, 10), slab(.6, 4, .4), 'wood', new=False)
    c.tube([(16, 52, 0), (16, 104, 0)], [1.8, 1.2], 'wood'); c.tube([(16, 100, 0), (44, 58, 0)], [.6], 'dark'); c.tube([(16, 100, 0), (-34, 56, 0)], [.6], 'dark')
    for i, m in enumerate(('red', 'white', 'gold', 'turq')): p = np.array([16, 100, 0]) + (np.array([44, 58, 0]) - (16, 100, 0)) * (.2 + .2 * i); c.poly([p + (-3, 0, .6), p + (3, -4, .6), p + (-1, -9, .6)], m, normal=(0, .2, 1))
    for y in range(4, 34, 5): c.tube([(-26, y, 16), (-18, y, 16)], [.9], 'wood')
    for x in (-26, -18): c.tube([(x, 0, 17), (x, 36, 14)], [1.1], 'wood')
    return done(c)


def tower(lamp=True):
    c = Canvas(110, 210, 55, 8, yaw=20, pitch=7); c.hull((0, 5, 0), crag(4, 34, 9, 28), 'stone')
    for i in range(6): c.hull((0, 22 + 24 * i, 0), drum(12, 22 - 1.7 * i, 20, 20.3 - 1.7 * i), 'white' if i % 2 == 0 else 'red')
    for y in (50, 98): c.hull((0, y, 20.4 - y * .07), slab(3, 5, 1.4, 1.4), 'pane')
    c.hull((0, 157, 0), drum(2, 18, 20), 'dark'); c.hull((0, 169, 0), drum(9, 9, 16), 'pane' if lamp else 'ice')
    for a in np.arange(8) * .785: c.tube([(9.6 * np.cos(a), 159, 9.6 * np.sin(a)), (9.6 * np.cos(a), 179, 9.6 * np.sin(a))], [.8], 'dark'); c.tube([(17 * np.cos(a), 159, 17 * np.sin(a)), (17 * np.cos(a), 165, 17 * np.sin(a))], [.7], 'dark')
    c.hull((0, 184, 0), drum(5.4, 13, 18, 3), 'red'); c.blob((0, 191, 0), 2.6, 'brass'); return done(c)


def beam(s, x, y, a0, half=.07, k=.5):
    yy, xx = grid(); an = np.arctan2(yy - y, xx - x); d = np.hypot(xx - x, yy - y); s.a = np.minimum(s.a + (np.exp(-((an - a0) / half) ** 2) * np.exp(-d / 420) * k)[..., None] * hx('fff0b0'), 1).astype(np.float32); s.glow(x, y, 120, 120, 'fff4c0', .7); return s


def person(name, anim='idle', i=0): return figure(name, anim, i)


def gull(s, x, y, k=2, up=True):
    """Three strokes in the sky."""
    for dx in range(-7, 8): dy = int(-abs(dx) * .7 + (abs(dx) ** 1.8) * .11) if up else int(abs(dx) * .3); X, Y = x + dx * k, y + dy * k; s.a[max(Y, 0):Y + k, max(X, 0):X + k] = hx('f8f4ff' if abs(dx) < 6 else '6c6484')
    s.a[y:y + 2 * k, x - k:x + 2 * k] = hx('f8f4ff'); s.a[y + k:y + 2 * k, x + 2 * k:x + 3 * k] = hx('ffc048')


def wave_bubble(s, x, y, k=1.):
    """What nobody sang for years, it fits exactly into the gap."""
    from story_dusk import bubble
    bubble(s, x, y, k, -1); yy, xx = grid(); w = np.abs(yy - y - 5 * k * np.sin((xx - x) / (5 * k))) < 2.4 * k; m = w & (np.abs(xx - x) < 26 * k); s.a[m] = hx('3c98c8'); w = np.abs(yy - y - 10 * k - 5 * k * np.sin((xx - x) / (5 * k))) < 1.6 * k; s.a[w & (np.abs(xx - x) < 20 * k)] = hx('78c8e0')


def pool(s, x, y, w, h, still=1.):
    """Water at last, with the evening in it."""
    yy, xx = grid(); d = ((xx - x) / w) ** 2 + ((yy - y) / h) ** 2; m = d < 1; t = np.clip((yy - y + h) / (2 * h), 0, 1); col = ramp(t, [(0, 'f8b890'), (.35, 'c47c9c'), (.7, '5870b0'), (1, '304c90')]); r = np.sin(yy * 1.3 + 3 * np.sin(xx / 30)) * np.sin(xx / 13 + yy / 6) > .6; col = np.where(r[..., None], np.minimum(col * 1.3 + .05, 1), col); s.a[(d < 1.06) & ~m] = hx('fff0d8'); s.a[m] = col[m].astype(np.float32); return m


# ---------------------------------------------------------------- the pictures

def town_drydock():
    s = grass(sky(16), 246); stand(s, tower(), 74, 290, 1, tint=EVE); beam(s, 74, 116, .10, .06, .4)
    for x, y, k, a in ((206, 268, 0, 26), (330, 262, 1, -24), (560, 276, 2, -26), (452, 262, 0, 24)): stand(s, boathouse(k, a), x, y, 1, tint=EVE * .92, shadow=.3)
    stand(s, keeper(), 262, 330, 1, shadow=.35); stand(s, child('bucket'), 326, 334, 1, shadow=.35); stand(s, folk('red', 'cream', None, 1., 'bark', build='bent', gear='net'), 470, 328, 1, True, shadow=.35); gull(s, 420, 90); gull(s, 474, 62); dark(s, 344, 392, .13); return s


def seabed():
    """From above: a lawn as wide as a sea, with ships on it that are in nobody's way."""
    s = grass(sky(14), 226, .7); r = np.random.default_rng(5)
    for y, k in ((252, .5), (282, .8), (318, 1.1), (352, 1.5)):
        for _ in range(int(5 / k) + 1):
            x = r.uniform(10, 630); w = 14 * k
            c = Canvas(int(w * 4), int(w * 5), w * 2, 5, yaw=float(r.uniform(-50, 50)), pitch=16); q = int(r.integers(3))
            for i in range(4): t = i / 3; [c.tube([(-w, w * (.1 + .2 * t), w * .4 * e * (.5 + .5 * t)), (w * .5, w * .2 * t, w * .45 * e * (.5 + .5 * t)), (w * 1.3, w * (.1 + .3 * t), 0)], [w * .12], ('wood', 'navy', 'red')[q] if i < 3 else 'cream') for e in (-1, 1)]
            c.tube([(0, 0, 0), (w * .1, w * 2, 0)], [w * .09, w * .05], 'wood'); c.tube([(0, w * 1.5, -w * .6), (0, w * 1.5, w * .6)], [w * .06], 'wood'); stand(s, done(c), x, y, 1, tint=EVE * .94, shadow=.3)
    s.glow(170, 116, 260, 130, '54b8f4', .5); c = ship.ship(ship.ALL[:9], legs=False, turn=-4, name=True); stand(s, (ship.finish(c), 150, 162), 340, 200, 1); dark(s, 344, 394, .12); return s


def lighthouse():
    """The first ship for years, and somebody who has kept a lamp on for it."""
    s = grass(sky(10), 250); stand(s, tower(), 110, 330, 2, tint=EVE); beam(s, 110, -10, .4, .08, .3); c = ship.ship(ship.ALL[:9], turn=ship.TURN, legs=False, name=True); c.cut(ship.ROW); stand(s, (ship.finish(c), 150, ship.ROW), 462, 296, 1, tint=EVE); s.sprite(ship.earth(), 150, 10, 462, 296, tint=EVE)
    big(s, keeper(), 278, 384, 3, True); big(s, tau(draw=hero.draw_daybreak), 556, 384, 3, True); big(s, riva('away'), 470, 384, 3, True); dark(s, 348, 394, .12); return s


def helmet():
    """On a cushion behind glass, and somebody knows it rather well."""
    s = soften(grass(sky(4), 270), 3); s.a *= np.array([.62, .6, .74], np.float32); s.glow(330, 170, 420, 380, 'ffd890', .45)
    c = Canvas(130, 130, 65, 8, yaw=-20, pitch=9); c.hull((0, 11, 0), slab(30, 11, 18, 2), 'wood'); c.hull((0, 23, 0), slab(33, 1.8, 21, 1), 'brass'); c.blob((0, 28, 0), (21, 5, 13), 'red'); c.blob((-16, 28, 9), 3, 'gold'); c.blob((16, 28, 9), 3, 'gold')
    c.blob((0, 48, 0), (17, 17, 16), 'brass'); c.hull((0, 34, 0), drum(2.4, 18, 20, 16), 'brass'); D = rot('y', -90); c.hull((3, 49, 14), disc(1.8, 10, 20), 'cream', R=D); c.hull((3, 49, 16), disc(1, 7.6, 20), 'deep', R=D)
    for a in np.arange(6) * 1.047: c.blob((3 + 9 * np.cos(a), 49 + 9 * np.sin(a), 16.4), 1.1, 'brass')
    c.tube([(0, 64, 0), (0, 72, -2), (-8, 80, -4)], [2.4, 1.6], 'red')
    for x in (-28, 28):
        for z in (-16, 16): c.tube([(x, 24, z), (x, 94, z)], [1], 'brass')
    c.hull((0, 96, 0), slab(31, 1.8, 19, 1), 'brass'); stand(s, done(c), 324, 384, 3); yy, xx = grid(); m = (np.abs(xx - 324) < 90) & (yy > 104) & (yy < 306); q = m & (np.abs(xx + yy * .6 - 400) < 12); s.a[q] = np.minimum(s.a[q] + .16, 1)
    c = Canvas(90, 60, 45, 6, yaw=0, pitch=14)                          # somebody still comes by every day
    for x, q in ((-24, 0), (2, 1), (26, 0)):
        c.hull((x, 5, 6), drum(5, 4, 12, 5.4), ('white', 'turq')[q])
        for i, a in enumerate((-.75, .05, .8)):
            e = np.array([x + 11 * np.sin(a), 14 + 11 * np.cos(a) + (i == 1) * 4, 9 + 2 * i]); m = ('coral', 'gold', 'white')[(i + q) % 3]; c.tube([(x, 9, 6), e], [1], 'leaf'); c.blob(e - (0, 6, 1), (3.4, 1.5, 1), 'leaf')
            for t in np.arange(5) * 1.257: c.blob(e + (3.7 * np.sin(t), 3.7 * np.cos(t), 0), (2.7, 2.7, 1.3), m, new=t == 0)
            c.blob(e + (0, 0, 1.6), 1.9, 'brass' if m != 'gold' else 'bark')
    stand(s, done(c), 324, 412, 3); big(s, keeper('point'), 104, 408, 4, True); big(s, riva('away'), 560, 400, 4, True); dark(s, 352, 398, .12); return s


def headscarf():
    """Hats are polite here, and red cloth can be anything."""
    s = soften(grass(sky(8), 264), 2.6); big(s, riva('away'), 176, 396, 4, tint=EVE); big(s, tau(i=3), 330, 396, 4, tint=EVE); big(s, keeper('jersey', yaw=-30), 540, 408, 4, tint=EVE); s.glow(330, 150, 300, 240, 'ffe0a0', .22); dark(s, 354, 398, .12); return s


def table(w=70):
    c = Canvas(w * 2 + 30, 60, w + 15, 6, yaw=0, pitch=12); c.hull((0, 30, 0), slab(w, 2.4, 17), 'wood')
    for x in (-w + 8, w - 8): c.hull((x, 14, 0), slab(2.6, 14, 12), 'bark')
    return c


def soup():
    """He came for the soup. The bucket he sits in is his own."""
    s = soften(grass(sky(4), 280), 3); s.a *= np.array([.80, .76, .86], np.float32); s.glow(320, 200, 520, 320, 'ffd890', .3); img, ox, oy = person('puddle', 'idle', 0); big(s, (img, ox, oy), 316, 352, 3)
    c = table(96)
    for x in (-66, -30, 34, 70): c.blob((x, 36, 3), (8, 4.6, 7), 'white'); c.hull((x, 39.4, 3), drum(1.4, 7.4, 16), 'white', new=False); c.hull((x, 41, 3), drum(.4, 6.2, 16), 'coral' if x != -30 else 'dark')
    big(s, done(c), 320, 416, 3); big(s, keeper(None, look='cross'), 66, 400, 3, True); big(s, tau(), 588, 396, 3, True); dark(s, 352, 398, .12); return s


def bench():
    """A bench with antlers. It has nothing against company."""
    s = place('moss', rays=.8); s.a *= np.array([.84, .84, .94], np.float32); s.glow(320, 150, 460, 360, 'e0ffb0', .24)
    c = Canvas(200, 170, 92, 8, yaw=-14, pitch=9)
    for x in (-44, 40):
        for z in (-9, 9): c.tube([(x, 24, z), (x - 3, 1, z)], [3.6, 2.8], 'bark')
    for z in (-10, -3, 4, 11): c.tube([(-56, 27, z), (52, 27, z)], [3], 'wood' if z % 2 else 'bark')
    for y in (39, 47, 55): c.tube([(-54, y, -13), (50, y, -13)], [3], 'wood')
    for x in (-50, 46): c.tube([(x, 27, -12), (x, 62, -14)], [3], 'bark')
    c.tube([(50, 28, 0), (62, 52, 0), (68, 78, 0)], [11, 9, 8], 'bark'); c.blob((74, 88, 0), (13, 9.6, 9), 'wood'); c.blob((86, 84, 0), (8, 6, 6), 'wood', new=False); c.blob((93, 85, 0), 2.4, 'dark'); c.dot((79, 90, 9), 4, 1, hexc('2c1620'))
    for e in (-1, 1):
        c.tube([(66, 96, 4 * e), (58, 112, 10 * e), (64, 130, 14 * e)], [2.6, 1.8], 'bark'); c.tube([(58, 112, 10 * e), (44, 122, 12 * e)], [1.8, 1.1], 'bark'); c.tube([(61, 121, 12 * e), (74, 134, 12 * e)], [1.6, 1], 'bark')
        for x, y in ((64, 131), (44, 123), (75, 135), (52, 118)): c.blob((x, y, 12 * e), 4.6, 'leaf')
    c.tube([(-54, 30, 0), (-64, 38, 0)], [5, 3], 'bark'); c.blob((-66, 41, 0), 4.6, 'leaf'); stand(s, done(c), 300, 384, 3, shadow=.3)
    big(s, tau('sit', draw=hero.draw_splinter), 190, 344, 3); big(s, riva('sit'), 316, 344, 3); dark(s, 356, 398, .12); return s


def deep():
    """Forty-one harbours, and the one who dug them sits down for the first time."""
    s = place('quarry', rays=.6); img, ox, oy = person('quarryking', 'down', 1); big(s, (img, ox, oy), 236, 384, 3, True); big(s, tau(draw=hero.draw_splinter), 470, 384, 3, True); big(s, riva('away'), 566, 384, 3, True); s.glow(236, 200, 420, 300, 'ffe0a0', .2); dark(s, 352, 398, .12); return s


def tubship(s, x, y, k, anim='idle', i=0): big(s, person('puddle', anim, i), x, y, k)


def gulls():
    """He has all of them on his side, because he feeds them."""
    s = sky(-20, .5, 'quarry'); s.layer('quarry_ground', 166, 320, tint=np.array([.96, .9, .98], np.float32)); r = np.random.default_rng(3); pts = [(150 + 34 * i, 60 + int(26 * np.cos(i * 1.7)) - int(22 * np.sin(np.pi * i / 10))) for i in range(11)]; yy, xx = grid()
    for x, y in pts:
        for t in np.linspace(0, 1, 60): X, Y = int(x + (320 + (x - 320) * .36 - x) * t), int(y + (196 - y) * t); s.a[Y:Y + 2, X:X + 2] = hx('5c4c5c')
    tubship(s, 320, 336, 3)
    for x, y in pts: gull(s, x, y, 3, (x // 34) % 2 == 0)
    for _ in range(9): gull(s, int(r.uniform(20, 620)), int(r.uniform(150, 320)), 2, r.random() < .5)
    dark(s, 346, 396, .12); return s


def nest():
    """The highest place of all. Two chairs, and no wind at all."""
    s = sky(40, .5, 'mast'); yy, xx = grid(); n = noise(480, 640, 60, 4, 8); m = yy > 316 + 20 * (n - .5) * 2; s.a[m] = ramp(np.clip((yy - 306) / 90 + (n - .5), 0, 1), [(0, 'f0c8b8'), (.4, 'a898c0'), (1, '4c4878')])[m]; s.a = s.a.astype(np.float32); s.glow(320, 150, 640, 300, 'ffc890', .25)
    c = Canvas(210, 130, 105, 8, yaw=0, pitch=12); c.tube([(0, 0, -6), (0, 124, -6)], [6, 4], 'wood')
    c.hull((0, 21, 0), drum(2.6, 78, 24), 'bark'); c.hull((0, 24, 0), drum(1.6, 80, 24), 'wood'); stand(s, done(c), 320, 402, 3)
    img, ox, oy = person('oldcaptain', 'idle', 0); big(s, (img, ox, oy), 452, 336, 3); big(s, tau(draw=hero.draw_splinter), 192, 336, 3)
    c = Canvas(210, 60, 105, 8, yaw=0, pitch=12); c.tube([(80 * np.cos(a), 34, 34 * np.sin(a)) for a in np.linspace(.15, 2.99, 17)], [2.4], 'wood')
    for a in np.linspace(.15, 2.99, 11): c.tube([(80 * np.cos(a), 10, 34 * np.sin(a)), (80 * np.cos(a), 34, 34 * np.sin(a))], [2], 'bark')
    stand(s, done(c), 320, 402, 3); dark(s, 334, 390, .12); return s


def half(side, edge):
    """Woven cloth that hangs from a hand: long folds run away from it, and threads stand out where it was torn."""
    c = Canvas(200, 150, 100, 62, yaw=0, pitch=0); rows, cols = 30, 34; hand = np.array([side * 50, 17.])
    def at(i, j):
        t, v = j / (cols - 1), i / (rows - 1); y = 46 - 92 * v; x = side * edge(y) + side * t * (62 + 7 * np.sin(v * 3 + .4)); y -= 15 * np.sin(np.pi * min(abs(x - hand[0]) / 70, 1)) * (1 - v) * .8 - 3 * np.sin(x * .09 + side) * v; return x, y
    def fold(x, y): d = np.array([x, y]) - hand; a = np.arctan2(d[0] * side, -d[1]); return np.cos(a * 9 + .5) * min(np.hypot(*d) / 26, 1)
    for i in range(rows - 1):
        for j in range(cols - 1):
            p = [at(i, j), at(i, j + 1), at(i + 1, j + 1), at(i + 1, j)]; mx, my = np.mean(p, 0); s = fold(mx, my); weave = .10 * ((i + j) % 2) - .05; rim = i == rows - 2 or i == 0
            c.poly([(x, y, 3 * fold(x, y)) for x, y in p], 'cloth' if not rim else 'hem', normal=(-.75 * s + weave, .28 + weave, .75), new=i == 0 and j == 0)
    for y in np.arange(-42, 36, 3.1): x = side * edge(y); c.tube([(x + side * 1, y, 1), (x - side * (1.6 + 1.6 * abs(np.sin(y * 1.9))), y - 1.1, 1.4)], [.5], 'hem', new=False)
    return c


def halves():
    """His hand and hers, and two pieces of red cloth: what one of them lacks at the edge stands out at the other."""
    s = soften(sky(60, .4, 'mast'), 4); s.a *= np.array([.62, .58, .74], np.float32); s.glow(320, 200, 620, 420, 'ffb880', .42); tear = lambda y: 5.5 * np.sin(y * .10 + .6) + 3 * np.sin(y * .27) + 1.4 * np.sin(y * .71)
    for side, x in ((-1, 286), (1, 354)):
        c = half(side, lambda y: side * tear(y)); wrist, arm = np.array([side * 66, 8, 12.]), np.array([side * 96, -26, 10.])
        if side < 0: c.tube([arm, wrist], [11, 8.6], 'turq'); c.tube([wrist - (4, 4, 0), wrist], [9.6], 'white'); hand = 'brown'
        else:
            c.tube([arm, wrist], [10, 8], 'plate'); hand = 'plate'
            for k in (.12, .42, .72): p = arm + (wrist - arm) * k; c.tube([p, p + (wrist - arm) * .07], [11 - 2 * k], 'steel')
            c.blob(wrist, (8.4, 8.4, 8), 'joint'); c.blob(arm + (wrist - arm) * .5 + (0, 2, 10), 2.4, 'turq')
        c.blob((side * 54, 16, 13), (9.4, 8.6, 7), hand)
        for i in range(4):
            y = 22.5 - 4.9 * i; c.tube([(side * 50, y, 17), (side * 41, y + .8, 17.6)], [2.8], hand, new=True); c.tube([(side * 41, y + .8, 17.6), (side * 35, y - .6, 14)], [2.5], hand, new=side > 0)
            if side > 0: c.blob((side * 41, y + .8, 18.4), 2.5, 'joint')
        c.tube([(side * 55, 24, 15), (side * 46, 30, 14)], [3, 2.6], hand)
        stand(s, done(c), x, 226, 3)
    dark(s, 356, 398, .12); return s


def shore(water):
    """The lake where she fought: the same place in both pictures, so that everybody sees what is gone."""
    s = place('lake', rays=.35 if water else .1, show=lambda x, k: k < .47 or k > .55 and x < 100)
    s.a *= np.array([1.06, .84, .86] if water else [1.05, .98, .92], np.float32); s.a = np.minimum(s.a + hx('e08870' if water else 'c8a8a0') * np.interp(np.arange(480), [60, 236, 260], [0, .42 if water else .30, .1])[:, None, None], 1).astype(np.float32); return s


def afloat(s, who, x, y, k, line, flip=False):
    """Somebody whose lower part is below the line."""
    keep = s.a.copy(); big(s, who, x, y, k, flip); s.a[line:] = keep[line:]


def thaw():
    """For one evening there is a lake. She rocks on it, the sailor is on land, and the hare has found a wave."""
    s = shore(True); yy, xx = grid(); pool(s, 320, 320, 262, 76); lap = ((xx - 320) / 262) ** 2 + ((yy - 320) / 76) ** 2; queen = person('lakequeen', 'idle', 0); img, ox, oy = queen
    under = s.a.copy(); s.sprite(img[::-1], ox, img.shape[0] - oy, 326, 290, 3, tint=np.array([.62, .6, .95], np.float32), alpha=.42); out = (lap > .97) | (yy < 312); s.a[out] = under[out]; afloat(s, queen, 326, 334, 3, 312)
    for y, w, c in ((310, 112, 'fff8f0'), (318, 90, 'd8c8e8'), (326, 128, 'a8a8d8'), (338, 70, '90a0d8')):    # rings in the water around her
        for x in range(326 - w, 326 + w, 2):
            if np.sin(x * .16 + y) > -.35 or y == 310: s.a[y:y + 2, x:x + 2] = hx(c)
    s.glow(326, 210, 620, 300, 'ffb888', .30); stand(s, person('frozensailor', 'idle', 0), 74, 306, 2, True, shadow=.35)
    for j in range(22):                                                                                   # a wave as high as a hare, and it leans over
        t = j / 21; x = 508 + 2 * j; top = 306 - int(36 * t ** 1.6) // 2 * 2; s.a[top:308, x:x + 2] = hx('4c84c4'); s.a[top:top + 4, x:x + 2] = hx('a8e0f0'); s.a[306:308, x:x + 2] = hx('f4fcff')
    for x, y, w in ((534, 268, 16), (526, 270, 12), (522, 274, 8), (520, 280, 6), (522, 286, 4), (538, 264, 10)): s.a[y:y + 6, x:x + w] = hx('f4fcff')
    for x, y in ((514, 262), (524, 256), (540, 254), (510, 282)): s.a[y:y + 4, x:x + 4] = hx('d8f4ff')
    stand(s, person('snowhare', 'idle', 1), 592, 316, 2, shadow=.3); dark(s, 356, 398, .13); s.a = s.a.astype(np.float32); return s


def mud():
    """The next morning. The tracks of a tub lead away, and beside them lies a teaspoon."""
    s = shore(False); yy, xx = grid(); lap = ((xx - 320) / 262) ** 2 + ((yy - 320) / 76) ** 2; n, f = noise(480, 640, 60, 4, 21), noise(480, 640, 9, 2, 22); m = lap < 1; v = np.clip(.46 + (n - .5) * .9 + (f - .5) * .4 + .10 * np.sin(yy / 4 + 5 * n), 0, 1)
    s.a[(lap < 1.05) & ~m] = hx('b89c94'); s.a[m] = ramp(v, [(0, '4c3440'), (.45, '7c5450'), (.8, 'a47c6c'), (1, 'ccA494'.lower())])[m]
    for x, y, w, h in ((150, 352, 34, 5), (336, 264, 26, 4), (500, 300, 24, 4), (404, 372, 40, 5)): q = ((xx - x) / w) ** 2 + ((yy - y) / h) ** 2 < 1; s.a[q] = hx('9c98bc'); q &= yy < y; s.a[q] = hx('c4bcd4')
    way = lambda t: (360 + 116 * t + 24 * np.sin(t * 4.4), 352 - 98 * t ** .72, 1 - .68 * t)                    # of the tub, from the middle up to the edge
    for t in np.linspace(0, 1, 300):
        x, y, k = way(t)
        for e in (-1, 1): X, Y = int(x + e * 30 * k) // 2 * 2, int(y + e * 3 * k) // 2 * 2; w = max(int(11 * k) // 2 * 2, 2); s.a[Y:Y + 4, X:X + w] = hx('2c1824'); s.a[Y:Y + 4, X - 2:X] = hx('d8b4a0')
    for i in range(12):
        x, y, k = way(i / 11.5); h = int(9 * k) // 2 * 2
        for e in (-1, 1): X, Y = int(x + e * 48 * k) // 2 * 2, int(y) // 2 * 2; s.a[Y:Y + h // 2 + 2, X:X + h + 2] = hx('3c2430'); [s.a.__setitem__((slice(Y - 4, Y), slice(X + j, X + j + 2)), hx('3c2430')) for j in range(0, h + 2, 4)]
    r = np.random.default_rng(4)
    for _ in range(34): x, y, k = way(r.uniform(0, .95)); X, Y, q = int(x + r.normal(0, 16 * k)) // 2 * 2, int(y + r.normal(0, 4)) // 2 * 2, max(int(8 * k * r.uniform(.4, 1)) // 2 * 2, 2); s.a[Y:Y + q, X:X + q] = hx('d8e4f8'); s.a[Y:Y + 2, X:X + 2] = hx('ffffff')   # and foam
    s.a = s.a.astype(np.float32); afloat(s, person('lakequeen', 'idle', 0), 208, 350, 3, 330, True)
    for x in range(94, 326, 2): h = int(4 + 4 * np.sin(x * .13) + 3 * np.sin(x * .31)) // 2 * 2; s.a[326 - h:334, x:x + 2] = hx('5c3c44'); s.a[326 - h:328 - h, x:x + 2] = hx('a47c6c')
    big(s, keeper('point'), 588, 370, 3); c = Canvas(60, 40, 30, 14, yaw=0, pitch=10); c.tube([(-14, 5, 0), (8, 1, 0)], [1.3], 'silver'); c.blob((-18, 6, 0), (5.4, 3.4, 1.8), 'silver', R=rot('z', -10)); stand(s, done(c), 462, 350, 2); dark(s, 358, 398, .13); return s


def choir():
    """On the lawn, before the lighthouse, and for the first time somebody sings the gap."""
    s = grass(sky(10), 262); s.a *= np.array([.74, .72, .94], np.float32); stand(s, tower(), 560, 330, 2, tint=EVE * .9); beam(s, 560, -10, 2.6, .1, .3)
    for i, (co, h, ha) in enumerate((('red', 'cream', 'bark'), ('turq', 'red', 'silver'), ('leaf', 'navy', 'bark'), ('navy', 'cream', 'silver'), ('red', 'gold', 'bark'))): stand(s, folk(co, h, None, 1., ha, 26, 'sing' if i != 2 else 'shut', **kind(i)), 150 + 82 * i, 330 - (i % 2) * 14, 2, tint=EVE * (.9 if i % 2 else 1))
    stand(s, folk('dark', 'red', 'up', 1., 'silver', -34, build='bent', gear='fork'), 56, 392, 3); wave_bubble(s, 300, 118, 1.5); dark(s, 352, 398, .12); return s


def crowd(s, y, hats=True, skip=()):
    coats = ('red', 'turq', 'navy', 'coral', 'leaf', 'navy', 'red', 'turq'); hat = ('cream', 'red', 'gold', 'navy', 'cream', 'red', 'gold', 'navy')
    for i in range(8):
        if i in skip: continue
        stand(s, folk(coats[i], hat[i], 'bucket' if hats else 'hat', 1., ('bark', 'silver')[i % 2], -30 if i < 4 else 30, hatless=not hats, **kind(i) | dict(gear='scarf' if i % 3 == 0 else None)), 40 + 80 * i, y - 8 * (i % 2), 1, tint=EVE * .94, shadow=.3)


def tub():
    """Everybody has come, at a polite distance."""
    s = place('bath', rays=.8, show=lambda x, k: k > .6 or k < .43); crowd(s, 292, skip=(3, 4)); s.glow(320, 190, 420, 300, 'fff0d8', .24); tubship(s, 320, 372, 3); big(s, tau(draw=hero.draw_salt), 70, 384, 3); big(s, riva('away'), 566, 384, 3, True); dark(s, 352, 398, .12); return s


def plug():
    """Behind him a hand is already on the chain, it is his own."""
    s = soften(place('bath', rays=.8, show=lambda x, k: k < .43), 2.4); s.glow(260, 180, 480, 380, 'fff0d8', .22); big(s, person('puddle', 'idle', 2), 236, 392, 4, True); big(s, child('cup'), 520, 402, 4); dark(s, 356, 398, .12); return s


def swim():
    """Basin 41, and it is full. The hats are off."""
    s = place('quarry', rays=.7, show=lambda x, k: k < .5); yy, xx = grid(); m = yy > 262; s.a[m] = ramp((yy - 262) / 140, [(0, 'e8ccb0'), (1, '9c7480')])[m]; tile = m & ((yy - 262) % 22 < 2); s.a[tile] *= .8; s.a = s.a.astype(np.float32); crowd(s, 292, False); w = pool(s, 320, 346, 290, 46)
    c = Canvas(90, 60, 45, 20, yaw=20, pitch=16); keep = s.a.copy(); big(s, child('up'), 320, 398, 3); low = grid()[0] > 344; s.a[low] = keep[low]; s.a[344:348, 270:370] = hx('f8fcff'); s.a[352:355, 250:392] = hx('b0dcf0')
    for x, y in ((250, 322), (396, 318), (268, 298), (380, 292), (228, 340), (420, 338), (302, 270), (348, 266)): s.a[y:y + 6, x:x + 4] = hx('d8f4ff')
    s.glow(320, 330, 520, 200, 'fff0c0', .22); dark(s, 366, 404, .14); return s


def seaside(s, y=290):
    """The planks of the jetty from the side, and the water below them."""
    yy, xx = grid(); m = yy > y - 34; pool(s, 320, y + 60, 620, 100); s.a[(yy > y) & (yy < y + 16)] = hx('8c5c50'); s.a[(yy > y) & (yy < y + 4)] = hx('d8a078')
    for x in range(20, 640, 26): s.a[y + 4:y + 16, x:x + 2] = hx('5c3c44')
    for x in (60, 220, 420, 580): s.a[y + 16:y + 110, x:x + 14] = hx('54384c'); s.a[y + 16:y + 110, x:x + 4] = hx('a87468')
    s.a = s.a.astype(np.float32)


def jetty():
    """Two who look at a sea as large as a swimming bath."""
    s = sky(10); s.a[:] *= np.array([.9, .86, 1.], np.float32); seaside(s, 300); s.glow(130, 170, 420, 300, 'ffc890', .25); big(s, tau('sit', draw=hero.draw_salt), 392, 320, 3, True); big(s, keeper(None, sit=True), 250, 320, 3, True); s.glow(320, 130, 300, 200, 'ffe8b0', .1); dark(s, 356, 398, .14); return s


def lamp():
    """The room at the top of the lighthouse. They have known each other for longer than the lamp."""
    s = sky(60, .3); s.a *= np.array([.5, .46, .72], np.float32); yy, xx = grid()
    for x in (24, 172, 460, 608): s.a[:320, x:x + 10] = hx('241c38'); s.a[:320, x:x + 3] = hx('6c5c7c')
    for y in (18, 306): s.a[y:y + 14] = hx('241c38'); s.a[y:y + 3] = hx('6c5c7c')
    m = yy > 320; s.a[m] = ramp((yy - 320) / 70, [(0, '9c6450'), (1, '3c2840')])[m]; s.a = s.a.astype(np.float32)
    c = Canvas(90, 130, 45, 8, yaw=0, pitch=8); c.hull((0, 9, 0), drum(9, 17, 20, 13), 'dark'); c.hull((0, 20, 0), drum(2, 19, 20), 'brass'); c.hull((0, 52, 0), drum(29, 14, 20), 'pane')
    for y in (30, 41, 52, 63, 74): c.hull((0, y, 0), drum(1.4, 17, 20), 'ice')
    c.hull((0, 84, 0), drum(3, 19, 20, 14), 'brass'); c.hull((0, 93, 0), drum(6, 12, 16, 4), 'brass'); stand(s, done(c), 320, 392, 3); s.glow(320, 226, 760, 520, 'fff0a8', .6)
    big(s, keeper(None), 118, 396, 3, True); big(s, person('oldcaptain', 'idle', 0), 532, 392, 3); dark(s, 356, 398, .14); return s


def turtle():
    """A hill with a wood and a jetty on it, and it has opened one eye."""
    s = grass(sky(4), 268); c = Canvas(230, 140, 100, 14, yaw=22, pitch=8); RX, RY, RZ = 66, 54, 48; dome = lambda a, b, k=1.: np.array([RX * np.cos(a) * np.cos(b), 12 + RY * np.sin(b), RZ * np.sin(a) * np.cos(b)]) * (k, 1 if k == 1 else k, k)
    c.blob((0, 12, 0), (RX - 3, RY - 3, RZ - 3), 'moss'); r = np.random.default_rng(6)
    for b, n, off, big_ in ((.18, 12, 0, 1.), (.62, 9, .3, 1.02), (1.04, 5, .1, 1.)):                        # large plates, with moss in the joints
        for i in range(n):
            a = off + i * 2 * np.pi / n; w, t = 2 * np.pi / n * .43, .20 * big_
            for q, m, k in ((1., 'mud', 1.03), (.66, 'plate7', 1.055), (.34, 'plate8', 1.075)): c.poly([dome(a + w * q * x, b + t * q * y, k) for x, y in ((-1, -.55), (-.62, -1), (.62, -1), (1, -.55), (1, .55), (.62, 1), (-.62, 1), (-1, .55))], m, new=q == 1)
    for q, m, h in ((22, 'mud', 1.5), (15, 'plate7', 2.6), (8, 'plate8', 3.4)): c.hull((0, 12 + RY - 1, 0), drum(h, q + 3, 7, q), m)
    for i in range(16): t = i / 15 * 2 * np.pi; c.blob((RX * 1.04 * np.cos(t), 13, RZ * 1.04 * np.sin(t)), (8.6, 4.4, 7), 'mud', new=i % 2 == 0)
    for i in range(30): a, b = r.uniform(0, 6.28), r.uniform(.05, 1.4); c.blob(dome(a, b, 1.04), (r.uniform(2, 4.6), 1.8, r.uniform(2, 4)), 'moss' if i % 3 else 'fresh')
    for x, z, h in ((-30, 12, 15), (-8, 20, 21), (-18, -8, 22)): y = 12 + RY * (1 - (x / RX) ** 2 - (z / RZ) ** 2) ** .5; c.tube([(x, y - 3, z), (x, y + h, z)], [2.4], 'bark'); c.blob((x, y + h + 5, z), (9.6, 8, 9), 'leaf'); c.blob((x - 4, y + h + 9, z + 3), (6, 5, 5.6), 'fresh', new=False)
    # a jetty that somebody once built on a hill beside the water, and the lamp at its end
    for x in (12, 26, 40): c.tube([(x, 40, 24), (x, 63, 24)], [1.6], 'wood'); c.tube([(x, 34, 36), (x, 63, 36)], [1.6], 'wood')
    for i in range(12): c.hull((6 + 4 * i, 63.6, 30), slab(1.7, 1, 9, .3), 'wood' if i % 3 else 'bark', new=True)
    c.tube([(50, 62, 36), (50, 80, 36), (55, 81, 36)], [1.2], 'bark'); c.blob((55, 75, 36), (3.6, 4.2, 3.6), 'pane'); c.hull((55, 79.6, 36), drum(.8, 3.6, 10, 1.6), 'brass'); c.hull((55, 70.6, 36), drum(.8, 3.4, 10), 'brass')
    # neck, head and feet
    c.tube([(50, 18, 20), (70, 24, 25), (80, 30, 28)], [17, 14.6, 13.6], 'hide')
    for i in range(4): t = i / 3; e = np.array([60 + 14 * t, 22 + 6 * t, 23 + 4 * t]); c.tube([e + (2, 14.6 - t, 4), e + (6, 2, 15.4 - t), e + (4, -11, 9)], [1.7], 'hide2')
    c.blob((92, 38, 32), (20, 16.4, 16), 'hide'); c.blob((104, 31, 38), (11.4, 8.6, 9.6), 'hide', new=False); c.tube([(84, 24, 42), (98, 24.6, 47.6), (112, 28, 43)], [1.2], 'hide2')
    e = np.array([97, 41, 45.4]); c.blob(e, (7.4, 6.6, 3), 'white'); c.dot(e + (1, -1.4, 4), 6, 8, hexc('2c2430')); c.dot(e + (1, -1.4, 4), 2, 3, hexc('ffffff'), dx=-2, dy=-2)
    c.blob(e + (-1, 6.8, .6), (9.6, 4.4, 4.2), 'hide', R=rot('z', 10)); c.tube([e + (-8, -4, 2), e + (0, -7.4, 3.4), e + (7, -4.6, 2)], [1], 'hide2'); c.dot((112, 36, 42), 2, 2, hexc('1c3c30'))
    for x, z in ((-46, 42), (36, 48)):
        c.blob((x, 6, z), (18, 9.6, 12), 'hide')
        for i in range(3): c.blob((x + 11 + i * .6, 2.4, z + 3 + 4.6 * i - 4), (3.4, 2.4, 2.2), 'white')
    c.cut(c.h - c.oy + 4); stand(s, done(c), 214, 356, 3, shadow=.3); r = np.random.default_rng(8)
    for x in range(0, 420, 6): h = int(r.uniform(4, 16)) // 2 * 2; s.a[372 - h:378, x:x + 4] = hx(('3c6450', '54805c', '2c5044')[int(r.integers(3))])
    for x, k in ((572, 0),): stand(s, boathouse(k, -26), x, 292, 1, tint=EVE * .92)
    for i, x in enumerate((556, 588, 620)): stand(s, folk(('red', 'navy', 'turq')[i], ('cream', 'gold', 'red')[i], None, 1., 'bark', 30, **kind(i)), x, 356, 1, shadow=.3)
    dark(s, 356, 398, .13); return s


def whole():
    """All thirteen are back, both bunks are lit, and the lamp of the tower lies in the water."""
    s = grass(sky(4), 240); s.a *= np.array([.82, .78, .96], np.float32); stand(s, tower(), 60, 306, 1, tint=EVE); beam(s, 60, 132, -.10, .06, .5); pool(s, 320, 372, 330, 62); s.glow(330, 180, 700, 380, 'ffc890', .25); c = ship.ship(ship.ALL, yaw=-10, legs=False, name=True); img = ship.finish(c)
    m = img[::-1].copy(); keep = s.a.copy(); s.sprite(m, 150, 14, 338, 330, 2, tint=np.array([.6, .6, .9]), alpha=.4); yy, xx = grid(); out = ((xx - 320) / 330) ** 2 + ((yy - 372) / 62) ** 2 > 1; s.a[out] = keep[out]; s.sprite(img, 150, 162, 338, 330, 2)
    for t in np.linspace(0, 6.28, 240): x, y = int(338 + 306 * np.cos(t)), int(176 + 24 * np.sin(t) - 60 * np.cos(t) * .2); s.a[y:y + 4, max(x, 0):x + 4] = np.minimum(s.a[y:y + 4, max(x, 0):x + 4] * .3 + hx('ffe07c') * .8, 1) if (t < 3.14 or abs(x - 338) > 220) else s.a[y:y + 4, max(x, 0):x + 4]
    dark(s, 366, 404, .14); return s


def notice3():
    """The last one hangs on the notice board of the town."""
    s = Stage(); yy, xx = grid(); n = noise(480, 640, 90, 3, 5); s.a[:] = ramp(np.clip(.5 + .1 * np.sin(yy / 5 + 14 * n) + (n - .5) * .5, 0, 1), [(0, '4c3444'), (.5, '7c5454'), (1, 'ac7c64')]); r = np.random.default_rng(2)
    for x in range(0, 640, 128): s.a[:, x:x + 4] *= .55; s.a[:, x + 4:x + 6] *= 1.15
    for _ in range(16):
        x, y = int(r.uniform(-20, 600)) // 2 * 2, int(r.uniform(-10, 330)) // 2 * 2; w, h = int(r.uniform(60, 110)), int(r.uniform(50, 90)); X = max(x, 0); s.a[max(y, 0) + 5:y + h + 5, X + 5:x + w + 5] *= .7; s.a[max(y, 0):y + h, X:x + w] = hx(('e0cca8', 'c8d0d8', 'e4c8b0')[int(r.integers(3))]) * .72
        for j in range(3): s.a[y + 14 + 12 * j:y + 16 + 12 * j, X + 8:max(x + w - 10 - 8 * j, 0)] = hx('6c5c6c')
    x0, y0, x1, y1 = 144, 34, 498, 330; s.a[y0 + 8:y1 + 8, x0 + 8:x1 + 8] *= .5; s.a[y0:y1, x0:x1] = hx('f8f0dc'); s.a[y1 - 4:y1, x0:x1] = hx('d0c4b0'); ink = '3a2a4c'; mid = (x0 + x1) // 2
    s.text('Notice 3 of 3', mid, y0 + 26, ink, 3, None, True)
    for y in (y0 + 12, y0 + 58): s.a[y:y + 2, x0 + 16:x1 - 16] = hx('58486c')
    for j, t in enumerate(('Case 400', 'starts again', 'tomorrow.')): s.text(t, mid, y0 + 84 + 34 * j, ink, 3, None, True)
    s.a[y0 + 198:y0 + 200, x0 + 16:x1 - 16] = hx('a898a0'); s.text('Last notice', x0 + 24, y0 + 226, ink, 2, None)
    d = np.hypot(xx - 430, yy - 280); s.a[(np.abs(d - 34) < 2.4) | (np.abs(d - 27) < 1.4)] = hx('c83848'); s.text('400', 430, 274, 'c83848', 2, None, True); d = np.hypot(xx - mid, yy - y0 - 6); s.a[d < 8] = hx('c83848'); s.a[np.hypot(xx - mid - 2, yy - y0 - 3) < 3] = hx('ffb0a0'); s.a = s.a.astype(np.float32); return s


ALL = ('seabed', 'lighthouse', 'helmet', 'headscarf', 'soup', 'bench', 'deep', 'gulls', 'nest', 'halves', 'thaw', 'mud', 'choir', 'tub', 'plug', 'swim', 'jetty', 'lamp', 'turtle', 'whole', 'notice3')
