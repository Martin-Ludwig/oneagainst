"""The stills of the forty-ninth act: she says what she did, somebody puts a lamp down in front of her, and the two of them turn the old sun on again.

The most important picture is sunrise_six_o_clock: at six the kitchen is dark, and the small door opens from inside."""
from story_broom import *
from story_rusk import _there_
import captainflint, crumbboss, hush, inspector, lampbits, matchguard, scene_sunrise as SU, sootking, sootmite
from PIL import Image, ImageFilter

GLYPHS.setdefault('D', (1.1, [[(.02, 1.74), (.02, .02)], [(0, 1.74), (.5, 1.66), (.94, 1.3), (1., .86), (.9, .4), (.5, .08), (0, .02)]])); GLYPHS.setdefault('P', (1., [[(0, 1.75), (.02, 0)], [(0, 1.72)] + arc(.35, 1.28, .5, .45, 80, -90, 9) + [(.04, .84)]])); GLYPHS.setdefault('S', (.95, [[(.86, 1.5), (.6, 1.76), (.2, 1.7), (.04, 1.36), (.3, 1.02), (.7, .82), (.9, .46), (.66, .08), (.26, 0), (0, .26)]]))
for k_, v_ in SU.low.SEA.items(): story_evenfield.MATS.setdefault(k_, v_)


def up_(p, kind='', b=0): SU.low.SCRIPT = 'scene_sunrise.py'; s = _there_(p, kind); return soft(s, b) if b else s
def lamp_(s, x, y, k=2, on=True): s.glow(x, y - 12 * k, 40 * k, 32 * k, 'ffd078', .34 if on else 0); f32(s); return pic(s, (lampbits.small(dict(on=on))[0], 12, 29), x, y, k)


def sunny(s, k=1., mask=None):
    """The same place with the sun on: warm, bright, and every colour comes back."""
    a = s.a.copy(); g = a.mean(-1, keepdims=True); b = clip((g + (a - g) * 1.5) * np.array([1.62, 1.44, 1.10]) + np.array([.13, .09, .02])); Y = XY()[1][..., None]; h = clip(1.1 - Y / 330); b = 1 - (1 - b) * (1 - np.array([.62, .50, .26]) * (.25 + .75 * h)); m = np.float32(k) if mask is None else mask[..., None]; s.a = a * (1 - m) + b * m; return f32(s)


def rays_(s, x, y, k=.10, n=9):
    X, Y = XY(); t = np.arctan2(Y - y, X - x); q = np.sin(t * n * 2) > .2; s.a[q] = s.a[q] * (1 - k) + hx('fff0b0') * k; s.glow(x, y, 420, 300, 'ffe08c', .5); return f32(s)


def berries(s, P, r=5., n=None):
    """Berries on a string. They are pink, because red belongs to the cloth of the two."""
    X, Y = XY(); [s.a.__setitem__(seg(X, Y, a, b) < 1.4, hx('f4e4c4')) for a, b in zip(P[:-1], P[1:])]; q = np.array(P, float); d = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]
    for t in np.arange(r, d[-1], r * 2.3): x, y = np.interp(t, d, q[:, 0]), np.interp(t, d, q[:, 1]); ell_(s, x, y, r + 1.4, r + 1.4, '4c1434'); ell_(s, x, y, r, r, 'd8588c'); ell_(s, x - r * .3, y - r * .35, r * .36, r * .36, 'fcc8d8')
    return f32(s)


def spoon_(s, x, y, L=120, k=1., flip=1):
    """A spoon that lies: x, y is its middle."""
    X, Y = XY(); u = (X - x) * flip / k; v = (Y - y) / k
    for g, c in ((2.4 / k, '141830'), (0, 'a8b4cc')): s.a[(np.hypot((u + L * .36) / (20 + g), v / (9 + g)) < 1) | ((np.abs(u - L * .10) < L * .36 + g) & (np.abs(v) < 2.6 + g + (u > L * .3) * 1.8))] = hx(c)
    s.a[np.hypot((u + L * .37) / 13, (v + 1) / 5) < 1] = hx('f4f8ff'); s.a[(np.abs(u - L * .10) < L * .34) & (np.abs(v + .9) < .8)] = hx('f4f8ff'); return f32(s)


def crowd(s, L, y=348, k=2, an='idle', **kw): [pic(s, sm(w, an, i % 2, **kw), x, y + d, k) for i, (w, x, d) in enumerate(L)]; return s
ALL_ = (('c', 356, -14), ('a', 412, -16), ('d', 470, -14), ('b', 530, -16), ('e', 588, -14), ('farmer', 384, 2), ('child', 500, 2), ('b', 614, 2))


# ---------------------------------------------------------------- Saturday night

def sunrise_not_for_strangers():
    """The square under the old sun, just before midnight."""
    s = square_(b=2); dim(s, .84); pic(s, sm('speck', 'talk', 0), 372, 350, 3); pic(s, sm('old', 'idle', 0), 508, 350, 3); return done(f32(two(s, 74, rider='bobbin')))


def alone(L=ALL_, dark_=.66, **kw):
    """She stands in front of all of them."""
    s = square_(b=3); dim(s, dark_); crowd(s, L, **kw); pic(s, riva_s('rest', 1, nod=10, rider='bobbin'), 116, 350, 4); return f32(s)


def sunrise_did_you_look():
    """She says what she did."""
    s = alone(ALL_[:5]); pic(s, sm('old', 'talk', 0), 420, 350, 3); return done(f32(s))


def sunrise_nobody_speaks():
    """Nobody says a word."""
    s = alone(dark_=.5); s.a = s.a * .82; f32(s); s.glow(116, 250, 90, 110, '94a0d8', .2); return done(f32(s))


def sunrise_one_lamp():
    """Somebody puts a lamp down in front of her."""
    s = alone(ALL_[:5], dark_=.5); s.a = s.a * .84; f32(s); s.glow(262, 320, 190, 120, 'ffc868', .5); f32(s); pic(s, riva_s('rest', 1, nod=10, rider='bobbin'), 116, 350, 4); pic(s, sm('child', 'shy', 0, la=(-22, 16), ra=(14, 20)), 336, 352, 3); lamp_(s, 262, 352, 3); return done(f32(s))


def sunrise_kicked_your_sky():
    """He goes and stands next to her."""
    s = alone(ALL_[:5], dark_=.6); lamp_(s, 322, 352, 2); pic(s, tau_s('rest', 1), 214, 351, 4); return done(f32(s))


def sunrise_more_than_two():
    """A second lamp, and then many."""
    s = square_(b=3); dim(s, .8); s.glow(330, 330, 400, 130, 'ffc868', .44); f32(s); crowd(s, ALL_[:5], an='glad'); [lamp_(s, x, 330, 1) for x in (330, 372, 440, 500, 560, 610)]; pic(s, sm('child', 'talk', 0), 452, 350, 3); two(s, 74, rider='bobbin'); [lamp_(s, x, y, 2) for x, y in ((264, 352), (320, 350), (376, 353), (530, 353), (590, 351))]; return done(f32(s))


def sunrise_forty_people():
    """Forty hands thread berries on a string."""
    s = square_(b=6); dim(s, .72); s.glow(320, 200, 330, 190, 'ffcc80', .4); f32(s); P = [(x, 196 + 34 * np.sin((x - 60) / 520 * np.pi) + 5 * np.sin(x / 34)) for x in range(-10, 651, 10)]; berries(s, P, 9)
    for i, (x, sk, co, up) in enumerate(((44, 'd8a07c', '5c307c', 0), (132, '8c5848', '34683c', 1), (222, 'cc9470', '9c7424', 0), (314, 'e4b890', '242c60', 1), (406, '8c5848', '18747c', 0), (498, 'cc9470', '5c307c', 1), (590, 'b88068', '34508c', 0))):
        y = np.interp(x, [q[0] for q in P], [q[1] for q in P]); d = -1 if up else 1; X, Y = XY(); y1 = y + d * 160
        for g, c in ((3, '241420'), (0, co)): s.a[seg(X, Y, (x, y + d * 52), (x - 8, y1)) < 20 + g] = hx(c)
        for g, c in ((3, '241420'), (0, sk)): s.a[seg(X, Y, (x, y + d * 30), (x, y + d * 46)) < 14 + g] = hx(c); s.a[seg(X, Y, (x - 6, y + d * 28), (x - 6, y + d * 7)) < 5.4 + g] = hx(c); s.a[seg(X, Y, (x + 7, y + d * 28), (x + 5, y + d * 5)) < 5.4 + g] = hx(c)
    return done(low(f32(s), 344, 372))


# ---------------------------------------------------------------- up the stove

def sunrise_how_this_ends():
    """An old drawing pin with a rucksack wants to come along."""
    s = up_('flue', b=2); pic(s, rider('old_tack'), 470, 344, 4); return done(f32(two(s, 84, rider='bobbin')))


def sunrise_i_didnt_tell():
    """She reaches into her pocket, and somebody sits there already."""
    s = up_('flue', b=6); dim(s, .84); pic(s, riva_s('rest', 1, nod=16, rider='hush'), 320, 420, 7); return done(f32(s))


def hole_(s, x=440, y=316, k=1.): ell_(s, x, y, 44 * k, 15 * k, '080816'); ell_(s, x, y - 1, 40 * k, 12.6 * k, '5c689a'); ell_(s, x, y + 1.6, 36 * k, 10.6 * k, '080816'); return f32(s)


def sunrise_where_it_goes_in():
    """A high plain of black iron, and in the middle a small hole."""
    s = up_('hob'); hole_(s); pic(s, sm('speck', 'points', 0), 540, 350, 3); return done(f32(two(s, 74, rider='bobbin')))


def turner(s, a=0., k=1., x=320, y=330):
    """The crank stands in the hole: a post, a bar across it, a grip at each end. a: how far it has gone round."""
    X, Y = XY(); w, h = 128 * k * np.cos(np.radians(a)), 20 * k * np.sin(np.radians(a)); B = y - 82 * k; hole_(s, x, y, .8 * k)
    for g, c in ((3, '2c1808'), (0, 'd8a038')): s.a[seg(X, Y, (x, y), (x, B)) < 8 * k + g] = hx(c); s.a[seg(X, Y, (x - w, B + h), (x + w, B - h)) < 8 * k + g] = hx(c)
    s.a[seg(X, Y, (x - 3, y - 4), (x - 3, B)) < 2] = hx('fff0b0'); s.a[seg(X, Y, (x - w, B + h - 3), (x + w, B - h - 3)) < 2] = hx('fff0b0')
    for d in (-1, 1): u, v = x + d * w, B - d * h; rect(s, u - 10 * k, v - 26 * k, u + 10 * k, v + 14 * k, '2c1808'); rect(s, u - 7 * k, v - 23 * k, u + 7 * k, v + 11 * k, 'a8704c'); rect(s, u - 7 * k, v - 23 * k, u - 3 * k, v + 11 * k, 'e0ac80')
    ell_(s, x, B, 15 * k, 13 * k, '2c1808'); ell_(s, x, B, 11 * k, 9.6 * k, 'e8bc54'); return f32(s)


def sunrise_the_ring_fits():
    """The Countess puts her ring into Riva's hand, and with it the crank holds."""
    s = up_('hob', 'lights', 5); dim(s, .84); s.glow(330, 220, 200, 140, 'ffd890', .3); f32(s); pic(s, riva_s('rest', 1, nod=8, rider='bobbin'), 206, 384, 6); pic(s, sm('countess', 'idle', 0, tiny=True, la=(-30, 40)), 530, 376, 4); X, Y = XY()
    x, y = 372, 214
    for g, c in ((2.4, '3c2008'), (0, 'e8b848')): s.a[np.abs(np.hypot(X - x, Y - y) - 15) < 4.4 + g] = hx(c); s.a[(np.abs(X - x) < 15 + g) & (np.abs(Y - y + 22) < 5 + g)] = hx(c)
    rect(s, x - 10, y - 24, x + 10, y - 20, '3c2008'); s.glow(x, y - 8, 60, 60, 'fff0a8', .4); return done(f32(s))


def turning(kind, a):
    s = up_('hob', kind); turner(s, a, 1., 270); pic(s, tau_s('rest', 1, nod=4), 92, 350, 3); pic(s, riva_s('rest', 1, nod=4, rider='bobbin'), 450, 350, 3, True); return f32(s)


def sunrise_first_turn():
    """He is at one end and she at the other, and it is still dark."""
    s = turning('lights', 0); X, Y = XY(); [s.a.__setitem__((np.abs(np.hypot((X - 270) / 1.3, Y - 248) - r) < 1.6) & (Y < 240) & (np.abs(X - 270) < r * .7), hx('fce8b0')) for r in (30, 44, 58)]; return done(f32(s))


def sunrise_second_turn():
    """Behind the iron it glows, and the old lady cries and laughs."""
    s = turning('red', 14); s.glow(320, 200, 420, 200, 'f0642c', .16); f32(s); dot_(s, 588, 352, 3, eyes='glad'); [drop_(s, x, y, .2) for x, y in ((576, 310), (600, 313))]; return done(f32(s))


def sunrise_third_turn():
    """It turns golden, street by street."""
    s = street_(b=0); X, Y = XY(); m = clip((430 - X - (Y - 170) * .5 + 14 * np.sin(Y / 21)) / 60).astype(np.float32); sunny(s, mask=m); L = s.a.copy(); s.glow(30, 20, 520, 420, 'ffe08c', .5); f32(s); s.a = L * (1 - m[..., None]) + s.a * m[..., None]; f32(s); crowd(s, (('a', 74, 0), ('farmer', 150, 2), ('child', 212, 2)), an='glad'); crowd(s, (('b', 470, 0), ('d', 548, 2)), an='up'); return done(f32(s))


def day_street(b=0): s = sunny(street_(b=b)); return rays_(s, 330, -30)


def sunrise_match_street():
    """The street in colour, and all of them stand in front of their houses."""
    s = day_street(); crowd(s, (('c', 226, -12), ('a', 300, -14), ('e', 372, -12), ('b', 444, -14)), an='glad'); pic(s, foe(lampreader), 550, 350, 2); return done(f32(two(s, 40, k=2, rider='dot')))


def sunrise_just_as_small():
    """The Countess in the brightest light of the country."""
    s = day_street(3); crowd(s, (('a', 60, -12), ('e', 124, -14), ('b', 188, -12)), k=2); pic(s, sm('child', 'talk', 0), 232, 350, 4, True); pic(s, sm('countess', 'idle', 0, tiny=True, eyes='fierce'), 490, 350, 4); return done(f32(s))


# ---------------------------------------------------------------- Sunday

def sunrise_a_hand_like_weather():
    """A hand as large as the weather takes hold of the stove, and below everybody picks up the children."""
    s = square_(b=2); sunny(s, .55); big_hand(s, (((690, -60), (470, 26), 104, 88), ((520, -20), (250, 66), 34, 25), ((500, 28), (232, 122), 34, 25), ((520, 78), (268, 176), 32, 23), ((590, 70), (420, 214), 34, 26)), 'd8a07c', 'f4cca4', '3c1c20'); s.a[:200] *= .94; f32(s)
    for x, w in ((90, 'farmer'), (216, 'a'), (344, 'e'), (470, 'c'), (580, 'b')): pic(s, sm(w, 'up', 0, la=(-15, 30), ra=(6, 26)), x, 352, 2); pic(s, sm('child', 'idle', 0, eyes='wide'), x - 24, 308, 1)
    return done(f32(s))


def by_stove(lamp=.5, b=2): s = galley_(lamp, b); return stove_(s, 330, 660, 96, .6)


def sunrise_somebody_lives_there():
    """Madame Hush puts her ear to the back of the stove."""
    s = by_stove(); pic(s, foe(hush, 'idle', 0, eyes='shut'), 250, 350, 2, True); X, Y = XY(); [s.a.__setitem__((np.abs(np.hypot(X - 352, Y - 236) - r) < 1.6) & (X < 352) & (np.abs(Y - 236) < r * .8), hx('fce8a8')) for r in (22, 34)]; return done(f32(s))


def sunrise_who_lit_it():
    """The stove is warm, and the hands that hold it do not move."""
    s = by_stove(.5, 3); pic(s, emil_('stand', 1), 232, 348, 3); big_hand(s, (((700, 330), (640, 250), 60, 46), ((650, 200), (596, 214), 22, 17), ((650, 236), (588, 250), 22, 17), ((652, 270), (594, 286), 21, 16))); s.glow(470, 250, 170, 120, 'ffb860', .3); pic(s, foe(hush, 'idle', 0), 104, 346, 1); return done(f32(s))


def sunrise_now_a_reason():
    """He crosses out Sunday on his form."""
    s = galley_(.5, 6); dim(s, .8); X, Y = XY(); q = (X > 262) & (X < 610) & (Y > 30) & (Y < 330); s.a[(X > 268) & (X < 616) & (Y > 36) & (Y < 336)] *= .5; s.a[q] = hx('fcf4e0'); s.a[q & (np.abs(Y - 74) < 1.4)] = hx('b8a888'); f32(s); write(s, 'Sunday', 306, 142, 14, '3c4c8c', 491, k=2.8); [rect(s, 306, y, 306 + w, y + 3, 'c8b898') for y, w in ((186, 250), (212, 210), (238, 236))]; s.a[seg(X, Y, (292, 138), (468, 116)) < 3.4] = hx('2c7480')
    for g, c in ((3, '5c3c14'), (0, 'f4d47c')): s.a[(X > 292 - g) & (X < 590 + g) & (np.abs(Y - 288) < 15 + g)] = hx(c)
    [rect(s, x, 274, x + 2, 274 + (12 if i % 5 == 0 else 7), '5c3c14') for i, x in enumerate(range(300, 588, 9))]; f32(s); pic(s, foe(inspector, 'idle', 0), 138, 350, 2, True); return done(f32(s))


def sunrise_how_high():
    """On the other side the two of them sit in the sun."""
    s = sunny(square_(b=3)); rays_(s, 330, -20); pic(s, tau_s('rest', 1, nod=4), 220, 350, 4); pic(s, sm('speck', 'talk', 0, la=(-22, 52)), 420, 350, 4); return done(f32(s))


def small_door(s, x, y, k=1., open_=0., bell=True, mat=True):
    """The second door: a handle, a bell, a mat."""
    door_(s, x, y, True, k); X, Y = XY(); ell_(s, x + 74 * k, y - 100 * k, 9 * k, 9 * k, '3c2410'); ell_(s, x + 74 * k, y - 100 * k, 6.6 * k, 6.6 * k, 'f0c45c')
    if bell: rect(s, x + 116 * k, y - 160 * k, x + 122 * k, y - 142 * k, 'e0b044'); ell_(s, x + 119 * k, y - 132 * k, 15 * k, 14 * k, '3c2410'); ell_(s, x + 119 * k, y - 132 * k, 12 * k, 11 * k, 'f0c45c'); rect(s, x + 102 * k, y - 126 * k, x + 136 * k, y - 116 * k, '3c2410'); rect(s, x + 105 * k, y - 125 * k, x + 133 * k, y - 119 * k, 'fce08c'); ell_(s, x + 119 * k, y - 112 * k, 4 * k, 4 * k, '9c6420')
    if mat: s.a[(np.abs(X - x) < (96 + (Y - y) * .8) * k + 3) & (Y > y + 2) & (Y < y + 25 * k)] = hx('3c2410'); s.a[(np.abs(X - x) < (96 + (Y - y) * .8) * k) & (Y > y + 4) & (Y < y + 23 * k)] = hx('b88448'); s.a[(np.abs(X - x) < (80 + (Y - y) * .8) * k) & (np.abs(Y - y - 13 * k) < 5 * k) & (np.sin(X * .5) > 0)] = hx('e4b878')
    return f32(s)


def sunrise_second_door():
    """A proper small door with a handle, a bell and a mat."""
    s = sunny(square_(b=5), .8); X, Y = XY(); q = (X > 296) & (Y < 316); n = noise(480, 640, 40, 3, 5) - .5; s.a[(X > 291) & (Y < 316)] = hx('241828'); s.a[q] = ramp(clip(.6 + .3 * n - Y / 900), [(0, '7c6470'), (1, 'dcc0b0')])[q]; rect(s, 296, 306, 640, 316, '9c7c84'); small_door(s, 452, 306, 1.); return done(f32(two(s, 66, rider='dot')))


def sunrise_big_again():
    """They are large again, and there is a table above them."""
    s = galley_(.7, 2); X, Y = XY(); pic(s, tau('rest', 1, nod=10), 236, 372, 4); pic(s, riva('rest', 1, nod=10), 372, 370, 4, True); rect(s, 120, 88, 494, 116, '3c2018'); rect(s, 124, 92, 490, 112, 'b0744c'); rect(s, 124, 92, 490, 97, 'f4cc94'); [(rect(s, x - 3, 116, x + 21, 344, '3c2018'), rect(s, x, 112, x + 18, 344, '8c5838'), rect(s, x, 112, x + 5, 344, 'c08458')) for x in (134, 460)]
    for x in (236, 372): [s.a.__setitem__(seg(X, Y, (x + 30 * np.cos(t), 122 + 9 * np.sin(t)), (x + 46 * np.cos(t), 122 + 17 * np.sin(t))) < 2.2, hx('fff0a0')) for t in (.3, 1.0, 2.1, 2.8)]
    f32(s); pic(s, foe(fenna, 'glad', 0), 574, 350, 2); thread_(s, [(534, 226), (530, 240), (537, 252), (531, 266), (536, 280)], 2.); return done(f32(s))


def supper(who='all'):
    s = galley_(.7, 3); crew(s, 262); pic(s, riva('rest', 1), 196, 330, 2); pic(s, tau('rest', 1), 268, 331, 2); return s


def sunrise_a_monument():
    """Supper, and all of them are there."""
    s = supper(); pic(s, emil_('stand', 1), 400, 296, 3); table_edge(s, 272); [plate(s, 60 + 104 * i, 296, 1.) for i in range(6)]; return done(f32(s))


def sunrise_nearer_to_the_edge():
    """He moves a little nearer to the edge of his chair."""
    s = galley_(.7, 6); dim(s, .9); X, Y = XY()
    for a, b in ((250, 268), (400, 418)): rect(s, a - 3, 262, b + 3, 372, '3c2018'); rect(s, a, 262, b, 372, '9c6440'); rect(s, a, 262, a + 5, 372, 'd09868')
    s.a[(X > 397) & (X < 421) & (Y > 60) & (Y < 262)] = hx('3c2018'); s.a[(X > 400) & (X < 418) & (Y > 63) & (Y < 262)] = hx('9c6440')
    rect(s, 240, 238, 428, 266, '3c2018'); rect(s, 243, 241, 425, 262, 'b0744c'); rect(s, 243, 241, 425, 247, 'f4cc94'); f32(s); pic(s, emil_('stand', 0), 268, 246, 4); [ell_(s, a, b, r, r * .8, c) for a, b, r, c in ((206, 300, 5, 'e4b46c'), (186, 326, 4, 'f8dca4'), (222, 336, 4, 'e4b46c'), (170, 288, 3, 'f8dca4'))]; return done(f32(s))


def floor_room(light=.16):
    """The kitchen at night from the floor: boards, a skirting board, and the stove as a wall."""
    s = Stage(); X, Y = XY(); n = noise(480, 640, 60, 3, 9) - .5; s.a[:] = ramp(clip(.3 + .3 * n + Y / 900), [(0, '10122a'), (1, '2c3058')]); q = (Y > 206) & (Y < 262); s.a[q] = ramp(clip(.6 + .3 * n - (Y - 206) / 160), [(0, '20223c'), (1, '464a74')])[q]; s.a[np.abs(Y - 206) < 2] = hx('6c74a4'); q = Y >= 262; z = (Y - 262) / 218 + .06; u = (X - 460) / (z * 330 + 60); s.a[q] = ramp(clip(.35 + .25 * n + .12 * np.sin(np.floor(u * 3) * 2.3)), [(0, '14162c'), (1, '3c3c60')])[q]; s.a[q & (np.abs((u * 3) % 1 - .5) > .475)] = hx('0a0c1c'); return f32(s)


def sunrise_six_o_clock():
    """Six o'clock. The kitchen is dark, the small door opens from inside, and its light falls as far as Riva's foot."""
    s = floor_room(); X, Y = XY(); x, y, w, h = 476, 264, 27, 62; t = clip((Y - y) / 90); m = (Y >= y) & (X > x - w - (Y - y) * 4.6) & (X < x + w - (Y - y) * 1.5) & (Y < 352)
    s.a[m] = (s.a * (.9 + .5 * (1 - t[..., None])) + hx('ffc860') * (.72 - .34 * t[..., None]))[m]; f32(s); s.glow(x, y - 30, 130, 110, 'ffd070', .5); f32(s)
    rect(s, x - w - 5, y - h - 5, x + w + 5, y, '14101e'); rect(s, x - w, y - h, x + w, y, 'fff0b0'); s.a[(X > x + w) & (X < x + w + 34) & (Y > y - h - 5 + (X - x - w) * .1) & (Y < y + 4 + (X - x - w) * .3)] = hx('14101e'); s.a[(X > x + w + 3) & (X < x + w + 31) & (Y > y - h + (X - x - w) * .1) & (Y < y + (X - x - w) * .3)] = hx('a87c54'); ell_(s, x + w + 26, y - 26, 3, 3, 'fce08c'); f32(s)
    q = Image.fromarray(np.asarray(sm('speck', 'waves', 0)[0]).astype(np.uint8)); q = q.resize((q.width // 2, q.height // 2), 0); pic(s, (np.asarray(q), smalls.OX // 2, (smalls.H - smalls.OY) // 2), x - 4, y + 2, 1)
    L = s.a.copy(); pic(s, riva('rest', 1, nod=16), 150, 356, 5); on = np.abs(s.a - L).sum(-1) > .02; k = clip((Y - 190) / 170)[..., None]; s.a = np.where(on[..., None], s.a * (np.array([.40, .42, .62]) * (1 - k) + np.array([1.08, .96, .74]) * k), s.a).astype(np.float32); return done(f32(s))


def sunrise_nine_spoons():
    """They bring back nine spoons, and they have polished them."""
    s = galley_(.7, 4); X, Y = XY(); q = Y > 268; s.a[q] = s.a[q] * .5 + hx('8c6448') * .5; f32(s)
    for y, xs in ((290, (330, 428, 526, 610)), (350, (232, 334, 432, 530, 616))):
        for n, x in enumerate(xs): [pic(s, sm(w, 'glad', i, la=(-13, 60), ra=(13, 60)), x + d, y, 1) for i, (d, w) in enumerate(((-24, 'abcde'[n]), (16, ('farmer', 'e', 'a', 'c', 'speck')[n])))]; spoon_(s, x - 2, y - 76, 92, .96)
    pic(s, tau('rest', 1, nod=12), 132, 352, 3); pic(s, riva('rest', 1, nod=12), 40, 350, 3); return done(f32(s))


def sunrise_please_knock():
    """A sign hangs on the stove."""
    s = galley_(.7, 5); stove_(s, 60, 580, 60, .6); X, Y = XY(); [s.a.__setitem__(seg(X, Y, (320, 104), (x, 156)) < 2, hx('f4e4c4')) for x in (190, 450)]; rect(s, 146, 152, 494, 290, '3c2018'); rect(s, 150, 156, 490, 286, 'f8ecd0'); f32(s); write(s, 'Do not kick.', 180, 210, 11, '5c4034', 494, k=2.2); write(s, 'Please knock.', 180, 258, 11, '2c7480', 495, k=2.2); return done(f32(s))


def sunrise_one_short_again():
    """She puts a spoon down in front of the small door."""
    s = floor_room(); s.a = s.a * 1.5 + .05; f32(s); small_door(s, 520, 270, .42); s.glow(470, 280, 260, 140, 'ffd8a0', .24); f32(s); spoon_(s, 430, 326, 116, 1.1, -1); pic(s, tau('rest', 1, nod=10), 80, 354, 4); pic(s, riva('rest', 1, nod=16), 214, 354, 4); return done(f32(s))


def behind(what, i=0):
    """What is going on behind the small door in the evening: the picture for a knock."""
    import lampbits
    s = floor_room(); s.a = s.a * 1.5 + .05; f32(s); a = lampbits.door(dict(what=what, i=i))[0]; s.glow(380, 250, 270, 190, 'ffd070', .45); f32(s); rect(s, 268, 336, 408, 348, '3c2410'); rect(s, 271, 339, 405, 345, 'b88448'); pic(s, (a, 18, 50), 338, 338, 5); return done(f32(s))


def sunrise_behind_cake(): return behind('cake')
def sunrise_behind_dance(): return behind('dance')
def sunrise_behind_lamps(): return behind('lamps')
def sunrise_behind_hopper(): return behind('hopper')


def sunrise_logbook():
    """One sun."""
    s = paper_(Stage()); s.a = s.a * .95; f32(s); write(s, 'One sun.', 96, 108, 13, '3c4c8c', 496, k=2.4); write(s, 'It squeaks at six,', 96, 178, 13, '3c4c8c', 497, k=2.4); write(s, 'and nobody is allowed', 96, 222, 13, '3c4c8c', 498, k=2.4); write(s, 'to oil it.', 96, 266, 13, '3c4c8c', 499, k=2.4); X, Y = XY(); ell_(s, 480, 112, 24, 24, 'e8b040'); ell_(s, 480, 112, 19, 19, 'fce08c'); [s.a.__setitem__(seg(X, Y, (480 + 32 * np.cos(t), 112 + 32 * np.sin(t)), (480 + 44 * np.cos(t), 112 + 44 * np.sin(t))) < 2.4, hx('e8b040')) for t in np.arange(0, 6.28, .785)]; return end_page(f32(s))


def sunrise_twelve_never_came():
    """The mill at night. It turns again, and twelve never came."""
    import ambush; from story_refund import still_mill
    a = f32(still_mill()).a[4:188, 396:596].copy(); a = np.kron(a[::2, ::2], np.ones((3, 3, 1), np.float32)); a = clip((a.mean(-1, keepdims=True) * .5 + a * .5) * np.array([.34, .40, .74]) + np.array([.02, .03, .09])); s = Stage(); X, Y = XY(); n = noise(480, 640, 60, 3, 4) - .5; s.a[:] = ramp(clip(.4 + .3 * n + .10 * np.sin(X * .16)), [(0, '241c30'), (.5, '4c3840'), (1, '8c6858')]); f32(s); h, w = a.shape[:2]
    rect(s, 66, 26, 66 + w + 20, 26 + h + 20, '2c1c20'); rect(s, 69, 29, 63 + w + 20, 23 + h + 20, 'a8704c'); s.a[36:36 + h, 76:76 + w] = a; f32(s); s.glow(120, 70, 60, 60, 'e8ecfc', .3); ell_(s, 112, 72, 14, 14, 'f4f0dc'); rect(s, 74 + w // 2, 36, 80 + w // 2, 36 + h, 'a8704c'); rect(s, 76, 34 + h // 2, 76 + w, 40 + h // 2, 'a8704c')
    ell_(s, 470, 100, 34, 34, '2c1c20'); ell_(s, 470, 100, 30, 30, 'f4e8cc'); s.a[(seg(X, Y, (470, 100), (467, 78)) < 2) | (seg(X, Y, (470, 100), (465, 84)) < 3)] = hx('3c2c34'); s.glow(520, 220, 200, 170, 'ffd08c', .32); f32(s); pic(s, (ambush.folk('flour', 'wall', 'flour', None, 'flour', t=0), 38, 78), 520, 352, 4, True); return done(f32(s))


ORDER = 'not_for_strangers:nicht-fuer-fremde did_you_look:hast-du-nachgesehen nobody_speaks:niemand-sagt-etwas one_lamp:eine-lampe kicked_your_sky:euer-himmel more_than_two:mehr-als-zwei forty_people:vierzig-leute how_this_ends:wie-es-ausgeht i_didnt_tell:nichts-verraten where_it_goes_in:da-gehoert-sie-hin the_ring_fits:der-ring-passt first_turn:erste-umdrehung second_turn:zweite-umdrehung third_turn:dritte-umdrehung match_street:die-strasse just_as_small:genauso-klein a_hand_like_weather:eine-hand-wie-das-wetter somebody_lives_there:da-wohnt-jemand who_lit_it:wer-hat-ihn-angemacht now_a_reason:jetzt-ein-grund how_high:wie-hoch second_door:die-zweite-tuer big_again:wieder-gross a_monument:ein-denkmal nearer_to_the_edge:naeher-an-die-kante six_o_clock:sechs-uhr nine_spoons:neun-loeffel please_knock:bitte-klopfen one_short_again:wieder-einer-zu-wenig behind_cake:hinter-der-tuer-kuchen behind_dance:hinter-der-tuer-tanz behind_lamps:hinter-der-tuer-lampen behind_hopper:hinter-der-tuer-gast logbook:logbuch twelve_never_came:zwoelf-kam-nicht'
SCENES = {f'sunrise_{a}': b for a, b in (q.split(':') for q in ORDER.split())}
NAMES = {n: n for n in SCENES}


if __name__ == '__main__':
    import sys
    for n in sys.argv[1:] or SCENES: globals()[n]().save(NAMES[n])
