"""The stills of the fifty-fifth act: one night on the old ship, a wall of boards, and one knock.

The most important picture is knock_two_fists: the wall is exactly in the middle, his fist on the left, hers on the right. Nobody ever sees who Riva was back then, only light through the cracks."""
from story_jar import *
from story_rusk import _there_
import floorboard, nightlight, scene_knock as KN, ship

for k_, v_ in KN.low.SEA.items(): story_evenfield.MATS.setdefault(k_, v_)


def at_ship(kind='', b=0): KN.low.SCRIPT = 'scene_knock.py'; s = _there_('sleepingship', kind); return soft(s, b) if b else s


def boards_(s, x0=0, x1=640, y1=338, w=74, k=1., light=0., hole=None, seed=3):
    """A wall of boards. light: how much comes through the cracks. hole: a knot hole (x, y, r)."""
    X, Y = XY(); n = noise(480, 640, 60, 3, 71) - .5; m = (X >= x0) & (X < x1) & (Y < y1); i = np.floor((X - x0) / w); u = (X - x0) - i * w; t = .5 + .17 * np.sin(i * 2.7 + seed) + .10 * np.sin(Y / 11 + 6 * n + 3 * np.sin(u / 16 + i * 2)) + .34 * n; s.a[m] = (ramp(clip(t), [(0, '2c2840'), (.5, '54445c'), (1, '8c6c74')]) * k)[m]; c = m & (u < 3.6); s.a[c] = hx('14142c'); s.a[m & (u >= 3.6) & (u < 6)] *= 1.24
    if light: q = m & (np.abs(u - 1.8) < 1.5) & (Y > 26) & (Y < y1 - 14); s.a[q] = hx('ffdc94') * light + s.a[q] * (1 - light)
    for j in range(int((x1 - x0) / w) + 1):
        for y in (34, y1 - 40): [ell_(s, x0 + j * w + d, y, 3, 3, '1c1c34') or ell_(s, x0 + j * w + d - .7, y - .7, 1.6, 1.6, '9ca4c0') for d in (18, w - 14)]
    if hole: x, y, r = hole; ell_(s, x, y, r + 7, r * 1.2 + 8, '3c3048'); ell_(s, x, y, r + 3, r * 1.2 + 3, '1c142c'); ell_(s, x, y, r, r * 1.2, 'ffe4a4')
    f32(s)
    if light: [s.glow(x0 + j * w, 190, 34, 210, 'ffcc80', .16 * light) for j in range(int((x1 - x0) / w) + 1)]; f32(s)
    if hole: s.glow(hole[0], hole[1], 110, 110, 'ffd88c', .5); f32(s)
    return s


def floor_(s, y=338):
    X, Y = XY(); m = Y >= y; s.a[m] = ramp(clip((Y - y) / 120), [(0, '4c4060'), (1, '14142c')])[m]; rect(s, 0, y - 12, 640, y, '14142c'); rect(s, 0, y - 10, 640, y - 2, '64506c'); return f32(s)


def needle_(s, x, y, a=0.):
    """The shadow of a needle with its thread, on the light behind the boards."""
    X, Y = XY(); u, v = np.cos(a), np.sin(a); P = (x + 30 * u, y + 30 * v); s.a[seg(X, Y, (x - 30 * u, y - 30 * v), P) < 2.6] = hx('54304c'); s.a[(np.hypot(X - x + 27 * u, Y - y + 27 * v) < 5.4) & (np.hypot(X - x + 27 * u, Y - y + 27 * v) > 2)] = hx('54304c'); ex, ey = x - 30 * u, y - 30 * v; t = (X - (ex - 66)) / 66; q = (t > 0) & (t < 1) & (np.abs(Y - (ey + 16 * np.sin(np.clip(t, 0, 1) * np.pi))) < 1.6); s.a[q] = hx('54304c'); return f32(s)


HIS, HERS = ('3c2018', '8c5838', 'b07850', 'fffaf0'), ('141c30', '8ca0b8', 'd0dce8', '58687c')


def fist_(s, x, y, d=1, k=1., c=HIS):
    """A fist that knocks. x, y: where the knuckles are. d: 1 it comes from the left, -1 from the right."""
    X, Y = XY(); P = lambda u, v: (x - d * u * k, y + v * k); L = lambda a, b, r, q: s.a.__setitem__(seg(X, Y, P(*a), P(*b)) < r * k, hx(q))
    L((150, 74), (420, 230), 50, c[0]); L((150, 74), (420, 230), 45, c[3]); L((150, 74), (420, 230), 45, c[3]); L((84, 34), (170, 86), 37, c[0]); L((84, 34), (170, 86), 32.4, c[1]); L((126, 58), (150, 74), 43, c[0]); L((126, 58), (150, 74), 38, c[3])
    L((58, -8), (72, 38), 48, c[0]); L((58, -8), (72, 38), 43, c[1])
    for i in range(4): v = -40 + 27 * i; L((20 + 3 * abs(i - 1.4), v), (54, v + 8), 17, c[0]); L((20 + 3 * abs(i - 1.4), v), (54, v + 8), 13, c[2]); L((22 + 3 * abs(i - 1.4), v - 5), (46, v + 1), 3.4, 'e0a878' if c is HIS else 'ffffff')
    L((82, 6), (40, 56), 18, c[0]); L((82, 6), (40, 56), 14, c[1]); L((80, 3), (44, 46), 4, c[2]); return f32(s)


def knock_opened_it_last_night():
    """She has opened it, by herself."""
    s = galley_(.7, 6); dim(s, .84); s.glow(400, 210, 190, 170, 'ffecb8', .42); f32(s); pic(s, rn('rest', 1), 214, 384, 5); table_edge(s, 300); glass_(s, 408, 340, 104, 126, 'ship', '7c74b4', shut=False); X, Y = XY(); rect(s, 490, 326, 570, 344, '1c2434'); rect(s, 493, 329, 567, 341, '7c74b4'); rect(s, 493, 329, 567, 332, 'b4acdc'); return done(f32(s))


def knock_the_pipe_isnt():
    """He puts the spoon down."""
    s = galley_(.7, 6); dim(s, .86); pic(s, tn('rest', 1), 130, 380, 5); pic(s, rn('rest', 1), 516, 378, 5, True); table_edge(s, 300); spoon_(s, 226, 330, 64, .3); dotted(s, 116, 356, 1.5); glass_(s, 352, 342, 66, 80, 'ship', '7c74b4', shut=False); return done(f32(s))


def knock_she_holds_it_out():
    """She does not ask."""
    s = galley_(.6, 6); dim(s, .78); s.glow(320, 220, 180, 160, 'ffecb8', .5); f32(s); pic(s, rn('rest', 1), 156, 392, 5); pic(s, tn('rest', 1), 506, 394, 5, True); glass_(s, 320, 296, 88, 106, 'ship', '7c74b4', shut=False); X, Y = XY(); [s.a.__setitem__(seg(X, Y, (262, 262 + 12 * i), (288, 264 + 11 * i)) < r, hx(c)) for i in range(3) for r, c in ((8, '1c2434'), (5.6, 'a8b8c8'))]; return done(f32(s))


def knock_all_thirteen_parts():
    """The old ship at night, and everything is still in its place."""
    s = Stage(); X, Y = XY(); n = noise(480, 640, 100, 3, 57) - .5; s.a[:] = ramp(clip(Y / 330 + .1 * n), [(0, '0c1030'), (.6, '2c3870'), (1, '6c70a4')]); r = np.random.default_rng(7); [rect(s, x, y, x + 2, y + 2, 'fff8e0') for x, y in zip(r.integers(0, 640, 70), r.integers(0, 230, 70))]; ell_(s, 540, 76, 38, 38, 'f4f0dc'); ell_(s, 528, 66, 9, 7, 'd0ccc4'); ell_(s, 552, 90, 7, 6, 'd0ccc4'); f32(s); s.glow(540, 76, 170, 150, 'c8d8ff', .4); f32(s)
    m = Y > 292 + 10 * np.sin(X / 120); s.a[m] = ramp(clip((Y - 292) / 90), [(0, '3c4c74'), (1, '141c3c')])[m]; f32(s); a = np.array(ship.finish(ship.ship(ship.ALL, turn=0, name=True))); im = np.asarray(Image.fromarray(a).resize((a.shape[1] * 2, a.shape[0] * 2), 0)).copy(); im[..., :3] = np.uint8(im[..., :3] * np.array([.62, .68, .92])); y = np.nonzero((im[..., 3] > 0).any(1))[0].max(); x = np.nonzero((im[..., 3] > 0).any(0))[0]; pic(s, (im, (x.min() + x.max()) // 2, y), 306, 326, 1)
    s.glow(300, 210, 200, 60, 'ffd890', .20); pic(s, tn('rest', 1), 60, 344, 1); pic(s, rn('rest', 1), 98, 343, 1); return done(f32(s))


def knock_thats_my_whole_job():
    """Creak."""
    s = at_ship(); pic(s, foe(floorboard, 'creaks', 0), 480, 344, 3); return done(f32(pair(s, 74)))


def knock_i_heard_it():
    """A wall of boards. Behind it somebody sews."""
    s = Stage(); boards_(s, light=.85); floor_(s); lit_(s, 474, 150); needle_(s, 474, 150, -.5); pic(s, rn('rest', 1), 90, 348, 3); pic(s, tn('rest', 1), 200, 350, 3); return done(f32(s))


def lit_(s, x, y, r=96):
    """Where the lamp stands close behind the boards, they let the light through."""
    X, Y = XY(); d = np.hypot((X - x) / (r * 1.35), (Y - y) / r); a = clip(1.15 - d)[..., None] * .82; u = X % 74; a = a * np.where(u < 3.6, 1, .74)[..., None]; s.a[:] = s.a * (1 - a) + hx('ffd488') * a; return f32(s)


def knock_his_fist():
    """It works only one single time."""
    s = Stage(); boards_(s, light=.85, w=92); floor_(s); X, Y = XY(); s.a[:] = s.a * (.7 + .5 * clip(X / 640))[..., None]; f32(s); s.glow(430, 170, 200, 170, 'ffd488', .30); f32(s); fist_(s, 380, 172, 1, 1.02); return done(f32(s))


def knock_the_sewing_stops():
    """The needle stands still."""
    s = Stage(); boards_(s, light=.9); floor_(s); lit_(s, 320, 166, 130); needle_(s, 330, 170, -1.5708); return done(f32(s))


def knock_the_very_same_second():
    """There is a knot hole in the wood, and light falls out of it."""
    s = Stage(); boards_(s, light=.8, w=92, hole=(452, 148, 17)); floor_(s); X, Y = XY(); dy = np.abs(Y - 148 - (452 - X) * .02); q = clip(1 - dy / (14 + (452 - X) * .22)) * (X < 436) * clip((X - 230) / 200); s.a[:] = s.a * (1 - .4 * q[..., None]) + hx('ffe4a4') * .4 * q[..., None]; f32(s); pic(s, rn('rest', 1), 222, 396, 5); return done(f32(s))


def costume_(s, x, y, k=1.):
    """One of her costumes on a hanger: a postman's coat for the next morning."""
    P = lambda *q: [(x + a * k, y + b * k) for a, b in q]; X, Y = XY(); a = lambda w, h, t, g: (np.abs(X - x) < (w + (Y - y) / k * t) * k + g) & (Y > y - g) & (Y < y + h * k + g)
    s.a[(np.abs(np.hypot(X - x, Y - y + 22 * k) - 8 * k) < 2.4) & ((X > x) | (Y < y - 22 * k))] = hx('1c1c30'); [s.a.__setitem__(seg(X, Y, (x, y - 13 * k), (x + d * 44 * k, y + 8 * k)) < 3.4, hx('6c4430')) for d in (-1, 1)]
    for g, c in ((4, '1c1c30'), (0, '3c6494')): s.a[a(38, 116, .16, g)] = hx(c); [s.a.__setitem__(seg(X, Y, (x + d * 36 * k, y + 14 * k), (x + d * 58 * k, y + 80 * k)) < 11 * k + g, hx(c)) for d in (-1, 1)]
    s.a[(np.abs(X - x) < 1.6) & (Y > y) & (Y < y + 116 * k)] = hx('24406c'); [ell_(s, x + 9 * k, y + (22 + 24 * i) * k, 4 * k, 4 * k, 'f0c050') for i in range(4)]; rect(s, x - 30 * k, y + 26 * k, x - 12 * k, y + 38 * k, 'fff4d8'); return f32(s)


def knock_two_fists():
    """The same second on both sides of the wall."""
    s = Stage(); X, Y = XY(); n = noise(480, 640, 80, 3, 73) - .5; s.a[:] = np.where((X < 320)[..., None], ramp(clip(Y / 420 + .14 * n), [(0, '1c2448'), (1, '3c4870')]), ramp(clip(Y / 420 + .14 * n), [(0, 'b87850'), (.5, 'e0a468'), (1, '9c6048')])); f32(s); s.glow(120, 70, 150, 120, 'a8bcf0', .3); f32(s); costume_(s, 566, 60, 1.); s.a[320:, 320:] *= .9; k = soft(Stage(), 0); q = s.a.copy(); soft(s, 3); s.glow(470, 110, 210, 190, 'ffe0a0', .3); f32(s)
    rect(s, 296, 0, 344, 480, '14142c'); m = (X > 300) & (X < 340); t = .5 + .16 * np.sin(Y / 9 + 5 * n + np.sin(X / 5)) + .3 * n + (X - 320) / 90; s.a[m] = ramp(clip(t), [(0, '3c3048'), (.5, '7c5c64'), (1, 'd09c78')])[m]; [rect(s, 296, y, 344, y + 3, '14142c') for y in (92, 262)]; f32(s)
    fist_(s, 292, 178, 1, .9); fist_(s, 348, 178, -1, .9, HERS); [s.a.__setitem__(seg(X, Y, (320 + a * d, 178 + b * d), (320 + a * e, 178 + b * e)) < 2.6, hx('fff4d0')) for a, b in ((0, -1), (.5, -.9), (-.5, -.9)) for d, e in ((88, 106),)]; return done(f32(s))


def knock_the_bolt():
    """A bolt goes back, and the door stays shut."""
    s = Stage(); boards_(s, 0, 640, 480, 92, 1.7); X, Y = XY(); s.a[:] = clip(s.a * np.array([1.16, .94, .72])); f32(s); s.glow(320, 170, 330, 230, 'ffcf88', .28); f32(s); rect(s, 398, 0, 408, 480, '14142c'); rect(s, 0, 28, 398, 54, '14142c'); rect(s, 0, 31, 398, 51, 'b08058'); rect(s, 0, 31, 398, 36, 'e0b484')
    rect(s, 176, 142, 380, 206, '14142c'); rect(s, 180, 146, 376, 202, '58688c'); rect(s, 180, 146, 376, 151, '9cb0d0'); rect(s, 438, 142, 500, 206, '14142c'); rect(s, 442, 146, 496, 202, '58688c'); rect(s, 442, 146, 496, 151, '9cb0d0'); rect(s, 438, 160, 480, 188, '14142c')
    rect(s, 136, 158, 344, 190, '14142c'); rect(s, 140, 162, 340, 186, 'c4d0e0'); rect(s, 140, 162, 340, 168, 'ffffff'); rect(s, 200, 156, 226, 192, '14142c'); rect(s, 203, 159, 223, 189, '58688c'); rect(s, 316, 156, 336, 192, '14142c') ; rect(s, 319, 159, 333, 189, '58688c'); rect(s, 262, 128, 284, 176, '14142c'); rect(s, 266, 132, 280, 174, 'f0c050'); ell_(s, 273, 126, 15, 15, '14142c'); ell_(s, 273, 126, 11.6, 11.6, 'f0c050'); ell_(s, 269, 122, 4, 4, 'fffbe0')
    [s.a.__setitem__(seg(X, Y, (120 - 14 * i, 164 + 10 * i), (104 - 14 * i, 164 + 10 * i)) < 1.8, hx('fff4d0')) for i in (0, 1, 2)]; return done(f32(s))


def knock_only_ever_heard_one():
    """She puts her hand on the wood."""
    s = Stage(); boards_(s, light=.7, w=92, hole=(560, 120, 12)); floor_(s); pic(s, rn('rest', 1), 196, 396, 5); X, Y = XY(); H = lambda a, b, r, c: s.a.__setitem__(seg(X, Y, a, b) < r, hx(c))
    for r, c in ((23, '141c30'), (19, '8ca0b8')): H((246, 300), (352, 236), r, c)
    for r, c in ((30, '141c30'), (26, 'b8c8d8')): H((364, 222), (372, 208), r, c)
    for x, y in ((342, 160), (364, 148), (386, 154), (404, 170)): [H((366 + (x - 366) * .5, 206), (x, y), r, c) for r, c in ((9.6, '141c30'), (6.4, 'd0dce8'))]
    [H((352, 224), (326, 200), r, c) for r, c in ((9.6, '141c30'), (6.4, 'd0dce8'))]; return done(f32(s))


def knock_logbook():
    """The answer took a little longer."""
    s = paper_(Stage()); s.a = s.a * .95; f32(s); [write(s, t, 84, 104 + 54 * i, 11, '3c4c8c', 550 + i, k=2.2) for i, t in enumerate(('One knock. The answer', 'took a little longer.'))]; X, Y = XY(); rect(s, 470, 226, 478, 330, '3c4c8c')
    for d in (-1, 1): ell_(s, 474 + 44 * d, 278, 27, 23, '3c4c8c'); ell_(s, 474 + 44 * d, 278, 23, 19, 'f4e8cc'); [ell_(s, 474 + 23 * d, 264 + 9 * i, 6, 5, '3c4c8c') for i in range(4)]; [s.a.__setitem__(seg(X, Y, (474 + 66 * d, 278 + e), (474 + 100 * d, 284 + e)) < 2, hx('3c4c8c')) for e in (-12, 12)]
    return end_page(f32(s))


def knock_still_with_me():
    """Night on board. An empty jar with a label stands on the shelf."""
    s = galley_(.2, 4); dim(s, .66); X, Y = XY(); s.glow(250, 160, 230, 190, 'a8bcf0', .34); f32(s); rect(s, 90, 226, 420, 246, '14142c'); rect(s, 94, 229, 416, 242, '8c6450'); rect(s, 94, 229, 416, 233, 'c89c7c'); glass_(s, 236, 226, 116, 140, '', '8ca0b8', label=False); rect(s, 186, 176, 288, 212, '6c5040'); rect(s, 189, 179, 285, 209, 'fff4d8'); f32(s); write(s, 'Case 1', 200, 199, 8, '3c4468', 560, k=1.7); pic(s, emil_('stand', 0), 500, 344, 3); return low(f32(s))


ORDER = 'opened_it_last_night:gestern-nacht the_pipe_isnt:das-rohr-nicht she_holds_it_out:sie-haelt-es-ihm-hin all_thirteen_parts:alle-dreizehn thats_my_whole_job:das-ist-mein-beruf i_heard_it:ich-habe-es-gehoert his_fist:seine-faust the_sewing_stops:das-naehen-hoert-auf the_very_same_second:in-derselben-sekunde two_fists:zwei-faeuste the_bolt:der-riegel only_ever_heard_one:nur-eins logbook:das-logbuch still_with_me:noch-bei-mir'
SCENES = {f'knock_{a}': b for a, b in (q.split(':') for q in ORDER.split())}
NAMES = {n: n for n in SCENES}


if __name__ == '__main__':
    import sys
    for n in sys.argv[1:] or SCENES: globals()[n]().save(NAMES[n])
