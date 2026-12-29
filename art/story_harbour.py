"""The stills of the twenty-seventh act: an old walrus, two cups, and a chair that is taken.

Nobody here is told to move on. He had a good evening, no more than that, and nobody in these pictures lies down, closes the eyes for long or looks out to sea."""
from story_carriage import *
import bollard, harbourgirl, hopper, oldtusk, scene_harbour as HB

story_evenfield.MATS |= {k: v for k, v in HB.HARBOUR.items() if k not in story_evenfield.MATS}
EVE, MORN = np.array([.86, .88, 1.04], np.float32), np.array([1.05, 1.0, .95], np.float32)


def tusk(an='idle', i=0, **kw): return foe(oldtusk, an, i, **kw)
def girl(an='idle', i=0, **kw): return foe(harbourgirl, an, i, **kw)
def chair_(k=1.): return made(int(52 * k), int(88 * k), lambda c: oldtusk.seat_(c, lambda x, y, z=0.: np.array([x, y, z], float), np.eye(3), 0, 0, k), -14, 9, 8)
def table3(cups=2, k=1.):
    def paint(c): n = lambda x, y, z=0.: np.array([x, y, z], float) * k; oldtusk.table_(c, n, np.eye(3), 0, 0, 1 if cups < 2 else 2); cups > 2 and oldtusk.cup_(c, n, np.eye(3), 1, 35.6, -8, 1.15, 'mustard')
    return made(int(60 * k), int(60 * k), paint, -14, 12, 8)
def little(): return prop(HB.skiff, 0, True)


def harbour(second=False, show=None, tint=(1, 1, 1)):
    """The harbour, and over the ice in front fresh snow, for that is where the text stands."""
    s = f32(place('lamps', rays=.3, show=show or NONE, **({'far': 'lamps_home_far'} if second else {}))); s.a = clip(s.a * np.array(tint, np.float32)); return f32(s)


def dawn(second=True):
    """Early in the morning: the sky is pale, and the lanterns still burn."""
    s = harbour(second); yy, xx = grid(); k = clip(1 - yy / 260)[..., None] * .62; s.a = s.a * (1 - k) + (hx('a8c4e8') * (1 - clip(yy / 170)[..., None]) + hx('ffdcc4') * clip(yy / 170)[..., None]) * k; s.a = clip(s.a * np.array((1.10, 1.06, .98))); f32(s); s.glow(520, 130, 420, 260, 'ffe4b8', .26); return f32(s)


def patch(s, x, y, w, h):
    """Four small holes and a bare place in the snow: here something stood for a very long time."""
    yy, xx = grid(); X, Y = xx // 2 * 2, yy // 2 * 2; m = np.maximum(np.abs(X - x - (Y - y) * .3) / w, np.abs(Y - y) / h) < 1; s.a[m] = ramp(clip(.4 + (Y - y) / h * .3), [(0, '30407c'), (1, '6478b8')])[m]; [s.a.__setitem__(np.hypot((X - x - a * w * .74 - b * h * .22) / 7, (Y - y - b * h * .6) / 3.4) < 1, hx('182450')) for a in (-1, 1) for b in (-1, 1)]; return f32(s)


def lamps_harbour():
    """In every boat a lantern burns, and somebody small goes from one to the next."""
    s = harbour(show=lambda x, k: x > 500 or x < 0); big(s, riva('rest', 1), 60, 336, 3, tint=EVE); big(s, tau('rest', 1, nod=-6), 152, 338, 3, tint=EVE); big(s, girl('talk', 1), 366, 336, 2, tint=EVE * 1.08); f32(s); s.glow(312, 122, 150, 150, 'ffc868', .45); return done(f32(s))


def old_tusk():
    """Two cups, and beside the table there is only a bare place in the snow."""
    s = harbour(); big(s, tau('rest', 1, nod=-8), 82, 338, 3, tint=EVE); f32(s); patch(s, 262, 322, 38, 13); big(s, tusk('idle', 1, chair=False, steam=1.), 458, 334, 2, tint=EVE); return done(f32(s), (430, 200, 420, 300, 'ffc070', .14))


def nine_winters():
    """She takes him aside. What she says is not a secret, one only says it quietly."""
    s = harbour(); big(s, tusk('idle', 0, chair=False), 548, 268, 1, tint=EVE * .9); f32(s); s.a = s.a * .86; f32(s); big(s, girl('whisper', 0), 330, 344, 3, tint=EVE * 1.08); big(s, tau('rest', 1, nod=9), 116, 338, 4, tint=EVE); f32(s); s.glow(244, 90, 170, 170, 'ffc868', .40); return done(f32(s))


def not_that_one():
    """The chair is back, and it was a long way. He has almost sat down on it, and a rope has something against that."""
    s = harbour(show=lambda x, k: x < 60); i = chair_(); trail(s, [(0, 326), (110, 330), (210, 328)], 1.1, 1.1, 8, '6478bc'); big(s, i, 300, 336, 3, tint=EVE); big(s, tau('sit', 0, nod=-12), 318, 250, 3, tint=EVE); f32(s); big(s, foe(bollard, 'slash', 0, la=(-52, 40), eyes='fierce'), 500, 338, 3, tint=EVE); return done(f32(s))


def seated(s, an, i=0, y=334, tint=EVE, **kw): big(s, tusk(an, i, **kw), 470, y, 2, tint=tint); f32(s); big(s, riva('sit', 0), 58, 338, 3, tint=tint); big(s, tau('sit', 0, nod=-10), 156, 342, 3, tint=tint); return f32(s)


def in_the_snow():
    """They sit on the ground, and the chair stays free."""
    return done(seated(harbour(), 'idle', 1, steam=1.), (430, 200, 460, 300, 'ffc070', .16))


def two_sugars():
    """He tells with both flippers. The lamps burn, and his tea gets cold, and today it does not matter."""
    s = harbour(True); seated(s, 'tells', 1); return done(f32(s), (430, 180, 500, 320, 'ffc070', .24))


def he_laughs():
    """He laughs so loudly that in the ice two boats crack. No text."""
    s = harbour(True); yy, xx = grid()
    for p in (((340, 330), (300, 316), (262, 322), (206, 304), (150, 306)), ((262, 322), (238, 336), (176, 338)), ((600, 330), (612, 300), (636, 292)), ((206, 304), (190, 288), (160, 284))):
        for a, b in zip(p, p[1:]): d = seg(xx, (yy - a[1]) * 1. + a[1], a, b); s.a[d < 3.2] = hx('d8ecff'); s.a[d < 1.8] = hx('182458')
    f32(s); [big(s, prop(HB.skiff, q), x, y, 2, f_, tint=EVE) for q, x, y, f_ in ((0, 96, 316, False), (2, 232, 268, True))]; f32(s)
    for x, y in ((96, 218), (232, 184)): [s.a.__setitem__(seg(xx, yy, (x + 50 * np.cos(a), y - 30 * np.sin(a)), (x + 66 * np.cos(a), y - 42 * np.sin(a))) < 2, hx('fffce0')) for a in (.5, 1.1, 2.0, 2.6)]
    big(s, tusk('laugh', 0), 478, 334, 2, tint=EVE); return done(f32(s), (450, 180, 500, 320, 'ffc070', .24))


def shed(s, x0=330, dark=1.):
    """The back wall of the shed: boards, snow on the roof, a window through which light falls."""
    yy, xx = grid(); X, Y = xx // 2 * 2, yy // 2 * 2; n = noise(480, 640, 30, 3, 5) - .5; m = (X > x0) & (Y > 86) & (Y < 334); c = np.floor((X - x0) / 34); s.a[m] = (ramp(clip(.5 + .22 * np.sin(c * 7) + .3 * n), [(0, '2c2448'), (1, '6c5474')]) * dark)[m]; s.a[m & ((X - x0) % 34 < 3)] *= .6; s.a[(X > x0 - 6) & (X < x0 + 8) & (Y > 86) & (Y < 334)] = hx('241c3c') * dark
    top = 96 - 10 * np.sin((X - x0) / 90) - 8 * n; m = (X > x0 - 34) & (Y > top - 40) & (Y < top); s.a[m] = ramp(clip(1 - (Y - top + 40) / 46), [(0, '7484bc'), (1, 'd8e4fc')])[m] * dark; [s.a.__setitem__((np.abs(X - x) < 4 * (1 - (Y - top) / l)) & (Y >= top - 2) & (Y < top + l), hx('b8d4f4') * dark) for x, l in ((x0 - 18, 26), (x0 + 30, 18), (x0 + 150, 24), (x0 + 224, 16))]; return f32(s)


def behind_the_shed():
    """Behind the shed stands somebody large and white, and listens. No text."""
    s = harbour(True); s.a = s.a * .92; f32(s); big(s, tusk('tells', 1), 108, 236, 1, tint=EVE); f32(s); s.glow(100, 180, 240, 200, 'ffc070', .34); f32(s); shed(s, 236, .8); big(s, aunt('idle', 1, lean=-5, la=(-40, 50), lb=(16, 62), rug=0., worry=.2, eyes='open', tilt=7), 436, 338, 2, True, tint=np.array([.62, .68, .94], np.float32)); return done(f32(s))


def morning():
    """In the morning the chair stands exactly where it always stood."""
    s = dawn(); seated(s, 'idle', 1, tint=MORN, eyes='glad', steam=1., la=(-30, 40)); return done(f32(s), (460, 160, 460, 300, 'ffe8c0', .16))


def third_cup():
    """Beside the two cups there is a third one."""
    s = dawn(); s.a = blurred(s.a); f32(s); s.glow(330, 180, 500, 320, 'ffe4b8', .25); f32(s); yy, xx = grid(); X, Y = xx // 4 * 4 + 2., yy // 4 * 4 + 2.; d = np.hypot((X - 320) / 290, (Y - 270) / 66); n = noise(480, 640, 40, 3, 7) - .5; m = (np.hypot((X - 320) / 290, (Y - 288) / 66) < 1); s.a[m] = hx('5c3428'); m = d < 1; s.a[m] = ramp(clip(.62 + .5 * n + .10 * np.sin(Y / 5 + 5 * n) - .2 * (Y - 270) / 66), [(0, '6c3c2c'), (.5, 'b07850'), (1, 'f0c890')])[m]; f32(s)
    cu = lambda m_, tea=True: made(34, 26, lambda c: oldtusk.cup_(c, lambda x, y, z=0.: np.array([x, y, z], float), np.eye(3), -1, 1, 0, 1.5, m_, tea), 0, 26, 6)
    [big(s, cu(m_, t), x, y, 5, tint=MORN) for m_, t, x, y in (('creamw', True, 196, 268), ('knit', True, 330, 262), ('mustard', True, 462, 294))]; f32(s); [pen_steam(s, 196 + d, 186) for d in (-10, 12)]; return done(f32(s))


def blurred(a, r=6):
    a = a.copy()
    for ax in (0, 1): a = sum(np.roll(a, i, ax) for i in range(-r, r + 1)) / (2 * r + 1)
    return a


def all_night():
    """Behind the shed the snow is trodden flat by two feet as large as doormats. Somebody has stood there all night."""
    s = dawn(); shed(s, 372, 1.1); big(s, riva('rest', 1), 66, 334, 3, tint=MORN); big(s, tau('rest', 1, nod=6), 162, 336, 3, tint=MORN); f32(s); yy, xx = grid(); X, Y = xx // 2 * 2, yy // 2 * 2; n = noise(480, 640, 12, 2, 3) - .5
    m = np.hypot((X - 402) / (136 + 26 * n), (Y - 314) / (25 + 8 * n)) < 1; s.a[m] = hx('8ca0d4') + .2 * n[m][:, None]
    for x in (352, 446):
        m = np.hypot((X - x) / 34, (Y - 316) / 13) < 1; s.a[m] = hx('4c60a4'); m = np.hypot((X - x) / 30, (Y - 318) / 10) < 1; s.a[m] = hx('6880bc'); [s.a.__setitem__(np.hypot((X - x - d) / 7.4, (Y - 299 - abs(d) * .12) / 4.4) < 1, hx('4c60a4')) for d in (-24, -8, 8, 24)]
    return done(f32(s))


def logbook():
    s, pen = page(('One chair,', 'and it is taken.', '', 'We sat', 'on the ground.'), size=12.4, seed=8)
    x = 128; pen([(x, 208), (x, 176), (x + 34, 176), (x + 34, 208)], '8c5834'); pen([(x + 2, 176), (x, 130), (x + 8, 114), (x + 26, 114), (x + 34, 130), (x + 32, 176)], '8c5834'); [pen([(x + d, 174), (x + d, 118)], '8c5834', 1.6) for d in (11, 23)]; pen([(x - 2, 172), (x + 36, 172)], 'c88c30', 4)
    pen(ring_(204, 172, 24, 7)); pen([(204, 180), (204, 208)]); [(pen([(a - 6, 158), (a - 4, 168), (a + 5, 168), (a + 7, 158), (a - 6, 158)]), pen(ring_(a + 9, 163, 3))) for a in (194, 214)]; [pen([(196, 150), (199, 143), (195, 136)], '7c88b8', 1.6)]
    for x, hair in ((132, 0), (190, 1)): pen(ring_(x, 246, 12)); pen([(x, 258), (x - 2, 284), (x + 24, 284), (x + 24, 294)]); pen([(x, 268), (x + 15, 274)]); pen(ring_(x, 242, 16, 11, 3.0, 6.4) if not hair else [(x - 11, 240), (x - 24, 248), (x - 22, 258)], '3c4c80' if not hair else 'a87848')
    pen([(104, 298), (300, 298)]); return end_page(s)


def empty_boat():
    """Early in the morning. Very carefully somebody large hangs a new lantern into a boat that was empty."""
    s = dawn(False); s.a = s.a * .92; f32(s); big(s, girl('idle', 1), 92, 338, 2, tint=MORN); f32(s); big(s, aunt('kind', 1, lean=-9, la=(-50, 84), lb=(26, 46), worry=.3, eyes='open'), 464, 336, 2, tint=MORN)
    def hull_(c): c.new(); [c.blob((36 * t, 10 + 8 * abs(t) ** 3, 0), (7, 10, 14 * (1 - abs(t) ** 2.4) ** .5 + 1), 'livery', new=False) for t in np.linspace(-1, 1, 17)]; c.tube([(39 * t, 19 + 8.6 * abs(t) ** 3, 14 * (1 - abs(t) ** 2.4) ** .5 + 1.4) for t in np.linspace(-1, 1, 17)], [1.9], 'planks'); c.blob((0, 1, 6), (43, 3, 15), 'snowm'); c.tube([(8, 12, 0), (8, 74, 0), (18, 76, 0)], [1.7], 'planks2')
    big(s, made(100, 90, hull_, 14, 10, 8), 262, 338, 3, tint=MORN); f32(s)
    import harbour as K; big(s, made(24, 40, lambda c: K.lamp_(c, lambda x, y, z=0.: np.array([x, y + 24, z], float), np.eye(3), 1.3), 0, 8, 5), 318, 176, 3); f32(s); s.glow(318, 138, 190, 190, 'ffcc70', .55); return done(flakes_(f32(s), 40, 7))


SCENES = dict(lamps_harbour='hafen-der-laternen', old_tusk='zwei-tassen', nine_winters='neun-winter', not_that_one='nicht-auf-den', in_the_snow='im-schnee', two_sugars='zwei-stueck-zucker', he_laughs='er-lacht', behind_the_shed='hinter-dem-schuppen', morning='morgen', third_cup='die-dritte-tasse', all_night='die-ganze-nacht', logbook='logbuch', empty_boat='das-leere-boot')
NAMES = {n if n.startswith('lamps') else 'lamps_' + n: n for n in SCENES}
