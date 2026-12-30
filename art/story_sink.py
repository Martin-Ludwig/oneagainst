"""The stills of the forty-third act: across a grey sea to an old lady who has still seen the sun.

The other spoon has the leaf of a laurel for a sail, and nobody explains it. In her pocket Riva has Ember, at the end Dot."""
from story_spoon import *
import bottlebrush, forkpirate, plugboss, scene_sink as SK, soapbubble, spongeboss
from scene_sink import C as C_

for m_ in (SK.low.SEA,): story_evenfield.MATS |= {k: v for k, v in m_.items() if k not in story_evenfield.MATS}
_there = there


def there(p, kind='', **kw): SK.low.SCRIPT = 'scene_sink.py'; return _there(p, kind, **kw)
def sea_(kind='', b=0): s = there('plates', kind); return soft(s, b) if b else s
def whirl_(kind='', b=0): s = there('whirl', kind); return soft(s, b) if b else s


def water(s, top=286, a='7c88b0', b='262e50'):
    """The grey sea in front."""
    X, Y = XY(); n = noise(480, 640, 60, 3, 5) - .5; q = Y > top + 2 * np.sin(X / 31); s.a[q] = ramp(clip((Y - top) / 130 + .16 * n), [(0, a), (1, b)])[q]; [s.a.__setitem__(q & (np.abs(Y - y - 2.4 * np.sin(X / 23 + y)) < 1.2) & (np.sin(X * .03 + y) > .1), hx('b4c0dc')) for y in range(top + 10, 350, 15)]; return f32(s)


def foam_(s, x, y, w, h, seed=1):
    """A heap of foam."""
    X, Y = XY(); r = np.random.default_rng(seed); B = []
    for i in range(int(w * h / 130)): u = r.uniform(-1, 1); v = r.uniform(0, 1) * (1 - abs(u) ** 1.7); B.append((v, x + u * w / 2, y - v * h, r.uniform(9, 19) * (1 - .3 * v)))
    for _, bx, by, q in sorted(B, reverse=True): ell_(s, bx, by, q, q, '7c8cb8'); ell_(s, bx - .6, by - 1, q - 2, q - 2, 'c0cee8'); ell_(s, bx - q * .24, by - q * .30, q * .56, q * .54, 'f0f6ff')
    return f32(s)


def crewed(s, x, y, k, who, flip=1, leaf='4c8c50'):
    """Somebody stands in a spoon. who: pictures with their place and size, drawn before the edge of the bowl."""
    spoonboat(s, x, y, k, leaf, flip); X, Y = XY(); keep = s.a.copy(); [pic(s, im, x + dx, y - 1 * k + 8, k_, fl) for im, dx, k_, fl in who]; m = (np.hypot((X - x) / (23.6 * k), (Y - y + 3 * k) / (9.6 * k)) < 1) & (Y > y - 6 * k) | (Y > y + 5 * k); s.a[m] = keep[m]; return f32(s)


def sink_mind_your_head():
    """That is their sink. For her it is the sea."""
    s = sea_(b=2); water(s, 292); spoonboat(s, 80, 296, .8, '8ca458', -1); crewed(s, 356, 322, 2.6, ((riva_s('rest', 1, rider='ember'), -112, 2, False), (tau_s('rest', 1), -46, 2, False), (sm('speck', 'talk', 0), 82, 2, False)), leaf='4c8c50'); return done(f32(s))


def sink_giants_are_nice():
    """He tells it with both arms, and the crew listens politely."""
    s = sea_(b=3); dim(s, .9); X, Y = XY(); s.a[Y > 316] = hx('343c5c'); q = np.hypot((X - 330) / 380, (Y - 340) / 44) < 1; s.a[q] = hx('8c98b8'); s.a[np.hypot((X - 330) / 372, (Y - 338) / 40) < 1] = hx('c4d0e4'); f32(s)
    [pic(s, sm(w, a, i), x, y, k) for w, a, i, x, y, k in (('b', 'idle', 0, 360, 336, 2), ('d', 'hands', 0, 430, 332, 2), ('c', 'idle', 1, 566, 334, 2), ('speck', 'idle', 0, 498, 350, 3))]; pic(s, riva_s('rest', 1, rider='ember'), 78, 346, 3); pic(s, tau_s('raise', -1), 214, 350, 3); return done(f32(s))


def sink_washing_up():
    """A column of water falls from above, and foam piles up."""
    s = sea_('down', 2); X, Y = XY(); w = 58 + 9 * np.sin(Y / 40); q = np.abs(X - 410) < w; s.a[q] = ramp(clip(.5 + .4 * np.sin((X - 410) / 9 + 1.2 * np.sin(Y / 50))), [(0, '7ca4d4'), (.6, 'b8d8f4'), (1, 'f8fcff')])[q]; s.a[(np.abs(np.abs(X - 410) - w) < 2)] = hx('5c80b4'); f32(s); water(s, 296); foam_(s, 410, 318, 380, 120, 7); s.glow(410, 180, 200, 180, 'e0f0ff', .3); f32(s); crewed(s, 118, 326, 1.9, ((riva_s('rest', 1, nod=-12), -22, 2, False), (tau_s('rest', 1, nod=-14), 30, 2, False))); return done(f32(s))


def sink_hand_over():
    """Hand over your ship. Where is your own? Nobody talks about that."""
    s = sea_(); pic(s, foe(forkpirate, 'raise', -1), 462, 350, 2); return done(f32(two(s, 92, rider='ember')))


def sink_not_scrubbed():
    """He had a bath in the soup, and one can see that."""
    s = whirl_(); pic(s, foe(bottlebrush), 462, 348, 2); return done(f32(two(s, 92, rider='ember')))


def sink_come_in():
    """A pan that soaks, and on it a lighthouse made of a pepper pot."""
    s = whirl_(b=5); dim(s, .84); X, Y = XY(); water(s, 300); rect(s, -10, 262, 480, 336, '14162a'); rect(s, -10, 266, 476, 334, '2c3048'); rect(s, -10, 266, 476, 274, '7480a0'); rect(s, 476, 278, 660, 298, '3c2820'); rect(s, 476, 280, 660, 288, '94684c'); foam_(s, 60, 270, 90, 26, 3); f32(s)
    x = 312; q = (np.abs(X - x) < 48 - (262 - Y) * .06) & (Y > 84) & (Y < 264); s.a[(np.abs(X - x) < 51 - (262 - Y) * .06) & (Y > 82) & (Y < 264)] = hx('1c2040'); s.a[q] = ramp(clip(.86 - (X - x + 48) / 110), [(0, '6c7898'), (.6, 'c4d0e4'), (1, 'fcfeff')])[q]; [s.a.__setitem__(q & (np.abs(Y - y - 3 * np.cos((X - x) / 34)) < 9), hx('3c5898')) for y in (118, 176)]
    ell_(s, x, 84, 56, 36, '1c2040'); ell_(s, x, 83, 52, 32, '8c98b8'); ell_(s, x - 12, 74, 32, 18, 'dce4f0'); rect(s, x - 60, 82, x + 60, 94, '1c2040'); rect(s, x - 57, 84, x + 57, 91, 'd8a840'); [ell_(s, x + dx, y, 3.4, 2.6, '1c2040') for dx, y in ((-22, 64), (-4, 60), (14, 62), (-12, 73), (6, 72), (28, 72))]
    for g, c in ((3, '241824'), (0, '7c5438')): s.a[(np.abs(X - x) < 17 + g) & (Y < 264) & ((Y > 222) | (np.hypot((X - x) / (17 + g), (Y - 222) / (17 + g)) < 1))] = hx(c)
    s.a[(np.abs(X - x) < 1) & (Y > 206) & (Y < 262)] = hx('5c3c28'); ell_(s, x + 9, 238, 2.6, 2.6, 'f4cc50'); ell_(s, x, 146, 12, 12, '241824'); ell_(s, x, 146, 9, 9, 'fcc860'); s.glow(x, 146, 60, 50, 'ffc868', .4); f32(s); pic(s, riva_s('rest', 1, rider='ember'), 92, 264, 2); pic(s, tau_s('rest', 1), 164, 264, 2); return done(f32(s))


def room_(s, light=.9):
    """Inside the lighthouse: a round wall of china, light that falls through the holes of the lid, a shelf, and a picture."""
    X, Y = XY(); n = noise(480, 640, 70, 3, 9) - .5; s.a[:] = ramp(clip(.74 - np.abs(X - 260) / 640 + .10 * n - Y / 1500), [(0, '3c4468'), (.5, '8c98b8'), (1, 'd8deea')]); [s.a.__setitem__(np.abs(Y - y - 16 * np.cos((X - 320) / 260)) < 11, s.a[np.abs(Y - y - 16 * np.cos((X - 320) / 260)) < 11] * np.array((.46, .58, .94), np.float32)) for y in (30, 262)]; q = Y > 306; s.a[q] = ramp(clip((Y - 306) / 60 + .2 * n), [(0, '8c6c54'), (1, '3c2c34')])[q]; [s.a.__setitem__(q & (np.abs(X - 320 - (x - 320) * (1 + (Y - 306) / 90)) < 1), hx('4c3434')) for x in range(0, 660, 46)]; s.a[(Y > 304) & (Y < 308)] = hx('342430'); s.a = s.a * light; f32(s); s.glow(300, 120, 260, 200, 'ffdca0', .30); return f32(s)


def shell_(s, x, y, k=1.):
    """Half a walnut with a cushion, for whoever is too old to get up."""
    X, Y = XY(); u, v = (X - x) / k, (Y - y) / k; m = lambda g: (np.hypot(u / (74 + g), (v + 20) / (52 + g)) < 1) & (v > -26 - g) & (v < 26 + g); s.a[m(3)] = hx('241418'); s.a[m(0)] = ramp(clip(.70 - v / 90 - u / 260 + .13 * np.sin(u / 5.6 + 1.5 * np.sin(v / 8))), [(0, '4c2818'), (.5, '9c643c'), (1, 'e0ac74')])[m(0)]; q = m(0) & (v < -19); s.a[q] = hx('f0cc98'); return f32(s)


def dot_(s, x, y, k=5, i=0, **kw): pic(s, rider('dot', i, **kw), x, y - 24, k); return shell_(s, x, y, k / 5 * 1.05)


def sink_with_a_squeak():
    """It came up with a squeak, every morning at six."""
    s = room_(Stage()); s.glow(420, 180, 160, 120, 'ffe0a0', .3); f32(s); dot_(s, 434, 316, 6); pic(s, tau_s('rest', 1), 92, 372, 4); pic(s, riva_s('rest', 1, rider='ember'), 214, 370, 4); return done(f32(s))


def sink_it_had_a_handle():
    """She has a cup in her hand, and she does not go on drinking."""
    s = room_(Stage(), .8); pic(s, riva_s('sit', 0, nod=6), 238, 392, 6); X, Y = XY(); table_edge(s, 292, ('4c3430', '7c5844', 'b08868')); f32(s)
    x, y = 356, 262
    for g, c in ((3, '241828'), (0, 'e4ecf8')): s.a[(np.abs(X - x) < 25 + g - np.maximum(Y - 266, 0) * .3) & (Y > 234 - g) & (Y < 292 + g)] = hx(c); s.a[np.abs(np.hypot((X - x - 27) / 1., (Y - 262) / 1.1) - 13) < 3.4 + g] = hx(c)
    s.a[(np.abs(X - x) < 25) & (np.abs(Y - 262) < 5)] = hx('5c7cbc'); ell_(s, x, 236, 25, 6, 'b8c4dc'); ell_(s, x, 237, 20, 4, '9c5c2c'); pic(s, rider('dot', 0), 560, 300, 3); return done(f32(s))


def sink_a_hand():
    """An old picture on the wall: a hand as large as the weather. It has taken something out, and it goes."""
    s = room_(Stage(), .7); X, Y = XY(); rect(s, 92, 26, 548, 316, '2c1c20'); rect(s, 98, 32, 542, 310, 'b07c3c'); rect(s, 104, 38, 536, 304, 'e4b870'); rect(s, 114, 48, 526, 294, '3c2828'); P = (X > 118) & (X < 522) & (Y > 52) & (Y < 290); n = noise(480, 640, 26, 3, 4) - .5
    s.a[P] = ramp(clip((Y - 52) / 200 + .3 * n), [(0, '4c5478'), (.5, '8c8ca4'), (1, 'd0b8a8')])[P]; q = P & (Y > 246 + 3 * np.sin(X / 15)); s.a[q] = ramp(clip((Y - 246) / 44 + .3 * n), [(0, '6c80a0'), (1, '34405c')])[q]
    # the hand comes out of the clouds: the back of it, four fingers and a thumb hold a small round knob
    sk = lambda a, b, w, g: s.a.__setitem__(P & (seg(X, Y, a, b) < w + g), hx('5c3830' if g else 'c8946c'))
    for g in (3, 0): [sk(a, b, w, g) for a, b, w in (((424, 60), (384, 104), 42), ((372, 104), (318, 158), 15), ((388, 118), (336, 180), 15), ((404, 130), (358, 192), 14), ((416, 136), (380, 194), 12), ((352, 96), (304, 122), 14), ((304, 122), (296, 152), 12))]
    [s.a.__setitem__(P & (seg(X, Y, a, b) < 4), hx('ecc098')) for a, b in (((392, 70), (358, 104)), ((364, 104), (318, 148)), ((344, 94), (304, 116)))]
    [s.a.__setitem__(P & (seg(X, Y, a, b) < 1.2), hx('845040')) for a, b in (((380, 122), (330, 172)), ((396, 134), (348, 186)), ((410, 142), (370, 192)))]
    for r, c in ((25, '4c2c14'), (22, 'd8a038'), (13, 'fce08c')): s.a[P & (np.hypot(X - 304 + (22 - r) * .3, Y - 172 + (22 - r) * .3) < r)] = hx(c)
    for x, y, a in ((470, 78, 50), (420, 62, 44), (512, 96, 34), (372, 58, 30)): m = P & (np.hypot((X - x) / a, (Y - y) / (a * .5)) < 1); s.a[m] = s.a[m] * .3 + hx('dcd4dc') * .7
    # one tiny person below waves
    ell_(s, 178, 232, 5, 5, 'f8f0ec'); s.a[P & (np.abs(X - 178) < 4 + (Y - 236) * .3) & (Y > 236) & (Y < 254)] = hx('a87cc0'); s.a[P & (seg(X, Y, (180, 240), (190, 226)) < 1.8)] = hx('a87cc0'); f32(s); s.a[P] = s.a[P] * np.array((1.04, 1., .90), np.float32); return done(f32(s))


def sink_coming_with_you():
    """She packs a bag."""
    s = room_(Stage()); X, Y = XY(); rect(s, 330, 236, 610, 250, '3c2828'); rect(s, 330, 236, 610, 243, 'b08458'); [rect(s, x, 250, x + 12, 316, '4c3230') for x in (346, 582)]
    x, y = 500, 214
    for g, c in ((3, '241828'), (0, '5cac9c')): s.a[(np.abs(X - x) < 34 + g) & (np.abs(Y - y) < 21 + g)] = hx(c); s.a[(np.abs(np.hypot((X - x) / 1.2, Y - y + 20) - 14) < 2.4 + g * .7) & (Y < y - 18)] = hx(c)
    rect(s, x - 34, y - 4, x + 34, y + 1, '2c7470'); rect(s, x - 5, y - 6, x + 5, y + 5, 'fcd870'); f32(s); s.a[(np.abs(X - x + 12) < 9) & (np.abs(Y - 190) < 9)] = hx('f4ecd8'); pic(s, rider('dot', 1), 398, 240, 5); pic(s, tau_s('rest', 1), 96, 372, 4); pic(s, riva_s('rest', 1, rider='ember'), 216, 370, 4); return done(f32(s))


def sink_crumb_on_your_chin():
    """From the pocket she looks up at him."""
    s = whirl_(b=6); dim(s, .84); pic(s, riva_s('rest', 1, rider='dot', nod=8), 196, 430, 7); pic(s, tau_s('rest', 1, nod=10), 478, 446, 7, True); pic(s, rider('dot', 0), 262, 330, 3); X, Y = XY(); s.glow(250, 270, 80, 70, 'ffe0b0', .24); return done(f32(s))


def sink_logbook():
    """The sun had a handle."""
    s = paper_(Stage()); s.a = s.a * .95; X, Y = XY(); [s.a.__setitem__(np.abs(Y - y) < .8, hx('c4c0c8')) for y in range(84, 330, 44)]; s.a[np.abs(X - 70) < 1] = hx('e0b48c'); f32(s); write(s, 'The sun had a handle.', 96, 124, 13, '3c4c8c', 431, k=2.4); write(s, 'Somebody took it.', 96, 212, 13, '3c4c8c', 432, k=2.4); q = np.hypot(X - 512, Y - 268); s.a[np.abs(q - 34) < 2] = hx('8c9cc4'); s.a[np.abs(q - 27) < 1] = hx('b4c0dc'); return end_page(f32(s))


def sink_small_round_hole():
    """At night, large again, in front of the stove. There is a small round hole in it."""
    s = galley_(.06, 5); dim(s, .5, (.84, .92, 1.3)); stove_(s, 250, 700, 30, .0); X, Y = XY(); s.a = s.a * .82; f32(s); pic(s, riva('rest', 1, nod=4), 116, 420, 6)
    # the front of the stove: three knobs and a round hole
    rect(s, 246, 36, 640, 186, '10122a'); rect(s, 248, 40, 640, 182, '3c4260'); rect(s, 248, 40, 640, 46, '7c84a8')
    for x in (520, 596): ell_(s, x, 132, 26, 26, '14162c'); ell_(s, x, 131, 22, 22, '8c6428'); ell_(s, x - 3, 127, 16, 16, 'd4a040'); rect(s, x - 2, 110, x + 3, 128, 'fff0b0')
    ell_(s, 380, 132, 19, 19, '6c7498'); ell_(s, 380, 132, 15, 15, '05060f'); s.a[(np.hypot(X - 380, Y - 132) < 19) & (np.hypot(X - 380, Y - 132) > 15) & (Y > 132)] = hx('a8b0cc')
    # her lamp
    ell_(s, 240, 232, 13, 17, '3c2818'); ell_(s, 240, 232, 9.6, 13.6, 'ffd070'); ell_(s, 238, 229, 5, 8, 'fffbe0'); rect(s, 228, 212, 252, 218, '8c6428'); rect(s, 228, 246, 252, 252, '8c6428'); f32(s); s.glow(244, 230, 190, 150, 'ffc868', .5); s.glow(374, 140, 120, 80, 'ffc868', .3); return end_page(f32(s))


SCENES = dict(sink_mind_your_head='kopf-einziehen', sink_giants_are_nice='riesen-sind-nett', sink_washing_up='oben-wird-abgewaschen', sink_hand_over='schiff-her', sink_not_scrubbed='nicht-geschrubbt', sink_come_in='der-leuchtturm', sink_with_a_squeak='mit-einem-quietschen', sink_it_had_a_handle='die-tasse', sink_a_hand='die-hand', sink_coming_with_you='sie-packt', sink_crumb_on_your_chin='ein-kruemel', sink_logbook='logbuch', sink_small_round_hole='ein-rundes-loch')
NAMES = {n: n for n in SCENES}


if __name__ == '__main__':
    import sys
    for n in sys.argv[1:] or SCENES: globals()[n]().save(NAMES[n])
