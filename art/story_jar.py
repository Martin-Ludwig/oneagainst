"""The stills of the fifty-fourth act: behind the little door every minute is kept in a jar, and all of them go back. One of them was theirs.

The most important picture is jar_he_swaps_the_bowls: he takes the bowl with the crack, so that she gets the good one."""
from story_shoes import *
from story_rusk import _there_
import auntieonce, fenna, jamjar, nearly, partner, puddle, rushhour, scene_jar as JA, story_dusk as DU

for k_, v_ in JA.low.SEA.items(): story_evenfield.MATS.setdefault(k_, v_)


def in_(p, b=0): JA.low.SCRIPT = 'scene_jar.py'; s = _there_(p, ''); return soft(s, b) if b else s
def fen(an='idle', i=0, **kw): return foe(fenna, an, i, **kw)
def tiny_(i=0, **kw): return foe(nearly, 'idle', i, bare=1., **kw)


def glass_(s, x, foot, w, h, kind='', lid='c06898', k=1., inside=None, label=True, shut=True):
    """A jar as large as one likes. inside: a picture (rows, columns, 3) that is seen in it."""
    X, Y = XY(); r = lambda g: (np.abs(X - x) < w / 2 + g - .14 * w * clip((foot - h * .84 - Y) / (h * .12)) ** 2) & (Y > foot - h * .96 - g) & (Y < foot + g); s.a[r(4)] = hx('1c2434'); m = r(0); v = clip((foot - Y) / h)
    s.a[m] = ramp(v, [(0, '7cb4c0'), (.5, 'b4dcdc'), (1, 'd8f0ec')])[m] * k; q = (np.hypot((X - x) / (w * .41), (Y - foot + h * .46) / (h * .37)) < 1) & m
    if inside is not None: ih, iw = inside.shape[:2]; z = max(w * .84 / iw, h * .76 / ih); yi = ((Y - foot + h * .46) / z + ih / 2).astype(int).clip(0, ih - 1); xi = ((X - x) / z + iw / 2).astype(int).clip(0, iw - 1); s.a[q] = inside[yi, xi][q]
    elif kind:
        g = 4; W_, H_ = JA.W, JA.H; im = np.zeros((H_, W_, 3)); JA.jar(im, 200, 200, 120, 120 * h / w, kind, label=False); z = w / 120; yi = (200 + (Y - foot) / z).astype(int).clip(0, H_ - 1); xi = (200 + (X - x) / z).astype(int).clip(0, W_ - 1); s.a[q] = im[yi, xi][q] * k
    s.a[(np.abs(X - x + w * .39) < w * .025) & (Y > foot - h * .78) & (Y < foot - h * .2)] = hx('ffffff')
    if shut: c = hx(lid); rect(s, x - w * .43 - 4, foot - h * 1.08 - 4, x + w * .43 + 4, foot - h * .92, '1c2434'); e = (np.abs(X - x) < w * .43) & (Y > foot - h * 1.08) & (Y < foot - h * .94); s.a[e] = c * k; s.a[e & (Y < foot - h * 1.045)] = np.clip(c * 1.35, 0, 1) * k
    if label: rect(s, x - w * .27, foot - h * .22, x + w * .27, foot - h * .05, '8c6848'); rect(s, x - w * .27 + 2, foot - h * .22 + 2, x + w * .27 - 2, foot - h * .05 - 2, 'fff4d8')
    return f32(s)


def ferry(b=0, lamp=1.):
    """The deck of the ferry in the evening, with a long table."""
    s = Stage(); X, Y = XY(); n = noise(480, 640, 90, 3, 54) - .5; s.a[:] = ramp(clip(Y / 210 + .12 * n), [(0, '3c3c74'), (.5, '9c6c94'), (.85, 'f0a884'), (1, 'fcd4a0')]); f32(s)
    m = Y > 196; s.a[m] = ramp(clip((Y - 196) / 90), [(0, 'e8a88c'), (.3, '7c7ca4'), (1, '3c4c84')])[m]; w = (np.sin(Y * .5 + 6 * n) > .75) & m; s.a[w] = hx('fcd8b0'); q = (Y > 178 - 14 * np.abs(np.sin(X / 90 + 1))) & (Y < 198); s.a[q] = hx('54507c')
    f32(s); soft(s, 3)
    for y in (214, 236): rect(s, 0, y, 640, y + 9, '1c2434'); rect(s, 0, y + 2, 640, y + 7, 'c89868')
    for x in range(28, 640, 98): rect(s, x - 7, 200, x + 7, 264, '1c2434'); rect(s, x - 5, 202, x + 5, 264, 'e0b480')
    m = Y > 258; u = (X - 320) / (30 + (Y - 240) * .62); s.a[m] = ramp(clip(.4 + .16 * np.sin(np.floor(u) * 2.4) + .5 * n), [(0, '744c3c'), (.5, 'a87854'), (1, 'd8a878')])[m]; s.a[m & (np.abs(u % 1 - .5) > .47)] = hx('5c3c34'); rect(s, 0, 256, 640, 260, '3c2834')
    rect(s, 560, 0, 584, 262, '1c2434'); rect(s, 563, 0, 581, 262, 'b8845c'); rect(s, 563, 0, 568, 262, 'e0b080'); u = clip((X - 0) / 572); y = 40 + 40 * np.sin(u * np.pi); s.a[(np.abs(Y - y) < 1.4) & (X < 562)] = hx('2c2844')
    for i in range(6): x = 50 + 96 * i; y = 40 + 40 * np.sin(x / 572 * np.pi); ell_(s, x, y + 12, 11, 14, '2c2844'); ell_(s, x, y + 12, 8.6, 11.6, ('fcd070', 'f8a868', '8cd4c4')[i % 3]); f32(s); s.glow(x, y + 12, 64, 60, 'ffd890', .32 * lamp); f32(s)
    return soft(s, b) if b else s


def table_(s, y=292, x0=120, x1=520):
    rect(s, x0 - 3, y - 3, x1 + 3, y + 17, '1c2434'); rect(s, x0, y, x1, y + 14, 'c08c5c'); rect(s, x0, y, x1, y + 5, 'ecc48c'); [rect(s, x - 7, y + 17, x + 7, y + 62, '1c2434') or rect(s, x - 4, y + 17, x + 4, y + 60, '8c5c40') for x in (x0 + 24, x1 - 24)]; return f32(s)


def guests(s):
    pic(s, tn('rest', 1), 62, 346, 3); pic(s, rn('rest', 1), 172, 344, 3); return s


def jar_the_captain_sneezed():
    """Supper on the ferry, and everybody listens to her."""
    s = ferry(); guests(s); table_(s, 296, 236, 420); [bowl(s, x, 300, .8, c) for x, c in ((280, 'c88c44'), (376, '6c94b8'))]; pic(s, fen('talk', 0), 500, 346, 3); return done(f32(s))


def jar_she_puts_the_spoon_down():
    """She laughs and puts the spoon down."""
    s = ferry(3); dim(s, .9); pic(s, fen('glad', 0), 340, 336, 4); table_(s, 306, 60, 580); bowl(s, 180, 316, 1.4, 'c88c44'); steam(s, 180, 270, 3, 5); spoon_(s, 470, 306, 60, .6); return done(f32(s))


def jar_end_of_a_story():
    """He counts them on his fingers."""
    s = ferry(3); dim(s, .9); pic(s, rn('rest', 1), 176, 348, 4); pic(s, tn('rest', 1), 462, 350, 4, True); X, Y = XY()
    for i, t in enumerate((JA, JA, JA)): glass_(s, 268 + 52 * i, 140 + 6 * (i % 2), 38, 46, ('rain', 'dance', 'boat')[i], ('c06898', '5c9c94', 'd09848')[i])
    for i in range(3): s.a[np.hypot(X - 268 - 52 * i, Y - 164 - 6 * (i % 2)) < 3.4] = hx('fff0c8')
    return done(f32(s))


def door_ajar(s, x, y, k=1.):
    """The little door on the wheel of the mill, open by a hand's breadth."""
    rect(s, x - 64 * k, y - 170 * k, x + 64 * k, y, '1c1420'); rect(s, x - 58 * k, y - 164 * k, x + 58 * k, y - 5, 'b07c50'); rect(s, x - 46 * k, y - 152 * k, x + 46 * k, y - 5, '1c1420'); X, Y = XY(); m = (np.abs(X - x) < 42 * k) & (Y > y - 148 * k) & (Y < y - 6); s.a[m] = ramp(clip((y - Y) / (150 * k)), [(0, 'f0b070'), (.6, 'fce0a0'), (1, 'fff4c8')])[m]; f32(s)
    for i, yy in enumerate((y - 20 * k, y - 66 * k, y - 110 * k)): rect(s, x - 42 * k, yy, x + 42 * k, yy + 5 * k, '7c5038'); [glass_(s, x + d * k, yy, 18 * k, 28 * k, ('cake', 'ship', 'rain', 'dance', 'snow', 'boat')[(i * 2 + j) % 6], ('c06898', '5c9c94', 'd09848')[(i + j) % 3], label=False) for j, d in enumerate((-30, -7, 16))]
    d = (X - x - 14 * k) / (54 * k); q = (d > 0) & (d < 1) & (Y > y - 150 * k + 13 * k * d) & (Y < y - 4 + 9 * k * d); s.a[(d > -.05) & (d < 1.06) & (Y > y - 154 * k + 13 * k * d) & (Y < y + 9 * k * d)] = hx('1c1420'); s.a[q] = hx('3c7464'); s.a[q & (np.abs(d - .5) < .3) & (np.abs(Y - y + 110 * k - 12 * k * d) < 26 * k)] = hx('2c5c50'); s.a[q & (np.abs(d - .5) < .3) & (np.abs(Y - y + 46 * k - 10 * k * d) < 26 * k)] = hx('2c5c50'); ell_(s, x + 24 * k, y - 78 * k, 5 * k, 5 * k, 'f0c050'); f32(s); s.glow(x, y - 80 * k, 150 * k, 150 * k, 'ffe4a8', .42); return f32(s)


def jar_look_inside():
    """The little door stands open by a crack, and there is much more behind it than there should be."""
    s = at_('millworks', b=3); dim(s, .7); cog_(s, 320, 170, 190, 16); door_ajar(s, 314, 286, 1.35); return done(f32(s))


def jar_a_label_on_every_one():
    """Shelves up to the roof."""
    return done(f32(pair(in_('cuckoohouse'), 74)))


def jar_without_sound():
    """In the middle of the room there is something that looks like a night."""
    s = in_('notneeded', 0); pic(s, rn('rest', 1), 96, 348, 3); pic(s, tn('rest', 1), 206, 350, 3); return done(f32(s))


def jar_only_eleven_more():
    """Half a midnight made of moments that belong to others."""
    s = in_('notneeded'); pic(s, bird('talk', 0), 490, 344, 3); return done(f32(pair(s, 60)))


def shelf_(s, y=214, seed=1, x0=0, x1=640, w=46):
    rect(s, x0, y, x1, y + 14, '1c1420'); rect(s, x0, y + 2, x1, y + 11, 'a87848'); rect(s, x0, y + 2, x1, y + 5, 'dcac74')
    for i, x in enumerate(range(x0 + 34, x1 - 20, w + 14)): glass_(s, x, y, w, 58 + 5 * (i * 7 % 3), ('cake', 'dance', 'rain', 'ship', 'snow', 'boat')[(i + seed) % 6], ('c06898', '5c9c94', 'd09848', '7c74b4')[(i * 3 + seed) % 4])
    return s


def jar_never_asked_any():
    """He sits in front of the shelf and reads one label after the other."""
    s = in_('notneeded', 6); dim(s, .8); shelf_(s, 120, 1); shelf_(s, 226, 4); pic(s, bird('sorry', 0), 330, 346, 3); return done(f32(s))


def jar_take_it():
    """He holds out the first jar."""
    s = in_('notneeded', 5); dim(s, .84); pic(s, tn('rest', 1), 140, 350, 4); pic(s, bird('points', 1), 500, 344, 4); s.glow(334, 232, 120, 110, 'fff0c0', .45); f32(s); glass_(s, 334, 268, 62, 76, 'boat', '5c9c94'); return done(f32(s))


def jar_take_it_anyway():
    """He knows what will fall over."""
    s = in_('notneeded', 2); pic(s, tn('rest', 1), 116, 350, 3); pic(s, bird('glad', 0), 470, 344, 4); glass_(s, 178, 262, 40, 50, 'boat', '5c9c94'); return done(f32(s))


def swarm(s, P, n=120, seed=2, r0=3, r1=11, spread=60):
    """Hundreds of minutes that all go the same way. P: where they come along."""
    X, Y = XY(); r = np.random.default_rng(seed); P = np.array(P, float); L = np.linspace(0, len(P) - 1.001, n)
    for i, t in enumerate(L): a = int(t); x, y = P[a] + (P[a + 1] - P[a]) * (t - a); q = t / (len(P) - 1); x += r.normal() * spread * (1 - .6 * q); y += r.normal() * spread * .5 * (1 - .6 * q); z = r0 + (r1 - r0) * (1 - q) * r.uniform(.6, 1.); ell_(s, x, y, z + 2, z + 2, '6c4c5c'); ell_(s, x, y, z, z, ('fce08c', 'f8b8a0', 'b0e0e8', 'e0c0f0', 'fff4d0')[int(r.integers(5))]); ell_(s, x - z * .3, y - z * .3, z * .32, z * .32, 'ffffff')
    return f32(s)


def jar_midnight_falls_over():
    """The half midnight falls over, and hundreds of minutes run to the tower."""
    s = in_('notneeded', 4); dim(s, .8); X, Y = XY(); s.glow(320, 200, 330, 200, 'ffe8b0', .42); f32(s); swarm(s, [(620, 60), (470, 150), (300, 200), (90, 250), (-30, 300)], 110, 2, 4, 13, 56); r = np.random.default_rng(8)
    for i in range(7):
        x, y, a = 400 + 40 * (i % 4) - 20 * (i // 4), 318 - 58 * (i // 4) - 14 * (i % 3), r.uniform(-60, 60); im = Stage(); im.a[:] = 1.; glass_(im, 60, 104, 60, 76, ('cake', 'dance', 'rain', 'ship', 'snow', 'boat', 'cake')[i], ('c06898', '5c9c94', 'd09848', '7c74b4')[i % 4]); A = np.uint8(np.clip(im.a[:120, :120, :3], 0, 1) * 255); al = np.uint8(~(A == 255).all(-1)) * 255; al[20:104, 34:88] = 255; q = np.array(Image.fromarray(np.dstack([A, al])).rotate(a, Image.NEAREST)); pic(s, (q, 60, 100), x, y, 1)
    return done(f32(s))


def jar_right_at_the_bottom():
    """They all run to the large clock. That is where minutes go when they do not know who they belong to."""
    s = in_('towerdoor', 2); dim(s, .9); swarm(s, [(-20, 330), (120, 296), (240, 250), (322, 190)], 90, 5, 3, 10, 34); pic(s, bird('sorry', 0), 520, 344, 3); return done(f32(s))


def jar_they_all_want_to_go_home():
    """All the hands turn, and behind the door it is much too full."""
    s = in_('towerdoor'); X, Y = XY(); s.glow(320, 200, 160, 160, 'fff0c0', .3); f32(s); swarm(s, [(320, 160), (326, 240), (318, 300)], 26, 9, 6, 9, 26); pic(s, bird('points', 0), 540, 344, 2); return done(f32(pair(s, 30, k=2)))


def jar_me_first():
    """The heap gets up."""
    s = in_('towerdoor', 1); pic(s, foe(rushhour, 'shouts', 0), 446, 352, 2); return done(f32(pair(s, 34)))


def jar_one_after_the_other():
    """It has no idea what that is supposed to mean."""
    s = in_('towerdoor', 1); pic(s, foe(rushhour, 'idle', 0), 446, 352, 2); return done(f32(pair(s, 34)))


def cap_(s, x, y, k=1.):
    """A knitted cap. It belongs to him."""
    X, Y = XY(); m = lambda g: (np.hypot((X - x) / (62 * k + g), (Y - y) / (46 * k + g)) < 1) & (Y < y + g); s.a[m(4)] = hx('1c2434'); q = m(0); s.a[q] = ramp(clip(.7 - (X - x) / (160 * k) - (Y - y + 20) / (120 * k)), [(0, '8c5c14'), (.5, 'd8a034'), (1, 'fce080')])[q]; s.a[q & ((X - x + 200) % (13 * k) < 2.4)] *= .82; rect(s, x - 66 * k, y - 8 * k, x + 66 * k, y + 13 * k, '1c2434'); rect(s, x - 63 * k, y - 5 * k, x + 63 * k, y + 10 * k, '3ca49c'); ell_(s, x, y - 48 * k, 14 * k, 13 * k, '1c2434'); ell_(s, x, y - 48 * k, 11 * k, 10 * k, 'fff4d8'); return f32(s)


def shield_(s, x, y, k=1.):
    """Her shield, on top of him like a lid."""
    X, Y = XY(); [ell_(s, x, y, (92 - a) * k, (25 - a * .5) * k, c) for a, c in ((-4, '1c2434'), (0, '5c7c9c'), (9, '8cb0cc'), (22, 'c4dcec'))]; ell_(s, x, y - 7 * k, 17 * k, 9 * k, '1c2434'); ell_(s, x, y - 8 * k, 14 * k, 7 * k, '5ce0d0'); return f32(s)


def jar_on_the_stairs():
    """They sit on the stairs of the tower. His cap is on her head, and her shield is on his."""
    s = in_('towerdoor', 7); dim(s, .8); X, Y = XY()
    for i in range(5): y = 196 + 34 * i; rect(s, 0, y, 640, y + 34, '1c1a38'); rect(s, 0, y + 2, 640, y + 31, ('8478ac', '74689c', '64588c', '544a7c', '463c6c')[i]); rect(s, 0, y + 2, 640, y + 8, 'b0a4d0')
    f32(s); pic(s, rn('sit', 0), 214, 318, 4); pic(s, tn('sit', 0), 434, 322, 4, True); cap_(s, 212, 118, .8); shield_(s, 438, 88, .9); return done(f32(s))


def jar_a_good_little_door():
    """He takes off his own little door and wedges it under the door of the tower."""
    s = in_('towerdoor', 6); dim(s, .8); X, Y = XY(); rect(s, 150, 0, 500, 326, '1c1420'); rect(s, 156, 0, 494, 320, '8c5c3c'); [rect(s, x, 0, x + 4, 320, '54342c') for x in (238, 324, 410)]; [rect(s, 156, y, 494, y + 18, 'b8a0c8') or rect(s, 156, y, 494, y + 5, 'e8d8f0') for y in (60, 236)]; ell_(s, 196, 160, 13, 13, '1c1420'); ell_(s, 196, 160, 9, 9, 'f0c050'); rect(s, 0, 324, 640, 332, '1c1a38'); f32(s)
    q = (Y > 330 - 40 * clip((X - 250) / 170)) & (X > 250) & (X < 424) & (Y < 334); s.a[(Y > 325 - 42 * clip((X - 246) / 170)) & (X > 244) & (X < 430) & (Y < 338)] = hx('1c1420'); s.a[q] = hx('3c7464'); s.a[q & (Y < 336 - 40 * clip((X - 250) / 170)) ] = hx('68b094'); ell_(s, 392, 316, 5, 5, 'f0c050'); s.glow(320, 330, 220, 40, 'ffe8b0', .4); f32(s); pic(s, tiny_(0), 520, 338, 3); return done(f32(s))


def jar_very_small():
    """For the first time one sees him without his door. He is very small."""
    s = in_('towerdoor', 6); dim(s, .74); s.glow(330, 280, 190, 110, 'fff0c8', .5); f32(s); pic(s, tiny_(1), 330, 336, 2); pic(s, (np.asarray(tn('rest', 1)[0]), *tn('rest', 1)[1:]), 96, 348, 4); return done(f32(s))


def jar_a_hat_on_a_duck():
    """She has opened her jar, and everybody leans forward."""
    s = ferry(); guests(s); table_(s, 296, 226, 440); s.glow(330, 210, 170, 130, 'fff0c0', .4); f32(s); glass_(s, 330, 294, 60, 74, 'boat', '5c9c94', shut=False); pic(s, fen('glad', 0), 514, 346, 3); X, Y = XY()
    ell_(s, 330, 176, 25, 15, '1c2434'); ell_(s, 330, 176, 22, 12, 'fcd468'); ell_(s, 312, 158, 13, 13, '1c2434'); ell_(s, 312, 158, 10.4, 10.4, 'fcd468'); ell_(s, 298, 161, 8, 4, 'e88830'); ell_(s, 309, 155, 2, 2.4, '1c2434'); rect(s, 294, 143, 330, 149, '1c2434'); rect(s, 301, 126, 324, 146, '1c2434'); rect(s, 303, 128, 322, 143, '34447c'); rect(s, 303, 138, 322, 142, 'f0c050'); return done(f32(s))


def jar_better_with_the_end():
    """High up on the mast somebody listens."""
    s = Stage(); X, Y = XY(); n = noise(480, 640, 90, 3, 55) - .5; s.a[:] = ramp(clip(Y / 340 + .1 * n), [(0, '242858'), (.6, '6c5c94'), (1, 'e09c8c')]); r = np.random.default_rng(3); f32(s)
    for _ in range(50): x, y = r.integers(0, 640), r.integers(0, 230); rect(s, x, y, x + 2, y + 2, 'fff4d8')
    rect(s, 306, 150, 338, 480, '1c2434'); rect(s, 310, 150, 334, 480, 'b8845c'); rect(s, 310, 150, 317, 480, 'e0b080'); rect(s, 176, 262, 468, 278, '1c2434'); rect(s, 179, 265, 465, 275, 'c89868'); ell_(s, 322, 270, 26, 13, '1c2434'); ell_(s, 322, 270, 22, 9, 'e8d4ac'); s.glow(320, 400, 420, 150, 'ffd890', .42); f32(s); pic(s, tiny_(2), 330, 264, 3); return done(f32(s))


def jar_both_got_your_name():
    """He stands at the hatch, a jar under each wing."""
    s = galley_(.6, 3); X, Y = XY(); rect(s, 424, 74, 600, 336, '1c1c30'); rect(s, 430, 80, 594, 336, '5c6884'); m = (X > 440) & (X < 584) & (Y > 90) & (Y < 334); s.a[m] = ramp(clip((Y - 90) / 240), [(0, '1c2050'), (1, '6c5c94')])[m]; [ell_(s, x, y, 1.6, 1.6, 'fff4d8') for x, y in ((460, 110), (500, 140), (552, 118), (570, 170), (470, 190))]; f32(s); pic(s, tiny_(0), 516, 334, 3)
    glass_(s, 470, 296, 44, 54, 'cake', 'd09848'); glass_(s, 566, 296, 44, 54, 'ship', '7c74b4'); return done(f32(pair(s, 78)))


def jar_first_breakfast():
    """She holds the jar in her hands for a long time."""
    s = galley_(.6, 6); dim(s, .8); s.glow(368, 220, 190, 170, 'ffecb8', .5); f32(s); pic(s, rn('rest', 1, nod=8), 216, 390, 5); back = clip(old_kitchen().a[70:350, 190:600, :3]); glass_(s, 392, 322, 124, 150, inside=back, lid='d09848'); X, Y = XY()
    for d in (-1, 1): [s.a.__setitem__(seg(X, Y, (392 + d * 74, 268 + 15 * i), (392 + d * 44, 276 + 13 * i)) < r, hx(c)) for i in range(3) for r, c in ((9, '1c2434'), (6.4, 'f0c8a0' if d > 0 else 'a8b8c8'))]
    return done(f32(s))


def old_kitchen(swap=False, spoon=False):
    """The galley of the first evening on board: two bowls, and one of them has a crack."""
    from story_home import board, bowl_, steam as steam_
    s = DU.kitchen()
    def things(c): bowl_(c, -13, crack=True); bowl_(c, 14)
    if swap: pic(s, DU.riva('away'), 512, 336, 3)
    board(s, things if not swap else (lambda c: None)); f32(s); return s


def jar_he_swaps_the_bowls():
    """Seen through the window: she turns round for the salt, and he swaps the bowls."""
    k = old_kitchen(True); pic(k, (hero.draw_dusk(of(HF, 'rest', 1, hero.stills()) | dict(nod=8))[0], hero.OX, hero.H - hero.OY), 196, 338, 3); X, Y = XY(); bowl(k, 300, 292, 1.); crack_(k, 316, 292, 1.); bowl(k, 398, 292, 1., 'c88c44'); f32(k)
    for a, d in ((1, 246), (-1, 268)): m = (np.abs(np.hypot((X - 349) / 50, (Y - 262) / 22) - 1) < .10) & ((Y < 256) if a > 0 else (Y < 0)); k.a[m] = hx('fff0c0')
    k.a[(np.abs(X - 398) < 9) & (np.abs(Y - 262) < 9) & (Y - 262 < 9 - 2 * np.abs(X - 398))] = hx('fff0c0'); f32(k)
    s = Stage(); n = noise(480, 640, 60, 3, 5) - .5; s.a[:] = ramp(clip(.3 + .3 * n + (X - Y) / 2600), [(0, '10142c'), (1, '30406c')]); [rect(s, 0, y, 640, y + 2, '10142c') for y in range(40, 480, 70)]; [ell_(s, x, y, 3, 3, '5c6c94') for x in range(20, 640, 60) for y in range(52, 480, 70)]; f32(s)
    rect(s, 74, 26, 586, 344, '1c1c30'); rect(s, 80, 32, 580, 338, 'c89858'); rect(s, 80, 32, 580, 38, 'f4d49c'); rect(s, 96, 48, 564, 322, '1c1c30'); a = np.clip(k.a[62:326, 104:560, :3], 0, 1); s.a[54:318, 102:558, :3] = a; rect(s, 326, 54, 333, 318, 'c89858'); rect(s, 60, 338, 600, 352, '1c1c30'); rect(s, 64, 341, 596, 349, 'e0b47c'); f32(s); s.glow(330, 190, 330, 210, 'ffd898', .22); return done(f32(s))


def jar_the_shiny_spoon():
    """The same moment, closer. In a shiny spoon on the wall one sees that she has noticed, and that she smiles."""
    k = old_kitchen(True); s = soft(k, 7); dim(s, .7); f32(s); X, Y = XY(); x, y = 330, 196
    rect(s, 0, 26, 640, 38, '1c1c30'); rect(s, 0, 28, 640, 35, 'f0c050'); rect(s, x - 13, 0, x + 13, 90, '1c1c30'); rect(s, x - 9, 0, x + 9, 90, 'c4d0e0'); rect(s, x - 9, 0, x - 4, 90, 'f8fcff'); q = lambda g: np.hypot((X - x) / (116 + g), (Y - y) / (132 + g)) < 1; s.a[q(5)] = hx('1c1c30'); s.a[q(0)] = hx('dce8f4'); m = q(-12); s.a[m] = ramp(clip((Y - 70) / 250), [(0, 'f4e4d0'), (.5, 'd8b8a8'), (1, '8c7c94')])[m]; keep = s.a.copy(); f32(s)
    im = np.asarray(partner.draw(PF['rest'][1] | dict(eyes='glad', mouth=.0))[0]); pic(s, (im, partner.OX, partner.H - partner.OY), x - 2, 500, 6); s.a[~m] = keep[~m]; e = m & (np.abs(np.hypot((X - x) / 104, (Y - y) / 120) - .86) < .05) & (X < x - 34) & (Y < y); s.a[e] = hx('ffffff'); f32(s); s.glow(x, y, 220, 200, 'fff0d8', .22); return done(f32(s))


def jar_the_one_with_the_crack():
    """Today, at the table."""
    s = dinner(); potlid(s, 222, 350, 1.3); bowl(s, 416, 350, 1.7, 'c88c44'); glass_(s, 320, 344, 44, 54, 'cake', 'd09848', shut=False); return done(f32(s))


def jar_should_have_told_you():
    """The pot lid stands between them."""
    s = galley_(.7, 6); dim(s, .86); s.glow(320, 200, 280, 190, 'ffd8a0', .32); f32(s); pic(s, tn('rest', 1), 120, 380, 5); pic(s, rn('rest', 1), 520, 378, 5, True); table_edge(s, 300); potlid(s, 320, 352, 1.8); steam(s, 320, 290, 3, 5); return done(f32(s))


def jar_red_dot_to_his_thumb():
    """She turns it for him, although there is no crack to feel any more. The red dot lies where his thumb is."""
    s = galley_(.6, 6); dim(s, .76); s.glow(320, 200, 300, 200, 'ffd8a0', .42); f32(s); table_edge(s, 262); dotted(s, 320, 334, 4.6); steam(s, 320, 200, 4, 7); X, Y = XY()
    for r, c in ((34, '1c2434'), (30, '8c5838')): s.a[seg(X, Y, (40, 330), (196, 286)) < r] = hx(c)
    for i in range(3): [s.a.__setitem__(seg(X, Y, (176, 276 + 17 * i), (236 + 3 * i, 288 + 13 * i)) < r, hx(c)) for r, c in ((12, '3c2018'), (9, 'a46c44'))]
    [s.a.__setitem__(seg(X, Y, (186, 256), (262, 262)) < r, hx(c)) for r, c in ((12.6, '3c2018'), (9.6, 'b07850'))]; [s.a.__setitem__(seg(X, Y, (640, 336), (470, 292)) < r, hx(c)) for r, c in ((32, '141c30'), (28, 'a8b8c8'))]
    for i in range(3): [s.a.__setitem__(seg(X, Y, (478, 276 + 17 * i), (424 - 3 * i, 286 + 13 * i)) < r, hx(c)) for r, c in ((12, '141c30'), (9, 'c8d8e4'))]
    return done(f32(s))


def jar_by_myself():
    """She takes the second jar to her cabin."""
    s = galley_(.4, 3); dim(s, .84); X, Y = XY(); rect(s, 420, 40, 600, 340, '1c1c30'); rect(s, 427, 47, 593, 340, 'fce0a8'); rect(s, 427, 47, 593, 54, 'fff4d0'); f32(s); s.glow(510, 200, 200, 190, 'ffe0a0', .34); f32(s); pic(s, tn('rest', 1), 110, 350, 4); pic(s, rn('rest', 1), 400, 348, 4, True); glass_(s, 330, 262, 44, 54, 'ship', '7c74b4'); return done(f32(s))


def jar_logbook():
    """One minute back."""
    s = paper_(Stage()); s.a = s.a * .95; f32(s); [write(s, t, 84, 104 + 54 * i, 13, '3c4c8c', 580 + i, k=2.4) for i, t in enumerate(('One minute back.', 'It was ours.'))]; bowl(s, 420, 312, 1.3); crack_(s, 442, 312, 1.3); bowl(s, 530, 312, 1.3, 'c88c44'); return end_page(f32(s))


def jar_which_cake():
    """Night in the mill. A note sticks to her glass, and it is her own writing."""
    s = at_('millworks', b=3); dim(s, .7); s.glow(330, 200, 220, 210, 'c8f0ff', .4); f32(s); pic(s, lady('talk', 0), 370, 344, 3); X, Y = XY(); q = lambda g: (np.abs((X - 170) + (Y - 196) * .1) < 84 + g) & (np.abs((Y - 196) - (X - 170) * .1) < 62 + g); s.a[q(4)] = hx('1c1420'); s.a[q(0)] = hx('fff4d8'); f32(s); [write(s, t, 100, 160 + 28 * i, 8, '3c4468', 590 + i, k=1.7) for i, t in enumerate(('Please be at', 'the table with', 'the cake.'))]; return low(f32(s))


ORDER = 'the_captain_sneezed:der-kapitaen-nieste she_puts_the_spoon_down:sie-legt-den-loeffel-weg end_of_a_story:das-ende-einer-geschichte look_inside:schau-hinein a_label_on_every_one:ein-schild-an-jedem without_sound:ohne-ton only_eleven_more:nur-noch-elf never_asked_any:nie-gefragt take_it:nimm-es take_it_anyway:nimm-es-trotzdem midnight_falls_over:mitternacht-faellt-um right_at_the_bottom:ganz-unten they_all_want_to_go_home:alle-wollen-heim me_first:ich-zuerst one_after_the_other:einer-nach-dem-anderen on_the_stairs:auf-der-treppe a_good_little_door:ein-gutes-tuerchen very_small:sehr-klein a_hat_on_a_duck:ein-hut-auf-einer-ente better_with_the_end:besser-mit-dem-ende both_got_your_name:dein-name-auf-beiden first_breakfast:das-erste-fruehstueck he_swaps_the_bowls:er-tauscht-die-schuesseln the_shiny_spoon:der-blanke-loeffel the_one_with_the_crack:die-mit-dem-sprung should_have_told_you:haette-es-sagen-sollen red_dot_to_his_thumb:der-rote-punkt by_myself:allein logbook:das-logbuch which_cake:welcher-kuchen'
SCENES = {f'jar_{a}': b for a, b in (q.split(':') for q in ORDER.split())}
NAMES = {n: n for n in SCENES}


if __name__ == '__main__':
    import sys
    for n in sys.argv[1:] or SCENES: globals()[n]().save(NAMES[n])
