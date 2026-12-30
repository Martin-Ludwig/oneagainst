"""The stills of the fiftieth act: midnight does not come any more, and behind a narrow door in the mill lies yesterday, seen from behind.

The most important pictures are minute_how_clean_you_are and minute_a_root: he sees his own first morning, and helps himself."""
from story_sunrise import *
from story_rusk import _there_
from story_inside import bowl
import ambush, auntieonce, eggtimer, hopper, nearly, scene_minute as MI, stagehand, themillstone, theprompter

GLYPHS.setdefault("'", (.3, [[(.14, 1.8), (.10, 1.44)]])); GLYPHS.setdefault('G', (1.1, [arc(.55, .88, .55, .88, 50, 330, 14) + [(1.04, .8), (.62, .8)]]))
for k_, v_ in MI.low.SEA.items(): story_evenfield.MATS.setdefault(k_, v_)


def at_(p, kind='', b=0): MI.low.SCRIPT = 'scene_minute.py'; s = _there_(p, kind); return soft(s, b) if b else s
def old_(p, b=0): s = _there_(p, ''); return soft(s, b) if b else s
def tn(pose='rest', i=1, **kw): return tau(pose, i, look='thursday', **kw)
def rn(pose='rest', i=1, **kw): return riva(pose, i, look='thursday', **kw)
def pair(s, x=74, y=348, k=3): pic(s, rn(), x, y - 2, k); return pic(s, tn(), x + 38 * k, y, k)
def bird(an='idle', i=0, **kw): return foe(nearly, an, i, **kw)
def lady(an='idle', i=0, **kw): return foe(auntieonce, an, i, **kw)
def miller_(): return ambush.folk('flour', 'wall', 'flour', None, 'flour', t=0), 38, 78


def young(pose='idle', i=0):
    """He himself on his first morning: the look of the first act, and a very clean scarf."""
    return hero.draw(of(HF, pose, i, hero.stills()))[0], hero.OX, hero.H - hero.OY


def locust(an='idle', i=0):
    w, h, ox, oy = hopper.KINDS['locust']['size']; return hopper.draw(hopper.frames('locust')[an][i])[0], ox, h - oy


def front(s, x0, y0, x1, y1, figs=(), cx=320, ground=330, k=1.):
    """The front of the scenery: a bright piece of the meadow that everybody knows, in a frame of boards. figs: (picture, x, scale, flip) in the picture that is cut out."""
    m = old_('meadow'); m.a = clip(m.a * 1.16 + .05); f32(m); [pic(m, im, x, ground, z, fl) for im, x, z, fl in figs]; w, h = int((x1 - x0) / k) // 2 * 2, int((y1 - y0) / k) // 2 * 2; a = m.a[ground + 22 - h:ground + 22, cx - w // 2:cx - w // 2 + w]; yi, xi = (np.arange(int(y1 - y0)) / k).astype(int).clip(0, h - 1), (np.arange(int(x1 - x0)) / k).astype(int).clip(0, w - 1)
    rect(s, x0 - 10, y0 - 10, x1 + 10, y1 + 6, '1c1420'); rect(s, x0 - 7, y0 - 7, x1 + 7, y1 + 6, 'e0b878'); rect(s, x0 - 2, y0 - 2, x1 + 2, y1, '1c1420'); s.a[y0:y1, x0:x1] = a[yi][:, xi]; f32(s); s.glow((x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) * .8, (y1 - y0) * .9, 'fff0c0', .16); return f32(s)


def narrow(s, x, y, h=200, w=70, see='backmeadow', open_=True, tone=None, side=-1):
    """A narrow door in the wall. see: the place behind it, or tone: only its light. It opens towards us."""
    rect(s, x - w / 2 - 9, y - h - 9, x + w / 2 + 9, y, '1c1420'); rect(s, x - w / 2 - 6, y - h - 6, x + w / 2 + 6, y, '94644c'); rect(s, x - w / 2 - 6, y - h - 6, x + w / 2 + 6, y - h - 3, 'd8a878'); rect(s, x - w / 2 - 2, y - h - 2, x + w / 2 + 2, y, '1c1420')
    if tone: X, Y = XY(); q = (np.abs(X - x) < w / 2) & (Y > y - h) & (Y < y); s.a[q] = ramp(clip((Y - y + h) / h), [(0, tone[0]), (1, tone[1])])[q]
    else: b = at_(see).a; hh = int(h) // 2 * 2; ww = int(w) // 2 * 2; f = 330 / hh; yi, xi = (20 + np.arange(hh) * f).astype(int), (320 + (np.arange(ww) - ww / 2) * f * .9).astype(int); s.a[int(y) - hh:int(y), int(x) - ww // 2:int(x) - ww // 2 + ww] = clip(b[yi][:, xi] * 1.12)
    if open_:
        X, Y = XY(); a = x + side * (w / 2 + 2); d = (X - a) * side; W_ = w * .62; t = clip(d / W_); q = (d > 0) & (d < W_) & (Y > y - h + 14 * t - 2) & (Y < y + 10 * t); g = (d > -2) & (d < W_ + 3) & (Y > y - h + 14 * t - 5) & (Y < y + 10 * t + 3); s.a[g] = hx('1c1420'); s.a[q] = hx('3c7464'); s.a[q & (np.abs((d / W_ * 3) % 1 - .5) > .44)] = hx('285048'); s.a[q & (d > W_ - 4)] = hx('6cac94'); ell_(s, a + side * W_ * .8, y - h * .46, 4, 4, 'e8b848')
    f32(s); s.glow(x, y - h * .5, w * 1.6, h * .8, tone[1] if tone else 'fff0c0', .26); return f32(s)


def cog_(s, x, y, r, n=14, a=.1, c=('6c4a34', 'b08050')):
    """The great wheel of the mill from near."""
    X, Y = XY(); d = np.hypot(X - x, Y - y); t = np.arctan2(Y - y, X - x) + a; te = r + r * .12 * clip(2.4 * np.cos(n * t) + .5); f = lambda g: (d < te + g) & (d > r * .76 - g) | (d < r * .22 + g) | ((np.min([np.abs((X - x) * np.sin(np.pi * i / 4 + a) - (Y - y) * np.cos(np.pi * i / 4 + a)) for i in range(4)], 0) < r * .07 + g) & (d < r * .8))
    s.a[f(3)] = hx('1c1420'); m = f(0); s.a[m] = ramp(clip(.5 - ((X - x) * .5 + (Y - y) * .8) / (1.9 * r)), [(0, c[0]), (1, c[1])])[m]; s.a[m & (np.abs(d - r * .88) < 1.6)] = hx('3c2420'); ell_(s, x, y, r * .09, r * .09, 'e0b060'); return f32(s)


def crack_(s, x, y, k=1.):
    """The crack in his bowl. x: where it is on the side of the bowl, y: its foot."""
    X, Y = XY(); P = [(x, y - 25 * k), (x - 4 * k, y - 19 * k), (x + 2 * k, y - 14 * k), (x - 2 * k, y - 7 * k)]; [s.a.__setitem__(seg(X, Y, p, q) < 1.1 * k ** .5, hx('102c34')) for p, q in zip(P, P[1:])]; return f32(s)


def ball_(s, x, y, r=9): s.glow(x, y, r * 7, r * 6, 'ffe08c', .42); f32(s); ell_(s, x, y, r + 2, r + 2, '8c5c18'); ell_(s, x, y, r, r, 'ffe07c'); ell_(s, x - r * .3, y - r * .3, r * .5, r * .5, 'ffffff'); return f32(s)


def feather_(s, x, y, k=1.):
    X, Y = XY(); a, b = (x, y), (x + 13 * k, y - 25 * k)
    for g, c in ((2.4, '1c1c34'), (0, '8cb0dc')): s.a[seg(X, Y, (x + 3 * k, y - 7 * k), b) < 4.6 * k + g] = hx(c)
    s.a[seg(X, Y, a, b) < 1.1 * k] = hx('f0f8ff'); return f32(s)


# ---------------------------------------------------------------- it stays Thursday

def minute_page_wont_come_off():
    """He shakes the calendar, and nothing falls out of it."""
    s = galley_(.7, 5); X, Y = XY(); c, d = np.cos(.09), np.sin(.09); u, v = (X - 470) * c + (Y - 176) * d, -(X - 470) * d + (Y - 176) * c
    for g, t in ((4, '3c2430'), (0, 'fffaec')): s.a[(np.abs(u) < 118 + g) & (np.abs(v) < 104 + g)] = hx(t)
    s.a[(np.abs(u) < 118) & (v < -70) & (v > -104)] = hx('2c8c8c'); [ell_(s, 470 + q, 88 + q * .09, 5, 5, '3c2430') for q in (-60, 60)]; f32(s); write(s, 'Thursday', 384, 196, 20, '3c4c8c', 501, k=3.6, tilt=.09); [s.a.__setitem__((np.abs(u) < 90) & (np.abs(v - q) < 1.4), hx('d4c8b4')) for q in (54, 74)]; f32(s); pic(s, emil_('stand', 1), 318, 348, 4); pic(s, tn(), 140, 350, 4); return done(f32(s))


def dinner(far=False):
    s = galley_(.7, 3); pic(s, tn('rest', 1, nod=8), 210, 338, 4); pic(s, rn('rest', 1, nod=8), 438, 336, 4, True); table_edge(s, 292); return s


def minute_soup_for_two():
    """The table is laid for two. She turns his bowl until the crack lies where his thumb is."""
    s = dinner(); bowl(s, 236, 350, 1.7); crack_(s, 210, 350, 1.7); bowl(s, 416, 350, 1.7, 'c88c44'); steam(s, 236, 298, 3, 5); steam(s, 416, 298, 3, 5); X, Y = XY(); [s.a.__setitem__((np.abs(np.hypot((X - 236) / 66, (Y - 344) / 17) - 1) < .06) & (Y > 346) & (X < 262), hx('fff0c0'))]; s.a[(X > 256) & (X < 272) & (np.abs(Y - 360) < (272 - X) * .5)] = hx('fff0c0'); return done(f32(s))


def night_window():
    s = sunrise_twelve_never_came(); return s


def minute_now_listen():
    """The miller at the window, in front of the clock on the wall."""
    s = night_window(); pair(s, 262, 350); return low(f32(s))


def minute_the_wheel_stops():
    """The wheel stands still. It is so quiet that one can hear the dough rise."""
    s = at_('millworks', b=3); dim(s, .8); cog_(s, 452, 150, 128); table_edge(s, 286); X, Y = XY(); ell_(s, 210, 262, 84, 54, '1c1420'); q = np.hypot((X - 210) / 80, (Y - 262) / 50) < 1; s.a[q] = ramp(clip((Y - 212) / 80 + (X - 210) / 300), [(0, 'fffaf0'), (.6, 'f0dcb8'), (1, 'c8a884')])[q]; f32(s)
    for g, c in ((3, '1c1420'), (0, 'c07c48')): t = clip((Y - 256) / 70); s.a[(np.abs(X - 210) < 100 + g - 34 * t) & (Y > 256 - g) & (Y < 326 + g)] = hx(c)
    rect(s, 112, 256, 308, 264, 'f0c088'); f32(s); s.glow(210, 230, 220, 130, 'ffd898', .3); return done(f32(s))


def minute_never_got_to_twelve():
    """The mill turns again, and it was not twelve."""
    s = at_('millworks', b=1); pic(s, miller_(), 480, 350, 4, True); return done(f32(pair(s, 96)))


# ---------------------------------------------------------------- the door in the mill

def minute_im_nearly():
    """A narrow door is open in the wall, and in front of it hangs a bird, half out of his own."""
    s = at_('millworks', b=2); narrow(s, 500, 316, 214, 74, side=1); pic(s, bird('talk', 0), 412, 350, 4); return done(f32(pair(s, 70)))


def minute_behind_the_scenery():
    """Through the gap one sees a meadow, from behind."""
    s = at_('millworks', b=5); dim(s, .8); narrow(s, 300, 340, 300, 170, side=-1); pic(s, bird('points', 0), 500, 350, 5); return done(f32(s))


def minute_the_narrow_door():
    """The two of them look at each other in front of it."""
    s = at_('millworks', b=5); dim(s, .8); narrow(s, 320, 330, 296, 120, side=1); pic(s, tn(), 176, 354, 5); pic(s, rn(), 500, 352, 5, True); return done(f32(s))


def minute_hard_boiled():
    """An egg timer gives them three minutes."""
    s = at_('millworks'); pic(s, foe(eggtimer, 'idle', 0), 486, 350, 3); return done(f32(pair(s, 84)))


# ---------------------------------------------------------------- the meadow from behind

def minute_how_clean_you_are():
    """At the front stands a young man with a very clean scarf."""
    s = at_('backmeadow', b=1); front(s, 292, 40, 560, 262, ((young('idle', 0), 330, 2, False),), 330, k=1.2); pic(s, rn('rest', 1), 96, 356, 4); pic(s, tn('rest', 1), 214, 358, 4); return done(f32(s))


def minute_wrong_side():
    """Somebody with a painted tree asks whether they are in this scene."""
    s = at_('backmeadow'); pic(s, foe(stagehand, 'asks', 0), 430, 350, 3); return done(f32(pair(s, 84)))


def minute_he_is_losing():
    """At the front he fights, and it does not look good."""
    s = at_('backmeadow', b=3); dim(s, .8); front(s, 170, 24, 610, 292, ((young('hurt', 0), 226, 2, False), (locust('raise', 3), 384, 2, False)), 312, k=1.36); pic(s, tn(), 88, 372, 4); return done(f32(s))


def root_(s, P, r):
    X, Y = XY()
    for g, c in ((3, '1c1420'), (0, '7c5038')):
        for i, (a, b) in enumerate(zip(P, P[1:])): s.a[seg(X, Y, a, b) < r * (1 - .10 * i) + g] = hx(c)
    [s.a.__setitem__(seg(X, Y, (a[0], a[1] - r * .4), (b[0], b[1] - r * .4)) < r * .2, hx('c89468')) for a, b in zip(P, P[1:])]; return f32(s)


def minute_a_root():
    """He pushes a root in front of its feet, from behind."""
    s = at_('backmeadow', b=4); dim(s, .74); front(s, 296, 20, 624, 300, ((locust('idle', 0), 320, 3, False),), 330, k=1.24); root_(s, [(214, 318), (276, 322), (336, 306), (392, 318), (438, 304)], 11); pic(s, tn('gather', 1), 150, 362, 5); return done(f32(s))


def minute_he_stumbles():
    """It has stumbled, and nobody will ever know."""
    s = at_('backmeadow', b=3); front(s, 208, 30, 440, 236, ((locust('down', -1), 356, 2, False), (young('idle', 0), 236, 2, False)), 300, k=1.0); pic(s, tn(), 128, 354, 4); pic(s, rn(), 514, 352, 4, True); return done(f32(s))


def minute_click():
    """At the front somebody cheers with a clean scarf. In the mill something goes click."""
    a = at_('backmeadow', b=5); front(a, 26, 30, 300, 330, ((young('raise', 3), 250, 3, False), (locust('down', -1), 392, 2, False)), 300, k=1.); b = at_('millworks', b=4); dim(b, .7); b.glow(500, 230, 150, 130, 'ffd878', .4); f32(b); pic(b, bird('locks', 0), 500, 344, 4); X, Y = XY(); q = X > 330 + (Y - 180) * -.12; a.a[q] = b.a[q]; e = np.abs(X - 330 + (Y - 180) * .12); a.a[e < 5] = hx('1c1420'); a.a[e < 2.4] = hx('fce8b0'); return done(f32(a))


def minute_painted_at_the_front():
    """He knocks on the scenery: it is only painted at the front."""
    s = at_('backmeadow'); pic(s, emil_('stand', 1), 486, 350, 4); X, Y = XY(); [s.a.__setitem__((np.abs(np.hypot(X - 566, Y - 262) - r) < 1.6) & (np.abs(np.arctan2(Y - 262, X - 566)) < .7), hx('fff0c0')) for r in (14, 23, 32)]; return done(f32(pair(s, 96)))


# ---------------------------------------------------------------- good evening

def barrel_(s, x, y, k=1.):
    X, Y = XY(); v = clip((y - Y) / (120 * k)); w = (44 + 34 * v * (1 - v)) * k
    for g, c in ((3, '1c1420'), (0, None)):
        q = (np.abs(X - x) < w + g) & (Y > y - 120 * k - g) & (Y < y + g); s.a[q] = hx(c) if c else ramp(clip((X - x) / (2.2 * w) + .5), [(0, 'c08c5c'), (1, '5c3830')])[q]
    q = (np.abs(X - x) < w) & (Y > y - 120 * k) & (Y < y); s.a[q & (np.abs((X - x) / w * 3.5 % 1 - .5) > .46)] = hx('54342c'); [s.a.__setitem__(q & (np.abs(v - t) < .035), hx('7c84a0')) for t in (.14, .5, .86)]; ell_(s, x, y - 120 * k, 46 * k, 13 * k, '1c1420'); ell_(s, x, y - 120 * k, 43 * k, 11 * k, '4494c8'); ell_(s, x - 8 * k, y - 122 * k, 24 * k, 4 * k, 'b4f0f4'); return f32(s)


def pour(s, P, r=6):
    X, Y = XY(); [s.a.__setitem__(seg(X, Y, a, b) < r + 2, hx('24509c')) for a, b in zip(P, P[1:])]; [s.a.__setitem__(seg(X, Y, a, b) < r, hx('78c8e4')) for a, b in zip(P, P[1:])]; [s.a.__setitem__(seg(X, Y, (a[0] - 2, a[1]), (b[0] - 2, b[1])) < r * .3, hx('f0ffff')) for a, b in zip(P, P[1:])]; return f32(s)


def bucket(s, x, y, k=1.):
    X, Y = XY(); c, d = np.cos(.7), np.sin(.7); u, v = ((X - x) * c + (Y - y) * d) / k, (-(X - x) * d + (Y - y) * c) / k
    for g, t in ((3, '1c1420'), (0, '8c98b8')): s.a[(np.abs(u) < 20 - .18 * v + g) & (np.abs(v) < 20 + g)] = hx(t)
    s.a[(np.abs(u + 8) < 3) & (np.abs(v) < 17)] = hx('dce4f4'); return f32(s)


def minute_the_rain_barrel():
    """She fills the glass again, at the rain barrel."""
    s = at_('goodevening', b=1); barrel_(s, 78, 344, 1.05); pic(s, lady('half_idle', 1, water=.7, eyes='glad'), 454, 354, 3); X, Y = XY(); pic(s, rn('rest', 1), 206, 352, 4); [s.a.__setitem__(seg(X, Y, a, b) < 3.4, hx('1c1420')) or s.a.__setitem__(seg(X, Y, a, b) < 2, hx('d4b074')) for a, b in (((300, 8), (300, 74)), ((276, 8), (270, 236)))]; rect(s, 262, 0, 316, 12, '1c1420'); rect(s, 265, 0, 313, 9, '7c84a0'); pour(s, [(318, 96), (344, 104), (366, 130), (390, 200)], 7); bucket(s, 300, 98, 1.1); return done(f32(s))


def minute_who_might_you_be():
    """The glass is full, and she is pleased to meet somebody."""
    s = at_('goodevening'); pic(s, lady('talk', 0), 462, 352, 3); return done(f32(pair(s, 70)))


def minute_the_poor_bird():
    """She sees the small feather, and for a moment she does not swim."""
    s = at_('goodevening', b=4); dim(s, .86); pic(s, lady('still', 1), 466, 372, 4); pic(s, rn('rest', 1), 130, 366, 5); feather_(s, 236, 250, 1.8); s.glow(248, 226, 60, 50, 'c8e4ff', .3); return done(f32(s))


# ---------------------------------------------------------------- the thief

def minute_only_borrowed():
    """He sits on the great wheel and tells them everything."""
    s = at_('millworks', b=2); dim(s, .9); cog_(s, 474, 316, 104, 12); pic(s, bird('shrugs', 0), 474, 212, 3); return done(f32(pair(s, 80)))


DOORS_ = ((250, ('a8441c', 'fcb848')), (390, ('2c5c9c', 'a8dcf4')), (530, ('7c4c74', 'f4dcc4')))


def three(s, y=300, h=170, x0=250, dx=140, w=62): [narrow(s, x0 + dx * i, y, h, w, tone=t, side=1) for i, (x, t) in enumerate(DOORS_)]; return s


def minute_three_good_ones():
    """Three shining balls fall out and roll away, each through another door."""
    s = at_('millworks', b=3); dim(s, .8); three(s); pic(s, bird('spills', 0, drop=0), 96, 350, 4); X, Y = XY()
    for x, y, r in ((226, 330, 9), (366, 322, 8), (510, 314, 7)): [s.a.__setitem__(np.hypot(X - x + 16 * j, Y - y - 1.6 * j) < 4 - .7 * j, hx('fff0b4')) for j in range(1, 5)]; ball_(s, x + 8, y, r)
    return done(f32(s))


def minute_thats_fair():
    """Three doors are open, and three minutes are to be fetched."""
    s = at_('millworks', b=3); dim(s, .84); three(s, 262, 160, 246, 104, 46); pic(s, bird('talk', 1), 546, 352, 3); return done(f32(pair(s, 70, 352)))


# ---------------------------------------------------------------- the next morning

def minute_he_turns_the_bowl():
    """The crack points away from him. He waits a moment, and turns the bowl himself."""
    s = dinner(); bowl(s, 236, 350, 1.7); crack_(s, 268, 350, 1.7); bowl(s, 416, 350, 1.7, 'c88c44'); steam(s, 236, 298, 3, 5); steam(s, 416, 298, 3, 5); return done(f32(s))


def minute_id_have_noticed():
    """He puts the salt on the table."""
    s = galley_(.7, 3); pic(s, rn(), 140, 336, 4); pic(s, tn(), 288, 338, 4); pic(s, emil_('stand', 1), 480, 326, 5); table_edge(s, 292); bowl(s, 160, 346, 1.4, 'c88c44'); bowl(s, 306, 346, 1.4); rect(s, 400, 296, 426, 340, '241c34'); rect(s, 403, 306, 423, 337, 'f4f8ff'); rect(s, 403, 299, 423, 307, '8c98b8'); [ell_(s, x, 302, 1.6, 1.6, '241c34') for x in (408, 413, 418)]; return done(f32(s))


def minute_logbook():
    """One thief found."""
    s = paper_(Stage()); s.a = s.a * .95; f32(s); [write(s, t, 84, 104 + 54 * i, 13, '3c4c8c', 510 + i, k=2.4) for i, t in enumerate(('One thief found.', 'He was very honest about it.', 'Three minutes to fetch.'))]; [(ell_(s, x, 290, 19, 19, 'b88428'), ell_(s, x, 290, 16, 16, 'fce08c'), ell_(s, x - 5, 285, 5, 5, 'ffffff')) for x in (110, 170, 230)]; return end_page(f32(s))


def minute_fourteen_more():
    """Behind the tiny door it is much larger than one would think. He puts a shining jar on the shelf."""
    s = Stage(); X, Y = XY(); n = noise(480, 640, 60, 3, 9) - .5; s.a[:] = ramp(clip(.5 - np.hypot((X - 300) / 520, (Y - 200) / 340) + .2 * n), [(0, '08081a'), (.6, '1c1a3c'), (1, '3c3058')]); f32(s); rect(s, 0, 196, 640, 214, '1c1020'); rect(s, 0, 199, 640, 211, '6c4434'); rect(s, 0, 199, 640, 202, 'c89060')
    def jar(x, y, on=1): s.glow(x, y - 28, 70, 60, 'ffd868', .34); f32(s); rect(s, x - 19, y - 52, x + 19, y, '14142c'); rect(s, x - 16, y - 48, x + 16, y - 3, 'e8b84c'); rect(s, x - 12, y - 42, x + 12, y - 8, 'ffe890'); rect(s, x - 12, y - 44, x - 8, y - 12, 'ffffff'); rect(s, x - 14, y - 58, x + 14, y - 50, '14142c'); rect(s, x - 11, y - 56, x + 11, y - 52, '8c6448')
    [jar(30 + 52 * i, 198) for i in range(7)]; f32(s); jar(424, 198); pic(s, bird('glad', 0, la=(-26, 60)), 508, 350, 5); f32(s); s.glow(430, 230, 170, 150, 'ffd878', .16); return done(f32(s))


# ---------------------------------------------------------------- what lies behind old places

def back_(tone, k=.72, b=5): s = at_('backmeadow', b=b); g = s.a.mean(-1, keepdims=True); s.a = clip((g * .75 + s.a * .25) * hx(tone) * 1.7 * k); return f32(s)


def minute_back_meadow():
    """A folding chair behind the hill."""
    s = at_('backmeadow', b=3); dim(s, .84); X, Y = XY(); s.glow(320, 200, 240, 180, 'ffe8b0', .3); f32(s)
    for g, c in ((4, '1c1420'), (0, 'b07c48')): [s.a.__setitem__(seg(X, Y, a, b_) < 7 + g, hx(c)) for a, b_ in (((250, 336), (384, 214)), ((392, 336), (258, 214)), ((258, 214), (240, 84)), ((384, 214), (402, 84)))]
    for g, c in ((4, '1c1420'), (0, '2c8c8c')): s.a[(np.abs(X - 321) < 74 + g) & (Y > 206 - g) & (Y < 228 + g)] = hx(c); s.a[(np.abs(X - 321) < 80 + g) & (Y > 92 - g) & (Y < 146 + g)] = hx(c)
    [s.a.__setitem__((np.abs(X - q) < 9) & (((Y > 92) & (Y < 146)) | ((Y > 206) & (Y < 228))), hx('f0e4c4')) for q in (276, 321, 366)]; return done(f32(s))


def sheet_(s, x0, y0, x1, y1, c='fbf0d4', e='3c2430'): rect(s, x0 - 4, y0 - 4, x1 + 4, y1 + 4, e); rect(s, x0, y0, x1, y1, c); return f32(s)


def minute_back_cinder():
    """A note on the oven, in Riva's hand."""
    s = back_('c88c70'); X, Y = XY(); q = (np.abs(X - 320) < 230) & (Y > 30); s.a[(np.abs(X - 320) < 235) & (Y > 25)] = hx('1c1420'); r = np.floor(Y / 26); s.a[q] = ramp(clip(.5 + .3 * np.sin(r * 2.3 + np.floor((X + 26 * (r % 2)) / 52) * 1.9)), [(0, '743c34'), (1, 'b86c50')])[q]; s.a[q & ((Y % 26 < 3) | ((X + 26 * (r % 2)) % 52 < 3))] = hx('3c2430'); f32(s); s.glow(320, 340, 260, 100, 'ff9c40', .4); sheet_(s, 150, 96, 490, 232); ell_(s, 320, 104, 7, 7, 'e8b848'); [write(s, t, 176, y, 13, '2c7480', 520 + i, k=2.6) for i, (t, y) in enumerate((('He eats', 154), ('the crust first.', 204)))]; return done(f32(s))


def minute_back_graveyard():
    """The back of a gravestone."""
    s = back_('7c94c0'); X, Y = XY(); f = lambda g: (np.abs(X - 320) < 190 + g) & (Y > 130 - g) | (np.hypot((X - 320) / (190 + g), (Y - 130) / (104 + g)) < 1); n = noise(480, 640, 24, 3, 6) - .5; s.a[f(5)] = hx('1c1c30'); q = f(0); s.a[q] = ramp(clip(.55 + .5 * n - (X - 320) / 700), [(0, '5c6484'), (1, 'a8b0c8')])[q]; s.a[q & ~f(-7)] = hx('ccd4e4'); f32(s); [write(s, t, 172, 122 + 50 * i, 13, '2c3050', 530 + i, k=3.) for i, t in enumerate(('Please knock', "twice, I'm a", 'deep sleeper.'))]; [ell_(s, x, 326, r, 9, '6ca070') for x, r in ((160, 26), (236, 18), (430, 30), (486, 20))]; return done(f32(s))


def minute_back_lake():
    """Painted fish on threads below the ice. One of them is not painted."""
    s = Stage(); X, Y = XY(); n = noise(480, 640, 70, 3, 3) - .5; s.a[:] = ramp(clip(Y / 400 + .2 * n), [(0, '6cb8d4'), (.5, '2c6ca4'), (1, '14305c')]); q = Y < 44 + 6 * np.sin(X / 40); s.a[q] = ramp(clip(.6 + .6 * n), [(0, 'a8dcec'), (1, 'f4ffff')])[q]; s.a[np.abs(Y - 44 - 6 * np.sin(X / 40)) < 2] = hx('ffffff'); f32(s)
    def fish(x, y, k, c, live=False):
        a, b = c
        if not live: rect(s, x - 1, 40, x + 1, y, 'e8f4fc')
        for g, t in ((3, '14203c'), (0, a)): s.a[(np.hypot((X - x) / (40 * k + g), (Y - y) / (22 * k + g)) < 1) | ((X - x > 30 * k - g) & (X - x < 62 * k + g) & (np.abs(Y - y) < (X - x - 26 * k) * .66 + g))] = hx(t)
        if live: ell_(s, x - 4, y + 7 * k, 28 * k, 11 * k, b); [ell_(s, x - 20 * k, y - 4 * k, r * k, r * k, t) for r, t in ((8, '14203c'), (6.4, 'ffffff'), (3.4, '14203c'))]; [ell_(s, x - 54 * k - 6 * i, y - 14 * k - 20 * i, 4 + i, 4 + i, 'd8f4fc') for i in range(3)]
        else: s.a[(np.abs(np.abs(X - x + 4) - 14 * k) < 2) & (np.abs(Y - y) < 13 * k)] = hx(b); ell_(s, x - 24 * k, y - 4 * k, 4 * k, 4 * k, '14203c'); rect(s, x - 5, y - 24 * k, x + 5, y - 14 * k, 'c89858')
    fish(130, 150, 1.0, ('e8b04c', 'fce8a0')); fish(300, 108, .8, ('8c78c8', 'd0c0f4')); fish(520, 140, 1., ('5cb48c', 'c0f0d0')); fish(196, 282, .9, ('5cb48c', 'c0f0d0')); fish(540, 292, .8, ('e8b04c', 'fce8a0')); fish(372, 236, 1.5, ('e08038', 'fcc880'), True); return done(f32(s))


def minute_back_fair():
    """The back of a mirror."""
    s = back_('b088c0'); X, Y = XY(); f = lambda g: np.hypot((X - 320) / (196 + g), (Y - 178) / (158 + g)) < 1; s.a[f(6)] = hx('1c1420'); s.a[f(0)] = hx('d8a848'); s.a[f(-10)] = hx('8c5c2c'); n = noise(480, 640, 30, 3, 8) - .5; q = f(-14); s.a[q] = ramp(clip(.5 + .5 * n + .1 * np.sin(X / 7)), [(0, 'a87c50'), (1, 'd8ac78')])[q]; f32(s); write(s, 'You look fine.', 190, 172, 14, '3c2430', 540, k=3.); write(s, 'Go home.', 236, 226, 14, '3c2430', 541, k=3.); rect(s, 306, 26, 334, 40, '7c84a0'); return done(f32(s))


def minute_back_tower():
    """Behind the clock there is a tiny door with a small perch."""
    s = back_('8c80b8', .6); cog_(s, 96, 120, 96, 12, c=('4c4058', '8c7898')); cog_(s, 566, 250, 82, 11, .3, ('4c4058', '8c7898')); rect(s, 236, 60, 404, 300, '1c1420'); rect(s, 241, 65, 399, 295, '7c5844'); rect(s, 241, 65, 399, 70, 'd0a074'); rect(s, 262, 88, 378, 292, '1c1420'); rect(s, 266, 92, 374, 290, '14102c'); X, Y = XY(); s.glow(320, 200, 90, 110, '8ca0e0', .12)
    for g, c in ((3, '1c1420'), (0, 'c89460')): s.a[seg(X, Y, (274, 250), (366, 250)) < 5 + g] = hx(c)
    rect(s, 296, 246, 344, 252, 'f4d8a8'); d = (X - 402) / 60; q = (d > 0) & (d < 1) & (Y > 84 + 16 * d) & (Y < 296 + 10 * d); s.a[(d > -.05) & (d < 1.06) & (Y > 80 + 16 * d) & (Y < 300 + 10 * d)] = hx('1c1420'); s.a[q] = hx('3c7464'); s.a[q & (d > .9)] = hx('6cac94'); ell_(s, 450, 196, 4, 4, 'e8b848'); f32(s); feather_(s, 300, 326, 1.); return done(f32(s))


ORDER = 'page_wont_come_off:das-blatt-geht-nicht-ab soup_for_two:suppe-fuer-zwei now_listen:und-jetzt-horcht the_wheel_stops:das-rad-steht never_got_to_twelve:zwoelf-kam-nicht im_nearly:nearly behind_the_scenery:hinter-der-kulisse the_narrow_door:die-schmale-tuer hard_boiled:hartgekocht how_clean_you_are:wie-sauber-du-bist wrong_side:falsche-seite he_is_losing:er-verliert a_root:eine-wurzel he_stumbles:sie-stolpert click:klick painted_at_the_front:nur-vorn-bemalt the_rain_barrel:die-regentonne who_might_you_be:und-wer-sind-sie the_poor_bird:der-arme-vogel only_borrowed:nur-geliehen three_good_ones:drei-gute thats_fair:das-ist-fair he_turns_the_bowl:er-dreht-die-schuessel id_have_noticed:das-haette-ich-gemerkt logbook:logbuch fourteen_more:noch-vierzehn back_meadow:hintertuer-green-meadow back_cinder:hintertuer-cinder-works back_graveyard:hintertuer-graveyard back_lake:hintertuer-silent-lake back_fair:hintertuer-glass-fair back_tower:hintertuer-midnight-tower'
SCENES = {f'minute_{a}': b for a, b in (q.split(':') for q in ORDER.split())}
NAMES = {n: n for n in SCENES}


if __name__ == '__main__':
    import sys
    for n in sys.argv[1:] or SCENES: globals()[n]().save(NAMES[n])
