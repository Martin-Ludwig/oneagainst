"""The stills of the forty-fifth act: tea with a Countess whose castle is a sewing basket, and on her finger is something that belongs to a handle.

She is seen smiling once, and that is not a kind smile. Nobody but Riva looks at the ring."""
from story_rusk import *
from story_rusk import _there_
from story_yesterday import GLYPHS, arc
import dukebodkin, hookandeye, label as label_, madampinking, needleguard, ribbonfoe, scene_title as TT, titlesash

for m_ in (TT.low.SEA,): story_evenfield.MATS |= {k: v for k, v in m_.items() if k not in story_evenfield.MATS}

GLYPHS.setdefault('C', (1.1, [arc(.6, .88, .58, .88, 50, 312, 15)]))


def gate_(kind='', b=0): TT.low.SCRIPT = 'scene_title.py'; s = _there_('pins', kind); return soft(s, b) if b else s
def hall_(kind='', b=0): TT.low.SCRIPT = 'scene_title.py'; s = _there_('ribbons', kind); return soft(s, b) if b else s
def cc(an='idle', i=0, **kw): return sm('countess', an, i, **kw)


def candle_(s, x, y, k=1., lit=True):
    rect(s, x - 5 * k, y - 34 * k, x + 5 * k, y, '5c4450'); rect(s, x - 3.6 * k, y - 32 * k, x + 3.6 * k, y, 'f4ece0'); ell_(s, x, y, 12 * k, 4 * k, 'c49038')
    if lit: ell_(s, x, y - 43 * k, 5 * k, 9 * k, 'f89c38'); ell_(s, x, y - 41 * k, 3 * k, 6 * k, 'fff4b8'); f32(s); s.glow(x, y - 40 * k, 44 * k, 40 * k, 'ffc868', .34)
    return f32(s)


def cookie_(s, x, y, k=1.):
    ell_(s, x, y, 15 * k, 13 * k, '5c3414'); ell_(s, x, y, 13 * k, 11 * k, 'd8a050'); ell_(s, x - 3 * k, y - 3 * k, 8 * k, 6 * k, 'f4cc88'); [ell_(s, x + a * k, y + b * k, 1.6 * k, 1.4 * k, '7c4818') for a, b in ((-5, 2), (4, -4), (5, 4), (-1, -6))]; return f32(s)


def long_table(s, y=286, cups=(), lit=True, xs=(60, 180, 300, 420, 540)):
    """The long table with its white cloth, and lights from one end to the other."""
    X, Y = XY(); q = Y > y; s.a[q] = ramp(clip(1.1 - (Y - y) / 90 + .10 * np.sin(X / 13)), [(0, '6c4c70'), (.6, 'd0b8c8'), (1, 'fff8f0')])[q]; s.a[np.abs(Y - y) < 2] = hx('3c2440'); q = np.abs(Y - y - 24 - 9 * np.abs(np.sin(X / 26))) < 2; s.a[q] = hx('a88cb0'); f32(s); [candle_(s, x, y + 4, 1., lit) for x in xs]
    for x in cups: rect(s, x - 14, y - 16, x + 14, y + 6, '343c58'); rect(s, x - 12, y - 14, x + 12, y + 4, 'a8b4d0'); [ell_(s, x + dx, y + dy, 1.6, 1.6, '5c6888') for dy in (-7, -1) for dx in (-7, 0, 7)]; rect(s, x - 14, y - 17, x + 14, y - 13, 'e8bc54')
    return f32(s)


def title_tea_is_at_four():
    """Come alone, please, and be impressed."""
    s = port_(5); dim(s, .8); s.glow(326, 190, 220, 170, 'ffe4c0', .4); f32(s); X, Y = XY(); rect(s, 176, 54, 476, 232, '34184c'); rect(s, 180, 58, 472, 232, 'fffaf0'); rect(s, 188, 66, 464, 228, 'dcc49c'); rect(s, 190, 68, 462, 228, 'fffaf0'); f32(s); write(s, 'Tea is at four.', 216, 100, 12, '4c2c6c', 451, k=2.); write(s, 'Please come alone.', 210, 148, 11, '4c2c6c', 452, k=2.); envelope(s, 326, 262, 2.); return done(f32(s))


def title_sewing_basket():
    """Her own sewing basket is a castle, and there is light in every window."""
    s = gate_(); pic(s, sm('speck', 'points', 0), 548, 350, 3, True); return done(f32(two(s, 92, rider='bobbin')))


def title_hard_biscuits():
    """Without a title one gets the hard biscuits."""
    s = gate_(b=2); pic(s, foe(label_), 440, 348, 3)
    for i, (t, x, y) in enumerate((('unmoved', 548, 150), ('served', 548, 206), ('punctual', 548, 262))): im = titlesash.draw(dict(title=t))[0]; pic(s, (im, titlesash.OX, titlesash.H), x, y, 3)
    return done(f32(two(s, 84, rider='bobbin')))


def title_you_may_later():
    """He would like to speak to the Coun"""
    s = hall_(); pic(s, foe(madampinking, 'cuts', 1), 470, 350, 2); return done(f32(two(s, 92, rider='bobbin')))


def chair_(s, x, y, k=1., c='5c307c', d='8c58b0'):
    """A chair of a doll, with a cushion."""
    for g, a, b in ((2, '241428', '241428'), (0, 'b07c40', c)): rect(s, x - 34 * k - g, y - 40 * k - g, x + 34 * k + g, y - 30 * k + g, b); [rect(s, x + q * k - g, y - 30 * k, x + (q + 6) * k + g, y + g, a) for q in (-32, 26)]; rect(s, x + 26 * k - g, y - 96 * k - g, x + 34 * k + g, y - 30 * k + g, a)
    rect(s, x - 34 * k, y - 40 * k, x + 34 * k, y - 37 * k, d); return f32(s)


def title_fewer_pins():
    """A long table full of lights. She sits on a chair that stands on a chair."""
    s = hall_(b=3); chair_(s, 474, 318, 1.6); chair_(s, 474, 254, .95, '18747c', '34b0a8'); pic(s, cc('talk', 0), 470, 220, 2); pic(s, tau_s('sit', 0), 78, 320, 3); pic(s, riva_s('sit', 0, rider='bobbin'), 196, 318, 3); long_table(s, 296, (128, 262, 352), xs=(30, 310, 394, 556, 610)); return done(f32(s))


def title_so_dark_outside():
    """He has a biscuit in his hand and asks why it is so dark outside."""
    s = hall_(b=6); dim(s, .84); pic(s, tau_s('rest', 1), 236, 404, 6); long_table(s, 300, (430,), xs=(60, 520, 590)); cookie_(s, 338, 258, 1.7); return done(f32(s))


def title_they_stop_chewing():
    """The whole hall stops chewing. She pours herself some more."""
    s = hall_(b=3); dim(s, .84); [pic(s, sm(w, a, i, eyes='wide'), x, 304, 2, fl) for w, a, i, x, fl in (('a', 'idle', 0, 60, False), ('b', 'shy', 0, 128, False), ('d', 'idle', 0, 264, False), ('e', 'shy', 0, 332, False))]; pic(s, foe(ribbonfoe), 206, 292, 1); pic(s, cc('idle', 0, la=(-34, 44)), 514, 360, 4); long_table(s, 284, (92, 230, 300), xs=(30, 172, 360, 610)); X, Y = XY()
    # a tea pot made of a hazelnut pours into her thimble
    ell_(s, 418, 214, 27, 23, '2c1810'); ell_(s, 418, 214, 24, 20, 'a86c40'); ell_(s, 411, 207, 11, 8, 'e0ac74'); s.a[seg(X, Y, (400, 222), (376, 212)) < 6] = hx('2c1810'); s.a[seg(X, Y, (400, 222), (376, 212)) < 3.6] = hx('c88c54'); s.a[np.abs(np.hypot(X - 446, Y - 212) - 13) < 3] = hx('d8a840'); ell_(s, 418, 192, 6, 5, 'd8a840'); s.a[(np.abs(X - 373) < 2.4) & (Y > 214) & (Y < 272)] = hx('b8702c'); rect(s, 358, 270, 388, 292, '343c58'); rect(s, 360, 272, 386, 290, 'a8b4d0'); rect(s, 357, 268, 389, 273, 'e8bc54'); return done(f32(s))


def title_two_titles():
    """Two sashes and a key on a cushion. She wants something for them."""
    s = hall_(b=6); dim(s, .7); X, Y = XY(); s.glow(320, 200, 260, 170, 'ffe0b0', .4); f32(s); q = lambda g: (np.abs((X - 320) / (220 + g)) ** 3 + np.abs((Y - 232) / (84 + g)) ** 3) < 1; s.a[q(4)] = hx('1c1030'); s.a[q(0)] = ramp(clip(.86 - (Y - 150) / 190 - np.abs(X - 320) / 900), [(0, '34184c'), (.5, '6c3c8c'), (1, 'ac78cc')])[q(0)]; [ell_(s, x, y, 13, 13, 'e8bc54') for x, y in ((106, 162), (534, 162), (106, 306), (534, 306))]; f32(s)
    for t, x, y in (('unmoved', 240, 218), ('wellfed', 400, 218)): im = titlesash.draw(dict(title=t))[0]; pic(s, (im, titlesash.OX, titlesash.H), x, y, 4)
    for g, c in ((3, '3c2010'), (0, 'e8bc54')): s.a[seg(X, Y, (268, 262), (388, 262)) < 5 + g] = hx(c); s.a[np.abs(np.hypot(X - 246, Y - 262) - 18) < 5.4 + g] = hx(c); [s.a.__setitem__((np.abs(X - x) < 4.6 + g) & (Y > 260) & (Y < 284 + g), hx(c)) for x in (364, 382)]
    s.a[seg(X, Y, (268, 260), (386, 260)) < 1.4] = hx('fff4c0'); return done(f32(s))


def title_the_rest_as_well():
    """He turns the biscuit over. He would have to tell the rest as well."""
    s = hall_(b=6); dim(s, .80); pic(s, tau_s('rest', 1, nod=12), 150, 404, 6); pic(s, cc('idle', 0), 516, 336, 4); long_table(s, 300, (420,), xs=(330, 610)); cookie_(s, 252, 262, 1.7); X, Y = XY(); [s.a.__setitem__((np.abs(np.hypot((X - 252), (Y - 262) / .86) - r) < 1.6), hx('94602c')) for r in (17,)]; return done(f32(s))


def title_unusual_ring():
    """On her finger is a screw made of brass."""
    s = hall_(b=8); dim(s, .72); X, Y = XY(); pic(s, riva_s('rest', 1, nod=6, rider='bobbin'), 92, 420, 6)
    f_ = lambda a, b, w0, w1, c: s.a.__setitem__((lambda d, t: d < w0 + (w1 - w0) * t)(seg(X, Y, a, b), clip(((X - a[0]) * (b[0] - a[0]) + (Y - a[1]) * (b[1] - a[1])) / ((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2))), hx(c))
    P = (((640, 250), (520, 230), 50, 46), ((520, 206), (372, 176), 20, 15), ((520, 234), (350, 224), 21, 16), ((524, 262), (362, 270), 20, 15), ((534, 286), (396, 306), 17, 13), ((556, 200), (470, 128), 20, 15))
    for g, c in ((4, '3c1c20'), (0, 'd8a07c')): [f_(a, b, w0 + g, w1 + g, c) for a, b, w0, w1 in P]
    [f_((a[0] - 8, a[1] - 7), (b[0] + 4, b[1] - 6), w0 * .4, w1 * .34, 'f4ccA4'.lower()) for a, b, w0, w1 in P[1:]]; [ell_(s, x, y, 8, 6, 'e8bcc8') for x, y in ((364, 174), (342, 223), (354, 270), (390, 306))]
    for i in range(5): ell_(s, 604 + 6 * np.sin(i), 188 + 34 * i, 24, 21, '9c94b8'); ell_(s, 602 + 6 * np.sin(i), 186 + 34 * i, 21, 18, 'f8f8ff')
    # the screw, wound round her finger like a ring, its head up like a stone
    for dx in (-13, -4, 5, 14): s.a[seg(X, Y, (432 + dx, 204), (428 + dx, 250)) < 5.4] = hx('4c2c0c'); s.a[seg(X, Y, (432 + dx, 206), (428 + dx, 248)) < 3.6] = hx('d8a038'); s.a[seg(X, Y, (431 + dx, 210), (430 + dx, 222)) < 1.6] = hx('fff0b0')
    ell_(s, 432, 186, 32, 22, '4c2c0c'); ell_(s, 432, 185, 28, 18, 'c48828'); ell_(s, 430, 181, 26, 15, 'f0c454'); ell_(s, 424, 177, 13, 6, 'fff0b0'); s.a[seg(X, Y, (412, 188), (450, 174)) < 3.6] = hx('5c380c'); f32(s); s.glow(432, 180, 80, 60, 'fff0c0', .4); return done(f32(s))


def title_one_candle_out():
    """She smiles and blows out one single candle, and all of them go home very quietly."""
    s = hall_('dark', 2); dim(s, .82); pic(s, cc('idle', 0, eyes='shut', mouth=.4, lean=8, nod=8), 450, 356, 4); [pic(s, sm(w, 'shy', 0), x, 330, 2, True, (.62, .60, .86)) for w, x in (('b', 570), ('a', 616))]; pic(s, sm('d', 'shy', 0), 34, 330, 2, False, (.62, .60, .86)); long_table(s, 298, (150,), False, xs=(60, 300, 560)); dim(s, .86); X, Y = XY(); [ell_(s, 296 - 3 * i + 5 * np.sin(i * .8), 252 - 9 * i, 5 + i * .8, 5 + i * .6, c) for i, c in zip(range(9), ('c8c0d8', 'b8b0cc', 'a8a0c0', '9890b4', '8880a8', '78709c', '686090', '5c5484', '504878'))]; f32(s); s.glow(420, 180, 120, 120, 'b0a8f0', .22); return done(f32(s))


def title_screw_from_a_handle():
    """In front of the gate. Behind them the basket goes dark."""
    s = gate_('dark'); pic(s, riva_s('rest', 1, rider='bobbin'), 196, 350, 3); pic(s, tau_s('rest', 1), 92, 352, 3); pic(s, sm('speck', 'talk', 0), 460, 350, 3); return done(f32(s))


def title_logbook():
    """Tea with a Countess."""
    s = paper_(Stage()); s.a = s.a * .95; X, Y = XY(); [s.a.__setitem__(np.abs(Y - y) < .8, hx('c4c0c8')) for y in range(84, 330, 44)]; s.a[np.abs(X - 70) < 1] = hx('e0b48c'); f32(s); write(s, 'Tea with a Countess.', 96, 124, 13, '3c4c8c', 455, k=2.4); write(s, 'The biscuits were good,', 96, 212, 13, '3c4c8c', 456, k=2.4); write(s, 'and that was all.', 96, 256, 13, '3c4c8c', 457, k=2.4); cookie_(s, 520, 286, 1.8); return end_page(f32(s))


def title_the_big_drawer():
    """Night in the sewing basket. She stands alone in the dark, without a candle, and listens."""
    s = hall_('dark', 3); dim(s, .54, (.86, .92, 1.36)); X, Y = XY(); s.glow(300, 90, 190, 200, '7c8ce0', .34); f32(s); [s.a.__setitem__((np.abs(X - 300 - (Y - 0) * .10 - d) < 13) & (Y < 330), s.a[(np.abs(X - 300 - (Y - 0) * .10 - d) < 13) & (Y < 330)] * 1.24 + .02) for d in (-34, 0, 34)]; f32(s); pic(s, cc('idle', 0, la=(-10, 34), nod=-4, eyes='wide'), 330, 352, 4, False, (.80, .80, 1.06)); [candle_(s, x, 340, 1.1, False) for x in (150, 500)]; return end_page(f32(s))


SCENES = dict(title_tea_is_at_four='tee-um-vier', title_sewing_basket='der-naehkorb', title_hard_biscuits='harte-kekse', title_you_may_later='sie-duerfen-spaeter', title_fewer_pins='weniger-nadeln', title_so_dark_outside='so-dunkel-draussen', title_they_stop_chewing='niemand-kaut', title_two_titles='zwei-titel', title_the_rest_as_well='den-rest-auch', title_unusual_ring='ein-ungewoehnlicher-ring', title_one_candle_out='eine-kerze-aus', title_screw_from_a_handle='schraube-von-einem-griff', title_logbook='logbuch', title_the_big_drawer='die-grosse-schublade')
NAMES = {n: n for n in SCENES}


if __name__ == '__main__':
    import sys
    for n in sys.argv[1:] or SCENES: globals()[n]().save(NAMES[n])
