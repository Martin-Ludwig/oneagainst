"""The stills of the twenty-eighth act: a giant who would like to come to supper, a door that does not fit, and all the butter of a village.

He is never made smaller. In the end his arm lies in the kitchen, the table stands on his hand, and he looks in through the window."""
from story_harbour import *
from story_peak import _folk, outside
import doorstep, little as hand_, scene_giant as SG

story_evenfield.MATS |= {k: v for k, v in SG.GIANT.items() if k not in story_evenfield.MATS}
DAY, STAR = np.array([1.02, 1.0, .97], np.float32), np.array([.62, .70, 1.0], np.float32)


def fist(an='idle', i=0, **kw): return foe(hand_, an, i, **kw)
def sky_(stage): return ('tallorder_sleeps_far', 'tallorder_far', 'tallorder_down_far', 'tallorder_half_far')[stage]                                            # asleep, awake, the church down, half up
def elbow(stage=0, show=None): return f32(place('tallorder', rays=.3, show=show or NONE, far=sky_(stage)))
def folks(i, look='calm'): return _folk(look=look, **(dict(coat='cream', hat='cream', hair='gold'), dict(coat='mustard', hat='navy', build='tall', hair='silver'), dict(coat='plum', hat='gold', build='bent'), dict(coat='mint', hat='mustard', build='tall', hair='gold'))[i])


def raw_far(stage=1):
    from PIL import Image; import os; return np.asarray(Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', sky_(stage) + '.png')).convert('RGB')).astype(np.float32) / 255


def close(stage, x0, y0, k, tint=(1, 1, 1), night=False):
    """The far away part of the village, k times as large as it is painted, from x0, y0 on."""
    import xbr; a = raw_far(stage); h, w = -(-480 // k), -(-640 // k); s = Stage(); q = 1
    a = a[np.clip(np.arange(h) + y0, 0, a.shape[0] - 1)][:, np.clip(np.arange(w) + x0, 0, a.shape[1] - 1)]
    while q < k: a = xbr.double(a); q *= 2
    s.a = scaled(np.dstack([a, np.ones(a.shape[:2], np.float32)]), k / q)[:480, :640, :3] * np.array(tint, np.float32)
    if night: g = s.a.mean(-1, keepdims=True); s.a = (s.a * .6 + g * .4) * np.array((.30, .38, .72), np.float32)
    return f32(s)


def giant_bakery():
    """A bakery in a very large elbow. The hill behind it breathes."""
    s = elbow(0, lambda x, k: x < 60); big(s, folks(0), 452, 336, 3, True, tint=DAY); big(s, riva('rest', 1), 70, 338, 3, tint=DAY); big(s, tau('rest', 1, nod=-6), 164, 340, 3, tint=DAY); f32(s)
    big(s, prop(SG.cart, 1), 572, 334, 2, tint=DAY); return done(f32(s))


def hat_im(col='mustard', band='creamw'): return made(34, 24, lambda c: (c.hull((0, 5, 0), drum(1.2, 14, 26), col), c.hull((0, 10, 0), drum(5, 9, 24, 8), col), c.hull((0, 8, 0), drum(1.6, 9.4, 24), band)), 0, 14, 6)


def giant_hats_fly():
    """He says good morning, and every hat in the village takes off."""
    s = close(1, 96, 26, 4); yy, xx = grid()
    for y, x0, l in ((96, 40, 130), (176, 10, 170), (250, 70, 150), (132, 470, 130), (222, 452, 150)): m = (np.abs(yy - y - 5 * np.sin((xx - x0) / 26)) < 2.4) & (xx > x0) & (xx < x0 + l); s.a[m] = s.a[m] * .3 + .70
    f32(s); from PIL import Image as I_
    for (c, b), x, y, k, r in ((('mustard', 'creamw'), 100, 78, 3, 24), (('plum', 'gold'), 208, 236, 3, -30), (('livery', 'creamw'), 560, 96, 3, 38), (('teal', 'gold'), 494, 268, 3, -16), (('creamw', 'plum'), 40, 210, 2, 50)): a = np.asarray(I_.fromarray(hat_im(c, b)[0]).rotate(r, I_.NEAREST, expand=True)); big(s, (a, a.shape[1] // 2, a.shape[0] // 2), x, y, k)
    return done(f32(s))


def giant_invited():
    """He puts his head back as far as it goes, and asks whether somebody would like to come to supper."""
    s = close(1, 116, 20, 4); big(s, tau('rest', 1, nod=-22), 84, 342, 2, tint=DAY); big(s, riva('rest', 1, nod=-16), 34, 340, 2, tint=DAY); return done(f32(s))


def ruler_(s, x, y0, y1):
    yy, xx = grid(); rect(s, x - 10, y0 - 2, x + 10, y1 + 2, '3c2820'); rect(s, x - 8, y0, x + 8, y1, 'f4d068'); [rect(s, x - 8, y, x - 8 + (10 if i % 5 == 0 else 5), y + 2, '5c3c28') for i, y in enumerate(range(y0 + 4, y1, 8))]; return f32(s)


def greased(s, spots):
    """Butter wherever somebody has pushed: thick, shining, and it runs down slowly."""
    yy, xx = grid(); X, Y = xx, yy; shape = lambda x, y, r, e=0: (np.hypot((X - x) / 1.4, Y - y) < r + e) | ((np.abs(X - x + r * .5) < 5 + e) & (Y > y) & (Y < y + 2.8 * r + e)) | ((np.abs(X - x - r * .6) < 4 + e) & (Y > y) & (Y < y + 1.9 * r + e))
    for x, y, r in spots: s.a[shape(x, y, r, 4)] = hx('8c5c28')
    for x, y, r in spots: m = shape(x, y, r); s.a[m] = hx('fce080'); s.a[m & (Y < y - r * .3)] = hx('fffcd8'); s.a[m & (X > x + r * .8)] = hx('f0c050')
    return f32(s)


def giant_measured():
    """First she measured the hatch, and then a finger. The finger is wider."""
    s = outside(1., 0, 0, 'day'); snowy(s, 322, ('8ca4d0', 'd0dcf0', 'ffffff'), 6, 4); f32(s); big(s, riva('rest', 1, nod=-12), 100, 344, 3, tint=DAY); big(s, fist('one', 0), 526, 344, 3, tint=DAY); f32(s); ruler_(s, 424, 64, 196); return done(f32(s))


def giant_sleeves_up():
    """The whole village rolls up its sleeves. Nobody has ever had a guest who had to be pushed."""
    s = elbow(1, lambda x, k: x < 60); big(s, prop(SG.tub, 1), 300, 336, 3, tint=DAY); [big(s, folks(i, 'sing'), x, y, 2, fl, tint=DAY) for i, x, y, fl in ((1, 402, 318, True), (3, 578, 320, True), (0, 454, 334, True), (2, 528, 336, True))]; f32(s); big(s, foe(doorstep, 'ovation', 1), 612, 344, 2, tint=DAY); big(s, riva('fist', 1), 70, 338, 3, tint=DAY); big(s, tau('fist', 1), 166, 340, 3, tint=DAY); return done(f32(s))


def arm_across(palm_up=False, butter=True, long=150):
    """His arm from the right, as long as the kitchen. With the palm up something can stand on it."""
    def paint(c):
        c.new(); [c.blob((x, 26, 0), (7, 20 + .05 * max(0, x - 40), 18), 'gskin', new=False) for x in np.arange(-8, 60, 2)]; c.new(); [c.hull((x, 27, 0), slab(3, 25 + (int(x / 6) % 2) * 1., 22, 8), 'moss', new=False) for x in np.arange(56, long, 5)]; c.hull((56, 27, 0), slab(6, 28, 24, 9), 'creamw')
        if palm_up:
            c.new(); c.hull((-34, 24, 0), slab(31, 11, 23, 9), 'gskin'); [c.tube([(-60, 25, z), (-82, 25 + 2 * i % 3, z * 1.1), (-98 + 3 * i, 34, z * 1.1), (-104 + 5 * i, 44, z)], [7.6, 7.2, 6.4], 'gskin') for i, z in enumerate((-16, -5, 6, 17))]; c.tube([(-22, 26, 22), (-34, 32, 34), (-50, 38, 36)], [9.4, 8.4, 7], 'gskin')
        else:
            c.new(); c.hull((-34, 22, 0), slab(31, 13, 22, 10), 'gskin'); [c.tube([(-60, 26, z), (-80, 28, z * 1.1), (-98 + 3 * i, 18, z * 1.1), (-104 + 4 * i, 7, z)], [7.6, 7.2, 6.4], 'gskin') for i, z in enumerate((-16, -5, 6, 17))]; c.tube([(-22, 16, 22), (-40, 11, 32), (-56, 8, 32)], [9.4, 8.4, 7], 'gskin')
        if butter: [c.blob((x, y, z), r, 'butter') for x, y, z, r in ((8, 40, 12, (9, 6, 8)), (30, 44, 8, (12, 5, 9)), (24, 16, 18, (8, 5, 3)), (46, 38, 17, (7, 9, 4)), (-26, 35 if not palm_up else 14, 17, (9, 4, 6)))]; [c.tube([(x, y, 19), (x, y - l, 20)], [2.4, 1.8], 'butter') for x, y, l in ((30, 40, 17), (46, 32, 15), (9, 36, 11))]
    return made(270, 84, paint, 0, 14, 14)


def giant_arm_in_the_hatch():
    """The arm is in up to the elbow, and there is butter everywhere. Counted as a guest, he fits."""
    s = f32(kitchen(None, .34)); big(s, arm_across(), 424, 344, 2); f32(s); big(s, tau('rest', 1, nod=-4), 62, 340, 3); f32(s); greased(s, ((250, 86, 13), (420, 60, 17), (330, 142, 10), (556, 118, 14), (154, 150, 9)))
    return done(f32(s))


def supper(c, x=0):
    """The table with everything on it, as small as it is on his hand."""
    c.hull((x, 24, 0), slab(33, 1.8, 15, 1), 'planks'); [c.tube([(x + a, 0, d), (x + a, 23, d)], [1.8], 'planks2') for a in (-28, 28) for d in (-10, 10)]; c.hull((x, 31, 0), drum(5, 7, 20, 8.4), 'silver'); c.hull((x, 36, 0), drum(.8, 8.4, 20), 'copper'); [c.hull((x + a, 28, 6), drum(1.8, 3, 14, 5), m) for a, m in ((-22, 'teal'), (-12, 'mustard'), (13, 'plum'), (23, 'creamw'))]; c.tube([(x + 26, 26, -6), (x + 26, 34, -6)], [1.5], 'creamw'); c.blob((x + 26, 37, -6), (1.6, 2.6, 1.6), 'glowy')


def porthole(s, x, y, r):
    """The round window, and there is only one eye in it, because more does not fit."""
    yy, xx = grid(); X, Y = xx + .5, yy + .5; d = np.hypot(X - x, Y - y); s.a[d < r + 16] = hx('241c2c'); m = d < r + 12; s.a[m] = ramp(clip(.7 - (Y - y) / r * .4), [(0, '8c5820'), (1, 'fcdc80')])[m]; s.a[d < r] = hx('e0a890'); q = np.hypot((X - x) / 1.25, Y - y - 4) / (r * .62); s.a[(q < 1.1) & (d < r)] = hx('6c3c48'); s.a[(q < 1) & (d < r)] = hx('fffaf4')
    e = np.hypot(X - x + 10, Y - y - 10); s.a[(e < r * .42) & (q < 1)] = hx('5c8c5c'); s.a[(e < r * .37) & (q < 1)] = hx('88b870'); s.a[(e < r * .20) & (q < 1)] = hx('241c2c'); s.a[np.hypot(X - x + 20, Y - y - 1) < 7] = hx('ffffff'); b = (np.abs(Y - y + r * .72 - .004 * (X - x) ** 2) < 6) & (d < r); s.a[b] = hx('8c5838'); [s.a.__setitem__(np.hypot(X - x - (r + 6) * np.cos(a), Y - y - (r + 6) * np.sin(a)) < 4, hx('6c4418')) for a in np.arange(0, 6.2, .785)]; return f32(s)


def giant_table_on_his_hand():
    """If he does not come to the table, the table comes to him. He looks in at the window, and it is like a tiny play."""
    s = f32(kitchen(None, .34)); yy, xx = grid(); X = xx; n = noise(480, 640, 30, 3, 5) - .5; m = (yy < 336) & (yy > 44); s.a[m] = (ramp(clip(.52 + .1 * n + .05 * np.sin(np.floor(X / 72) * 5)), [(0, '3c3448'), (1, '7c6c78')]))[m]; s.a[m & (X % 72 < 4)] *= .72; f32(s); porthole(s, 474, 128, 64)
    big(s, arm_across(True, False), 430, 350, 2); f32(s); big(s, made(84, 56, supper, 0, 12, 8), 356, 302, 2); f32(s); big(s, riva('sit', 0), 56, 338, 3); big(s, tau('sit', 0, nod=-8), 146, 340, 3); f32(s); s.glow(380, 210, 260, 200, 'ffc868', .30); return done(f32(s))


def giant_stretches():
    """Under the stars he can stretch, and that did not work in there."""
    s = close(1, 86, 0, 3, night=True); yy, xx = grid(); r = np.random.default_rng(5); [s.a.__setitem__((np.abs(xx - x) + np.abs(yy - y) < q) & (yy < 90), hx('fff8d8')) for x, y, q in zip(r.uniform(0, 640, 50), r.uniform(0, 90, 50), r.uniform(1.6, 3.4, 50))]; f32(s)
    big(s, fist('flat', 0, fan=.9, th=1., tilt=-8), 552, 334, 2, tint=STAR * .95); big(s, fist('flat', 0, fan=.9, th=1., tilt=-8), 84, 334, 2, True, tint=STAR * .95); f32(s); big(s, story_evenfield.tie(), 318, 338, 1, tint=STAR * 1.2); f32(s); s.glow(330, 300, 120, 110, 'ffc868', .60); return done(f32(s))


def giant_pocket():
    """The pocket of his trousers is as large as a barn door, and a button holds it."""
    s = Stage(); yy, xx = grid(); X, Y = xx, yy; n = noise(480, 640, 60, 3, 8) - .5; w = ((X + Y) // 4 % 3 == 0) * .12; s.a[:] = ramp(clip(.60 + .5 * n + w - .0006 * Y), [(0, '1c2c50'), (.5, '34588c'), (1, '6c9cc8')])
    top = 96 + 16 * np.sin((X - 300) / 150); hole = (X > 214) & (X < 578) & (np.abs(Y - top - 13) < 15 + 6 * np.sin((X - 214) / 364 * np.pi)); s.a[hole] = hx('0c1430'); inn = hole & (Y > top + 12); s.a[inn] = hx('3c3040'); m = (X > 214) & (X < 578) & (Y > top + 28 + 5 * np.sin((X - 214) / 364 * np.pi)); s.a[m] = np.minimum(1, s.a[m] * 1.12 + .02); k = m & (Y < top + 58 + 5 * np.sin((X - 214) / 364 * np.pi)); s.a[k] = s.a[k] * .90
    for x in (214, 578): e = (np.abs(X - x) < 3) & (Y > 90); s.a[e] = hx('142444'); e = (np.abs(X - x - (12 if x < 300 else -12)) < 2.4) & (Y > 120) & (Y % 18 < 11); s.a[e] = hx('f0b850')
    e = k & (np.abs(Y - top - 52) < 2.4) & (X % 20 < 12); s.a[e] = hx('f0b850'); f32(s); s.glow(400, 116, 330, 90, 'ffc868', .50); f32(s)
    for x, y in ((222, 116), (570, 116)): d = np.hypot(X - x, Y - y); s.a[d < 13] = hx('3c2418'); s.a[d < 10] = hx('d08c40'); s.a[(d < 10) & (Y < y - 3)] = hx('fcd88c')
    big(s, prop(SG.ladder, 1), 330, 336, 3, tint=DAY); big(s, riva('rest', 1, nod=-14), 62, 338, 3); big(s, tau('rest', 1, nod=-16), 158, 340, 3); return done(f32(s))


def giant_candle():
    """In the pocket: a pillow, a candle, and a note. Somebody has slept well here."""
    s = Stage(); yy, xx = grid(); X, Y = xx, yy; n = noise(480, 640, 70, 3, 4) - .5; f = np.sin(X / 44 + 2 * n + Y / 190); s.a[:] = ramp(clip(.46 + .30 * f + .3 * n + (((X + Y) // 4) % 3 == 0) * .05 - .0007 * np.maximum(0, 200 - Y)), [(0, '1c1c38'), (.5, '4c4468'), (1, '9c8494')]); m = Y > 286 + 12 * np.sin(X / 90) + 8 * n; s.a[m] = ramp(clip(.7 - (Y - 286) / 160 + .3 * n), [(0, '2c2440'), (1, 'b4949c')])[m]
    for i in range(26): r = np.random.default_rng(i); x, y = r.uniform(0, 640), r.uniform(296, 334); s.a[np.hypot((X - x) / r.uniform(6, 16), (Y - y) / 4) < 1] = hx(('d4c4cc', 'b8a0ac')[i % 2])
    f32(s); s.glow(432, 190, 460, 380, 'ffb850', .50); f32(s)
    def pillow(c): c.hull((0, 12, 0), slab(34, 11, 17, 10), 'creamw'); [c.tube([(28 * a, 12 + 6 * b, 8), (39 * a, 12 + 11 * b, 9)], [6, 1.6], 'creamw', new=False) for a in (-1, 1) for b in (-1, 1)]; [c.tube([(x, 2, 17), (x, 12, 19), (x, 22, 15)], [1.5], 'livery') for x in (-20, -7, 7, 20)]; c.blob((-3, 24, 2), (14, 1.6, 9), 'creamw')
    def candle(c): c.hull((0, 2, 0), drum(1.6, 13, 24, 15), 'gold'); c.tube([(13, 3, 0), (20, 7, 0), (15, 11, 0)], [1.6], 'gold'); c.hull((0, 15, 0), drum(12, 5.6, 18), 'creamw'); c.tube([(-5, 24, 3), (-5.4, 15, 4)], [1.8, 1.2], 'creamw'); c.tube([(0, 27, 0), (0, 31, 0)], [.8], 'nose'); c.blob((0, 36, 0), (3.6, 6.4, 3.6), 'glowy')
    big(s, made(96, 50, pillow, -10, 14, 8), 190, 326, 4, tint=np.array([1., .95, .86], np.float32)); big(s, made(50, 56, candle, 0, 14, 8), 452, 320, 4); f32(s); s.glow(452, 172, 200, 200, 'ffe090', .55); f32(s)
    rect(s, 300, 252, 392, 322, '3c2c38'); rect(s, 303, 255, 389, 319, 'fcf0d0'); [rect(s, 312, y, 312 + w, y + 3, '5c6494') for y, w in ((268, 64), (281, 56), (294, 66), (307, 32))]; return done(f32(s))


def giant_laurel_leaf():
    """On the window sill, in the snow, lies a single leaf."""
    s = Stage(); yy, xx = grid(); X, Y = xx, yy; n = noise(480, 640, 60, 3, 6) - .5; s.a[:] = ramp(clip(Y / 230 + .2 * n), [(0, '18245c'), (.7, '4c64a8'), (1, '8ca4d4')]); f32(s); flakes_(s, 60, 5); s.glow(320, 90, 560, 300, 'ffc878', .26); f32(s)
    for x in (30, 610): rect(s, x - 16, 0, x + 16, 226, '6c4438'); rect(s, x - 16, 0, x - 8, 226, 'a87450')
    top = 214 + 8 * np.sin(X / 70) + 10 * n; m = Y > top; s.a[m] = ramp(clip(1.06 - (Y - top) / 120 + .4 * n), [(0, '6c84c0'), (.6, 'c4d4f0'), (1, 'ffffff')])[m]; rect(s, 0, 322, 640, 348, '8c5c44'); rect(s, 0, 322, 640, 327, 'd09c70'); f32(s)
    a = np.radians(-14); U = (X - 322) * np.cos(a) + (Y - 262) * np.sin(a); V = -(X - 322) * np.sin(a) + (Y - 262) * np.cos(a); leaf = lambda u, v, e=0: (np.abs(u) < 104 + e) & (np.abs(v - 5 * np.sin(u / 34)) < 30 * (1 - np.abs(u / 104) ** 2.2).clip(0) + e * .6)
    sh = leaf(U - 6, V - 12, 4); s.a[sh] = s.a[sh] * .62; o = leaf(U, V, 3); s.a[o] = hx('142c24'); m = leaf(U, V); s.a[m] = ramp(clip(.64 - (V - 5 * np.sin(U / 34)) / 70 + .12 * n), [(0, '1c4c34'), (.5, '3c8450'), (1, '90c874')])[m]; r = m & (np.abs(V - 5 * np.sin(U / 34)) < 2.2); s.a[r] = hx('c4e49c')
    for q in range(-80, 90, 22): r = m & (np.abs(np.abs(V - 5 * np.sin(U / 34)) - (U - q) * .9) < 1.5) & (U > q) & (U < q + 26); s.a[r] = hx('84bc70')
    st = seg(U, V, (-104, -1), (-140, 8)) - 3.4; s.a[st < 2.4] = hx('142c24'); s.a[st < 0] = hx('6c9c54'); return done(f32(s))


def giant_the_door_didnt():
    """On the way back. The plan did not work, and he came to supper all the same."""
    s = outside(1., 0, 0, 'day'); greased(s, ((226, 120, 15), (330, 44, 19), (428, 96, 13), (420, 214, 17), (222, 246, 13), (520, 60, 11), (276, 300, 12))); snowy(s, 326, ('8ca4d0', 'd0dcf0', 'ffffff'), 6, 4); f32(s); big(s, riva('rest', 1, nod=-4), 88, 344, 3, tint=DAY); big(s, tau('rest', 1), 556, 346, 3, True, tint=DAY); return done(f32(s))


def giant_logbook():
    s, pen = page(('One giant,', 'one window.', '', 'He came', 'to supper.'), size=13, seed=4)
    pen([(100, 250), (100, 180), (180, 180), (180, 250)]); pen([(92, 180), (140, 146), (188, 180)]); pen(ring_(140, 206, 15), 'a87848'); pen(ring_(140, 206, 7, 5)); pen(ring_(142, 206, 2)); pen([(112, 250), (112, 222), (126, 222), (126, 250)])
    pen(ring_(246, 176, 44, 52, 2.4, 6.9)); pen([(206, 140), (216, 122), (276, 122), (288, 142), (206, 142)], 'a87848'); pen(ring_(246, 112, 6)); [pen(ring_(246 + 16 * q, 164, 4)) for q in (-1, 1)]; pen(ring_(244, 182, 7, 6)); pen(ring_(244, 196, 18, 9, .3, 2.84)); pen([(222, 222), (206, 240), (184, 238)]); pen([(272, 222), (262, 262), (184, 258)])
    pen([(96, 288), (304, 288)]); [pen([(x - 7, 274), (x - 5, 284), (x + 5, 284), (x + 7, 274), (x - 7, 274)]) for x in (130, 160, 190)]; return end_page(s)


def giant_long_ladder():
    """At night his nose stands above the clouds, and a very long ladder leans on it. At the top somebody thin puts a key into the sky, and a star goes out and on again."""
    s = Stage(); yy, xx = grid(); X, Y = xx, yy; s.a[:] = ramp(clip(Y / 330), [(0, '080c30'), (.6, '1c2c6c'), (1, '4c64a8')]); r = np.random.default_rng(6); [s.a.__setitem__(np.abs(X - x) + np.abs(Y - y) < q, hx('e8ecff')) for x, y, q in zip(r.uniform(0, 640, 90), r.uniform(0, 240, 90), r.uniform(1.6, 3.6, 90))]
    n = noise(480, 640, 40, 3, 5) - .5; d = np.hypot((X - 330) / 120, (Y - 330) / 142); m = d < 1; s.a[m] = ramp(clip(.86 - .62 * d + .2 * n - (X - 330) / 500), [(0, '3c3464'), (.5, '7c6c9c'), (1, 'c8b4cc')])[m]
    sn = m & (Y < 212 + 14 * n * 3 + .003 * (X - 326) ** 2); s.a[sn] = hx('dce4fc'); s.a[Y > 330] = hx('44588c'); f32(s)
    for i, (x, y, q) in enumerate(((20, 318, 60), (130, 326, 54), (250, 330, 62), (370, 322, 56), (480, 330, 66), (600, 318, 62), (70, 348, 70), (320, 350, 80), (540, 352, 80))): m = np.hypot((X - x) / 1.5, Y - y) < q * .62; s.a[m] = ramp(clip(.9 - (Y - y + q * .62) / (q * 1.2)), [(0, '34487c'), (1, 'a4b8e8')])[m]
    f32(s); a, b = np.array([520., 330.]), np.array([372., 92.]); u = (b - a) / np.linalg.norm(b - a); v = np.array([-u[1], u[0]])
    for q in (-11, 11): e = seg(X, Y, a + v * q, b + v * q); s.a[e < 4.4] = hx('1c1838'); s.a[e < 2.6] = hx('b08858')
    for t in np.arange(12, np.linalg.norm(b - a), 18): p = a + u * t; e = seg(X, Y, p - v * 11, p + v * 11); s.a[e < 2.6] = hx('d8b078')
    f32(s); big(s, lock('lock', 1), 398, 142, 2, True, tint=DUSK); f32(s); q = np.abs(X - 462) + np.abs(Y - 66); star = (np.minimum(np.abs(X - 462) * 4 + np.abs(Y - 66), np.abs(X - 462) + np.abs(Y - 66) * 4) < 34); s.a[star] = hx('fff8d0'); f32(s); s.glow(462, 66, 130, 130, 'ffe8a0', .7); return done(f32(s))


SCENES = dict(giant_bakery='die-baeckerei', giant_hats_fly='guten-morgen', giant_invited='eingeladen', giant_measured='gemessen', giant_sleeves_up='aermel-hoch', giant_arm_in_the_hatch='so-weit-er-passt', giant_table_on_his_hand='der-tisch', giant_stretches='er-streckt-sich', giant_pocket='die-tasche', giant_candle='kissen-und-kerze', giant_laurel_leaf='ein-blatt', giant_the_door_didnt='die-tuer', giant_logbook='logbuch', giant_long_ladder='die-lange-leiter')
NAMES = {n: n for n in SCENES}
