"""The stills of the fifty-sixth act: the very first morning, one chair and a cake. Emil decides for himself, and afterwards the two find out what they could do all along.

The most important pictures are cherry_the_spark_stays and cherry_both_move."""
from story_knock import *
from story_rusk import _there_
import emil
import bench, chalk, firstrule, scene_cherry as CH, thecrowd, youngemil, youngman

for k_, v_ in CH.low.SEA.items(): story_evenfield.MATS.setdefault(k_, v_)
EF, YF, MF_ = emil.frames(), youngemil.frames(), youngman.frames()
MAN = ('3c2018', '9c6c48', 'd0a070', 'fffaf0')


def on_(p, b=0): CH.low.SCRIPT = 'scene_cherry.py'; s = _there_(p, ''); return soft(s, b) if b else s
def small_(an='idle', i=0): return youngemil.draw(YF[an][i])[0], youngemil.OX, youngemil.H - youngemil.OY
def man_(an='stand'): return youngman.draw(MF_[an][0])[0], youngman.OX, youngman.H - youngman.OY


def folding(s, x, foot, k=1., a=0., open_=False):
    """The folding chair. Shut it is only a flat thing with two bars, a: how far it leans. open_: one can sit on it (it looks to the right)."""
    X, Y = XY(); t = np.radians(a); P = lambda u, v: (x + k * (u * np.cos(t) - v * np.sin(t)), foot + k * (u * np.sin(t) + v * np.cos(t)))
    def bar(p, q, w, c): [s.a.__setitem__(seg(X, Y, P(*p), P(*q)) < r * k, hx(z)) for r, z in ((w + 1.3, '1c2434'), (w, c))]
    def pad(p, q, w): [s.a.__setitem__(seg(X, Y, P(*p), P(*q)) < r * k, hx(z)) for r, z in ((w + 1.3, '1c2434'), (w, '2c9488'), (w * .45, '68ccb4'))]
    if open_: bar((-15, 0), (12, -32), 1.7, '94a8c0'); bar((14, 0), (-15, -34), 1.7, 'c4d4e4'); bar((-15, -34), (-21, -66), 1.7, 'c4d4e4'); pad((-17, -35), (12, -33), 3.4); pad((-19, -52), (-21, -63), 3.6)
    else: bar((-4, 0), (-4, -68), 1.8, '94a8c0'); bar((4, 0), (4, -70), 1.8, 'c4d4e4'); pad((0, -56), (0, -66), 5.4); pad((0, -24), (0, -40), 5.4)
    return f32(s)


def cake_(s, x, foot, k=1., cut=False, one=False):
    """A cake with cherries. They are pink here, because red belongs to the cloth of the two. one: a single piece."""
    E = lambda a, b, c, d, z: ell_(s, x + a * k, foot + b * k, c * k, d * k, z); B = lambda a, b, c, d, z: rect(s, x + a * k, foot + b * k, x + c * k, foot + d * k, z)
    if one: E(0, 0, 28, 6, '1c2434'); E(0, -1, 26, 4.6, 'dce8f0'); B(-16, -25, 16, -3, '1c2434'); B(-14, -23, 14, -5, 'f4d0a0'); B(-14, -15, 14, -11, 'f0a0b0'); B(-16, -29, 16, -21, '1c2434'); B(-14, -27, 14, -21, 'fffaf4'); E(0, -31, 6, 6, '1c2434'); E(0, -31, 4.4, 4.4, 'e87898'); E(-1.4, -32.6, 1.3, 1.3, 'ffffff'); return f32(s)
    E(0, 0, 50, 8, '1c2434'); E(0, -1, 48, 6.4, 'dce8f0'); B(-36, -38, 36, -2, '1c2434'); B(-34, -36, 34, -4, 'f4d0a0'); B(-34, -36, -28, -4, 'fce4bc'); B(-34, -22, 34, -16, 'f0a0b0'); B(-37, -46, 37, -32, '1c2434'); B(-35, -44, 35, -34, 'fffaf4'); [E(a, -33, 5.4, 6, 'fffaf4') for a in range(-30, 32, 12)]; [(E(a, -49, 6, 6, '1c2434'), E(a, -49, 4.4, 4.4, 'e87898'), E(a - 1.4, -50.6, 1.3, 1.3, 'ffffff')) for a in (-24, -8, 8, 24)]
    if cut: B(12, -46, 38, -3, 'c89868'); B(12, -46, 15, -3, '8c5c3c')
    return f32(s)


def set_table(s, x, foot, w=150, h=62, cut=False, short=False):
    X, Y = XY(); [rect(s, x + d * w * .40 - 5, foot - h, x + d * w * .40 + 5, foot - 6 * (short and d > 0), '1c2434') or rect(s, x + d * w * .40 - 3, foot - h, x + d * w * .40 + 3, foot - 2 - 6 * (short and d > 0), 'a8744c') for d in (-1, 1)]; rect(s, x - w / 2 - 3, foot - h - 3, x + w / 2 + 3, foot - h + 26, '1c2434'); rect(s, x - w / 2, foot - h, x + w / 2, foot - h + 23, 'fffaf0'); rect(s, x - w / 2, foot - h + 17, x + w / 2, foot - h + 23, '8cc8c8'); [rect(s, a, foot - h, a + 2, foot - h + 17, 'e0dcd0') for a in np.arange(x - w / 2 + 16, x + w / 2, 22)]; f32(s); return cake_(s, x - 10, foot - h - 1, 1., cut)


def emptyjar(s, x, foot, w, h): glass_(s, x, foot, w, h, '', '8ca0b8', label=False); rect(s, x - w * .43, foot - h * .36, x + w * .43, foot - h * .10, '6c5040'); rect(s, x - w * .43 + 3, foot - h * .36 + 3, x + w * .43 - 3, foot - h * .10 - 3, 'fff4d8'); f32(s); write(s, 'Case 1', round(x - w * .31), round(foot - h * .17), 8, '3c4468', 560, k=w / 68); return f32(s)


def hatch_(s, x0=424, x1=600, day=False):
    """The hatch of the ship stands open."""
    X, Y = XY(); rect(s, x0, 74, x1, 336, '1c1c30'); rect(s, x0 + 6, 80, x1 - 6, 336, '5c6884'); m = (X > x0 + 16) & (X < x1 - 16) & (Y > 90) & (Y < 334); s.a[m] = ramp(clip((Y - 90) / 240), [(0, '8cc4e0'), (1, 'f8e4b8')] if day else [(0, '1c2050'), (1, '6c5c94')])[m]; return f32(s)


def cherry_never_able_to_fill():
    """An empty jar on the table."""
    s = galley_(.7, 6); dim(s, .84); s.glow(330, 210, 180, 150, 'd8ecff', .34); f32(s); pic(s, tiny_(0), 540, 312, 3); pic(s, emil_('stand', 0), 104, 312, 3, True); table_edge(s, 304); emptyjar(s, 320, 344, 116, 140); return done(f32(s))


def cherry_there_was_cake():
    """He looks at the jar for a long time."""
    s = galley_(.6, 6); dim(s, .76); s.glow(420, 200, 190, 160, 'd8ecff', .4); f32(s); pic(s, emil_('idle', 0), 180, 340, 5, True); table_edge(s, 316); emptyjar(s, 436, 340, 110, 132); return done(f32(s))


def cherry_a_second_chair():
    """He stands at the hatch already, with a folding chair."""
    s = galley_(.7, 3); hatch_(s); pic(s, tn('rest', 1), 392, 350, 4, True); folding(s, 322, 330, 2.1, -6); pic(s, emil_('stand', 0), 122, 340, 3, True); return done(f32(s))


def cherry_every_wall():
    """She stands in front of the hatch and says it first this time."""
    s = galley_(.7, 3); hatch_(s); pic(s, tn('rest', 1), 136, 350, 4); folding(s, 226, 330, 2.1, 6); pic(s, rn('rest', 1), 512, 348, 4, True); return done(f32(s))


def cherry_the_other_end():
    """She takes the other end."""
    s = galley_(.6, 5); dim(s, .84); s.glow(320, 220, 260, 170, 'ffe0a8', .4); f32(s); pic(s, tn('rest', 1), 126, 372, 5); pic(s, rn('rest', 1), 520, 370, 5, True); folding(s, 208, 262, 3.1, 90); return done(f32(s))


def cherry_this_ones_free():
    """He holds the door open."""
    s = at_('millworks', b=3); dim(s, .8); door_ajar(s, 300, 330, 1.75); pic(s, tiny_(1), 500, 338, 4); return done(f32(s))


def cherry_no_name():
    """Five houses, and there is no number on any door."""
    s = on_('villagebefore'); pic(s, emil_('stand', 0), 96, 342, 2, True); pic(s, tn('rest', 1), 160, 348, 2); pic(s, rn('rest', 1), 226, 347, 2); return done(f32(s))


def cherry_more_of_the_same():
    """It has just drawn a line."""
    s = on_('villagebefore'); X, Y = XY(); m = np.abs(Y - 330 - (X - 300) * .06 - 1.6 * np.sin(X / 9)) < 3.4; s.a[m & (X > 270) & (noise(480, 640, 5, 2, 4) > .34)] = hx('fffdf4'); pic(s, foe(chalk, 'idle', 1), 492, 338, 3); return done(f32(pair(s, 74)))


def cherry_benches_for_the_cake():
    """Four benches around a ring of chalk."""
    return done(f32(pair(on_('firstrow'), 74)))


def cherry_everybody_sits_down():
    """In a friendly way."""
    s = on_('firstrow'); pic(s, foe(bench, 'pats', 0), 470, 342, 3); return done(f32(pair(s, 74)))


def morning_(b=0): return on_('notmet', b)


def lawn(b=0):
    """The same place, but table and chair are painted large by the still itself."""
    s = on_('firstrow', 7); X, Y = XY(); m = Y > 236; s.a[m] = ramp(clip((Y - 236) / 110 + .2 * (noise(480, 640, 40, 3, 9) - .5)), [(0, 'c4e08c'), (1, '78a850')])[m]; return f32(s)


def cherry_the_one_with_the_ears():
    """A table with a cake, and one chair. A very small dormouse sits on it."""
    s = lawn(); set_table(s, 300, 330, 170, 76); pic(s, small_('idle', 0), 452, 336, 3, True); pic(s, man_('stand'), 560, 340, 2, True); pic(s, emil_('stand', 0), 90, 342, 3, True); return done(f32(s))


def ring_(s, gap=False):
    X, Y = XY(); d = np.hypot((X - 320) / 270, (Y - 330) / 66); m = (np.abs(d - 1) < .034) & (noise(480, 640, 5, 2, 4) > .3); s.a[m & ~((X > 380) & (Y < 330) & gap)] = hx('fffdf4'); return f32(s)


def cherry_the_chair_in_his_hand():
    """The way is free. A piece of the chalk is washed away."""
    s = morning_(1); ring_(s, True); X, Y = XY(); q = np.hypot((X - 486) / 66, (Y - 292) / 13) < 1; s.a[q] = hx('8cc4d8') * .7 + s.a[q] * .3; f32(s); pic(s, tn('rest', 1), 128, 354, 4); folding(s, 224, 326, 2.2, 8); return done(f32(s))


def cherry_do_you_want_it():
    """An old paw lies on the back of the chair."""
    s = lawn(); dim(s, .94); X, Y = XY(); H = lambda a, b, r, c: s.a.__setitem__(seg(X, Y, a, b) < r, hx(c))
    for r, c in ((29, '1c2434'), (24, 'c4d4e4')): H((210, 196), (210, 480), r - 12, c); H((430, 196), (430, 480), r - 12, c)
    for r, c in ((46, '1c2434'), (41, '2c9488')): H((206, 186), (434, 186), r, c)
    H((206, 166), (434, 166), 9, '68ccb4'); f32(s)
    for r, c in ((44, '3c2018'), (38, 'fffaf0')): H((-20, 340), (96, 232), r, c)
    for r, c in ((30, '3c2018'), (25, '8c5838')): H((120, 212), (168, 184), r, c)
    for i in range(4): [H((166 + 2 * i, 152 + 21 * i), (214 + 3 * i, 158 + 19 * i), r, c) for r, c in ((12, '3c2018'), (8.6, 'b07850'))]
    for r, c in ((50, '4c4460'), (44, 'f0ecf8')): H((660, 300), (520, 190), r, c)
    H((560, 200), (514, 176), 5, 'c4c0dc')
    for r, c in ((31, '5c3c34'), (26, 'c89468')): H((484, 168), (452, 160), r, c)
    for i in range(4): [H((446 - 4 * i + 6, 140 + 14 * i), (414 - 2 * i, 146 + 14 * i), r, c) for r, c in ((10, '5c3c34'), (7, 'e4bc90'))]
    return done(f32(s))


def cherry_opened_my_drawer():
    """He looks at the small one, and at the two of them."""
    s = lawn(); pic(s, tn('rest', 1), 84, 350, 3); pic(s, rn('rest', 1), 190, 348, 3); pic(s, emil_('stand', 0), 376, 344, 4); pic(s, small_('idle', 0), 566, 338, 3, True); return done(f32(s))


def cherry_everybody_cheers():
    """It did not take a minute. A young man has a laurel leaf in his hair."""
    s = morning_(5); X, Y = XY(); s.glow(320, 130, 200, 170, 'fff8d0', .5); f32(s); pic(s, man_('up'), 320, 262, 3); hats = np.zeros((CH.H, CH.W, 3)) - 1; CH.hatrow(hats, 128, 40, 700, 52, 12, 1.7); h = np.kron(hats, np.ones((2, 2, 1)))[60:540, 40:680]; pad = np.zeros((480, 640, 3)) - 1; pad[:h.shape[0], :h.shape[1]] = h[:480]
    for i, x in enumerate(range(40, 640, 96)): a = -.16 + .32 * (i % 3) / 2; [s.a.__setitem__(seg(X, Y, (x, 250), (x + 60 * np.sin(a), 128 + 16 * (i % 2))) < r, hx(c)) for r, c in ((11, '1c2434'), (8, ('5480b0', '4c9080', '8c689c', 'b87c48')[i % 4]))]; ell_(s, x + 62 * np.sin(a), 120 + 16 * (i % 2), 13, 13, '1c2434'); ell_(s, x + 62 * np.sin(a), 120 + 16 * (i % 2), 10, 10, ('d8a478', '8c5838', 'f0ccA4')[i % 3].lower())
    m = pad[..., 0] >= 0; s.a[m] = pad[m]; return done(f32(s))


def cherry_he_isnt_sitting_down():
    """He has got the chair now, and he stands beside it."""
    s = lawn(); set_table(s, 200, 330, 170, 76, True); X, Y = XY(); b = lambda *q: rect(s, *q); [b(x - 5, y0, x + 5, 334, '1c2434') or b(x - 2.6, y0 + 2, x + 2.6, 332, 'c88c54') for x, y0 in ((348, 206), (398, 274))]; b(342, 268, 406, 282, '1c2434'); b(345, 271, 403, 279, 'e8b880'); [b(338, y, 358, y + 12, '1c2434') or b(341, y + 3, 355, y + 9, 'e8b880') for y in (212, 236)]; f32(s); pic(s, man_('stand'), 494, 344, 3); return done(f32(s))


def cherry_is_this_seat_taken():
    """He carries the folding chair over to the small one."""
    s = lawn(); folding(s, 430, 336, 2.1, 0, True); pic(s, emil_('stand', 0), 296, 344, 4, True); pic(s, small_('looks', 1), 556, 344, 4, True); return done(f32(s))


def cherry_cake_together():
    """Two dormice eat cake, and a bowl with a goldfish moves closer."""
    s = lawn(); pic(s, lady('idle', 0), 516, 342, 2); pic(s, emil_('stand', 0), 262, 344, 4, True); pic(s, small_('cake', 0), 132, 344, 4, True); cake_(s, 340, 338, 1.3, one=True); return done(f32(s))


def cherry_the_worst_minute():
    """The two of them on the bench behind."""
    s = lawn(); [rect(s, x - 7, 278, x + 7, 340, '1c2434') or rect(s, x - 4, 278, x + 4, 338, '8c5c3c') for x in (104, 546)]; rect(s, 64, 268, 586, 288, '1c2434'); rect(s, 67, 271, 583, 285, 'c88c54'); rect(s, 67, 271, 583, 275, 'f0c48c'); f32(s); pic(s, tn('sit', 0), 210, 330, 4); pic(s, rn('sit', 0), 440, 328, 4, True); return done(f32(s))


def cherry_which_of_you_starts():
    """They want to go, and they do their handshake. A goldfish has watched."""
    s = on_('villagebefore', 1); pic(s, tn('past', 0), 118, 350, 3); pic(s, rn('past', 0), 262, 348, 3, True); pic(s, lady('greets', 0), 506, 344, 3); return done(f32(s))


def fists_(s, k=.92, gap=0): fist_(s, 318 - gap, 164, 1, k); return fist_(s, 322 + gap, 164, -1, k, HERS)


def cherry_they_look_at_their_fists():
    """He starts it. She starts it."""
    s = on_('villagebefore', 7); dim(s, .92); return done(f32(fists_(s)))


def cherry_you_both_did():
    """To her it looked as if they both did."""
    s = on_('villagebefore', 4); pic(s, lady('talk', 0), 330, 344, 3); return done(f32(s))


def cherry_take_turns():
    """The fists still touch."""
    s = on_('villagebefore', 4); pic(s, tn('past', 0), 176, 366, 5); pic(s, rn('past', 0), 464, 364, 5, True); return done(f32(s))


def ray_(s, x, y, r0, r1, n, c, w=3., k=.8):
    X, Y = XY(); a = np.arctan2(Y - y, X - x); d = np.hypot(X - x, Y - y); q = (np.abs(((a / 6.2832 * n) % 1) - .5) < .10 + .06 * np.sin(np.floor(a / 6.2832 * n) * 2.1)) & (d > r0) & (d < r1 * (.8 + .2 * np.sin(np.floor(a / 6.2832 * n) * 3.7))); s.a[q] = s.a[q] * (1 - k) + hx(c) * k; return f32(s)


def bang(s, x, y, r):
    X, Y = XY(); a = np.arctan2(Y - y, X - x); d = np.hypot(X - x, Y - y); u = 1 - .52 * np.abs(((a / 6.2832 * 8) % 1) * 2 - 1); [s.a.__setitem__(d < z * u, hx(c)) for z, c in ((r + 5, '8c5418'), (r, 'fcd468'), (r * .66, 'fff4b8'), (r * .34, 'ffffff'))]; return f32(s)


def cherry_the_spark_stays():
    """The spark between the fists does not go out any more."""
    s = on_('villagebefore', 8); s.a[:] = s.a * np.array([.40, .36, .56]); f32(s); s.glow(320, 160, 360, 270, 'ffd890', .55); f32(s); ray_(s, 320, 160, 70, 330, 18, 'fff0b8', k=.34); fists_(s, .92, 12); bang(s, 320, 158, 62); s.glow(320, 158, 130, 120, 'fff8d0', .4); return done(f32(s))


def cherry_both_move():
    """For the first time both of them move at once."""
    s = on_('villagebefore', 6); s.a[:] = s.a * np.array([.50, .46, .64]); X, Y = XY(); f32(s); s.glow(320, 190, 400, 240, 'ffd890', .5); f32(s); r = np.random.default_rng(3)
    for i in range(26): y = r.uniform(20, 330); l = r.uniform(60, 150); x = r.uniform(-60, 420); q = (np.abs(Y - y) < 1.6) & (X > x) & (X < x + l); s.a[q] = s.a[q] * .4 + hx('fff4d0') * .6
    f32(s); pic(s, tn('slash', 0), 122, 350, 4); pic(s, rn('stab', 0), 318, 344, 4); bang(s, 556, 196, 58); s.glow(556, 196, 130, 120, 'fff8d0', .4); return done(f32(s))


def cherry_up_here():
    """The jar is still empty."""
    s = galley_(.7, 5); dim(s, .86); pic(s, tiny_(0), 524, 312, 3); pic(s, emil_('stand', 0), 120, 316, 4, True); table_edge(s, 304); emptyjar(s, 330, 344, 106, 128); cake_(s, 212, 342, 1.1, one=True); return done(f32(s))


def cherry_rest_of_the_cake():
    """He points at his forehead, and then he eats what is left of the cake."""
    s = galley_(.7, 6); dim(s, .8); s.glow(300, 200, 230, 190, 'ffe8b0', .4); f32(s); pic(s, emil.draw(EF['stand'][0] | dict(handN=(1, 26, 11), eyes='shut'))[:1] + (emil.OX, emil.H - emil.OY), 300, 372, 6); table_edge(s, 312); cake_(s, 430, 352, 1.7, one=True); return done(f32(s))


def cherry_logbook():
    """One seat was free."""
    s = paper_(Stage()); s.a = s.a * .95; f32(s); [write(s, t, 84, 104 + 54 * i, 11, '3c4c8c', 570 + i, k=2.2) for i, t in enumerate(('Case 1, seen from the back.', 'One seat was free.'))]; folding(s, 440, 330, 1.5, 0, True); folding(s, 530, 330, 1.5, 0, True); return end_page(f32(s))


def cherry_wobble():
    """Evening, and everybody has gone. He pushes a small folded card under the leg of the table."""
    s = lawn(); s.a[:] = s.a * np.array([.66, .52, .72]); X, Y = XY(); s.glow(520, 120, 300, 200, 'ffb070', .42); f32(s); set_table(s, 220, 330, 200, 104, True, True); rect(s, 291, 324, 311, 332, '1c2434'); rect(s, 293, 326, 309, 330, 'fffaf0'); pic(s, man_('kneels'), 404, 346, 3, True); return low(f32(s))


ORDER = 'never_able_to_fill:nie-voll there_was_cake:es-gab-kuchen a_second_chair:ein-zweiter-stuhl every_wall:jede-wand the_other_end:das-andere-ende this_ones_free:der-hier-ist-frei no_name:ohne-namen more_of_the_same:noch-mehr-davon benches_for_the_cake:baenke-fuer-den-kuchen everybody_sits_down:alle-setzen-sich the_one_with_the_ears:der-mit-den-ohren the_chair_in_his_hand:der-stuhl-in-der-hand do_you_want_it:willst-du-es opened_my_drawer:meine-schublade everybody_cheers:alle-jubeln he_isnt_sitting_down:er-setzt-sich-nicht is_this_seat_taken:ist-hier-frei cake_together:kuchen-zu-zweit the_worst_minute:die-schlimmste-minute which_of_you_starts:wer-faengt-an they_look_at_their_fists:die-faeuste you_both_did:ihr-beide take_turns:abwechselnd the_spark_stays:der-funke-bleibt both_move:beide-zugleich up_here:hier-oben rest_of_the_cake:der-rest-kuchen logbook:das-logbuch wobble:es-wackelt'
SCENES = {f'cherry_{a}': b for a, b in (q.split(':') for q in ORDER.split())}
NAMES = {n: n for n in SCENES}


if __name__ == '__main__':
    import sys
    for n in sys.argv[1:] or SCENES: globals()[n]().save(NAMES[n])
