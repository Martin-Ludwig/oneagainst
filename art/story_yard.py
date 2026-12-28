"""The stills of the twentieth act: one yard, two ships that were made in it, and she who made them.

What counts lies above y 335, for below it stands what is said. Foundry Mother never looks angry here: her eyes are soft, and the
fire is only bright. The hand fits into the dent of our ship, because she once carried it while it was still warm."""
import functools
import numpy as np
from PIL import Image
import hero, hopper, mother, nightwatch, scene_low as L, scene_yard as Y, story_moor as M, village
from clock import drum
from raster import Canvas, bezier, hexc, rot, slab
from scene import blur, noise, ramp
from stage import *
from story import big, place
from story_august import rect
from story_evenfield import her, hum, made, tie
from story_low import grid
from story_moor import FINGERS, NONE, board, dish, sky, stars
from story_passage import HF, done, low, of, seg
from story_post import f32
from story_yesterday import clip, paper, planks, write
from yard import YARD
import story_evenfield

story_evenfield.MATS |= {k: v for k, v in YARD.items() if k not in story_evenfield.MATS}
riva, mouse = M.riva, M.mouse; CALM = dict(sheathed=True, bare=True)
def tau(pose='rest', i=1, draw=None, **kw): return (draw or hero.draw_rope)(of(HF, pose, i, hero.stills()) | CALM | kw)[0], hero.OX, hero.H - hero.OY
def smock(pose='rest', i=1, **kw): return tau(pose, i, hero.draw_smock, **kw)
def scorch(pose='rest', i=1, **kw): return tau(pose, i, hero.draw_scorch, **kw)
def mum(an='idle', i=0, **kw): p = mother.at_home()[an]; return mother.draw(p[min(i, len(p) - 1)] | kw)[0], mother.OX, mother.H - mother.OY
def watch(an='idle', i=0, **kw): return nightwatch.draw(nightwatch.frames()[an][i] | kw)[0], nightwatch.OX, nightwatch.H - nightwatch.OY
def little(): return hopper.draw(hopper.frames('hopper')['idle'][0])[0], hopper.KINDS['hopper']['size'][2], hopper.KINDS['hopper']['size'][1] - hopper.KINDS['hopper']['size'][3]
WARM = np.array([1.06, .92, .82], np.float32)


# ---------------------------------------------------------------- what comes again and again

@functools.cache
def far(kind):
    if kind == 'hall': img = blur(clip(Y.hall(False)), .5)
    if kind == 'evening': img = L.sky((0, '2c3c70'), (.3, '50609c'), (.55, '9484b0'), (.72, 'dca8a8'), (.84, 'f4c8a0'), (1, '8c7c9c')); L.stars(img, 40, 70, 5); Y.works(img, 40, 230, '4c4878'); m = L.YY > 230; img[m] = ramp(clip(.70 - (L.YY - 230) / 130 + .2 * (noise(L.H, L.W, 50, 3, 4) - .5)), [(0, '6c5868'), (1, 'd4b4a4')])[m]
    a = np.dstack([np.concatenate([img[19::-1], img]), np.ones((320, 720))]); return np.kron(clip(a[::2, ::2]), np.ones((2, 2, 1))).astype(np.float32)


def hall(ships=False, show=NONE, bright=0.):
    s = f32(place('furnace', rays=.2, show=show, far=None if ships else far('hall')))
    if bright: s.glow(320, 126, 560, 420, 'ffb050', bright); f32(s)
    return s


def open_air(kind='evening'):
    s = Stage(); a = far(kind); s.a[:] = 0; s.a[:320] = a[:320, 40:680, :3]; s.a[320:] = a[319, 40:680, :3]; return f32(s)


def smith():
    """The smith without a hammer. He has taken his cap off and does not know what to do with his hands."""
    kept = village.CELL; village.CELL = (72, 76); c = None
    try:
        c = Canvas(72, 76, 36, 5, yaw=16, pitch=9)
        for x in (-3.8, 3.8): c.tube([(x, 1, 0), (x, 10, 0)], [3, 3.2], 'bark'); c.blob((x, 1.6, 1.6), (3.4, 2, 4.2), 'leather')
        c.hull((0, 19, 0), drum(10, 11.6, 12, 8.6), 'linen'); c.hull((0, 16.6, 9.6), slab(6, 8.4, 1.4, 1.6), 'leather'); c.blob((0, 36, 1), (8.8, 8.6, 8.6), 'skin'); c.blob((0, 34.4, 9.6), (1.9, 1.7, 1.6), 'skin')
        for x in (-1, 1): c.dot((3.2 * x, 37, 9.8), 2, 3, hexc('241c2c')); c.tube([(1.6 * x, 41, 9.4), (5.4 * x, 39.8, 8.6)], [.8], 'bark')
        c.blob((0, 30, 7.2), (6.6, 6, 3.6), 'bark'); c.blob((0, 41, -1.4), (9.6, 6.2, 8.6), 'bark'); [c.blob((8 * x, 36, 0), (2.2, 4.4, 4), 'bark', new=False) for x in (-1, 1)]
        for x in (-1, 1): c.tube([(9.6 * x, 26, 1), (13.4 * x, 18, 6), (5 * x, 17, 13)], [3.8, 3], 'skin'); c.blob((4.6 * x, 17, 13.6), 2.9, 'skin')
        c.hull((0, 18.6, 15), drum(2.8, 6.4, 14, 4.6), 'blue'); c.hull((0, 15.4, 16), drum(.8, 7, 14), 'blue'); return village.done(c)
    finally: village.CELL = kept


def clay(i, k=1.):
    """One of the seven small ships of clay. Each has a shape of its own, the first is square and the second is round."""
    def paint(c):
        c.tube([(0, 0, 0), (0, 5, 0)], [2.6], 'pine'); c.hull((0, 1, 0), drum(1, 8, 14), 'pine')
        if i == 0: c.hull((0, 11, 0), slab(17, 6, 7, 3), 'clay'); c.hull((-3, 18.6, 0), slab(7, 2, 5, 1), 'clay'); c.hull((-15, 19, 0), slab(3, 4, 1.6, 1), 'clay')
        if i == 1: c.blob((0, 12, 0), (18, 8, 9), 'clay'); c.blob((0, 20, 0), (8, 4, 6), 'clay'); c.tube([(17, 13, 0), (23, 18, 0)], [2.4, 1.2], 'clay')
        if i == 2: c.blob((0, 11, 0), (21, 5, 6), 'clay'); c.hull((-15, 17, 0), slab(2.6, 6, 1.4, 1), 'clay'); c.hull((3, 16, 0), slab(4, 2, 3, 1), 'clay')
        if i == 3: [c.blob((x, 11 + abs(x) * .1, 0), (8, 7, 7), 'clay') for x in (-12, 0, 12)]; c.hull((0, 19, 0), drum(2.4, 3, 12), 'clay')
        if i == 4: c.blob((2, 13, 0), (11, 11, 9), 'clay'); c.hull((-12, 10, 0), slab(4, 3, 3, 1), 'clay'); [c.hull((x, 24, 0), drum(2.4, 1.8, 10), 'clay') for x in (-2, 5)]
        if i == 5: c.blob((0, 9, 0), (19, 5, 8), 'clay'); c.tube([(0, 12, 0), (0, 28, 0)], [1.4], 'clay'); c.hull((5, 21, 0), slab(5, 5.4, .8, 1), 'clay')
        if i == 6: c.hull((0, 9, 0), slab(15, 4, 8, 3), 'clay'); c.blob((0, 14, 0), (18, 3.4, 9.4), 'clay'); c.hull((-2, 20, 0), slab(8, 4, 5, 1), 'clay'); c.hull((-2, 25, 0), slab(9.4, 1.2, 6, .6), 'clay'); c.hull((-6, 30, 0), drum(4, 2, 12, 2.6), 'clay'); c.hull((-17, 21, 0), slab(2, 6, 1.2, .8), 'clay'); [c.mark((x, 20 + a, 5.6 + b * 0), hexc('6c3c30'), 3) for x in (-7, -2, 3) for a in np.arange(-1.4, 1.5, .4) for b in (0,)] if k == 1 else [c.blob((x, 20, 5), (1.7, 1.9, .8), 'dark') for x in (-7, -2, 3)]
        a = {0: 18, 1: 16, 2: 20, 3: 18, 4: 13, 5: 18, 6: 16}[i]
        if i == 6: c.tube([(9, 11.4 + 6.6 * np.cos(t), 10.4 * np.sin(t)) for t in np.linspace(-.2, 2.9, 13)], [.7], 'hemp'); c.tube([(9, 6, 9.8), (11, 2, 11.6), (8, -3, 12), (11, -7, 12)], [.7], 'hemp'); [c.tube([(11, -7, 12), (11 + d, -10, 12)], [.5, .3], 'hemp') for d in (-2, 0, 2)]; return
        P = [(-a * .5, 9, 9), (-a * .55, 2, 11), (-a * .5 + 1, -5, 11.6)]; c.tube(P, [.8], 'hemp')
        if i < 6: c.hull((-a * .5 + 2, -9, 12), slab(6.4, 3.8, .5, .8), 'creamp'); [c.mark((-a * .5 + 2 + x, -8 - 2.4 * j, 12.8), hexc('6c5468'), 3) for j in range(2) for x in np.arange(-4, 4.1 - 2 * j, .5)]
    return made(int(62 * k), int(58 * k), paint, -14, 8, int(20 * k), k)


def dug(s, x, w, y=292):
    """A hollow in the sand with a frame of iron, high enough to hide the feet of what lies in it."""
    yy, xx = grid(); n = noise(480, 640, 7, 2, 3); m = (np.abs(xx - x) < w) & (yy > y - 16 + 5 * np.sin(xx / 14)) & (yy < y + 6); s.a[m] = ramp(clip(.75 - (yy - y + 16) / 50 + .3 * (n - .5)), [(0, 'a87c5c'), (1, 'f0cc98')])[m]
    rect(s, x - w - 10, y - 2, x + w + 10, y + 34, '241c34'); rect(s, x - w - 8, y, x + w + 8, y + 32, '54465c'); rect(s, x - w - 8, y, x + w + 8, y + 6, 'a48c94'); rect(s, x - w - 8, y + 26, x + w + 8, y + 32, '3c3048'); [rect(s, a, y + 13, a + 6, y + 19, 'd8ac78') for a in range(int(x - w + 8), int(x + w - 8), 34)]; return f32(s)


# ---------------------------------------------------------------- arrival

def hums():
    """She sits before the furnace and hums. Our ship has landed beside her, and neither of them says a word."""
    s = hall(); big(s, tie(), 78, 326, 2); big(s, mum('hum'), 456, 326, 3, tint=WARM); f32(s); return done(hum(s, 300, 92, 1.1), (320, 126, 420, 320, 'ffb050', .16))


def square_one():
    """She looks at the ship as one looks at a child that has grown."""
    s = hall(); big(s, tie(), 22, 354, 3); big(s, mum('idle', 1, lean=8, handN=(-8, 22, 44)), 500, 330, 3, tint=WARM); return done(f32(s), (320, 126, 420, 320, 'ffb050', .10))


def hand_in_dent():
    """Her hand in the dent of our ship. It fits exactly."""
    s = M.keel(False); yy, xx = grid(); cx, cy = 330, 176; under = yy > 286 - ((xx - 330) / 30.) ** 2 * .9 + 2; s.a[under] = (blur(hall().a, 2) * .62)[under]; d = np.hypot((xx - cx) / 1.12, yy - cy) - 40
    for x, y, _ in FINGERS: d = np.minimum(d, seg(xx, yy, (cx + x * .5, cy + y * .3), (cx + x * 1.05, cy + y * 1.12)) - 12.5)
    d = np.minimum(d, seg(xx, yy, (cx + 26, cy + 16), (cx + 82, cy - 8)) - 13); arm = np.where(yy > cy + 20, np.abs(xx - cx - (yy - cy) * .16) - 31 - (yy - cy - 20) * .10, 99); q = np.minimum(d + 1, arm); rim = (d < 9) & (d > 0) & (arm > 0); side = np.gradient(d)[0] + .8 * np.gradient(d)[1]; s.a[rim] = clip(s.a[rim] * (1 + .42 * side * (1 - d / 9))[rim][:, None])
    s.a[np.roll(q < 2, 5, 0) & (q > 0)] *= .62; m = q < 0; h = 1 - np.exp(np.minimum(q, 0) / 10); g = np.gradient(h); f = noise(480, 640, 5, 2, 8) - .5; n = noise(480, 640, 40, 3, 4) - .5; v = clip(.40 + .10 * h + 3.4 * g[0] + 2.2 * g[1] + .10 * n + .10 * f)
    s.a[m] = ramp(v, [(0, '1c1828'), (.35, '3c3448'), (.6, '645868'), (.85, '9c8c94'), (1, 'dcc4b8')])[m]; f32(s); s.a[(np.abs(q) < 1.6)] = hx('140e1c')
    for x, y, _ in FINGERS:                                                   # two joints on every finger, through which one sees that she is warm
        for t in (.52, .80): a, b = cx + x * (.5 + .55 * t), cy + y * (.3 + .82 * t); L_ = np.hypot(x, y); u = (xx - a) * x / L_ + (yy - b) * y / L_; w = np.abs(-(xx - a) * y / L_ + (yy - b) * x / L_); k = (np.abs(u) < 2.2) & (w < 9.6) & m; s.a[k] = hx('ff9c3c'); s.a[(np.abs(u) < .9) & (w < 7) & m] = hx('ffe49c')
    for x, y in ((-24, -8), (-6, -16), (14, -14), (30, -4)): k = np.hypot(xx - cx - x, yy - cy - y); s.a[k < 5] = hx('241c2c'); s.a[k < 3.6] = hx('a8949c'); s.a[(k < 3.6) & (yy < cy + y - 1)] = hx('e4d0c4')
    for y, w in ((66, 8), (128, 8)): k = m & (np.abs(yy - cy - y) < w); s.a[k] = ramp(clip(.7 - (xx - cx + 30) / 90), [(0, '6c3c1c'), (.5, 'd89034'), (1, 'ffe49c')])[k]; k = m & (np.abs(np.abs(yy - cy - y) - w) < 1.4); s.a[k] = hx('241424')
    f32(s); s.glow(cx, cy, 300, 260, 'ff9c50', .16); return low(f32(s))


def your_mother():
    """Tau and Riva look from the hand to the ship and back."""
    s = hall(); big(s, tie(legs=False), 610, 240, 3); f32(s); big(s, riva('rest', 1), 118, 334, 4); big(s, tau('rest', 1, nod=-8), 268, 334, 4); return done(f32(s), (320, 126, 420, 320, 'ffb050', .10))


def rivets():
    """The smith has taken off his cap."""
    s = hall(); big(s, mum('sit', 1), 566, 326, 3, tint=WARM); f32(s); big(s, riva('rest', 1), 66, 334, 4); big(s, tau('rest', 1), 176, 334, 4); big(s, smith(), 336, 334, 4, True); return done(f32(s))


def not_a_word():
    """She bends down to our ship. Its light is on, for it is speaking."""
    s = hall(); big(s, tie(), 60, 372, 4); f32(s); s.glow(236, 170, 200, 160, 'ffe0a0', .22); f32(s); big(s, mum('laid', 0, lean=17, lids=.1, big=0., handF=(34, 30, -38), handN=(4, 16, 46)), 520, 338, 4, tint=WARM); return done(f32(s))


def pour_again():
    """She has stood up, and the furnace behind her becomes brighter."""
    s = hall(bright=.62); yy, xx = grid(); d = np.hypot(xx - 320, (yy - 126) * 1.05); r = clip(1.08 - d / 190); s.a = s.a * (1 - .5 * r[..., None]) + hx('ffdc80') * .5 * r[..., None]; a = np.arctan2(yy - 126, xx - 320); m = (np.sin(a * 11) > .55) & (d > 80); s.a[m] = clip(s.a[m] * (1 + .22 * np.exp(-d[m] / 220))[:, None]); f32(s)
    big(s, mum('ladle', 0, lids=.2), 500, 334, 3, tint=np.array([.98, .80, .72], np.float32)); return done(f32(s), (320, 126, 640, 420, 'ff9838', .2))


def apron_on():
    """Tau pulls the cloth tighter. Both wear an apron now as well, since it is hot here."""
    s = hall(bright=.34); big(s, riva('rest', 1), 452, 334, 4, True); big(s, smock('cloth', 1, eyes='open'), 226, 344, 5); return done(f32(s), (320, 126, 520, 380, 'ffa040', .10))


# ---------------------------------------------------------------- the seven

def heap_of(s, dark_=.62): s.a = blur(s.a, 2.4) * dark_; return f32(s)


def seven_models():
    """Seven little ships of clay stand on a board, each with a string."""
    s = heap_of(f32(place('slag_heap', rays=.3))); s.glow(320, 150, 640, 330, 'ffd8a0', .26); f32(s); board(s, 40, 600, 164, 14); board(s, 40, 600, 304, 14)
    for i in range(7): x, y = ((110, 164), (250, 164), (390, 164), (530, 164), (180, 304), (320, 304), (460, 304))[i]; big(s, clay(i), x, y, 3)
    return done(f32(s))


def empty_string():
    """The seventh, turned round. There is a string, and nothing hangs from it."""
    s = heap_of(f32(place('slag_heap', rays=.3)), .5); s.glow(330, 170, 560, 360, 'ffd8a0', .34); f32(s); board(s, 60, 580, 262, 20)
    for i, x in ((4, 96), (5, 556)): big(s, clay(i), x, 262, 2, tint=np.array([.6, .56, .66], np.float32))
    f32(s); big(s, clay(6, 2.2), 326, 264, 3); return done(f32(s))


def form(size=1., full=True):
    """The mould that the smith brings: two halves, each with a round hollow the size of a skill, and a channel from the one to the other."""
    s = size
    def paint(c):
        T = rot('x', -14)
        for i, x in enumerate((-27, 27)):
            c.hull((x, 23, 0), slab(23, 22, 4, 3), 'pine', R=T); f = lambda a, b, d: np.array([x, 23, 0]) + T @ np.array([a, b, d], float); c.hull(f(0, 0, 4), drum(.8, 17.4, 32), 'castm', R=T @ rot('x', 90)); c.hull(f(0, 0, 5), drum(.6, 15, 32), 'hot' if i == 0 and full else 'dark', R=T @ rot('x', 90)); [c.blob(f(19 * u, 18 * v, 4.4), 1.7, 'brass') for u in (-1, 1) for v in (-1, 1)]
        P = [np.array([a, 23, 0]) + T @ np.array([0, 0, 6.6]) for a in (-13, 13)]; c.tube(P, [4.4], 'castm'); c.tube([P[0] + T @ np.array([-1, 0, 3]), P[0] * .45 + P[1] * .55 + T @ np.array([0, 0, 3])], [2.4], 'hot'); c.tube([P[0] * .45 + P[1] * .55 + T @ np.array([0, 0, 2.6]), P[1] + T @ np.array([1, 0, 2.6])], [2.4], 'dark')
    return made(int(116 * s), int(60 * s), paint, 0, 8, int(8 * s), s)


def mould():
    """The smith brings a mould on board: what is on the left flows to the right."""
    from story_yesterday import galley
    s = f32(galley()); big(s, M.small_table(), 392, 340, 5); f32(s); big(s, form(), 392, 232, 3); s.glow(312, 160, 190, 170, 'ffb050', .4); f32(s); big(s, smith(), 150, 336, 4); return done(f32(s))


def plan_(s, x0, y0, x1, y1):
    yy, xx = grid(); n = noise(480, 640, 60, 3, 5) - .5; rect(s, x0 - 3, y0 - 3, x1 + 3, y1 + 3, '142858'); m = (xx >= x0) & (xx < x1) & (yy >= y0) & (yy < y1); w = (x1 - x0) / 4; i = np.floor((xx - x0) / w); s.a[m] = (np.where((i % 2 == 0)[..., None], hx('3c74c8'), hx('3468b8')) * (1 + .14 * n[..., None]))[m]
    for g in range(x0 + 20, x1, 40): rect(s, g, y0, g + 1, y1, '5088d8')
    for g in range(y0 + 20, y1, 40): rect(s, x0, g, x1, g + 1, '5088d8')
    return f32(s)


def pen(s, pts, col='f4faff', w=2.): yy, xx = grid(); [s.a.__setitem__(seg(xx, yy, p, q) < w, hx(col)) for p, q in zip(pts, pts[1:])]


def table_first():
    """The plan, unfolded. Round the table the ship is drawn, and in the margin stands a note in her own writing."""
    s = planks(Stage()); s.a = s.a * .5; f32(s); plan_(s, 30, 22, 610, 400); a = np.linspace(0, 6.284, 49); cx, cy = 236, 176
    pen(s, [(cx + 176 * np.sign(np.cos(t)) * abs(np.cos(t)) ** .7, cy + 92 * np.sign(np.sin(t)) * abs(np.sin(t)) ** .8) for t in a], 'b8d8fc', 1.7); pen(s, [(cx - 176, cy), (cx - 198, cy - 46), (cx - 158, cy - 40)], 'b8d8fc', 1.7); pen(s, [(cx - 176, cy), (cx - 198, cy + 46), (cx - 158, cy + 40)], 'b8d8fc', 1.7)
    for x in (-116, 116): pen(s, [(cx + x + 15 * np.cos(t), cy - 26 + 15 * np.sin(t)) for t in a[::4]], 'b8d8fc', 1.5)
    pen(s, [(cx - 66, cy + 4), (cx + 66, cy + 4), (cx + 66, cy + 14), (cx - 66, cy + 14), (cx - 66, cy + 4)], w=2.6); [pen(s, [(cx + x, cy + 14), (cx + x, cy + 58)], w=2.6) for x in (-52, 52)]                                     # the table is drawn more firmly than anything else
    for x in (-88, 88): d = np.sign(x); pen(s, [(cx + x + 14 * d, cy - 4), (cx + x + 14 * d, cy + 58)]); pen(s, [(cx + x + 14 * d, cy + 28), (cx + x - 12 * d, cy + 28), (cx + x - 12 * d, cy + 58)])
    paper(s, 422, 62, 602, 236, 'fbf0d4', (), 5)
    for j, l in enumerate(('Table in', 'the middle,', 'for talking.')): write(s, l, 438, 112 + 42 * j, 12.6, '8c4434', 4 + j, k=2.8)
    pen(s, [(418, 190), (372, 206), (318, 194)], 'fcd890', 2.4); pen(s, [(334, 188), (318, 194), (330, 206)], 'fcd890', 2.4); f32(s); s.glow(300, 170, 640, 380, 'ffe8b8', .10); s.vignette(); return low(f32(s))


DIGITS = {1: [[(0, .75), (.3, 1), (.3, 0)]], 2: [[(0, .8), (.25, 1), (.6, .8), (.5, .5), (0, 0), (.65, 0)]], 3: [[(0, .9), (.4, 1), (.6, .75), (.25, .53), (.65, .3), (.4, 0), (0, .08)]], 4: [[(.45, 0), (.45, 1), (0, .35), (.7, .35)]], 5: [[(.6, 1), (.1, 1), (.05, .55), (.45, .6), (.65, .3), (.4, 0), (0, .06)]], 6: [[(.5, 1), (.12, .6), (.05, .25), (.3, 0), (.6, .2), (.45, .5), (.08, .35)]]}
def no_number():
    """The list of the Night Watch. Six numbers, and four of them still say: not yet. Below the sixth there is room for one more line."""
    s = open_air(); s.a = blur(s.a, 3) * .5; f32(s); s.glow(320, 170, 620, 420, 'ffd890', .4); f32(s); paper(s, 168, 16, 472, 330, 'fbf0d4', (), 5)
    for i in range(7): rect(s, 192, 62 + 40 * i, 448, 64 + 40 * i, 'd8c8bc')
    for i in range(1, 7):
        y = 58 + 40 * (i - 1); [pen(s, [(206 + 24 * a, y - 27 * b) for a, b in P], '3c4c80', 2.1) for P in DIGITS[i]]
        if i > 2: write(s, 'not yet', 262, y - 4, 13, '9484a4', 3 + i, k=2.3)
        else: pen(s, [(264, y - 16), (274, y - 4), (298, y - 28)], 'd07c34', 3)
    f32(s); s.vignette(); return low(f32(s), 344, 366)


# ---------------------------------------------------------------- the two of them, and the end

def moulds_(s, lean=0., eyes=.45, legs=False):
    big(s, tie(legs=False), -34, 306, 2); big(s, her(lean, legs=False, eyes=eyes), 792, 316, 2); f32(s); dug(s, 40, 120); return dug(s, 620, 130)


def in_the_hollows():
    """Both ships lie in their moulds, and between them the furnace glows."""
    s = hall(bright=.3); return done(moulds_(s), (320, 126, 420, 320, 'ffb050', .16))


def both_hum():
    """The ladle lies on the ground, and both ships hum the same line."""
    s = hall(); moulds_(s); big(s, mum('laid', 0, eyes='shut'), 334, 330, 3, tint=WARM); f32(s); hum(s, 70, 70, 1.1); hum(s, 560, 60, 1.1); return done(s)


def not_crooked():
    """She looks from the one to the other, and there is nothing crooked about them."""
    s = hall(); big(s, tie(legs=False), -150, 336, 3); big(s, her(0, legs=False, eyes=.6), 912, 346, 3); f32(s); big(s, mum('laid', 1, lids=.05), 340, 336, 3, tint=WARM); return done(f32(s))


def long_table():
    def paint(c): c.hull((0, 25, 0), slab(74, 1.8, 13, .6), 'pine'); [c.tube([(x, 24, z), (x * 1.03, 0, z)], [2.2], 'pine') for x in (-64, 64) for z in (-8, 9)]
    return made(168, 46, paint, 0, 14, 8)


def small_plates():
    """All of them at one table in the yard. Her plate is no larger than one of her buttons."""
    s = open_air(); s.glow(330, 210, 620, 320, 'ffd090', .24); f32(s)
    big(s, mum('sit', 0, eyes='soft', handN=(18, 30, 44), handF=(24, 34, -30)), 356, 322, 4, tint=np.array([1, .94, .92], np.float32)); f32(s); big(s, scorch('rest', 1), 82, 330, 4); big(s, riva('rest', 1), 560, 330, 4, True); big(s, long_table(), 326, 336, 3)
    for x in (186, 266, 346, 426, 472): big(s, dish('egg', 'milk', 7.), x, 262, 2)
    return done(f32(s))


def a_song():
    """Our ship stands at the edge of its mould and looks into it."""
    s = open_air(); yy, xx = grid(); n = noise(480, 640, 50, 3, 4); w = np.sin((yy + 6 * np.sin(xx / 60)) / 5); m = yy > 232; s.a[m] = ramp(clip(.72 - (yy - 232) / 230 + .18 * (n - .5) + .06 * w), [(0, '6c5868'), (1, 'e4c4a4')])[m]; d = np.hypot((xx - 482) / 136, (yy - 296) / 28); s.a[d < 1.08] = hx('f0d4b0'); q = d < 1; s.a[q] = ramp(clip((yy - 270) / 60), [(0, '3c3048'), (1, '94707c')])[q]; f32(s)
    big(s, tie(), 172, 316, 2); f32(s); return done(hum(s, 420, 118, 1.1), (300, 200, 640, 320, 'ffd8a0', .12))


def was_i_wrong():
    """The white ship turns round once more. Below, somebody waves with a ladle."""
    s = open_air(); s.glow(400, 170, 460, 300, 'ffe8c8', .3); f32(s); big(s, her(5, legs=False, eyes=.62), 476, 262, 2); big(s, mum('ladle', 0), 128, 330, 2); return done(f32(s))


def flies_off(k=1.):
    """She flies away over the works. k: how bright her light is, for it flickers, as if somebody thought about something."""
    s = sky('night'); stars(s, -160, 10, 0); im, ox, oy = her(-5, legs=False, eyes=.3 * k, left=False, sign=False); im = np.asarray(im)[::2, ::2]; x, y = 420, 196; s.glow(x, y - 30, 320, 240, 'fff0d0', .42 * k); f32(s); big(s, (im, ox // 2, oy // 2), x, y, 2, tint=np.array([1, 1, 1], np.float32) * (.62 + .38 * k)); f32(s); k > .5 and s.glow(510, 176, 150, 120, 'ffe8b0', .5); f32(s)
    yy, xx = grid(); hill = yy > 300 + 8 * np.sin(xx / 47) + 3 * np.sin(xx / 13); s.a[hill] = hx('141a3c'); s.glow(96, 306, 150, 90, 'ff9c50', .6); f32(s); rect(s, 90, 262, 104, 304, '141a3c'); rect(s, 88, 260, 106, 265, 'ffb868'); return done(f32(s))


def flickers(): return flies_off(.2)


def light_on():
    """The crane hangs the lantern on the gate, and it stays on."""
    s = open_air(); yy, xx = grid(); s.a *= .66; f = noise(480, 640, 8, 2, 4) - .5; row = np.floor(yy / 26); u = (xx + 24 * (row % 2)) % 48; brick = ramp(clip(.45 + .10 * np.sin(row * 5 + np.floor((xx + 24 * (row % 2)) / 48) * 3) + .22 * f), [(0, '4c3c5c'), (1, 'a0849c')]); brick[(yy % 26 < 3) | (u < 3)] = hx('3c3050')
    wall = (yy > 206) & (yy < 330); s.a[wall] = brick[wall]; m = (yy > 200) & (yy < 208); s.a[m] = hx('c0a0ac')
    for x in (58, 300): m = (np.abs(xx - x) < 38) & (yy > 104) & (yy < 330); s.a[m] = brick[m]; s.a[(np.abs(np.abs(xx - x) - 38) < 2) & (yy > 104) & (yy < 330)] = hx('241c38'); rect(s, x - 48, 90, x + 48, 108, '241c38'); rect(s, x - 46, 92, x + 46, 106, 'b89cac'); rect(s, x - 46, 92, x + 46, 97, 'ecd0c8')
    g = (xx > 98) & (xx < 260) & (yy > 124) & (yy < 330); s.a[g] = (far('evening')[:480, 40:680, :3] * .9 if False else np.broadcast_to(ramp(clip((yy - 100) / 230), [(0, '6c6ca4'), (.6, 'dca8a8'), (1, 'f8d0a4')]), s.a.shape))[g]
    for x in range(118, 260, 30): rect(s, x, 124, x + 6, 330, '3c3454')
    for y in (124, 206): rect(s, 98, y, 260, y + 8, '3c3454')
    m = yy >= 330; s.a[m] = hx('5c4c6c'); f32(s); big(s, watch(la=(-30, 40)), 466, 334, 2); f32(s); rect(s, 338, 196, 372, 204, '241c38'); rect(s, 338, 198, 370, 202, 'e0b060')
    s.glow(370, 240, 420, 340, 'ffd880', .5); return done(f32(s))


def logbook():
    """The page of this day: a large hand, and on it two ships."""
    s = planks(Stage()); s.a = s.a * .5; yy, xx = grid(); f32(s); rect(s, 70, 24, 572, 336, '34508c'); rect(s, 70, 332, 572, 338, '1c2c5c'); [paper(s, *b, 'fbf0d4', (), 4 + i) for i, b in enumerate(((82, 32, 320, 326), (320, 32, 560, 326)))]; m = (np.abs(xx - 320) < 26) & (yy > 32) & (yy < 328); s.a[m] *= (1 - .34 * np.exp(-np.abs(xx - 320) / 11))[m][:, None]
    for y in range(66, 320, 34): rect(s, 98, y, 304, y + 2, 'd4c8c8'); rect(s, 338, y, 544, y + 2, 'd4c8c8')
    for j, l in enumerate(('Two ships,', 'one mother.', 'Nobody was', 'poured again.')): write(s, l, 344, 98 + 34 * j + 34 * (j > 1), 12.4, '3c4c80', 3 + j, k=2.6)
    b = np.linspace(0, 6.284, 25); p = functools.partial(pen, s, col='3c4c80', w=1.7); p([(112, 168), (112, 142), (180, 142), (188, 156), (180, 168), (112, 168)]); p([(124, 142), (124, 132), (148, 132), (148, 142)]); p([(112, 156), (100, 144), (100, 170), (112, 160)]); p([(246 + 40 * np.cos(t), 154 + 16 * np.sin(t)) for t in b]); p([(230 + 34 * (t / 3.14), 139 - 9 * np.sin(t)) for t in np.linspace(0, 3.14, 9)])
    for x in (134, 152, 170): p([(x + 4 * np.cos(t), 154 + 4 * np.sin(t)) for t in b[::3]])
    for x in (230, 246, 262): p([(x + 4 * np.cos(t), 154 + 4 * np.sin(t)) for t in b[::3]])
    q = functools.partial(pen, s, col='a86848', w=2.); q([(156, 214), (164, 286), (228, 286), (236, 214)]); q([(196 + 42 * np.cos(t), 214 + 7 * np.sin(t)) for t in b]); [q([(x, 206), (x, 192), (x + 10, 192), (x + 10, 206)]) for x in (186, 202)]                 # she has an arm for each of them
    q([(158, 236), (136, 226), (142, 196), (126, 184), (164, 182)]); q([(234, 236), (258, 224), (250, 196), (232, 184), (266, 182)]); [q([(x + 5 * np.cos(t), 236 + 5 * np.sin(t)) for t in b[::3]]) for x in (182, 210)]; q([(184, 262), (196, 268), (208, 262)])
    f32(s); s.glow(320, 180, 640, 380, 'ffe8b8', .12); s.vignette(); return low(f32(s), 340, 360)


def corrected():
    """Night. She floats alone among the stars, and before her hangs a map in her own hand with red strokes across it."""
    s = sky('night'); stars(s, -40, 0, 40.); s.glow(560, 170, 420, 320, 'fff0d0', .34); f32(s); big(s, her(3, legs=False, eyes=.66, sign=False), 612, 254, 2); f32(s); s.a[np.hypot(*(np.array(grid()[::-1]) - np.array([210, 170])[:, None, None])) < 0] = 0
    paper(s, 44, 44, 380, 300, 'fbf0d4', (.5,), 6); yy, xx = grid(); ink = functools.partial(pen, s, col='6c84b4', w=1.8); a = np.linspace(0, 6.284, 21)
    P = [(92, 246), (150, 196), (204, 226), (262, 160), (330, 108)]; ink(P); [ink([(x + r * np.cos(t), y + r * np.sin(t)) for t in a]) for (x, y), r in zip(P, (11, 15, 9, 17, 13))]
    for x, y, w in ((74, 80, 96), (74, 98, 70), (232, 254, 104), (232, 272, 66)): ink([(x + 4 * k, y + 3 * np.sin(k * 1.9)) for k in range(w // 4)])                       # her writing: friendly and round
    red = functools.partial(pen, s, col='d42c34', w=3.2); red([(66, 90), (178, 78)]); red([(134, 214), (222, 212)]); red([(140, 180), (226, 246)]); red([(224, 182), (346, 88)]); red([(226, 262), (346, 254)]); red([(282, 208), (292, 222), (318, 190)]); red([(304 + 28 * np.cos(t), 108 + 24 * np.sin(t)) for t in a] if False else [(330 + 25 * np.cos(t), 108 + 22 * np.sin(t)) for t in a])
    return done(f32(s))


# ---------------------------------------------------------------- by the wayside

def bucket(n=5):
    """Spoons that went wrong: every one is bent in another place. n: how many are in it."""
    def paint(c):
        for x, l, bend, r in ((-15, 40, -7, -46), (-7, 58, 6, 24), (6, 48, -5, 6), (17, 58, 7, 44), (15, 34, 8, 78))[:n]:
            b = np.radians(r); a = np.array([x * 1.2, l, 0.]); u = np.array([np.sin(b), np.cos(b), 0]); c.tube([(x * .7, 14, 0), (x + bend, l * .55 + 8, 0), a, a + u * 5], [1.7], 'castm'); c.blob(a + u * 12, (5, 7.6, 2.4), 'castm', R=rot('z', -r)); c.blob(a + u * 12 + (0, 0, 1.8), (3.2, 5.4, 1.2), 'slag', R=rot('z', -r), new=False)
        c.hull((0, 12, 0), drum(12, 14, 20, 18), 'steel'); c.hull((0, 24, 0), drum(1.6, 19, 20), 'steel'); c.hull((0, 8, 0), drum(1.2, 16.4, 20), 'castm'); c.hull((0, 14, 17), slab(9, 5, .6, .6), 'creamp'); [c.mark((x, 16 - 3 * j, 18), hexc('6c5468'), 4) for j in range(2) for x in np.arange(-6, 6.1 - 4 * j, .5)]
    return made(96, 90, paint, 0, 14, 8)


def spoons(n=5): s = f32(place('slag_heap', rays=.3, show=lambda x, k: k < .5)); big(s, bucket(n), 320, 330, 4); return done(f32(s), (320, 200, 420, 300, 'ffe8c0', .14))
def one_missing(): return spoons(4)


def tiny_door(mat=False):
    """A mould for a very small door. It leans against the shelf and is exactly as high as a hopper. mat: somebody has put a doormat before it."""
    def paint(c):
        c.hull((0, 25, 0), slab(20, 25, 4, 3), 'pine'); c.hull((0, 23, 4.2), slab(13, 21, .6, 5), 'bark'); c.hull((0, 22, 4.8), slab(11, 19.4, .6, 4), 'sand'); c.hull((0, 31, 5.6), slab(6.4, 6, .5, 2.4), 'bark'); c.blob((7, 20, 5.8), 1.8, 'bark'); [c.blob((x, y, 4.6), 1.6, 'brass') for x in (-17, 17) for y in (5, 45)]
        if mat: c.hull((0, .8, 17), slab(19, .8, 10, .6), 'leather'); [c.hull((x, 1.4, 17), slab(1.6, .6, 9.6, .3), 'honey') for x in (-14, 0, 14)]; [c.tube([(x, 1, z), (x, .6, z + (2.6 if z > 17 else -2.6))], [.7], 'honey') for x in np.arange(-17, 18, 3.4) for z in (27,)]
    return made(74, 84, paint, -10, 24, 18)


def door_mould(mat=False): s = f32(place('pattern_loft', rays=.35, show=lambda x, k: k < .7 or x > 400)); big(s, tiny_door(mat), 320, 312, 4); return done(f32(s), (320, 200, 420, 300, 'ffe8c0', .12))
def doormat(): return door_mould(True)


def hollows(warm=False):
    """Seven hollows in the raked sand. warm: two of them have been used again."""
    s = open_air(); yy, xx = grid(); n = noise(480, 640, 50, 3, 4); w = np.sin((yy + 7 * np.sin(xx / 70)) / (2.4 + (yy - 170) / 70)); m = yy > 176; s.a[m] = ramp(clip(.62 - (yy - 176) / 420 + .16 * (n - .5) + .09 * w), [(0, '5c5078'), (.5, 'a48ca0'), (1, 'e4c8b4')])[m]; rect(s, 0, 170, 640, 178, '6c6088'); f32(s)
    for i, (x, y, k) in enumerate(((176, 208, .72), (320, 202, .72), (464, 208, .72), (92, 258, 1.), (548, 258, 1.), (226, 300, 1.2), (414, 300, 1.2))):
        d = np.hypot((xx - x) / (60 * k), (yy - y) / (17 * k)); s.a[d < 1.14] = clip(s.a[d < 1.14] * 1.16 + .03); q = d < 1; hot = warm and i in (5, 6); s.a[q] = ramp(clip((yy - y) / (34 * k) + .5), [(0, 'a8583c' if hot else '443c64'), (1, 'ffd08c' if hot else '9c84a0')])[q]; hot and s.glow(x, y - 6, 210, 110, 'ffb060', .42)
        if hot: [pen(s, [(x + e + 5 * np.sin(j * .9), y - 24 - 8 * j) for j in range(6)], 'fce4c8', 1.3) for e in (-24, 4, 30)]
        f32(s)
    return done(s)


def warm(): return hollows(True)


def top_shelf():
    """Up on the top shelf of the loft, between the moulds for cups, sits somebody small with a small case."""
    s = heap_of(f32(place('pattern_loft', rays=.3, show=NONE)), .72); board(s, 60, 580, 276, 18, ('8c5c3c', 'd4a068', '5c3830')); [rect(s, x, 0, x + 18, 330, '5c3830') or rect(s, x, 0, x + 5, 330, 'a8744c') for x in (42, 580)]
    def cup_(c): c.hull((0, 14, 0), slab(17, 14, 6, 1.6), 'pine'); c.hull((-2, 13, 6.2), slab(7.4, 7, .6, 3), 'bark'); c.tube([(5, 18, 6.8), (12, 17, 6.8), (12, 9, 6.8), (4.6, 8, 6.8)], [1.7], 'bark')
    def case_(c): c.hull((0, 8, 0), slab(12, 8, 4.4, 1.6), 'leather'); c.tube([(-4, 16, 0), (-3, 19.4, 0), (3, 19.4, 0), (4, 16, 0)], [1.], 'bark'); [c.hull((x, 8, 0), slab(1.2, 8.4, 4.8, .4), 'honey') for x in (-7, 7)]
    q = made(50, 44, cup_, -8, 10, 8); [big(s, q, x, 276, 3) for x in (120, 216, 520)]; big(s, little(), 336, 276, 3); big(s, made(40, 34, case_, -8, 10, 8), 426, 276, 3); return done(f32(s), (340, 200, 320, 260, 'ffe0b0', .22))


# ---------------------------------------------------------------- what is found, and what hangs in the galley

def bent_spoon():
    """The souvenir: a spoon that was not wrong, only early. It hangs from a nail by its bend."""
    def paint(c): c.tube([(-3, 60, 0), (3, 58, 0)], [1.4], 'brass'); c.tube(bezier([(12, 46, 0), (6, 66, 0), (-8, 62, 0), (0, 40, 0), (4, 28, 0), (0, 20, 0)], 25), [2.4, 2.6, 2.2], 'castm'); c.blob((-1, 11, 0), (8.4, 11, 3.4), 'castm', R=rot('z', 12)); c.blob((-1, 11, 2.2), (5.6, 8, 2), 'steel', R=rot('z', 12), new=False)
    return made(48, 78, paint, 10, 6, 6)


def scrap_of_plan():
    def paint(c):
        c.hull((0, 18, 0), slab(26, 16, .6, 1.4), 'plan'); c.hull((9, 20, 1), slab(13, 9, .5, .6), 'creamp'); L_ = lambda P: [c.mark(tuple(np.array(a) + (np.array(b) - a) * t) + (1.2,), hexc('f4faff'), 4) for a, b in zip(P, P[1:]) for t in np.linspace(0, 1, 40)]
        L_([(-21, 18), (-8, 18)]); L_([(-19, 18), (-19, 10)]); L_([(-10, 18), (-10, 10)]); L_([(-23, 6), (22, 6)]); [c.mark((x, 24 - 4 * j, 2.), hexc('a04c38'), 4) for j in range(3) for x in np.arange(0, 18 - 4 * (j == 2), .5)]
    return made(72, 48, paint, -8, 8, 7)


def list_():
    def paint(c):
        c.hull((0, 24, 0), slab(17, 24, .6, 1.2), 'creamp'); c.hull((0, 47, .6), slab(8, 2.4, 1, .6), 'castm')
        for i in range(6): y = 41 - 6.4 * i; [c.mark((-11 + a * 3, y - b * 3.4 + 3, 1.2), hexc('3c4c80'), 4) for P in DIGITS[i + 1] for (p, q), (u, v) in zip(P, P[1:]) for t in np.linspace(0, 1, 9) for a, b in ((p + (u - p) * t, 1 - q - (v - q) * t),)]; [c.mark((x, y + (.8 * np.sin(x * 2) if i > 1 else (0 if x > 3 else 99)), 1.2), hexc('9484a4' if i > 1 else 'd07c34'), 4) for x in np.arange(-3, 10 if i > 1 else 3, .4)]
        for t in np.linspace(0, 1, 12): [c.mark((-1 + 8 * t, 41 - 6.4 * i + (-3 * t if t < .4 else -1.2 + 4 * (t - .4)), 1.4), hexc('d07c34'), 4) for i in (0, 1)]
    return made(50, 64, paint, -8, 6, 7)


SCENES = dict(hums='sie-summt', square_one='kleines-eckiges', hand_in_dent='hand-in-der-delle', your_mother='von-der-hand-zum-schiff', rivets='muetze-in-der-hand', not_a_word='sie-beugt-sich', pour_again='der-ofen-wird-heller', apron_on='das-tuch-fester', seven_models='sieben-modelle', empty_string='das-siebte', mould='gussform', table_first='tisch-in-der-mitte', no_number='sechs-nummern', in_the_hollows='schiffe-in-den-mulden', both_hum='beide-summen', not_crooked='nichts-ist-krumm', small_plates='zu-kleine-teller', a_song='am-rand-der-mulde', was_i_wrong='sie-dreht-sich-um', flies_off='ihr-licht-an', flickers='ihr-licht-schwach', light_on='die-laterne-am-tor', logbook='logbuch', corrected='karte-mit-roten-strichen',
              spoons='weg-eimer', one_missing='weg-eimer-ein-loeffel-fehlt', door_mould='weg-kleine-tuer', doormat='weg-fussmatte', hollows='weg-sieben-mulden', warm='weg-zwei-sind-warm', top_shelf='oberstes-regal')
NAMES = {f'yard_{n}': n for n in SCENES}
ALL = tuple(NAMES)
