"""The stills of the seventeenth act, on the pass where everybody lets everybody go first.

What counts lies above y 335, for below it stands what is said. Riva wears the hatband from the end of the act on."""
import functools
import numpy as np
import agreeable as white, evenfield, hero, partner, queuefolk as q, scene_pass as pass_
from raster import Canvas, hexc
from scene import noise, ramp
from stage import *
from story import big, place
from story_august import rect
from story_low import child, grid
from story_post import f32
from story_shelf import MATS, lantern, made
from story_yesterday import GLYPHS, arc, clip, paper, planks, write

MATS.setdefault('box2', evenfield.EVEN['box2'])            # the leaves beside the rock
HF, PF = hero.frames(), partner.frames()


def of(F, pose, i, stills): f = stills[pose] if pose in stills else F[pose]; return f if isinstance(f, dict) else f[min(i, len(f) - 1)]
def tau(pose='rest', i=1, **kw): return hero.draw_cane(of(HF, pose, i, hero.stills()) | dict(sheathed=True, bare=True) | kw)[0], hero.OX, hero.H - hero.OY
def riva(pose='rest', i=1, band=False, **kw): return (partner.draw_band if band else partner.draw_robe)(of(PF, pose, i, partner.stills()) | dict(tool=False) | kw)[0], partner.OX, partner.H - partner.OY


def low(s, y0=338, y1=372, floor=.30):
    """Below stands what is said, so the picture gets dark there."""
    yy = np.arange(480)[:, None, None]; s.a = (s.a * (1 - np.clip((yy - y0) / (y1 - y0), 0, 1) * (1 - floor))).astype(np.float32); return s


def done(s, light=None): light and s.glow(*light); s.vignette(); return low(f32(s))


def mouth(s, x, y, k):
    """The way into the mountain, in the pixels of a still."""
    yy, xx = np.mgrid[0:240, 0:320].astype(float); a = s.a[::2, ::2].copy(); pass_.tunnel(a, k / 2, (x / 2, y / 2), xx, yy); s.a = np.kron(a, np.ones((2, 2, 1))).astype(np.float32); return s


@functools.cache
def backdrop(k): a = np.clip(pass_.hills(k), 0, 1); a = np.concatenate([np.repeat(a[:1], 20, 0), a]); a = np.kron(np.dstack([a, np.ones(a.shape[:2])]), np.ones((2, 2, 1))).astype(np.float32); return a


def road(k=.9, things=lambda x, k: False, name='passroad'): return f32(place(name, rays=.35, show=things, far=backdrop(k)))


def leant(who, by=.22):
    """Somebody in a hurry: the whole figure leans forward, to the side that it looks at (the left one)."""
    im, ox, oy = who; pad = int(oy * by) + 2; out = np.zeros((im.shape[0], im.shape[1] + 2 * pad, 4), np.uint8)
    for y in range(im.shape[0]): d = pad - int(round((oy - y) * by)); out[y, d:d + im.shape[1]] = im[y]
    return out, ox + pad, oy


# ---------------------------------------------------------------- arrival

def horizon():
    """A pass, a line that reaches to the horizon, and at its front a tunnel that stands open."""
    s = road(.55); mouth(s, 530, 300, 3.1); P = []
    for i in range(64): t = i / 63; P.append((44 + 330 * t + 22 * np.sin(9 * t), 262 - 30 * t ** .8, 1 - t))
    a = np.zeros(pass_.XX.shape + (3,)); a[:240, :320] = s.a[::2, ::2]; pass_.crowd(a, [(x / 2, y / 2, .20 + .34 * u ** 1.4) for x, y, u in P[::-1]], 7); s.a = np.kron(a[:240, :320], np.ones((2, 2, 1))).astype(np.float32)
    for x, y, k, who in ((44, 272, 1, 4), (76, 282, 1, 6), (112, 290, 1, 3), (152, 297, 1, 1), (194, 303, 1, 5), (238, 308, 1, 2), (306, 316, 2, 2)): big(s, q.waits(who), x, y, k, True)
    big(s, q.second(), 388, 322, 2, True); big(s, q.first(through=70), 462, 324, 2); return done(f32(s), (530, 240, 200, 200, 'fff4d0', .12))


def door(a, b, look='calm', **kw):
    s = road(1.); mouth(s, 548, 306, 4.); big(s, q.second(b, look), 284, 326, 3, True); big(s, q.first(a, look, through=80, **kw), 408, 326, 3); near = look == 'wow'; big(s, riva('rest', 1), 78 if near else 56, 326, 2 + near); big(s, tau(), 172 if near else 124, 330, 2 + near); return f32(s)


def after_you():
    """Two men with very long beards. Each of them has been letting the other one go first since spring."""
    s = door('please', 'after'); return done(f32(s))


def called_me():
    """Both hear at the same time what the white ship has said to the other one."""
    s = door(None, None, 'wow'); return done(s)


def last_place():
    """The very end of the line. Somebody has asked Tau to hold a place for her, and there is still room for her in it."""
    s = road(.42); mouth(s, 612, 222, 1.)
    for i, (x, y, k, w) in enumerate(((560, 262, 1, 2), (526, 272, 1, 4), (490, 286, 2, 1), (452, 302, 2, 5), (398, 326, 3, 3))): big(s, q.waits(w), x, y, k, True)
    big(s, made(60, 40, lambda c: (c.hull((0, 9, 0), pass_.drum(1.4, 9, 18), 'bake'), [c.tube([(6 * a, 8, 4 * b), (7 * a, 0, 5 * b)], [1.3], 'bake') for a in (-1, 1) for b in (-1, 1)], c.hull((0, 13.4, 0), pass_.drum(2.8, 2.4, 14, 3.4), 'cream'), c.tube([(3, 14.6, 0), (5.8, 14, 0), (3, 11.8, 0)], [.8], 'cream')), 10, 14, 6), 322, 330, 3)            # her cup stands where she stood
    big(s, tau('rest', 1), 240, 332, 4); big(s, riva('rest', 1), 96, 332, 4); return done(f32(s))


def turn_round():
    """She only points to the front, and all of them turn round to her."""
    s = road(.42); mouth(s, 596, 236, 1.5)
    for x, y, k, w, l in ((556, 268, 2, 6, 'calm'), (534, 288, 2, 2, 'calm'), (496, 306, 3, 4, 'wow'), (432, 322, 3, 5, 'wow')): big(s, q.waits(w, l, None), x, y, k)
    big(s, q.second(None, 'wow'), 346, 330, 4); big(s, riva('cast', 0), 98, 332, 4); return done(f32(s))


def armbands():
    """The swimmer wants to know how far the water is. Beside her sits somebody who was born in this line, at the rock over there."""
    s = road(.62); mouth(s, 566, 226, 1.4); f32(s)
    big(s, made(90, 50, pass_.rocks(5, 1.)[4], 16, 8, 6), 66, 300, 3); f32(s)
    big(s, child('up'), 206, 328, 4); big(s, q.little(), 346, 332, 4); big(s, tau('rest', 1), 496, 332, 4, True); return done(f32(s), (300, 230, 460, 260, 'fff0c8', .12))


# ---------------------------------------------------------------- the end

def nobody_goes():
    """The door is free, and the whole line shows with one hand who should be the next."""
    s = road(1.); mouth(s, 540, 306, 4.)
    for x, w in ((34, 1), (106, 3), (182, 5)): big(s, q.waits(w, 'calm', 'after'), x, 318, 2, True)
    big(s, q.second('after'), 282, 328, 3, True); big(s, q.first('please', braid=True, through=70), 398, 328, 3); return done(f32(s))


def push_in():
    """Only she and the way through. The button of this picture is hers."""
    s = road(1.4); mouth(s, 388, 320, 6.4); s.glow(388, 170, 210, 210, 'fff4d0', .30); f32(s); big(s, riva('rest', 1, band=True), 240, 330, 4); return done(f32(s))


def mouths_open():
    """She has done it. The whole line sees it, and nobody has a word for it."""
    s = road(.8, name='passback')
    for x, w, p in ((34, 3, None), (146, 0, 'gasp'), (240, 4, None), (346, 1, 'gasp'), (448, 6, None), (606, 0, None)): big(s, q.waits(w, 'wow', p), x, 284, 2, True)
    big(s, q.waits(2, 'wow', 'gasp'), 84, 326, 3, True); big(s, q.second(None, 'wow'), 196, 328, 3, True); big(s, q.first(None, 'wow', braid=True, through=40), 308, 328, 3); big(s, q.waits(5, 'wow', None), 432, 328, 3, True); big(s, q.waits(6, 'wow', 'gasp'), 548, 328, 3, True); return done(f32(s))


def after_her():
    """They all run after her to complain, and that is how they get through the tunnel."""
    s = inside(.92)
    for x, y, w, p, l in ((28, 306, 1, 'scold', 'cross'), (84, 312, 4, 'up', 'open'), (138, 306, 6, 'scold', 'cross'), (194, 316, 5, 'up', 'open')): big(s, leant(q.waits(w, l, p)), x, y, 2, True)
    big(s, leant(q.second('scold', 'cross')), 262, 322, 2, True); big(s, leant(q.first('scold', 'cross', braid=True, through=60), .16), 334, 324, 2, True); big(s, q.little('run'), 392, 330, 2, True); big(s, tau('rest', 1), 452, 330, 3); big(s, riva('rest', 1, band=True), 552, 332, 4); return done(f32(s))


def inside(light=1., x0=640):
    """In the tunnel: cut stone in large rows, a floor, and on the right side the day."""
    s = Stage(); yy, xx = grid(); n, f = noise(480, 640, 60, 3, 5), noise(480, 640, 6, 2, 8); row = np.floor(yy / 58); u = xx + 57 * (row % 2) + 8 * np.sin(row * 5); col = np.floor(u / 114); v = .50 + .22 * (n - .5) + .10 * (f - .5) + .10 * np.sin(col * 7 + row * 13) - .16 * clip(1 - yy / 120); s.a[:] = ramp(clip(v), [(0, '2c2848'), (.5, '6c6480'), (1, 'b4a4a4')])
    m = (yy % 58 < 4) | (u % 114 < 4); s.a[m] *= .62; m = (yy % 58 >= 4) & (yy % 58 < 7); s.a[m] = clip(s.a[m] * 1.16); y0 = 300; m = yy > y0; s.a[m] = ramp(clip(.62 - (yy - y0) / 420 + .22 * (n - .5) + .10 * (f - .5)), [(0, '3c3450'), (.6, '8c7c80'), (1, 'd0b898')])[m]; m = (yy > y0 - 8) & (yy < y0 + 2); s.a[m] = hx('3c3450'); f32(s); s.a = s.a * light; return f32(s)


GLYPHS.setdefault('O', (1.1, [arc(.5, .9, .5, .9, 90, 450, 18)])); GLYPHS.setdefault('q', (1., [arc(.45, .5, .45, .5, 90, 450, 14), [(.92, 1.), (.9, -.7)]]))
NIGHT = np.array([.20, .22, .40], np.float32)


def ship_(k_eyes): im = white.finish(white.agreeable(lean=0., legs=True, eyes=k_eyes, mirror=True, warm=k_eyes > 0)); w, h = im.shape[1], im.shape[0]; return im[:, ::-1], w - white.OX, h - white.OY


def in_the_tunnel(on):
    s = inside(); s.a = s.a * (1. if on else NIGHT); f32(s); tint = np.array([1.04, 1., .94], np.float32) if on else np.array([.26, .29, .46], np.float32)
    if on: s.glow(430, 180, 660, 460, 'ffe0a0', .20); f32(s)
    big(s, ship_(.62 if on else .12), 478, 318, 2, tint=tint); f32(s)
    x, y = 58, 96; rect(s, x - 2, 0, x + 2, y, '2c2440' if on else '141228'); big(s, made(24, 34, lantern, 10, 12, 4), x, y + 54, 2, tint=None if on else np.array([.24, .24, .40], np.float32)); f32(s)                                                # the lamp, and the switch is below it
    rect(s, x - 7, y + 62, x + 9, y + 84, '241c38' if on else '100e20'); rect(s, x - 5, y + 64, x + 7, y + 82, 'e8d8b8' if on else '3c3c58'); rect(s, x - 1, y + (66 if on else 74), x + 3, y + (72 if on else 80), '5c4c74' if on else '1c1a34')
    if on: s.glow(x, y + 38, 300, 270, 'ffd890', .40); f32(s)
    big(s, riva('rest', 1, band=True), 148, 332, 3, tint=tint); big(s, tau('rest', 1), 244, 334, 3, tint=tint); f32(s); return done(s)


def no_light():
    """In the tunnel stands the white ship and does not shine. She would like to."""
    return in_the_tunnel(False)


def there_it_is():
    """It was on the left, under the lamp."""
    return in_the_tunnel(True)


def logbook():
    """The page of this day, and on it the line as Riva has seen it."""
    s = Stage(); s = planks(s); s.a = s.a * .5; yy, xx = grid(); f32(s); rect(s, 70, 24, 572, 336, '34508c'); rect(s, 70, 332, 572, 338, '1c2c5c'); [paper(s, *b, 'fbf0d4', (), 4 + i) for i, b in enumerate(((82, 32, 320, 326), (320, 32, 560, 326)))]; m = (np.abs(xx - 320) < 26) & (yy > 32) & (yy < 328); s.a[m] *= (1 - .34 * np.exp(-(np.abs(xx - 320) / 9)))[..., None][m]; f32(s)
    for y in range(66, 320, 34): rect(s, 98, y, 304, y + 2, 'd4c8c8'); rect(s, 338, y, 544, y + 2, 'd4c8c8')
    for j, line in enumerate(('One queue,', 'one open door.', 'Somebody was', 'rude.')): write(s, line, 344, 98 + 34 * j + 34 * (j > 1), 12.4, '3c4c80', 3 + j, k=2.6)
    pen = lambda pts, c='3c4c80', w=1.5: [s.a.__setitem__(seg(xx, yy, p, r) < w, hx(c)) for p, r in zip(pts, pts[1:])]
    def one(x, y, c, h=26): pen([(x, y), (x, y - h * .5)], c); pen([(x - 5, y + 9), (x, y), (x + 5, y + 9)], c); pen([(x - 6, y - h * .3), (x, y - h * .42), (x + 6, y - h * .3)], c); s.a[np.abs(np.hypot(xx - x, yy - y + h * .5 + 6) - 6) < 1.5] = hx(c)
    [one(106 + 22 * i, 190 + (i % 2) * 2, '3c4c80') for i in range(6)]; a = np.linspace(np.pi, 0, 15); pen([(250, 200)] + [(271 + 21 * np.cos(t), 172 - 24 * np.sin(t)) for t in a] + [(292, 200)], '3c4c80', 2)                                                                       # the line and the door
    b = np.linspace(0, 1, 17); pen([(106 + 156 * t, 146 - 46 * np.sin(np.pi * t) + 26 * t) for t in b], 'a884e0', 2); pen([(250, 158), (262, 172), (266, 154)], 'a884e0', 2); f32(s); s.glow(320, 180, 640, 380, 'ffe8b8', .12); s.vignette(); return low(f32(s), 340, 360)


def seg(x, y, p, r): d = np.subtract(r, p).astype(float); t = np.clip(((x - p[0]) * d[0] + (y - p[1]) * d[1]) / max(d @ d, 1e-6), 0, 1); return np.hypot(x - p[0] - t * d[0], y - p[1] - t * d[1])


def seven_lines():
    """After everybody has gone she stays for a moment: seven lines of chalk on the wall, and two of them are ticked."""
    s = inside(); s.a = s.a * np.array([.27, .28, .46], np.float32); f32(s); s.glow(330, 190, 560, 420, 'ffb868', .62); f32(s); yy, xx = grid(); n = noise(480, 640, 4, 2, 3); near = np.exp(-(((xx - 330) / 270) ** 2 + ((yy - 190) / 190) ** 2)); c = hx('fff8ec')
    def chalk(p, r, w=3.6): m = (seg(xx, yy, p, r) < w) & (n > .30); s.a[m] = s.a[m] * .12 + (c * (.42 + .58 * near[..., None]))[m] * .88
    for i in range(7):
        x = 340 + 38 * i; chalk((x + 2, 92 + 3 * (i % 3)), (x - 2, 166 - 4 * (i % 2)))
        if i < 2: chalk((x - 13, 192), (x - 4, 206), 3.); chalk((x - 4, 206), (x + 13, 180), 3.)
    f32(s); big(s, q.little('look'), 206, 332, 5); f32(s); s.glow(286, 206, 110, 110, 'ffe8a8', .45); return done(f32(s))


def town_tents():
    """Behind the queue stand their tents. They have been here since spring, and everybody has a place of their own."""
    s = road(.62, name='passback'); [big(s, q.waits(w), x, y, 2, m) for x, y, w, m in ((70, 292, 1, False), (566, 290, 6, True), (150, 306, 4, False))]
    big(s, q.little(), 236, 318, 3); big(s, q.second('please'), 404, 326, 4, True); return done(f32(s), (404, 220, 380, 260, 'fff0c8', .14))


SCENES = dict(horizon='schlange-bis-zum-horizont', after_you='nach-dir', called_me='beide-staunen', last_place='ganz-hinten', turn_round='alle-drehen-sich-um', armbands='schwimmfluegel', nobody_goes='niemand-geht', push_in='vor-dem-tunnel', mouths_open='offene-muender', after_her='alle-hinterher', no_light='kein-licht', there_it_is='licht', logbook='logbuch', seven_lines='sieben-striche')
NAMES = {f'pass_{n}': n for n in SCENES}
ALL = tuple(NAMES)
