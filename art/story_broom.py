"""The stills of the forty-eighth act: for the people below it is the worst storm that anybody remembers, and above somebody only sweeps, so that nobody gets hurt.

For the first time he sees his friends the way the Smalls see them."""
from story_crank import *
from story_rusk import _there_
import stage
import broomshadow, little as hand_, scene_broom as BR, splinter, thebroom
from PIL import Image, ImageFilter

for m_ in (BR.low.SEA,): story_evenfield.MATS |= {k: v for k, v in m_.items() if k not in story_evenfield.MATS}


def boards_(kind='', b=0): BR.low.SCRIPT = 'scene_broom.py'; s = _there_('floor', kind); return soft(s, b) if b else s


def huge(s, im, x, y, k, blur=2.4, tint=(1, 1, 1), flip=False):
    """Somebody from upstairs: large and a bit out of focus. x, y: the middle of the feet, also far below the picture."""
    a, ox, oy = im; a = stage.casting.call(a, min(k, 4)) if stage.casting else a; F = getattr(a, 'F', 1); q = Image.fromarray(np.asarray(a).astype(np.uint8)); w = q.width / F; k_ = k / F
    if flip: q = q.transpose(Image.FLIP_LEFT_RIGHT); ox = w - ox
    q = q.resize((int(q.width * k_), int(q.height * k_)), Image.BICUBIC).filter(ImageFilter.GaussianBlur(blur)); l = Image.new('RGBA', (640, 480)); l.paste(q, (int(x - ox * k), int(y - oy * k))); b = np.asarray(l).astype(np.float32) / 255; s.a = s.a * (1 - b[..., 3:]) + b[..., :3] * np.array(tint, np.float32) * b[..., 3:]; return f32(s)


def broom_were_down_here():
    """A light swings over the sky like a nervous moon, and he calls up to it."""
    s = boards_(b=1); dim(s, .74); X, Y = XY(); huge(s, emil_('idle', 0), 470, 330, 6, 4, (.50, .48, .66)); t = np.arctan2(Y - 70, X - 372); q = (t > 1.7) & (t < 2.35); s.a[q] = s.a[q] * 1.16 + np.array((.10, .08, .03)); f32(s); s.glow(372, 70, 210, 160, 'ffe8a8', .62); f32(s); ell_(s, 372, 70, 38, 38, 'a87c3c'); ell_(s, 372, 70, 33, 33, 'fce08c'); ell_(s, 368, 66, 24, 24, 'fffbe0'); f32(s); pic(s, riva_s('rest', 1, nod=-14, rider='bobbin'), 92, 350, 3); pic(s, tau_s('rest', 1, nod=-16), 200, 351, 3); return done(f32(s))


def broom_a_huge_ear():
    """An enormous ear goes by, and hears nothing."""
    s = boards_(b=2); dim(s, .84); X, Y = XY(); x, y = 408, 116; n = noise(480, 640, 9, 3, 4) - .5
    s.a[np.hypot((X - 640) / 220, (Y + 20) / 210) < 1] = hx('b88450'); q = np.hypot((X - 640) / 214, (Y + 20) / 204) < 1; s.a[q] = ramp(clip(.6 + .5 * n - (X - 500) / 500), [(0, 'b07840'), (.6, 'e4b474'), (1, 'fce0ac')])[q]
    for a, b, c in ((150, 138, '6c4424'), (145, 133, 'dcaa6c')): ell_(s, x, y, a, b, c)
    q = np.hypot((X - x) / 145, (Y - y) / 133) < 1; s.a[q] = ramp(clip(.75 + .5 * n - (Y - y) / 500 - (X - x) / 600), [(0, 'a87440'), (.6, 'e0b074'), (1, 'fce4b8')])[q]; q = np.hypot((X - x + 8) / 104, (Y - y - 6) / 96) < 1; s.a[q] = ramp(clip(.85 - np.hypot((X - x - 14) / 130, (Y - y - 20) / 120) * .8), [(0, '9c4c64'), (.5, 'e08c90'), (1, 'fcc8bc')])[q]; f32(s)
    s = soft(s, 3); pic(s, riva_s('rest', 1, nod=-16, rider='bobbin'), 104, 350, 2); pic(s, tau_s('rest', 1, nod=-16), 178, 351, 2); return done(f32(s))


def small_run(s, x, y, who, k=1, flip=False, an='calls', i=0): return pic(s, sm(who, an, i, step=1., lean=14), x, y, k, flip)


def broom_wall_of_bristles():
    """A wall of bristles comes down on the floor."""
    s = boards_('fenna'); pic(s, foe(thebroom, 'raise', 1), 486, 340, 2); pic(s, sm('speck', 'up', 0), 232, 350, 2, True); pic(s, riva_s('rest', 1, nod=-8, rider='bobbin'), 62, 350, 2); pic(s, tau_s('rest', 1, nod=-8), 138, 351, 2); return done(f32(s))


def broom_into_the_gaps():
    """A street disappears. Baskets and hats fly, and all of them run to the gaps."""
    s = boards_('fenna', 1); dim(s, .84); pic(s, foe(thebroom, 'final', 0), 520, 340, 2); X, Y = XY(); r = np.random.default_rng(4)
    # the gap in front, and heads that are in it already
    q = np.abs(Y - 326 - 3 * np.sin(X / 40)) < 9; s.a[q & (X < 330)] = hx('0c0a16'); s.a[(np.abs(Y - 316.4 - 3 * np.sin(X / 40)) < 1.6) & (X < 330)] = hx('d4b08c')
    for x, w in ((60, 'c'), (112, 'b'), (246, 'e')): im = sm(w, 'up', 0, eyes='wide')[0].copy(); im[66 * getattr(im, 'F', 1):] = 0; pic(s, (im, smalls.OX, smalls.H - smalls.OY), x, 372, 1)
    for x, y, w, f_ in ((330, 312, 'a', False), (290, 296, 'd', False), (182, 306, 'farmer', False)): small_run(s, x, y, w, 1, f_)
    for x, y, k in ((300, 176, 1.), (236, 214, .8), (352, 226, .9)): basket_(s, x, y, k)
    [hat_(s, x, y, k) for x, y, k in ((262, 140, 1.), (196, 178, .9))]; [ell_(s, x, y, a, a * .8, c) for x, y, a, c in zip(r.uniform(180, 420, 26), r.uniform(150, 330, 26), r.uniform(2, 7, 26), r.choice(['a49cba', 'c4bcd8', 'e4b46c'], 26))]; return done(f32(s))


def broom_falls_like_a_tree():
    """The broom falls over, as slowly as a tree."""
    s = boards_(b=1); im, ox, oy = foe(thebroom, 'falls', 4); pic(s, (im, ox, oy), 440, 340, 2); X, Y = XY(); pic(s, riva_s('rest', 1, nod=-6, rider='bobbin'), 62, 350, 2); pic(s, tau_s('rest', 1, nod=-6), 138, 351, 2); return done(f32(s))


def face_(k=9, y=700, x=430, blur=3., **kw):
    """Her face, as large as the sky."""
    s = boards_(b=3); dim(s, .84); return huge(s, foe(fenna, 'idle', 0, **kw), x, y, k, blur, (.98, .96, .98))


def thread_(s, P, w=2.6):
    X, Y = XY(); [s.a.__setitem__(seg(X, Y, a, b) < w + 1.6, hx('4c0c18')) for a, b in zip(P[:-1], P[1:])]; [s.a.__setitem__(seg(X, Y, a, b) < w, hx('dc3c3c')) for a, b in zip(P[:-1], P[1:])]; return f32(s)


def fingers_(s, x, y):
    """Two fingers in a teal glove, as thick as trees, come from the right."""
    for g, c in ((4, '0c2c34'), (0, '2c7c84')): X, Y = XY(); s.a[seg(X, Y, (x, y), (x + 190, y - 34)) < 27 + g] = hx(c); s.a[seg(X, Y, (x + 6, y + 42), (x + 190, y + 40)) < 25 + g] = hx(c); s.a[seg(X, Y, (x + 170, y), (x + 300, y)) < 84 + g] = hx(c)
    X, Y = XY(); s.a[seg(X, Y, (x + 2, y - 8), (x + 180, y - 42)) < 8] = hx('6cc0bc'); s.a[seg(X, Y, (x + 8, y + 34), (x + 150, y + 30)) < 6] = hx('54a8a8'); return f32(s)


def broom_from_taus_scarf():
    """An enormous face comes down. Between two fingers is a red thread, as thin as a hair."""
    s = face_(8, 620, 250); X, Y = XY(); t = [(388 + 9 * np.sin(i * .8), 176 + 9 * i) for i in range(15)]; thread_(s, [(396, 158), *t], 2.); fingers_(s, 392, 128); [pic(s, im, x, 350, 1) for im, x in ((riva_s('rest', 1, nod=-14), 60), (tau_s('rest', 1, nod=-14), 98))]; return done(f32(s))


def drop_(s, x, y, k):
    X, Y = XY()
    for g, c in ((3, '2c5490'), (0, '8cc4ec')): v = (Y - y) / k; s.a[(np.hypot(X - x, Y - y) < 15 * k + g) | ((Y < y) & (v > -36 - g / k) & (np.abs(X - x) < (15 * k + g) * np.clip(1 + v / (36 + g / k), 0, 1) ** .8))] = hx(c)
    ell_(s, x - 5 * k, y + 1 * k, 4 * k, 6 * k, 'f4fcff'); return f32(s)


def pond_(s, x, y, a, b):
    X, Y = XY(); ell_(s, x, y, a + 4, b + 3, '2c3c68'); q = np.hypot((X - x) / a, (Y - y) / b) < 1; s.a[q] = ramp(clip(.35 + .30 * np.sin(np.hypot((X - x) / a, (Y - y) / b) * 17) + (y - Y) / 90), [(0, '3c68a8'), (.5, '7cb4e0'), (1, 'e4f8ff')])[q]; return f32(s)


def broom_a_tear():
    """A tear falls, and becomes a pond."""
    s = face_(9, 660, 330, nod=12, eyes='shut'); pond_(s, 330, 322, 150, 20); drop_(s, 330, 238, 1.3); X, Y = XY(); [s.a.__setitem__(seg(X, Y, (330 + a, 312), (330 + 1.5 * a, 294 + abs(a) * .14)) < 2.4, hx('d8f0fc')) for a in (-46, -22, 22, 46)]; return done(f32(s))


def broom_only_seen_their_boots():
    """At the edge of the pond they look up."""
    s = boards_(b=2); dim(s, .9); pond_(s, 420, 330, 200, 20); pic(s, riva_s('rest', 1, nod=-10, rider='bobbin'), 76, 350, 3); pic(s, tau_s('rest', 1, nod=-10), 184, 351, 3); pic(s, sm('speck', 'up', 0, nod=-10), 296, 352, 3, True); huge(s, foe(fenna, 'idle', 0, nod=10, eyes='shut'), 540, 420, 6, 4, (.80, .78, .88)); pond_(s, 450, 336, 180, 16); return done(f32(s))


def broom_little_at_sunrise():
    """She puts the thread away, and gets up."""
    s = boards_(b=3); dim(s, .88); huge(s, foe(fenna, 'cross' if 'cross' in fenna.frames() else 'idle', 0), 380, 400, 6, 2.6, (.94, .92, .96)); X, Y = XY(); thread_(s, [(330, 262), (326, 276), (334, 288), (328, 300)], 1.4); [pic(s, im, x, 350, 1) for im, x in ((riva_s('rest', 1, nod=-14), 60), (tau_s('rest', 1, nod=-14), 98))]; return done(f32(s))


def broom_no_roof_no_street():
    """They look out of the gaps, and all of them are there."""
    s = boards_(b=1); X, Y = XY()
    for y0, w, L in ((262, 7, ((330, 'a'), (392, 'c'), (456, 'b'), (520, 'e'), (584, 'd'))), (330, 10, ((300, 'child'), (372, 'e'), (448, 'farmer'), (590, 'b')))):
        s.a[(np.abs(Y - y0) < w) & (X > 266)] = hx('0c0a16'); s.a[(np.abs(Y - y0 + w + 1) < 1.6) & (X > 266)] = hx('d4b08c')
        for x, who in L: im = sm(who, 'idle', 0, eyes='wide' if who in 'ae' else 'open')[0].copy(); im[(62 if who != 'child' else 72) * getattr(im, 'F', 1):] = 0; pic(s, (im, smalls.OX, smalls.H - smalls.OY), x, y0 + (46 if w < 9 else 92), 1 if w < 9 else 2)
    pic(s, sm('old', 'talk', 0), 524, 350, 3); return done(f32(two(s, 62, rider='bobbin')))


def broom_little_finger():
    """She holds out her little finger, and he hooks his into it."""
    s = boards_('night', 7); dim(s, .74); s.glow(320, 200, 200, 160, 'ffd8a0', .34); f32(s); pic(s, riva_s('rest', 1, nod=4, rider='bobbin'), 156, 410, 6); pic(s, tau_s('rest', 1, nod=4), 482, 412, 6, True); X, Y = XY()
    for g in (3, 0): s.a[(np.abs(np.hypot((X - 316) / 1.15, Y - 236) - 12) < 5 + g) & ((X < 330) | (Y > 234))] = hx('4c2420' if g else 'fcdcb8'); s.a[seg(X, Y, (262, 240), (304, 238)) < 8 + g] = hx('4c2420' if g else 'fcdcb8'); s.a[(np.abs(np.hypot((X - 330) / 1.15, Y - 236) - 12) < 5 + g) & ((X > 318) | (Y < 236))] = hx('3c1c14' if g else '9c6040'); s.a[seg(X, Y, (342, 238), (384, 242)) < 8 + g] = hx('3c1c14' if g else '9c6040')
    return done(f32(s))


def broom_logbook():
    """Nobody was hurt."""
    s = paper_(Stage()); s.a = s.a * .95; X, Y = XY(); f32(s); write(s, 'Nobody was hurt.', 96, 124, 13, '3c4c8c', 481, k=2.4); write(s, 'The street has to be', 96, 212, 13, '3c4c8c', 482, k=2.4); write(s, 'found again.', 96, 256, 13, '3c4c8c', 483, k=2.4); thread_(s, [(430 + 9 * i, 296 + 9 * np.sin(i * .9)) for i in range(17)], 2.); return end_page(f32(s))


def broom_practising_with_eggs():
    """Upstairs all of them sleep sitting. Through the hatch comes a very large hand, and puts an egg on the table."""
    s = galley_(.26, 2); dim(s, .84, (.90, .94, 1.16)); X, Y = XY(); s.glow(170, 196, 130, 110, 'ffd890', .44); f32(s); pic(s, foe(fenna, 'idle', 0, eyes='shut', nod=16), 112, 338, 2, True); pic(s, emil_('idle', 0), 232, 340, 2); table_edge(s, 282, ('34243c', '6c4448', 'a87c60'))
    ell_(s, 178, 276, 13, 5, '3c2c30'); rect(s, 170, 246, 186, 276, 'fcd078'); rect(s, 167, 240, 189, 247, '8c5c28'); s.a[np.abs(np.hypot(X - 178, Y - 238) - 11) < 2] = hx('8c5c28'); thread_(s, [(187, 244), (196, 252), (192, 262), (200, 270)], 1.2); f32(s); s.glow(178, 260, 60, 50, 'ffe8a0', .5); f32(s)
    big_hand(s, (((660, 132), (548, 150), 62, 58), ((544, 124), (454, 176), 21, 15), ((548, 146), (440, 210), 21, 15), ((556, 168), (456, 240), 19, 14), ((520, 118), (414, 160), 19, 13)), 'd8a07c', 'f4cca4', '3c1c20'); ell_(s, 416, 250, 22, 29, '5c4448'); ell_(s, 416, 250, 19, 26, 'f4e8dc'); ell_(s, 410, 242, 9, 12, 'fffcf4'); f32(s); big_hand(s, (((470, 206), (434, 230), 15, 13), ((456, 176), (410, 218), 14, 11)), 'd8a07c', 'f4cca4', '3c1c20'); return end_page(f32(s))


SCENES = dict(broom_were_down_here='wir-sind-hier-unten', broom_a_huge_ear='ein-riesiges-ohr', broom_wall_of_bristles='wand-aus-borsten', broom_into_the_gaps='in-die-ritzen', broom_falls_like_a_tree='wie-ein-baum', broom_from_taus_scarf='von-taus-schal', broom_a_tear='eine-traene', broom_only_seen_their_boots='nur-ihre-stiefel', broom_little_at_sunrise='bei-sonnenaufgang', broom_no_roof_no_street='kein-dach-keine-strasse', broom_little_finger='kleiner-finger', broom_logbook='logbuch', broom_practising_with_eggs='mit-eiern-geuebt')
NAMES = {n: n for n in SCENES}


if __name__ == '__main__':
    import sys
    for n in sys.argv[1:] or SCENES: globals()[n]().save(NAMES[n])
