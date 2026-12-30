"""The stills of the forty-seventh act: at the very back of the drawer lies what is missing from the sun, and she has put it there herself.

Nobody comforts her with the sentence that she could not have known."""
from story_sock import *
from story_rusk import _there_
import battery, brasscrank, coachclip, driedpen, knotofbands, oldmanual, ringband, scene_crank as DR, sparekey, sugarcoach, tapemeasure

for m_ in (DR.low.SEA,): story_evenfield.MATS |= {k: v for k, v in m_.items() if k not in story_evenfield.MATS}


def drawer_(p='bands', kind='', b=0): DR.low.SCRIPT = 'scene_crank.py'; s = _there_(p, kind); return soft(s, b) if b else s
def bare_(an='idle', i=0, **kw): return sm('speck', an, i, hat=False, **kw)


def hat_(s, x, y, k=1.):
    """Half a walnut with a golden rim, held or lying there."""
    X, Y = XY(); u, v = (X - x) / k, (Y - y) / k; o = lambda g: (np.hypot(u / (17 + g), v / (11 + g)) < 1) & (v < 3 + g); s.a[o(1.4)] = hx('241418'); s.a[o(0)] = ramp(clip(.7 - v / 24 - u / 60 + .12 * np.sin(u * .9)), [(0, '6c4024'), (.5, 'a8704c'), (1, 'f0ccA4'.lower())])[o(0)]; rect(s, x - 18 * k, y + 2 * k, x + 18 * k, y + 5 * k, 'e8bc54'); return f32(s)


def big_hand(s, P, c='d8a07c', light='f4cca4', line='3c1c20', nails=()):
    """A hand from close by: tapering strokes, the palm first."""
    X, Y = XY(); f_ = lambda a, b, w0, w1, q: s.a.__setitem__((lambda d, t: d < w0 + (w1 - w0) * t)(seg(X, Y, a, b), clip(((X - a[0]) * (b[0] - a[0]) + (Y - a[1]) * (b[1] - a[1])) / ((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2))), hx(q))
    for g, q in ((4, line), (0, c)): [f_(a, b, w0 + g, w1 + g, q) for a, b, w0, w1 in P]
    [f_((a[0] - 4, a[1] - w0 * .34), (b[0], b[1] - w1 * .34), w0 * .36, w1 * .32, light) for a, b, w0, w1 in P[1:]]; [ell_(s, x, y, 7, 5, 'e8bcc8') for x, y in nails]; return f32(s)


def lace_(s, x, y, dy, n=5):
    for i in range(n): ell_(s, x + 6 * np.sin(i), y + dy * i, 24, 21, '9c94b8'); ell_(s, x - 2 + 6 * np.sin(i), y - 2 + dy * i, 21, 18, 'f8f8ff')
    return f32(s)


def small_key(s, x, y, k=1., a=90):
    X, Y = XY(); t = np.radians(a); d = np.array([np.cos(t), np.sin(t)]); n = np.array([-d[1], d[0]]); q = lambda u, v: (x + (d[0] * u + n[0] * v) * k, y + (d[1] * u + n[1] * v) * k)
    for g, c in ((1.8, '3c2008'), (0, 'e8b848')): s.a[seg(X, Y, q(8, 0), q(36, 0)) < 2.6 * k + g] = hx(c); [s.a.__setitem__(seg(X, Y, q(u, 0), q(u, 9)) < 2.4 * k + g, hx(c)) for u in (26, 34)]; s.a[np.abs(np.hypot(X - x, Y - y) - 8 * k) < 2.8 * k + g] = hx(c)
    s.a[seg(X, Y, q(10, -1), q(34, -1)) < .9 * k] = hx('fff4c0'); return f32(s)


def crank_tried_on_everything():
    """At the very back lies a crank made of brass, and the little Hopper sits on it."""
    s = drawer_('keys', b=2); s.glow(470, 220, 200, 130, 'ffe0a0', .4); f32(s); pic(s, hop_('idle', 0, case=False, hop=0), 436, 306, 2); pic(s, foe(brasscrank), 436, 350, 3); return done(f32(two(s, 58, rider='bobbin')))


def closeup_(speck=False):
    """She has her hand on it, from close by."""
    s = drawer_('keys', b=7); dim(s, .72); s.glow(420, 230, 220, 150, 'ffd890', .4); f32(s); X, Y = XY(); speck and pic(s, sm('speck', 'shy', 0), 560, 344, 4)
    for g, c in ((5, '2c1808'), (0, 'd8a038')): s.a[seg(X, Y, (396, 240), (660, 262)) < 19 + g] = hx(c); s.a[np.hypot(X - 396, Y - 240) < 47 + g] = hx(c)
    s.a[seg(X, Y, (440, 236), (660, 254)) < 5] = hx('fff0b0'); s.a[np.abs(np.hypot(X - 396, Y - 240) - 36) < 4] = hx('fcd878'); ell_(s, 396, 240, 20, 20, '2c1808'); ell_(s, 399, 243, 16, 16, '140c10'); f32(s); pic(s, riva_s('rest', 1, nod=0 if speck else 12, rider='bobbin'), 226, 418, 7); return s


def crank_in_her_hand():
    """She holds it, and says nothing."""
    return done(closeup_())


def crank_i_know_now():
    """The same picture, and now she looks at Speck."""
    return done(closeup_(True))


def crank_that_was_you():
    """He takes his hat off."""
    s = drawer_('keys', b=5); dim(s, .8); pic(s, bare_('shy', 0, nod=4, la=(-10, 30), ra=(4, 28)), 458, 380, 5); hat_(s, 426, 270, 3.); pic(s, riva_s('rest', 1, nod=10, rider='bobbin'), 176, 384, 5); return done(f32(s))


def crank_he_says_nothing():
    """He opens his mouth, and shuts it again."""
    s = drawer_('keys', b=7); dim(s, .70); pic(s, riva_s('rest', 1, nod=14, rider='bobbin'), 520, 350, 3, True); pic(s, tau_s('rest', 1, nod=4), 236, 430, 7); return done(f32(s))


def crank_a_screw_missing():
    """At one end there is a hole, and nothing in it."""
    s = drawer_('keys', b=4); dim(s, .86); s.glow(120, 270, 180, 120, 'ffd890', .4); f32(s); pic(s, riva_s('rest', 1, nod=6, rider='bobbin'), 236, 336, 3); pic(s, foe(brasscrank), 262, 352, 3); X, Y = XY(); s.a[np.abs(np.hypot(X - 94, Y - 310) - 58) < 2.6] = hx('fff4c0'); f32(s); pic(s, sm('speck', 'points', 0), 548, 352, 3); return done(f32(s))


def crank_lift():
    """She cannot lift it. Without a word he takes the other end."""
    s = drawer_('keys', b=2); pic(s, riva_s('sit', 0, nod=8, rider='bobbin'), 128, 346, 3); pic(s, tau_s('sit', 0, nod=8), 536, 346, 3, True); pic(s, foe(brasscrank, 'one_end', 1), 326, 350, 3); return done(f32(s))


def crank_good_for_something():
    """A town of things that wait for their great day."""
    s = drawer_('bands'); pic(s, foe(tapemeasure), 500, 350, 2); return done(f32(two(s, 92, rider='bobbin')))


def crank_what_for():
    """Four batteries on a bench, a manual, a dry pen."""
    s = drawer_('bands', b=2); X, Y = XY()
    for g, c in ((3, '241424'), (0, 'c89c64')): rect(s, 216 - g, 300 - g, 480 + g, 312 + g, c); [rect(s, x - g, 312, x + 10 + g, 344 + g, c) for x in (230, 456)]
    f32(s)
    for x, g, e in ((248, .8, 'open'), (316, .2, 'shut'), (384, 1., 'glad'), (450, 0., 'open')): pic(s, foe(battery, 'sits', 0, glow=g, eyes=e, la=(-21, 24), ra=(21, 24), squash=.92), x, 306, 1)
    pic(s, foe(oldmanual), 562, 350, 1); pic(s, foe(driedpen), 510, 352, 1); return done(f32(two(s, 40, rider='bobbin')))


def crank_too_heavy_for_me():
    """At the edge of the drawer the Countess stands with her guard, and claps politely."""
    s = drawer_('coach'); [pic(s, foe(needleguard), x, 336, 1) for x in (390, 590)]; pic(s, cc('talk', 0, la=(-12, 34), ra=(-2, 34)), 494, 352, 3); return done(f32(two(s, 74, rider='bobbin')))


def coach_(s, x, y, an='idle', i=0, k=2, clips=0, loose=0):
    pic(s, foe(sugarcoach, an, i), x, y, k); X, Y = XY()
    for j in range(clips): pic(s, foe(coachclip, 'idle', j), x - 166 - 64 * (j // 2), y - 12 * (1 - j % 2), 1)
    return f32(s)


def crank_i_have_the_key():
    """The coach stands, the lid is locked, and there is a key round her neck."""
    s = drawer_('coach', b=2); pic(s, foe(sugarcoach, 'locked', 0, eyes='open'), 500, 344, 2); [pic(s, foe(coachclip, 'free', i), x, y, 1, f) for i, x, y, f in ((1, 330, 318, True), (2, 366, 350, False))]; X, Y = XY()
    small_key(s, 484, 258, .8); return done(f32(two(s, 70, rider='bobbin')))


def crank_over_the_gap():
    """She holds the key over a deep crack between two boards, and her other hand is open."""
    s = drawer_('coach', b=9); dim(s, .6); X, Y = XY(); q = Y > 262; s.a[q] = ramp(clip(.95 - (Y - 262) / 150 + .10 * np.sin(Y * .7 + 3 * np.sin(X * .018))), [(0, '3c2830'), (.6, '7c5c4c'), (1, 'c49c7c')])[q]; w = 26 + (Y - 262) * .5; m = q & (np.abs(X - 246 - (Y - 262) * -.2) < w); s.a[m] = hx('080610'); e = q & (np.abs(np.abs(X - 246 - (Y - 262) * -.2) - w) < 2.6); s.a[e] = hx('e4bc94'); s.a[np.abs(Y - 262) < 2] = hx('e8c49c'); s.a[(np.abs(Y - 262) < 3) & (np.abs(X - 246) < 26)] = hx('080610'); f32(s); s.glow(250, 170, 130, 110, 'ffe4b0', .4); f32(s)
    small_key(s, 248, 150, 2.1); big_hand(s, (((640, 84), (404, 98), 40, 38), ((400, 92), (276, 112), 17, 11), ((404, 112), (288, 138), 16, 10), ((410, 128), (330, 150), 15, 11), ((430, 138), (366, 158), 14, 10)), nails=((280, 110), (292, 136))); lace_(s, 540, 44, 26, 5)
    big_hand(s, (((640, 246), (532, 238), 30, 28), ((530, 226), (438, 208), 12, 8), ((526, 236), (420, 226), 12, 8), ((526, 246), (424, 246), 12, 8), ((532, 256), (442, 264), 11, 7), ((560, 224), (516, 186), 12, 9))); lace_(s, 606, 206, 22, 4); return done(f32(s))


def snow_(im, k=.62):
    """Somebody who has sat in the sugar for a month."""
    a, x, y = im; a = np.array(a).copy(); m = a[..., 3] > 0; v = a[..., :3].astype(float); L = v.mean(-1, keepdims=True); d = L[..., 0] > 46; v = np.where(d[..., None], v * (1 - k) + (150 + .44 * L) * k * np.array([.97, .98, 1.03]), v); a[..., :3] = np.where(m[..., None], np.clip(v, 0, 255), 0); return a, x, y


def crank_a_bit_sticky():
    """Twelve of them climb out, white as snow."""
    s = drawer_('coach', b=2); pic(s, foe(sugarcoach, 'stands', 0, gap=1.4, nod=0), 520, 330, 2); who = 'a b c d e farmer'.split(); X, Y = XY()
    for j, (x, y, a) in enumerate(((180, 300, 'glad'), (236, 296, 'idle'), (292, 300, 'waves'), (350, 298, 'glad'), (404, 302, 'idle'), (206, 324, 'idle'), (264, 326, 'glad'), (322, 326, 'hands'), (380, 326, 'glad'), (236, 352, 'waves'), (296, 354, 'talk'), (356, 352, 'glad'))): pic(s, snow_(sm(who[j % 6], a, 0)), x, y, 1)
    r = np.random.default_rng(3); [ell_(s, x, y, 2, 1.6, 'ffffff') for x, y in zip(r.uniform(150, 440, 50), r.uniform(300, 358, 50))]; pic(s, riva_s('rest', 1, nod=4, rider='bobbin'), 44, 350, 2); pic(s, tau_s('rest', 1, nod=4), 112, 351, 2); return done(f32(s))


def crank_hat_back_on():
    """He looks at her, and puts his hat on again."""
    s = drawer_('coach', b=6); dim(s, .84); pic(s, sm('speck', 'idle', 0), 456, 384, 5); pic(s, riva_s('rest', 1, rider='bobbin'), 170, 386, 5); return done(f32(s))


def crank_terrible_draught():
    """She leaves on foot, and comes past the small door."""
    s = drawer_('coach'); pic(s, cc('talk', 0), 268, 338, 2); return done(f32(s))


def door_(s, x=320, y=300, shut=True, k=1.):
    X, Y = XY(); w, h = 92 * k, 208 * k
    for g, c in ((9, '241828'), (6, '9c7c84'), (0, '241828')): s.a[(np.abs(X - x) < w + g) & (Y < y) & (Y > y - h - g)] = hx(c)
    q = (np.abs(X - x) < w - 3) & (Y < y) & (Y > y - h + 3); s.a[q] = ramp(clip(.72 - (X - x) / 420 + .07 * np.sin(X * .32 + 2 * np.sin(Y * .02)) - (Y - y + h) / 900), [(0, '3c2424'), (.5, '7c5038'), (1, 'c08c5c')])[q]
    for y0, y1 in ((y - h + 20, y - h * .56), (y - h * .47, y - 18)): rect(s, x - w * .68, y0, x + w * .68, y1, '3c2424'); rect(s, x - w * .68 + 4, y0 + 4, x + w * .68, y1, '94643f'); rect(s, x - w * .68 + 4, y0 + 4, x + w * .68 - 4, y1 - 4, '6c4430')
    return f32(s)


def crank_the_door_shuts():
    """The small door shuts, and the lock turns."""
    s = drawer_('coach', 'shut', 8); dim(s, .62); X, Y = XY(); q = Y > 292; s.a[q] = ramp(clip(.8 - (Y - 292) / 100), [(0, '2c2030'), (1, '6c5450')])[q]; door_(s, 320, 296, True, 1.3); x, y = 396, 176; s.glow(x, y, 120, 100, 'ffdc98', .34); f32(s)
    ell_(s, x, y, 34, 42, '241418'); ell_(s, x, y, 30, 38, 'b88430'); ell_(s, x - 4, y - 5, 24, 31, 'e8b848'); ell_(s, x, y - 8, 9, 9, '1c1018'); s.a[(np.abs(X - x) < 4 + (Y - y + 4) * .16) & (Y > y - 4) & (Y < y + 20)] = hx('1c1018')
    for r, a0, a1 in ((54, -.9, .7), (64, -.7, .5)): t = np.arctan2(Y - y, X - x); s.a[(np.abs(np.hypot(X - x, Y - y) - r) < 1.8) & (t > a0) & (t < a1)] = hx('fce8b0')
    return done(f32(s))


def crank_two_empty_chairs():
    """Upstairs at dinner, and two chairs are empty."""
    s = galley_(.50, 3); dim(s, .92); X, Y = XY()
    def seat(x, k=1.):
        for g, c in ((3, '1c1020'), (0, '84543c')): [rect(s, x + a * k - g, 150 - g, x + (a + 8) * k + g, 330, c) for a in (-40, 32)]; [rect(s, x - 40 * k - g, y - g, x + 40 * k + g, y + 12 + g, c) for y in (156, 188)]
        rect(s, x - 40 * k, 156, x + 40 * k, 159, 'bc8860')
    seat(178); seat(300); f32(s); pic(s, foe(fenna, 'idle', 0), 492, 322, 2); table_edge(s, 280, ('34243c', '7c5048', 'b88460')); [(ell_(s, x, 284, 40, 8, '3c4468'), ell_(s, x, 281, 38, 7, 'f0f4fc'), ell_(s, x, 281, 25, 4, 'c4cce0')) for x in (178, 300, 452)]; ell_(s, 452, 279, 20, 4, 'e0943c'); [s.glow(x, 200, 50, 60, 'ffe0b0', .16) for x in (178, 300)]; return done(f32(s))


def crank_nobody_hears():
    """Down here both shout as loud as they can."""
    s = drawer_('coach', 'shut', 1); dim(s, .84); X, Y = XY(); pic(s, riva_s('rest', 1, nod=-18, rider='bobbin'), 176, 350, 3); pic(s, tau_s('rest', 1, nod=-18), 344, 351, 3)
    for x, y in ((208, 246), (384, 226)): t = np.arctan2(y - Y, X - x); [s.a.__setitem__((np.abs(np.hypot(X - x, Y - y) - r) < 1.7) & (t > .5) & (t < 1.2), hx('fce8c0')) for r in (24, 38, 52)]
    return done(f32(s))


def crank_logbook():
    """He writes it on the back of a stamp, because the logbook is upstairs."""
    s = Stage(); X, Y = XY(); n = noise(480, 640, 50, 3, 5) - .5; s.a[:] = ramp(clip(.42 + .24 * n + .10 * np.sin(Y * .2 + 2 * np.sin(X * .02))), [(0, '2c2028'), (.5, '5c4440'), (1, 'a88464')]); f32(s); q = (np.abs(X - 320) < 262) & (np.abs(Y - 186) < 142); h = (np.abs(((X - 58) % 26.2) - 13.1) ** 2 + np.minimum(np.abs(Y - 44), np.abs(Y - 328)) ** 2 < 49) | (np.abs(((Y - 44) % 25.8) - 12.9) ** 2 + np.minimum(np.abs(X - 58), np.abs(X - 582)) ** 2 < 49); s.a[(np.abs(X - 326) < 262) & (np.abs(Y - 192) < 142)] *= .6; m = q & ~h; s.a[m] = ramp(clip(.8 + .3 * n), [(0, 'd8c4a4'), (1, 'fff8e4')])[m]; f32(s)
    write(s, 'Twelve people out.', 106, 108, 13, '3c4c8c', 471, k=2.4); write(s, 'One crank gone,', 106, 192, 13, '3c4c8c', 472, k=2.4); write(s, 'and one door.', 106, 236, 13, '3c4c8c', 473, k=2.4); return end_page(f32(s))


def crank_nobody_will_look():
    """A long ladder up to the cold stove. She climbs it, and drags the crank behind her."""
    s = Stage(); X, Y = XY(); n = noise(480, 640, 60, 3, 8) - .5; s.a[:] = ramp(clip(.30 + .3 * n + Y / 1100), [(0, '10122a'), (.5, '242a4c'), (1, '444c78')]); s.a[Y < 96] = ramp(clip(.5 + .4 * n), [(0, '14162e'), (1, '30365c')])[Y < 96]; rect(s, 0, 92, 640, 104, '5c6894'); rect(s, 0, 92, 640, 95, 'a4b0d8'); ell_(s, 470, 88, 150, 26, '0a0c1c'); ell_(s, 470, 84, 142, 22, '1c2040'); [s.a.__setitem__(np.abs(np.hypot((X - 470) / r, (Y - 84) / (r * .155)) - 1) < .02, hx('3c446c')) for r in (120, 84, 46)]; [ell_(s, x, y, 4, 4, '6c78a4') for x in (60, 580) for y in range(140, 340, 60)]; f32(s); s.glow(300, 200, 200, 160, '8ca0f0', .22); f32(s)
    a, b = (150, 356), (338, 74); d = np.array(b, float) - a; L = np.hypot(*d); d /= L; m = np.array([-d[1], d[0]])
    for g, c in ((2.4, '10101c'), (0, 'b8905c')):
        for i in np.arange(10, L - 8, 26): o = np.array(a) + d * i; s.a[seg(X, Y, tuple(o - m * 20), tuple(o + m * 20)) < 3 + g] = hx(c)
        for q in (-20, 20): s.a[seg(X, Y, tuple(np.array(a) + m * q), tuple(np.array(b) + m * q)) < 4.4 + g] = hx('dcb47c' if g == 0 else c)
    f32(s); X, Y = XY(); s.a[seg(X, Y, (262, 186), (206, 290)) < 1.6] = hx('dcc8a0'); f32(s); pic(s, foe(brasscrank, 'one_end', 1), 176, 322, 2); pic(s, cc('idle', 0, lean=-8, ra=(24, 58), la=(-18, 20)), 286, 214, 2, True, (.84, .84, 1.06)); return end_page(f32(s))


SCENES = dict(crank_tried_on_everything='an-allem-probiert', crank_in_her_hand='in-ihrer-hand', crank_i_know_now='jetzt-weiss-ich-es', crank_that_was_you='das-warst-du', crank_he_says_nothing='er-sagt-nichts', crank_a_screw_missing='eine-schraube-fehlt', crank_lift='anheben', crank_good_for_something='zu-etwas-gut', crank_what_for='wofuer', crank_too_heavy_for_me='zu-schwer-fuer-mich', crank_i_have_the_key='ich-habe-den-schluessel', crank_over_the_gap='ueber-der-ritze', crank_a_bit_sticky='etwas-klebrig', crank_hat_back_on='hut-wieder-auf', crank_terrible_draught='es-zieht', crank_the_door_shuts='die-tuer-faellt-zu', crank_two_empty_chairs='zwei-leere-stuehle', crank_nobody_hears='niemand-hoert', crank_logbook='logbuch', crank_nobody_will_look='niemand-sieht-nach')
NAMES = {n: n for n in SCENES}


if __name__ == '__main__':
    import sys
    for n in sys.argv[1:] or SCENES: globals()[n]().save(NAMES[n])
