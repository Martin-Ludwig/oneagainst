"""The stills of the sixtieth act: the sea has lost its salt, the boats lie in it up to the rail, and a fish would like to be the catch of the day."""
from story_ladle import *
from story_rusk import _there_
import grain, loudestgull, oldcaptain, pinchbits, saltcellar, scene_pinch as PI, sunkbuoy, thecatch, ticketgull

for k_, v_ in PI.low.SEA.items(): story_evenfield.MATS.setdefault(k_, v_)


def at_(p, b=0, kind=''): PI.low.SCRIPT = 'scene_pinch.py'; s = _there_(p, kind); return soft(s, b) if b else s
def captain(an='idle', i=0): return foe(oldcaptain, an, i)
def catch(an='idle', i=0): return foe(thecatch, an, i)
def cellar(an='idle', i=0): return foe(saltcellar, an, i)
def bit_(name, **kw): f = {n: (q, w, h, ox, oy) for n, q, F, w, h, ox, oy in pinchbits.ALL}[name]; return f[0](kw)[0], f[3], f[2] - f[4]


def sea_(s, y=250, a='88c4d0', b='2c6c94'):
    X, Y = XY(); w = y + 2 * np.sin(X / 17); m = Y > w; s.a[m] = ramp(clip((Y - y) / 120), [(0, a), (1, b)])[m]; s.a[np.abs(Y - w) < 1.6] = hx('f4fffc'); n = noise(480, 640, 26, 2, 6); [s.a.__setitem__(m & (np.abs(Y - q - 5 * np.sin(X / 23 + q)) < 1.4) & (n > .55), hx('c8e8ec')) for q in range(y + 16, 470, 18)]; return f32(s)


def skiff(s, x, y, k=1., d=1, col='e0944c', oars=True):
    """The rowing boat, its rail just above the water."""
    X, Y = XY(); u = (X - x) / k; v = (Y - y) / k; h = lambda g: (v > -26 + .0009 * -u * u - g) & (v < 14) & (np.abs(u) < 104 - .06 * np.maximum(v + 26, 0) ** 1.7 + g); s.a[h(4 / k)] = hx(E); s.a[h(0)] = hx(col); s.a[h(0) & (v < -17)] = hx('fffaf0'); s.a[h(0) & (np.abs(v + 4) < 1)] = hx('a86830'); f32(s)
    if oars: [s.a.__setitem__(seg(X, Y, (x + 14 * k, y - 34 * k), (x + 78 * k, y + 20 * k)) < r, hx(c)) for r, c in ((5 * k, E), (3 * k, 'c89460'))]
    return f32(s)


def tower(s, x, foot, k=1., tilt=0.):
    """The white tower that looks like a salt cellar and has a handle. tilt in degrees."""
    X, Y = XY(); a = np.radians(tilt); c, d = np.cos(a), np.sin(a); u = ((X - x) * c + (Y - foot) * d) / k; v = (-(X - x) * d + (Y - foot) * c) / k; B = lambda g: (v > -170 - g) & (v < g) & (np.abs(u) < 46 + .10 * (v + 170) + g); C_ = lambda g: (np.hypot(u / (45 + g), (v + 172) / (34 + g)) < 1) & (v < -160 + g); r = np.hypot(u - 60, (v + 104) * .8); h = (r < 38) & (r > 24) & (u > 48)
    e = 4 / k; s.a[((np.hypot(u - 60, (v + 104) * .8) < 38 + e) & (r > 24 - e) & (u > 46)) | B(e) | C_(e)] = hx(E); s.a[h] = hx('8c9cc0'); s.a[h & (r > 34)] = hx('c4d0e8'); m = B(0); s.a[m] = ramp(clip((u + 60) / 120), [(0, 'ffffff'), (.6, 'e8f0fa'), (1, 'a8b8d8')])[m]; [s.a.__setitem__(m & (np.abs(v + y) < 1.2), hx('b8c8e0')) for y in range(18, 160, 20)]; m = C_(0); s.a[m] = ramp(clip((u + 50) / 100), [(0, 'c4d4e8'), (1, '5c6c94')])[m]
    [s.a.__setitem__(np.hypot(u - a_, v + b_) < 3.4, hx(E)) for a_, b_ in ((-18, 190), (0, 194), (18, 190), (-9, 182), (10, 182))]; q = (np.abs(u) < 13) & (v > -32) & (v < -1); s.a[(np.abs(u) < 13 + e) & (v > -32 - e) & (v < -1)] = hx(E); s.a[q] = hx('4c8c98'); [s.a.__setitem__(np.hypot((u - a_) / 7, (v + b_) / 9) < 1, hx('3c5078')) for a_, b_ in ((-22, 128), (18, 128), (-22, 76), (18, 76))]; return f32(s)


def crystals(s, pts, r=3.):
    for x, y in pts: rect(s, x - r - 1, y - r - 1, x + r + 1, y + r + 1, '6c80a8'); rect(s, x - r, y - r, x + r, y + r, 'ffffff')
    return f32(s)


# ---------------------------------------------------------------- Low Tide
def pinch_up_to_the_rail():
    """She floats like a brick with good manners."""
    s = at_('lowwater'); pic(s, captain('idle', 0), 456, 344, 2); pic(s, tn('rest', 1), 78, 348, 3); pic(s, rn('rest', 1), 208, 346, 3); return done(f32(s))


def pinch_without_getting_up():
    """The water stands so high that he can wash his feet from the deck."""
    s = at_('lowwater', 4); sea_(s, 292); X, Y = XY(); rect(s, 0, 262, 470, 288, E); rect(s, 0, 265, 467, 285, 'b8804c'); rect(s, 0, 265, 467, 271, 'e8bc84'); [rect(s, x, 271, x + 2, 285, '7c5438') for x in range(40, 460, 52)]; pic(s, captain('idle', 0), 150, 266, 2, True); pic(s, tn('sit', 1), 330, 288, 3); [ell_(s, 372 + q, 322, 34 - 8 * i, 7 - 2 * i, c) for i, (q, c) in enumerate(((0, 'e8fafa'), (0, '64a8bc')))]; return done(f32(s))


def pinch_row_fast():
    """And row fast. She is getting lower while they are talking."""
    s = at_('lowwater', 2); sea_(s, 280); skiff(s, 180, 318, 1.5, oars=False); pic(s, rn('rest', 1), 118, 290, 3); pic(s, tn('rest', 1), 232, 292, 3); skiff(s, 180, 318, 1.5); X, Y = XY(); m = Y > 334; sea2 = Stage(); sea2.a[:] = s.a; f32(sea2); rect(s, 440, 290, 640, 316, E); rect(s, 443, 293, 640, 313, 'b8804c'); rect(s, 443, 293, 640, 299, 'e8bc84'); pic(s, captain('idle', 0), 540, 294, 2); return done(f32(s))


def pinch_the_white_tower():
    """A white tower on a sandbank, and in front of it the rowing boat."""
    s = Stage(); X, Y = XY(); s.a[:] = ramp(clip(Y / 250 + .08 * (noise(480, 640, 90, 3, 60) - .5)), [(0, '5c98bc'), (.6, 'b4dcdc'), (1, 'fceccc')]); f32(s); [ell_(s, x, y, a, b, 'fffdf4') for x, y, a, b in ((90, 60, 60, 13), (140, 72, 44, 10), (520, 46, 66, 12))]; sea_(s, 232); ell_(s, 408, 262, 170, 24, 'c8a470'); ell_(s, 408, 257, 166, 19, 'f4dca4'); f32(s); s.glow(400, 140, 200, 170, 'ffffff', .3); f32(s); tower(s, 400, 262, 1.12); X, Y = XY(); r = np.random.default_rng(2); [ell_(s, x, y, a, b, 'ffffff') for x, y, a, b in ((338, 262, 22, 9), (462, 264, 20, 8))]; skiff(s, 150, 320, 1., oars=False); pic(s, rn('rest', 1), 118, 302, 2); pic(s, tn('rest', 1), 186, 303, 2); skiff(s, 150, 320, 1.); return done(f32(s))


def pinch_i_sank():
    """Please don't look down here."""
    s = at_('lowwater', 1); pic(s, foe(sunkbuoy, 'idle', 0), 456, 344, 2); pic(s, rn('rest', 1), 78, 346, 3); pic(s, tn('rest', 1), 206, 348, 3); return done(f32(s))


def pinch_hello_number_eight():
    """Nobody has ever done that before."""
    s = at_('saltworks', 1); pic(s, foe(grain, 'waves', 0), 452, 342, 3); pic(s, rn('rest', 1), 78, 346, 3); pic(s, tn('rest', 1), 206, 348, 3); return done(f32(s))


# ---------------------------------------------------------------- the last show
def fishes(s, P):
    for i, (x, y, k, d) in enumerate(P): X, Y = XY(); c = ('88b8d4', 'e8b87c', '98ccb4', 'd8a0c0', 'b4b4dc', 'e8d078')[i % 6]; t = lambda g: (np.abs(Y - y) < ((x - X) * d - 12 * k) * .7 + g) & ((x - X) * d > 11 * k) & ((x - X) * d < 25 * k + g); s.a[t(2.4)] = hx(E); ell_(s, x, y, 16 * k + 2.4, 10 * k + 2.4, E); s.a[t(0)] = hx(c); ell_(s, x, y, 16 * k, 10 * k, c); ell_(s, x + 7 * d * k, y - 2 * k, 3.4 * k, 3.4 * k, 'ffffff'); ell_(s, x + 8 * d * k, y - 2 * k, 1.7 * k, 1.7 * k, E)
    return f32(s)


def pinch_the_nets_open():
    """The fish swim out through the open net. Under water, towards the open sea."""
    s = Stage(); X, Y = XY(); s.a[:] = ramp(clip(Y / 360 + .14 * (noise(480, 640, 80, 3, 61) - .5)), [(0, '8cd0d4'), (.4, '4c98b4'), (1, '1c4470')]); f32(s); [s.a.__setitem__(m, s.a[m] * .86 + hx('e8fff4') * .14) for m in [(np.abs(X - x0 - (Y - 0) * .5) < 14 + Y * .07) for x0 in (120, 300, 470)]]; f32(s); s.glow(560, 120, 260, 200, 'f8fff0', .4); f32(s)
    m = (X < 250 - 46 * np.sin(Y / 340 * 3.14)) & (Y < 420); g = (np.abs(np.sin((X + Y) / 34 * 1.57)) < .07) | (np.abs(np.sin((X - Y) / 34 * 1.57)) < .07); s.a[m & g] = hx('ecd4a8'); e = np.abs(X - 250 + 46 * np.sin(Y / 340 * 3.14)); s.a[e < 5] = hx(E); s.a[e < 3] = hx('d8a868'); f32(s)
    fishes(s, ((90, 120, 1., 1), (150, 214, 1.1, 1), (60, 280, .9, 1), (258, 150, 1.4, 1), (318, 236, 1.7, 1), (404, 122, 1.5, 1), (446, 292, 1.3, 1), (520, 196, 1.9, 1), (590, 90, 1.2, 1), (240, 300, 1.2, 1))); return done(f32(s))


def pinch_stayed_to_the_end():
    """They are all leaving, but they stayed to the end."""
    s = at_('catchoftheday', 7, 'dark'); s.glow(420, 200, 260, 190, 'c8d8f8', .3); f32(s); pic(s, catch('talk', 0), 462, 346, 2); pic(s, tn('rest', 1), 72, 348, 3); pic(s, rn('rest', 1), 190, 346, 3); return done(f32(s))


def shake_back():
    """The sea with the sandbank, without the tower."""
    s = Stage(); X, Y = XY(); s.a[:] = ramp(clip(Y / 250 + .08 * (noise(480, 640, 90, 3, 62) - .5)), [(0, '4c5c9c'), (.6, 'b490b4'), (1, 'fcd0a4')]); f32(s); sea_(s, 244, 'd8b4bc', '3c5088'); ell_(s, 420, 276, 170, 24, 'a87c64'); ell_(s, 420, 271, 166, 19, 'e8c094'); return f32(s)


def pinch_a_tower_with_a_handle():
    """The tower has a handle like a salt cellar. Somebody has leaned it over, and the salt runs back into the sea."""
    s = shake_back(); tower(s, 396, 272, 1.06, -34); r = np.random.default_rng(5); a = np.radians(-34); x0, y0 = 396 + np.sin(a) * 206 * 1.06, 272 - np.cos(a) * 206 * 1.06; t = r.random(70); crystals(s, [(x0 - 12 - 60 * q + r.uniform(-12, 12), y0 + 4 + 176 * q * q) for q in t], 2.6); [ell_(s, 226 + d, 300, 44 - 12 * i, 9 - 3 * i, c) for i, (d, c) in enumerate(((0, 'fff4f0'), (0, 'a88cac')))]; f32(s); return done(f32(s))


def pinch_up_she_comes():
    """The boats rise, one after the other, and he will need a ladder to get home."""
    s = at_('lowwater', 0, 'up'); pic(s, captain('idle', 0), 470, 344, 2); pic(s, rn('rest', 1), 78, 346, 3); pic(s, tn('rest', 1), 206, 348, 3); X, Y = XY(); return done(f32(s))


def pinch_a_better_one():
    """On the counter stands a tiny glass with one single pinch."""
    s = at_('saltworks', 6); s.glow(340, 230, 240, 160, 'fff8e0', .35); f32(s); pic(s, cellar('thanks', 0), 500, 304, 2); pic(s, tn('rest', 1), 122, 318, 4); table_edge(s, 292); pic(s, bit_('onepinch'), 318, 344, 3); return done(f32(s))


def gull(an='idle', i=0): return foe(ticketgull, an, i)


def pinch_very_nearly_served():
    """The fish sits on a chair on the pier, and three gulls listen to him."""
    s = at_('lowwater', 3, 'up'); s.glow(420, 200, 260, 190, 'fff0d0', .3); f32(s); pic(s, catch('tells', 0), 470, 344, 2); g = next(iter(ticketgull.frames())); [pic(s, gull(g, i), x, y, 1, True) for i, (x, y) in enumerate(((64, 338), (156, 346), (250, 340)))]; return done(f32(s))


def pinch_logbook():
    """The boats are up, and the fish has got a chair."""
    s = paper_(Stage()); s.a = s.a * .95; f32(s); [write(s, t, 84, 104 + 54 * i, 11, '3c4c8c', 595 + i, k=2.2) for i, t in enumerate(('The boats are up, and', 'the fish has got a chair.'))]; pic(s, bit_('wetboat', after=1), 500, 330, 1); return end_page(f32(s))


def pinch_the_third_course(): return menu(3)


def cloth_dinner(s, x, y):
    """Seven courses, still warm, on the sand."""
    ell_(s, x, y, 222, 34, E); ell_(s, x, y - 2, 218, 30, 'f4f0ec'); ell_(s, x, y - 2, 212, 26, 'e0d8dc')
    for i, u in enumerate(np.linspace(-172, 176, 7)): v = y - 4 - 9 * (i % 2); dish_(s, i if i < 4 else 4, x + u, v - 16, True, 21)
    return f32(s)


def pinch_still_warm():
    """Night on the beach. A wave has put a whole dinner on the sand, seven courses, and three gulls stand in front of it."""
    s = night_(f32(Stage()), '141c40', '46588c'); sea_(s, 196, '6c88b4', '1c2c58'); X, Y = XY(); l = 256 + 9 * np.sin(X / 90); m = Y > l; s.a[m] = ramp(clip((Y - 250) / 130), [(0, 'b8a4a4'), (1, '7c6c84')])[m]; s.a[np.abs(Y - l) < 5] = hx('ecf4fc'); f32(s); ell_(s, 520, 66, 34, 34, 'fff4d0'); f32(s); s.glow(520, 66, 130, 130, 'fff0c8', .4); f32(s); s.glow(400, 300, 260, 90, 'ffe0b0', .35); f32(s)
    cloth_dinner(s, 412, 324); vapour(s, 412, 280, 70, 5, 50, .4); g = next(iter(ticketgull.frames())); [pic(s, gull(g, i), x, y, 1, True) for i, (x, y) in enumerate(((26, 318), (78, 348), (128, 326)))]; return done(f32(s))


ORDER = 'up_to_the_rail:bis-zur-reling without_getting_up:ohne-aufzustehen row_fast:schnell-rudern the_white_tower:der-weisse-turm i_sank:ich-bin-gesunken hello_number_eight:hallo-nummer-acht the_nets_open:die-offenen-netze stayed_to_the_end:bis-zum-schluss-geblieben a_tower_with_a_handle:ein-turm-mit-griff up_she_comes:sie-steigt a_better_one:ein-besseres very_nearly_served:fast-serviert logbook:logbuch the_third_course:der-dritte-gang still_warm:noch-warm'
SCENES = {f'pinch_{a}': b for a, b in (q.split(':') for q in ORDER.split())}
NAMES = {n: n for n in SCENES}


if __name__ == '__main__':
    import sys
    for n in sys.argv[1:] or SCENES: globals()[n]().save(NAMES[n])
