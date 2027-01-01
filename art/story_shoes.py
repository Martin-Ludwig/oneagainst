"""The stills of the fifty-third act: under the long table of the feast. There one sees what the hands do while people talk above.

The most important picture is shoes_all_the_way_back: Emil sits down properly, for the first time."""
from story_plank import *
from story_rusk import _there_
from story_depot import sewn
from PIL import Image
import droppedfork, hourcandle, keeper, scene_shoes as SH

for k_, v_ in SH.low.SEA.items(): story_evenfield.MATS.setdefault(k_, v_)


def under(b=0): SH.low.SCRIPT = 'scene_shoes.py'; s = _there_('underneath', ''); return soft(s, b) if b else s


def hem(s, y=78, tone=1.):
    """The tablecloth above, with light behind it and a hem of lace."""
    X, Y = XY(); h = y + 7 * np.sin(X / 52) + 4 * np.sin(X / 21 + 2); m = Y < h; s.a[m] = (ramp(clip(1 - Y / (1.5 * y) + .14 * np.sin(X / 33)), [(0, 'd87c48'), (.4, 'f0a860'), (.8, 'fcd48c'), (1, 'ffecb8')]) * tone)[m]
    a = (X % 30 - 15) / 15; l = (Y >= h - 3) & (Y < h + 15 * np.sqrt(clip(1 - a * a))); s.a[(Y >= h) & (Y < h + 15 * np.sqrt(clip(1 - a * a)) + 3)] = hx('3c1c1c'); s.a[l] = hx('fff4d8') * tone; s.a[l & (np.hypot(X % 30 - 15, Y - h - 6) < 3.4)] = hx('a05c44'); s.a[(Y > h - 9) & (Y < h - 4)] = hx('fff8e4') * tone; return f32(s)


def dusk(b=5): s = under(b); dim(s, .8); return hem(s)


def leg_(s, x, y0, y1, w, c, e='1c1420'): X, Y = XY(); q = (np.abs(X - x) < w) & (Y > y0) & (Y < y1); s.a[(np.abs(X - x) < w + 3) & (Y > y0 - 3) & (Y < y1 + 3)] = hx(e); s.a[q] = (hx(c) * np.clip(1.12 - ((X - x) / w + .3) * .28, .7, 1.25)[..., None])[q]; return s


def boot(s, x, y, k, c, d=1, trim=None):
    X, Y = XY(); u, v = (X - x) * d / k, (Y - y) / k; f = lambda g: ((np.hypot((u - 7) / (14 + g), (v + 5) / (6 + g)) < 1) | (np.abs(u + 3) < 8 + g) & (v > -20 - g)) & (v < g); s.a[f(3 / k)] = hx('1c1420'); s.a[f(0)] = hx(c); s.a[f(0) & (v > -2)] = hx('2c1c24'); s.a[np.hypot((u - 10) / 6, (v + 7.4) / 1.6) < 1] = np.clip(hx(c) * 1.4, 0, 1)
    if trim: s.a[f(0) & (v < -15)] = hx(trim)
    return s


def turned(fig, deg, keep=1.):
    """A figure that leans so far that its head is where the table is."""
    im, ox, oy = fig; F = getattr(im, 'F', 1); ys, xs = np.nonzero(im[..., 3]); im = im[ys.min():ys.max() + 1, xs.min():xs.max() + 1]; im = im[:int(im.shape[0] * keep)]; r = np.array(Image.fromarray(im).rotate(deg, Image.NEAREST, expand=True)); import raster; return raster.painted(r, F), r.shape[1] // (2 * F), r.shape[0] // F


def shoes_those_are_mine():
    """A forest of legs, a sky of tablecloth, and above it somebody laughs."""
    return done(f32(pair(under(), 74)))


def shoes_too_good_a_time():
    """Far behind, something bright rolls under a chair."""
    s = under(); ball_(s, 402, 262, 7); return done(f32(pair(s, 74)))


def shoes_somebodys_bent_down():
    """A fork has been waiting for this."""
    s = under(); pic(s, foe(droppedfork, 'waits', 1), 450, 350, 2); return done(f32(pair(s, 74)))


def mitt(s, P, r, c, e='1c1420'):
    X, Y = XY(); [[s.a.__setitem__(seg(X, Y, p, q) < r + g, hx(t)) for p, q in zip(P, P[1:])] for g, t in ((3, e), (0, c))]; return s


def shoes_what_hands_do():
    """Four things that one only sees from below: a plate, two hands, a list and a chair."""
    s = dusk(6); X, Y = XY(); [rect(s, x - 2, 96, x + 2, 330, '3c2024') for x in (160, 320, 480)]
    # an iron hand hides a plate with cake
    mitt(s, [(40, 96), (34, 190), (62, 236)], 17, '5c6884'); ell_(s, 92, 236, 56, 13, '1c1420'); ell_(s, 92, 234, 53, 10.4, 'f4f0f0'); ell_(s, 92, 233, 36, 6, 'ccd0dc'); m = (Y > 176) & (Y < 230) & (X > 74) & (X < 74 + (Y - 170) * .9 + 4); s.a[(Y > 172) & (Y < 233) & (X > 70) & (X < 74 + (Y - 170) * .9 + 9)] = hx('1c1420'); s.a[m] = hx('8c5434'); s.a[m & (np.abs(Y - 206) < 4)] = hx('fce8c8'); s.a[m & (Y < 188)] = hx('fff4e0'); ell_(s, 84, 178, 7, 7, 'f09c38'); ell_(s, 118, 198, 11, 9, 'a86a48'); mitt(s, [(58, 246), (84, 252)], 9, '7c88a8')
    # a hand in a long glove pinches a blue sleeve, very gently
    mitt(s, [(300, 96), (288, 210), (272, 268)], 19, '4c6ca0'); mitt(s, [(272, 268), (262, 292)], 12, 'e8c8a8'); mitt(s, [(180, 96), (190, 176), (226, 214)], 14, 'f4ecf4'); mitt(s, [(226, 210), (262, 206)], 6, 'f4ecf4'); mitt(s, [(228, 222), (262, 220)], 6, 'dcccdc'); [s.a.__setitem__(seg(X, Y, (270 + 10 * np.cos(a), 188 + 10 * np.sin(a) - 4), (270 + 20 * np.cos(a), 188 + 20 * np.sin(a) - 4)) < 1.8, hx('ffecb0')) for a in (-2.2, -1.5, -.8)]
    # a list on the knee of a bird
    leg_(s, 372, 250, 330, 7, 'e8a040'); leg_(s, 432, 250, 330, 7, 'e8a040'); ell_(s, 402, 236, 66, 27, '1c1420'); ell_(s, 402, 235, 63, 24, '3c4c7c'); ell_(s, 392, 228, 40, 12, '5468a0'); q = lambda g: (np.abs((X - 404) + (Y - 190) * .16) < 37 + g) & (np.abs((Y - 184) - (X - 404) * .16) < 40 + g); s.a[q(3)] = hx('1c1420'); s.a[q(0)] = hx('fff4d8'); f32(s); [write(s, t, 376 - 4 * i, 164 + 24 * i, 8, '3c4468', 531 + i, k=1.6) for i, t in enumerate(('Bread', 'a seat', 'a song'))]; mitt(s, [(470, 150), (448, 176)], 6, '2c3c6c'); mitt(s, [(454, 168), (438, 184)], 2.4, 'f4f0e4')
    # a chair that looks empty from below, but for two small feet
    [leg_(s, x, 200, 330, 7, 'a87850') for x in (520, 604)]; rect(s, 502, 188, 622, 208, '1c1420'); rect(s, 505, 191, 619, 205, 'c89060'); m = (np.abs(X - 540) < 25 + (Y - 170) * .12) & (Y > 172) & (Y < 212); rect(s, 512, 168, 572, 216, '1c1420'); rect(s, 515, 171, 569, 212, 'f4f8ff'); [ell_(s, 515 + 9 * i, 212, 5, 5, 'dce4f4') for i in range(7)]
    for x in (528, 554): leg_(s, x, 215, 232, 4, 'f0c8a8'); ell_(s, x - 5, 240, 13, 9, '1c1420'); ell_(s, x - 5, 239, 10.4, 6.6, 'f8b4a4')
    return done(f32(s))


def his_chair(s, x, y0=96):
    """Two boots that he knows, on the rung of a chair."""
    [leg_(s, x + d, y0, 336, 9, 'a87850') for d in (-86, 86)]; rect(s, x - 98, 178, x + 98, 198, '1c1420'); rect(s, x - 95, 181, x + 95, 195, 'c89060'); return s


def shoes_he_bends_down():
    """The minute lies under a chair, and whoever sits on it is reaching for his fork."""
    s = dusk(5); his_chair(s, 230); [(leg_(s, x, 196, 296, 17, '7c88a4'), boot(s, x + 4, 336, 2.5, '7c4c30', 1, 'b07c50')) for x in (176, 262)]; ball_(s, 222, 318, 10)
    mitt(s, [(400, 92), (436, 190), (446, 254)], 20, '8c5838'); mitt(s, [(396, 92), (424, 160)], 25, 'dce4f0'); mitt(s, [(400, 92), (380, 92)], 14, 'dc2c44')
    for i in range(3): mitt(s, [(446, 262), (438 + 13 * i, 290)], 6, 'a46c44', '3c2018')
    X, Y = XY(); [s.a.__setitem__(seg(X, Y, (460, 318), (574, 324)) < 5 + g, hx(c)) for g, c in ((3, '1c2434'), (0, 'c4ccdc'))]; [s.a.__setitem__(seg(X, Y, (574, 324 + d), (612, 325 + d * 1.5)) < 2.4 + g, hx(c)) for g, c in ((2.4, '1c2434'), (0, 'dce4f0')) for d in (-10, -3.4, 3.4, 10)]; s.a[seg(X, Y, (572, 312), (572, 336)) < 4] = hx('c4ccdc'); return done(f32(s))


def two(s, k=6, dx=0, nod=0.):
    """Himself from the left, and himself from above on the right, head down, as somebody looks who bends on a chair."""
    pic(s, tn('rest', 1, nod=-6), 170 + dx, 520, k); im, ox, oy = turned(sewn(), 163, .60); pic(s, (im, ox, oy), 480 - dx, 350, 5, False); return s


def shoes_eye_to_eye():
    """Both of them look at each other. For two seconds nobody says anything."""
    s = under(7); dim(s, .8); two(s); return done(f32(hem(s, 54)))


def shoes_it_gets_louder():
    """He whispers, and the other one tells him."""
    s = under(7); dim(s, .72); s.glow(330, 180, 280, 200, 'ffd090', .32); f32(s); two(s, 6, 14); return done(f32(hem(s, 44)))


def shoes_from_above():
    """Above them there are the voices of that evening. Below, they both listen."""
    s = under(3); dim(s, .86); s.glow(320, 70, 340, 130, 'ffe0a0', .5); f32(s); pic(s, rn('rest', 1, nod=-16), 226, 348, 4); pic(s, tn('rest', 1, nod=-16), 430, 350, 4, True); X, Y = XY()
    for i in range(3): r = 40 + 26 * i; m = (np.abs(np.hypot((X - 320) / 1.5, Y - 50) - r) < 2.6) & (np.abs(X - 320) < r * .95) & (Y > 66); s.a[m] = s.a[m] * .3 + hx('fff4c8') * .7
    return done(f32(s))


def shoes_too_much_soup():
    """He remembers that."""
    s = under(4); dim(s, .9); pic(s, rn('rest', 1), 170, 348, 4); pic(s, tn('rest', 1), 450, 350, 4, True); return done(f32(s))


def shoes_kneeling_on_my_tail():
    """Today, on the ship. Emil holds the minute in his paw."""
    s = galley_(.8, 3); pic(s, emil_('idle', 0), 470, 344, 3); ball_(s, 408, 262, 9); return done(f32(pair(s, 80)))


def shoes_all_the_way_back():
    """He slides back on his chair until his feet hang in the air. He has always sat on the edge."""
    s = galley_(.8, 6); s.glow(320, 200, 260, 220, 'ffd898', .34); f32(s); X, Y = XY()
    for x in (226, 424): rect(s, x - 11, 34, x + 11, 350, '1c1420'); rect(s, x - 8, 37, x + 8, 347, 'a87850'); ell_(s, x, 34, 13, 13, '1c1420'); ell_(s, x, 34, 10, 10, 'd8a868')
    for y in (62, 118, 174): rect(s, 236, y, 414, y + 34, '1c1420'); rect(s, 237, y + 3, 413, y + 31, 'c08c58'); rect(s, 237, y + 3, 413, y + 9, 'e0b47c')
    a = s.a.copy(); pic(s, emil_('idle', 0), 330, 326, 5); e = Y > 236; b = s.a.copy(); s.a[e] = a[e]
    rect(s, 196, 236, 454, 268, '1c1420'); rect(s, 199, 239, 451, 265, 'd8a868'); rect(s, 199, 239, 451, 246, 'f4d098'); [rect(s, x - 12, 266, x + 12, 350, '1c1420') or rect(s, x - 9, 268, x + 9, 347, 'a87850') for x in (214, 436)]
    q = (np.abs(X - 288) < 34) & (Y > 214) & (Y < 262); rect(s, 252, 218, 330, 256, '8c9cc0'); rect(s, 255, 218, 327, 253, 'f4f8ff'); [ell_(s, 260 + 12 * i, 253, 6.4, 6, 'dce8f8') for i in range(6)]
    for x in (272, 308): leg_(s, x, 260, 278, 5, 'f0c8a8'); ell_(s, x - 6, 288, 16, 11, '1c1420'); ell_(s, x - 6, 287, 13, 8.4, 'f8b4a4')
    return done(f32(s))


def shoes_logbook():
    """Fourteen guests."""
    s = paper_(Stage()); s.a = s.a * .95; f32(s); [write(s, t, 84, 104 + 54 * i, 13, '3c4c8c', 570 + i, k=2.4) for i, t in enumerate(('Fourteen guests,', 'and two more', 'under the table.'))]
    [boot(s, x, 300 + 4 * (i % 2), 1.6, c, d, t) for i, (x, c, d, t) in enumerate(((372, '7c4c30', 1, 'b07c50'), (422, '7c4c30', 1, 'b07c50'), (510, '6c4430', -1, 'f0e0c0'), (560, '6c4430', -1, 'f0e0c0')))]; return end_page(f32(s))


def shoes_not_touched_it():
    """The tower at night. The keeper sits on the highest step and talks to the clock."""
    s = old_('tower', 4); dim(s, .6); X, Y = XY(); x, y = 206, 168; d = np.hypot(X - x, Y - y); s.glow(x, y, 260, 240, 'ffe8b0', .5); f32(s)
    for r, c in ((142, '1c1428'), (137, 'b08038'), (124, '1c1428'), (120, 'f4e8c8')): s.a[d < r] = hx(c)
    s.a[(d > 134) & (d < 137) & (X + Y < x + y)] = hx('f8d888')
    for i in range(60): a = i * np.pi / 30; l = 14 if i % 5 == 0 else 5; s.a[seg(X, Y, (x + 114 * np.sin(a), y - 114 * np.cos(a)), (x + (114 - l) * np.sin(a), y - (114 - l) * np.cos(a))) < (3 if i % 5 == 0 else 1.2)] = hx('3c3048')
    for a, l, w in ((-np.pi / 30, 98, 4), (-np.pi / 360, 62, 6)): s.a[seg(X, Y, (x, y), (x + l * np.sin(a), y - l * np.cos(a))) < w] = hx('2c2440')
    ell_(s, x, y, 11, 11, '2c2440'); ell_(s, x, y, 5, 5, 'e0b050'); [rect(s, 330 + 46 * i, 300 + 26 * i - 26, 640, 340, ('2c2440', '3c3254')[i % 2]) for i in range(1)]
    for i in range(3): rect(s, 380 - 44 * i, 292 + 22 * i, 640, 316 + 22 * i, '1c1428'); rect(s, 383 - 44 * i, 295 + 22 * i, 640, 314 + 22 * i, ('6c5c84', '5c4e74', '4c4064')[i]); rect(s, 383 - 44 * i, 295 + 22 * i, 640, 300 + 22 * i, '9c8cb0')
    f32(s); pic(s, foe(keeper, 'idle', 0), 508, 296, 2); return low(f32(s))


ORDER = 'those_are_mine:das-sind-meine too_good_a_time:zu-schoen-gefeiert somebodys_bent_down:jemand-bueckt-sich what_hands_do:was-haende-tun he_bends_down:er-bueckt-sich eye_to_eye:auge-in-auge it_gets_louder:es-wird-lauter from_above:von-oben too_much_soup:zu-viel-suppe kneeling_on_my_tail:auf-meinem-schwanz all_the_way_back:ganz-nach-hinten logbook:das-logbuch not_touched_it:nicht-angefasst'
SCENES = {f'shoes_{a}': b for a, b in (q.split(':') for q in ORDER.split())}
NAMES = {n: n for n in SCENES}


if __name__ == '__main__':
    import sys
    for n in sys.argv[1:] or SCENES: globals()[n]().save(NAMES[n])
