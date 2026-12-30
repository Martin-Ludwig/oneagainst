"""The stills of the fortieth act: a burglary in which nothing happens the way it was told, except for one thing, and that he had left out.

Whoever is out of the cabinet at the end has lost somebody. Nobody in these pictures says so."""
from story_told import *
from story_yesterday import GLYPHS
import bigscale, cabinetdoor, callbell, cloakroom, grandfatherclause, grandma, magpie, nightporter, scene_cabinet as SC, tumbler, wardenwicket, story as ST0

for m_ in (SC.low.SEA, magpie.MATS): story_evenfield.MATS |= {k: v for k, v in m_.items() if k not in story_evenfield.MATS}
BST = magpie.stills()
def tau_c(pose='rest', i=1, **kw): return tau(pose, i, look='cloak', **kw)
def riva_c(pose='rest', i=1, **kw): return riva(pose, i, look='cloak', **kw)
def baron_c(what='watch', **kw): im = magpie.draw(BST[what] | dict(cloak=True, held='none') | kw)[0]; return im, magpie.OX, magpie.H - magpie.OY
def tum(an='home', i=0, **kw): return foe(tumbler, an, i, cloak=True, **kw)
def old(an='sits', i=0, **kw): p = grandma.frames()[an][i] | dict(plain=False, bag=True) | kw; S = grandma.SEAT if p['chair'] else grandma.SIZE; return grandma.draw(p)[0], S[2], S[1] - S[3]
def bell(an='rings', i=1): return foe(callbell, an, i)
def there(p, kind='', rays=.3, blur_=0):
    s = f32(place(p, rays=rays, far=f'{p}_{kind}_far' if kind else f'{p}_far', show=NONE))
    if blur_: s.a = blurred(s.a, blur_); f32(s)
    return s


def glass(s, x, base, w, h, lit='fcecc4', back=True):
    """A case. back: what lies behind whoever stands in it; otherwise the pane and the frame in front."""
    X, Y = XY(); y0 = base - h; q = (np.abs(X - x) < w / 2) & (Y > y0) & (Y < base)
    if back:
        rect(s, x - w // 2 - 14, y0 - 18, x + w // 2 + 14, 480, '3c2030'); rect(s, x - w // 2 - 10, y0 - 14, x + w // 2 + 10, 480, '7c4c40'); s.a[q] = ramp(clip(1.15 - np.hypot((X - x) / (w * .8), (Y - y0 - 20) / (h * 1.05))), [(0, '2c3464'), (.5, '7480a8'), (1, lit)])[q]; rect(s, x - w // 2, base - 9, x + w // 2, base, '5c4488'); rect(s, x - w // 2, base - 9, x + w // 2, base - 6, 'a48ccc'); return f32(s)
    for g in (-.32, .02): m = q & (np.abs(X - x + (Y - y0) * .55 - w * (.30 + g)) < (9 if g < 0 else 3)); s.a[m] = s.a[m] * .72 + np.array(hx('f4ffff')) * .28
    for a, b, c, d in ((x - w // 2 - 8, y0 - 12, x - w // 2, base + 8), (x + w // 2, y0 - 12, x + w // 2 + 8, base + 8), (x - w // 2 - 8, y0 - 12, x + w // 2 + 8, y0), (x - w // 2 - 8, base, x + w // 2 + 8, base + 10)): rect(s, a - 1, b - 1, c + 1, d + 1, '5c3414'); rect(s, a, b, c, d, 'd8a03c'); rect(s, a, b, c, b + 3, 'fce494')
    return f32(s)


def cabinet_golden_door():
    """All of them in evening dress in front of a golden door."""
    s = f32(place('coatcheck', rays=0, far='coatcheck_far', show=NONE)); X, Y = XY(); n = noise(480, 640, 90, 3, 5) - .5; w = Y < 320; s.a[w] = ramp(clip(Y / 320 + .2 * n), [(0, '141c44'), (.7, '34406c'), (1, '5c6890')])[w]
    for y in range(20, 320, 34): [s.a.__setitem__((np.abs(Y - y) < 1.2) | ((np.abs(X - x - 34 * (y // 34 % 2)) < 1.2) & (Y > y) & (Y < y + 34)) & w, hx('242c5c')) for x in range(-20, 660, 68)]
    x = 332
    for g, c in ((26, '5c3414'), (22, 'dca038'), (12, '9c6420'), (8, 'fce494'), (4, 'dca038')): m = (np.abs(X - x) < 76 + g) & (Y > 70 - g) & (Y < 326) & ((np.hypot((X - x), (Y - 146)) < 76 + g) | (Y > 146)); s.a[m] = hx(c)
    m = (np.abs(X - x) < 76) & (Y > 70) & (Y < 326) & ((np.hypot(X - x, Y - 146) < 76) | (Y > 146)); s.a[m] = ramp(clip((X - x + 76) / 152), [(0, 'fce08c'), (.4, 'ecb848'), (1, 'b07c28')])[m]; s.a[m & (np.abs(X - x) < 1.6)] = hx('7c4c14')
    for sx in (-1, 1):
        for y, h in ((150, 34), (232, 30), (298, 18)): q = (np.abs(X - x - 38 * sx) < 24) & (np.abs(Y - y) < h); s.a[q] = hx('9c6420'); s.a[q & (np.abs(X - x - 38 * sx) < 21) & (np.abs(Y - y) < h - 3)] = hx('dcA440'.lower())
        s.a[np.hypot(X - x - 9 * sx, Y - 212) < 5] = hx('fff8d0')
    f32(s); s.glow(x, 190, 240, 200, 'ffd880', .22); f32(s); pic(s, foe(wardenwicket, 'stands', 0), 540, 344, 2); pic(s, baron_c('watch', tags=2), 262, 348, 3, True); pic(s, tum('home', 1), 378, 350, 1, True); pic(s, emil_('stand', 1), 438, 350, 2); pic(s, tau_c(), 154, 346, 3); pic(s, riva_c(), 66, 344, 3); return done(f32(s))


def cabinet_polite_bell():
    """The door has closed behind them. A bell rings, very politely."""
    s = there('coatcheck', blur_=2); X, Y = XY(); pic(s, bell('rings', 1), 330, 118, 3); s.glow(330, 60, 130, 90, 'fff0b0', .3); f32(s); rect(s, -4, 30, 66, 336, '5c3414'); rect(s, -4, 34, 60, 336, 'dca038'); rect(s, 4, 60, 48, 180, '9c6420'); rect(s, 7, 63, 45, 177, 'ecb848'); rect(s, 4, 200, 48, 320, '9c6420'); rect(s, 7, 203, 45, 317, 'ecb848'); f32(s); pic(s, foe(fenna, 'cross', 0) if 'cross' in fenna.frames() else foe(fenna, 'idle', 0), 398, 346, 2); pic(s, baron_c('watch'), 526, 348, 3); pic(s, tau_c(nod=-14), 236, 346, 3); pic(s, riva_c(nod=-14), 126, 344, 3); return done(f32(s))


def cabinet_two_of_him():
    """He is awake, his carpet is dry, and there are two of him."""
    s = there('coatcheck'); X, Y = XY(); m = (np.abs(X - 452) < 184 + (Y - 326) * 1.3) & (Y > 326) & (Y < 372); s.a[m] = hx('dcc890'); s.a[m & ((Y < 331) | (Y > 366))] = hx('a07c44'); s.a[m & (np.abs(Y - 348) < 1.6)] = hx('b89458'); f32(s); pic(s, foe(nightporter, 'idle', 0), 530, 350, 2); pic(s, foe(nightporter, 'idle', 3), 392, 352, 2); pic(s, tau_c(), 176, 346, 3); pic(s, riva_c(), 66, 344, 3); return done(f32(s))


def cabinet_small_waistcoat():
    """One hook hangs low, as if for somebody very small. He looks elsewhere."""
    s = there('coatcheck', blur_=5); X, Y = XY(); s.a = s.a * .82; f32(s); x, y = 318, 214
    s.a[(np.abs(X - x) < 27) & (Y > y + 6) & (Y < y + 66) & (np.abs(X - x) < 14 + (Y - y) * .25)] *= np.array([1.24, 1.2, 1.12]); f32(s)                       # where something hung for years the wall is lighter
    for g, c in ((2.4, '4c2810'), (0, 'dca038')): s.a[(np.abs(X - x) < 25 + g) & (np.abs(Y - y + 6) < 7 + g)] = hx(c); s.a[seg(X, Y, (x, y), (x, y + 24)) < 4 + g] = hx(c); s.a[seg(X, Y, (x, y + 24), (x + 13, y + 28)) < 4 + g] = hx(c); s.a[seg(X, Y, (x + 13, y + 28), (x + 17, y + 18)) < 4 + g] = hx(c)
    [s.a.__setitem__(np.hypot(X - x - d, Y - y + 6) < 2.4, hx('7c4c14')) for d in (-17, 17)]; s.a[seg(X, Y, (x - 2, y + 2), (x - 2, y + 22)) < 1] = hx('fff0b0'); s.glow(x, y + 20, 120, 100, 'ffe8b0', .16); f32(s); pic(s, riva_c(nod=4), 156, 348, 4); pic(s, baron_c('watch', look=(2, -1), beak=0., nod=-10), 506, 350, 4); return done(f32(s))


def cabinet_somebodys_favourite():
    """Everything in here has been loved by somebody once."""
    s = there('favourites', blur_=3); s.a = s.a * .86; f32(s); glass(s, 468, 300, 200, 236); import favouritetoy as FT; pic(s, foe(FT, 'waits' if 'waits' in FT.frames() else 'idle', 0), 470, 296, 2); glass(s, 468, 300, 200, 236, back=False); X, Y = XY(); rect(s, 0, 336, 640, 480, '181840'); s.a[Y > 336] = ramp(clip((Y - 336) / 100), [(0, '4c4c84'), (1, '181838')])[Y > 336]; f32(s); pic(s, tau_c(nod=-6), 268, 350, 4); pic(s, riva_c(nod=-6), 112, 348, 4); return done(f32(s))


def ladder2(s, x0, y0, x1, y1, w=54, c=('4c2c24', '9c6444', 'd49c6c')):
    X, Y = XY(); n = int(abs(y0 - y1) / 34)
    for i in range(1, n): t = i / n; a = x0 + (x1 - x0) * t; b = y0 + (y1 - y0) * t; [s.a.__setitem__(seg(X, Y, (a - w / 2, b), (a + w / 2, b)) < g, hx(q)) for g, q in ((6, c[0]), (4, c[1]))]; s.a[(np.abs(Y - b + 2) < 1) & (np.abs(X - a) < w / 2)] = hx(c[2])
    for d in (-w / 2, w / 2): [s.a.__setitem__(seg(X, Y, (x0 + d + o, y0), (x1 + d + o, y1)) < g, hx(q)) for g, q, o in ((8, c[0], 0), (6, c[1], 0), (1.6, c[2], -2.4))]
    return f32(s)


def cabinet_its_thursday():
    """She stops in front of the last ladder. He has brought a flask, of course."""
    s = there('favourites', blur_=3); ladder2(s, 566, 352, 520, -10, 70); pic(s, riva_c(), 408, 350, 4, True); pic(s, tau_c(), 176, 350, 4); X, Y = XY(); x, y = 252, 268
    for g, c in ((2.4, '1c2038'), (0, '4c7898')): s.a[(np.abs(X - x) < 14 + g) & (Y > y - 34 - g) & (Y < y + 26 + g)] = hx(c)
    rect(s, x - 14, y - 34, x + 14, y - 18, 'c8d0dc'); rect(s, x - 14, y - 34, x + 14, y - 30, 'ffffff'); rect(s, x - 14, y - 4, x + 14, y + 8, 'f0c050'); rect(s, x - 11, y - 16, x - 7, y + 24, '94bcd0'); return done(f32(s))


def spoon_(s, x, y, a, k=1.):
    X, Y = XY(); t = np.radians(a); u = np.array([np.cos(t), np.sin(t)]); p = np.array([x, y]); q = p + u * 30 * k
    for g, c in ((2, '24283c'), (0, 'ccd4e4')): s.a[seg(X, Y, p, q) < 2.4 * k + g] = hx(c); d = (X - q[0]) * u[0] + (Y - q[1]) * u[1]; e = -(X - q[0]) * u[1] + (Y - q[1]) * u[0]; s.a[np.hypot((d - 7 * k) / (11 * k + g), e / (7.4 * k + g)) < 1] = hx(c)
    s.a[np.hypot(X - q[0] - u[0] * 9 * k, Y - q[1] - u[1] * 9 * k) < 2.6 * k] = hx('7c88a4'); return f32(s)


def cabinet_two_dented_spoons():
    """Supper between two glass cases. Somebody keeps watch and looks over, for the third time."""
    s = there('favourites', blur_=4); s.a = s.a * np.array([.62, .62, .74], np.float32); f32(s); glass(s, 56, 250, 128, 200); pic(s, prop(SC.showcase, 1), 56, 262, 1); s2 = s; glass(s2, 56, 250, 128, 200, back=False); glass(s, 470, 250, 120, 200); glass(s, 470, 250, 120, 200, back=False); X, Y = XY(); q = Y > 326; s.a[q] = ramp(clip((Y - 326) / 110), [(0, '585c94'), (1, '181838')])[q]; f32(s); s.glow(262, 270, 200, 130, 'ffdc98', .4); f32(s); pic(s, tau_c('sit', 0, nod=6), 188, 350, 3); pic(s, riva_c('sit', 0, nod=6), 336, 350, 3, True); x, y = 262, 340
    for g, c in ((2.4, '1c2038'), (0, '4c7898')): s.a[(np.abs(X - x) < 13 + g) & (Y > y - 46 - g) & (Y < y + g)] = hx(c)
    rect(s, x - 13, y - 22, x + 13, y - 12, 'f0c050'); rect(s, x - 10, y - 44, x - 6, y - 2, '94bcd0'); [s.a.__setitem__((np.abs(X - x - d - 3 * np.sin(Y / 6)) < 1.6) & (Y < y - 52) & (Y > y - 82), hx('f4f4fc')) for d in (-5, 6)]; f32(s); spoon_(s, 222, 296, -34, .8); spoon_(s, 304, 296, 214, .8); pic(s, baron_c('watch', look=(-1, 2), beak=0.), 566, 348, 3); return done(f32(s))


def ship_at(s, x, y, k, turn=4): pic(s, tie_small(k, turn), x, y, 1); return s


def cabinet_you_are_late():
    """She has counted the nights, and she has kept a lamp on."""
    s = there('topshelf', 'gone', blur_=2); X, Y = XY(); s.a[np.hypot((X - 440) / 150, (Y - 330) / 22) < 1] = hx('3c3468'); s.a[np.hypot((X - 440) / 144, (Y - 325) / 19) < 1] = hx('7468ac'); f32(s); s.glow(440, 230, 230, 160, 'fff0b8', .35); ship_at(s, 470, 330, 1.45, 2); pic(s, emil_('stand', 1), 268, 346, 2); pic(s, tau_c(), 178, 346, 3); pic(s, riva_c(), 70, 344, 3); return done(f32(s))


def cabinet_built_this_lock():
    """She needs a moment to say goodbye to a lock."""
    s = there('topshelf', 'gone', blur_=4); X, Y = XY(); rect(s, 330, -4, 640, 344, '5c3414'); rect(s, 336, -4, 640, 340, 'dca038'); rect(s, 336, -4, 342, 340, 'fff0b0'); rect(s, 380, -4, 640, 340, '9c6420'); q = (X > 386) & (Y < 340); s.a[q] = ramp(clip((X - 386) / 254 + Y / 900), [(0, '9cc8d8'), (.5, 'c8e8ec'), (1, '6c9cb8')])[q]; [s.a.__setitem__(q & (np.abs(X + Y * .5 - v) < w), hx('f0fcff')) for v, w in ((560, 12), (600, 4))]; f32(s); ship_at(s, 540, 300, .9, 3); x, y = 360, 196
    for g, c in ((3, '3c2010'), (0, 'f0c050')): s.a[(np.abs(X - x) < 25 + g) & (np.abs(Y - y) < 34 + g)] = hx(c)
    rect(s, x - 25, y - 34, x + 25, y - 28, 'fff4c0'); [s.a.__setitem__((np.abs(np.hypot(X - x, (Y - y)) - r) < 1.2), hx('a8701c')) for r in (12, 18)]; s.a[(np.hypot(X - x, Y - y + 4) < 6) | ((np.abs(X - x) < 3) & (Y > y - 4) & (Y < y + 13))] = hx('2c1810'); f32(s); im, ox, oy = tum('home_talk', 0, look=(1, 0)); pic(s, (im, ox, oy), 214, 350, 2, True); return done(f32(s))


def cabinet_dented_old_thing():
    """He holds her as if she were made of glass."""
    s = there('topshelf', 'gone', blur_=5); s.glow(320, 190, 260, 180, 'fff0c0', .3); f32(s); pic(s, baron_c('reach', eyes='open', beak=.2, nod=6), 462, 350, 4); ship_at(s, 196, 206, 1.35, -3); return done(f32(s))


def cabinet_the_light():
    """Somebody has switched on the light. All of them stand in it."""
    s = there('topshelf', 'gone', rays=0); X, Y = XY(); dark_ = np.array([.24, .22, .40], np.float32); lit = (X > 150 - (Y - 320) * .2) & (X < 600) & (Y > 70 + (X - 150) * .0) if False else ((X - 640) * .10 + 74 < Y) & (X > 128) & (Y < 326 + (X - 128) * .03); fl = (Y > 326) & (X > 128 - (Y - 326) * 2.2) & (Y < 480)
    base = s.a.copy(); s.a = base * dark_; m = lit | fl; s.a[m] = np.clip(base[m] * np.array([1.28, 1.2, .98]) + .10, 0, 1); q = Y > 350; s.a[q] = (s.a * (1 - np.clip((Y - 350) / 70, 0, 1))[..., None])[q]; f32(s)
    X0 = ((tau_c(), 330, 3, False), (riva_c(), 226, 3, False), (emil_('stand', 1), 412, 2, False), (foe(fenna, 'idle', 0), 150, 2, False)); F_ = [(baron_c('watch', eyes='wide'), 520, 3, False), (tum('home', 0), 604, 1, True)] + list(X0)
    for im, x, k, fl_ in F_:                                                                       # shadows on the wall behind them, to the left
        t = s.a.copy(); pic(s, im, x - 34, 330, k, fl_, tint=np.array([0, 0, 0], np.float32)); d = np.abs(s.a - t).max(-1) > .02; s.a = np.where((d & lit)[..., None], t * np.array([.66, .56, .62]), t); f32(s)
    for im, x, k, fl_ in F_: pic(s, im, x, 348, k, fl_, tint=np.array([1.12, 1.08, .96], np.float32))
    return done(f32(s))


def cabinet_cold_tea():
    """An armchair by the wall, cold tea, eleven rings."""
    s = there('weighed', blur_=4); s.a = s.a * .84; f32(s); X, Y = XY(); s.glow(400, 200, 230, 200, 'ffdc98', .3); f32(s); pic(s, old('sits', 0), 410, 350, 3); rect(s, 154, 262, 262, 268, '5c3414'); rect(s, 156, 256, 260, 264, 'c08c54'); rect(s, 156, 256, 260, 259, 'f0c890'); rect(s, 202, 266, 214, 344, '8c5c3c'); rect(s, 180, 338, 236, 346, '8c5c3c'); m = lambda g: (np.abs(X - 206) < 23 + g - np.maximum(Y - 238, 0) * .5) & (Y > 224 - g) & (Y < 254 + g); s.a[m(2)] = hx('2c2440'); s.a[m(0)] = hx('ecf0f8'); s.a[m(0) & (X > 216)] = hx('acb4d0'); s.a[(np.abs(np.hypot(X - 232, Y - 236) - 7) < 2.4)] = hx('ecf0f8'); s.a[np.hypot((X - 206) / 21, (Y - 225) / 4) < 1] = hx('8c5c30'); s.a[np.hypot((X - 206) / 34, (Y - 254) / 4) < 1] = hx('c4cce0'); return done(f32(s))


def level(): p = bigscale.frames()['level'][0]; return bigscale.draw(p)[0], bigscale.OX, bigscale.H - bigscale.OY


def cabinet_exactly_the_same():
    """The scale does not move any more, and he takes off his hat."""
    s = there('weighed', blur_=3); s.glow(250, 160, 260, 170, 'ffe8b0', .3); f32(s); pic(s, level(), 232, 340, 2); pic(s, tare('bare', 1, big=.72, scale=0), 512, 346, 2); return done(f32(s))


def cabinet_enough():
    """He puts the ship into his friend's arms."""
    s = there('weighed', blur_=5); s.glow(320, 200, 260, 190, 'ffe8b8', .34); f32(s); pic(s, tau_c(nod=-4), 150, 350, 4); pic(s, baron_c('reach', eyes='open', beak=.2, nod=8), 520, 350, 4); ship_at(s, 262, 254, 1.05, 0); return done(f32(s))


def cabinet_shuts_the_door():
    """He pulls the door shut himself, from the inside."""
    s = there('weighed', blur_=6); s.a = s.a * np.array([.60, .60, .74], np.float32); f32(s); X, Y = XY(); glass(s, 320, 326, 300, 292); pic(s, baron_c('watch', cloak=False, beak=0., eyes='open', handN=(28, 34, 20), tags=1), 330, 320, 3); s.a = s.a.astype(np.float64); minihopper.small(s.a, X, Y, hx, 424, 304, 2.6); f32(s); glass(s, 320, 326, 300, 292, back=False)
    rect(s, 168, 26, 186, 336, '5c3414'); rect(s, 171, 28, 183, 334, 'fce494'); rect(s, 176, 28, 183, 334, 'dca038'); m = np.hypot(X - 178, Y - 196) < 8; s.a[m] = hx('5c3414'); s.a[np.hypot(X - 178, Y - 196) < 6] = hx('fff4c0'); s.glow(320, 90, 200, 130, 'fff0c8', .2); return done(f32(s))


def cabinet_written_on_my_beak():
    """A beak opens in front of the window, and it is larger than the window."""
    s = Stage(); X, Y = XY(); n = noise(480, 640, 90, 3, 5) - .5; s.a[:] = ramp(clip(Y / 340 + .14 * n), [(0, '1c2c60'), (1, '6c88bc')]); f32(s); pic(s, bill('idle', 0, full=.0, eyes='wide', mouth=.8), 400, 470, 3); keep = s.a.copy(); m = np.hypot((X - 326) / 262, (Y - 160) / 176) < 1; wall = there('weighed', blur_=6).a * .8; s.a = np.where(m[..., None], keep, wall).astype(np.float32)
    e = np.hypot((X - 326) / 262, (Y - 160) / 176); s.a[(e > 1) & (e < 1.075)] = hx('b07c34'); s.a[(e > 1) & (e < 1.02)] = hx('5c3414'); s.a[(e > 1.055) & (e < 1.075)] = hx('fce08c'); q = Y > 336; s.a[q] = s.a[q] * .5; f32(s); pic(s, tau_c(nod=-12), 120, 354, 3); pic(s, riva_c(nod=-12), 36, 352, 3); return done(f32(s))


def cabinet_from_outside():
    """The house at night, from below. High up somebody stands very straight."""
    s = Stage(); X, Y = XY(); n, f = noise(480, 640, 100, 3, 6) - .5, noise(480, 640, 8, 2, 7) - .5; s.a[:] = ramp(clip(Y / 380 + .10 * n), [(0, '0c1438'), (.6, '243868'), (1, '4c6494')]); r = np.random.default_rng(7); [s.a.__setitem__(np.hypot(X - x, Y - y) < q, hx('e4ecfc')) for x, y, q in zip(r.integers(4, 636, 70), r.integers(4, 250, 70), r.uniform(.8, 1.8, 70))]
    for x, y, a, b in ((40, 40, 170, 70), (610, 30, 160, 84), (30, 330, 190, 60), (620, 330, 170, 70)): s.a[np.hypot((X - x) / a, (Y - y + 9 * np.sin(X / 13)) / b) + .5 * f < 1] = hx('1c2c44')                    # leaves of the crown
    m = (np.abs(X - 330) < 118) & (Y > 62) & (Y < 360); s.a[m] = hx('242448'); s.a[m & (X < 222)] = hx('484c84'); t = (Y > 14) & (Y < 66) & (np.abs(X - 330) < 134 - (66 - Y) * 1.3); s.a[t] = hx('343464'); s.a[t & (X < 300 - (66 - Y))] = hx('5c60a0'); rect(s, 196, 62, 464, 70, 'c08c3c'); rect(s, 196, 62, 464, 64, 'fce08c')
    for y in (190, 268): rect(s, 212, y, 448, y + 5, '3c3c6c'); [rect(s, x - 17, y + 16, x + 17, y + 62, '12183c') for x in (254, 330, 406)]; [rect(s, x - 14, y + 19, x + 14, y + 59, '1c2850') for x in (254, 330, 406)]
    rect(s, 268, 82, 392, 184, 'c08c3c'); rect(s, 268, 82, 392, 85, 'fce494'); q = (X > 275) & (X < 385) & (Y > 90) & (Y < 178); s.a[q] = ramp(clip(1.1 - np.hypot((X - 330) / 90, (Y - 110) / 100)), [(0, 'c88c44'), (1, 'fff4c4')])[q]; f32(s); s.glow(330, 134, 200, 150, 'ffdc90', .36); f32(s); pic(s, baron_c('watch', cloak=False, beak=0., eyes='open', nod=0, handF=(6, 24, -22), tags=1), 330, 176, 1, tint=np.array([.34, .26, .40], np.float32)); return done(f32(s))


def cabinet_logbook():
    """The book is back, and the page was empty."""
    s = paper_(Stage()); s.a = s.a * .95; X, Y = XY(); [s.a.__setitem__(np.abs(Y - y) < .8, hx('c4c0c8')) for y in range(84, 330, 44)]; s.a[np.abs(X - 84) < 1] = hx('e0b48c'); f32(s); write(s, 'One ship back.', 116, 168, 14, '34406c', 401, k=2.6); write(s, 'One friend short.', 116, 256, 14, '34406c', 402, k=2.6); return end_page(f32(s))


def cabinet_the_stool():
    """Night. She sits where nobody was meant to see her sitting."""
    s = there('weighed', rays=0, blur_=5); s.a = s.a * np.array([.42, .44, .66], np.float32); f32(s); X, Y = XY(); glass(s, 212, 286, 208, 250, lit='dcd4c0'); pic(s, baron_c('watch', cloak=False, beak=0., eyes='shut', nod=8, handF=(6, 24, -22), tags=2), 218, 280, 2); glass(s, 212, 286, 208, 250, back=False); rect(s, 0, 336, 640, 480, '1c1838'); s.a[Y > 336] = ramp(clip((Y - 336) / 90), [(0, '3c3464'), (1, '141430')])[Y > 336]; f32(s)
    [rect(s, x, 306, x + 8, 350, '4c2c30') for x in (344, 398)]; rect(s, 338, 298, 412, 308, '5c4488'); rect(s, 338, 298, 412, 301, 'a48ccc'); T = np.array([.80, .80, 1.0], np.float32); pic(s, old('home', 0), 376, 310, 2, tint=T); pic(s, tare('idle', 0, big=.72, scale=0, lb=(-2, 96)), 556, 350, 2, tint=T); tag(s, 502, 196, 1.1, lines=1, a=-6); s.a[(np.abs(X - 505) < 18) & (np.abs(Y - 196) < 12)] = hx('fff4d8'); return done(f32(s))


SCENES = dict(cabinet_golden_door='die-goldene-tuer', cabinet_polite_bell='hoefliche-klingel', cabinet_two_of_him='zwei-davon', cabinet_small_waistcoat='der-kleine-haken', cabinet_somebodys_favourite='lieblingsding', cabinet_its_thursday='donnerstag', cabinet_two_dented_spoons='zwei-loeffel', cabinet_you_are_late='ihr-seid-spaet', cabinet_built_this_lock='das-schloss', cabinet_dented_old_thing='das-alte-ding', cabinet_the_light='das-licht', cabinet_cold_tea='kalter-tee', cabinet_exactly_the_same='genau-gleich', cabinet_enough='genug', cabinet_shuts_the_door='die-tuer-zu', cabinet_written_on_my_beak='auf-dem-schnabel', cabinet_from_outside='von-aussen', cabinet_logbook='das-logbuch', cabinet_the_stool='der-hocker')
NAMES = {n: n for n in SCENES}
