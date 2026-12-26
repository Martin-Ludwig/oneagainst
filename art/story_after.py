"""One short scene after the end of every act: something that Tau and Riva do not see. Painted by art/story.py, one still each.

Whoever is in them does not know that somebody watches, so nobody looks at the viewer. Nothing in them is a gift or a fight."""
import numpy as np
import inspector, scene_case, scene_roof, ship, story, story_case, story_depot, story_low, story_refund, story_yesterday as past
from clock import disc as plate_, drum
from raster import Canvas, bezier, hexc, rot, slab
from scene import noise, ramp
from stage import *
from story import big, dark, place
from story_august import rect, snail
from story_low import grid, soften
from story_yesterday import clip, f32, write

R = lambda *c: [hexc(x) for x in c]


def tinted(s, col, k=1.): s.a = np.clip(s.a * (hx(col) * k), 0, 1).astype(np.float32); return s


# ---------------------------------------------------------------- 1: the roof, after everybody has left

def seat(number=None, yaw=30, k=1.9, lying=False):
    """A chair of the auction from near. One has a number on its back."""
    c = Canvas(110, 130, 52, 10, yaw=yaw, pitch=12); T = rot('z', 180) if lying else np.eye(3); o = np.array([0, 60 * k / 1.9 if lying else 0, 0.]); g = lambda *v: o + T @ (np.array(v, float) * k); M = scene_roof.MATS
    for x in (-8, 8):
        for z in (-8, 8): c.tube([g(x, 0, z), g(x, 16, z)], [1.1 * k], 'gilt'); c.blob(g(x, 1, z), 1.5 * k, 'gilt')
    for a, b in (((-8, 7, -8), (8, 7, -8)), ((-8, 7, 8), (8, 7, 8)), ((0, 7, -8), (0, 7, 8))): c.tube([g(*a), g(*b)], [.7 * k], 'gilt')
    c.hull(g(0, 17, 0), slab(9.8 * k, 1.2 * k, 9.8 * k, .5), 'gilt', R=T); c.hull(g(.4, 19, 0), slab(8.8 * k, 1.8 * k, 8.8 * k, 1.2), 'seat', R=T); [c.blob(g(9.6, 17.4, z), .55 * k, 'gilt') for z in range(-8, 9, 4)]
    for z in (-8, 8): c.tube([g(-8, 18, z), g(-11, 42, z)], [1.1 * k], 'gilt'); c.blob(g(-11.4, 45, z), 1.7 * k, 'gilt')
    B = T @ rot('z', 7); m = g(-10, 34, 0); c.hull(m, slab(1.5 * k, 8.4 * k, 7.6 * k, .8), 'seat', R=B); c.tube([g(-11.2, 43.4, -8), g(-11.8, 46, 0), g(-11.2, 43.4, 8)], [1.3 * k], 'gilt'); c.tube([g(-9, 25, -8), g(-9, 25, 8)], [.8 * k], 'gilt')
    if number:                                                       # a round brass plate, and on it a figure that one reads from the last row
        p = m + B @ np.array([1.7 * k, 1.2 * k, 0]); c.hull(p, plate_(.7 * k, 6.2 * k, 20), 'gilt', R=B); c.hull(p + B @ np.array([.5 * k, 0, 0]), plate_(.6 * k, 5. * k, 20), 'paper', R=B)
        w = lambda y, z: p + B @ np.array([1.4 * k, y * k, z * k]); c.new(); [c.hull(w(y, z), slab(.3, h * k, b * k, .1), 'ink', R=B, new=False) for y, z, h, b in ((0, 0, 3.4, .62), (2.3, 1.1, .6, .9), (-3., 0, .5, 1.9))]
    return c.finish(M | {'ink': (R('20183c', '2c2450', '3c3064', '544880'), 0), 'paper': (R('a89080', 'e0ccac', 'fcf0d4', 'ffffff'), 0)}, front=1)[0], 52, 120


def bidder():
    """He stacks the chairs, and only one of them is dusted. Nobody has ever sat on it."""
    s = place('roof', sky=(1, .92, .84), land=(1, .92, .86), rays=.9, show=story.BARE); s = soften(s, 2.4); s.glow(320, 150, 640, 330, 'ffd090', .35)
    def pile(x, y, n, k, t):
        for i in range(n): big(s, seat(lying=i % 2 == 1, k=1.5), x + 3 * (i % 3) - 3 * i % 5, y - i * 34 * k, k, tint=t)
    pile(66, 316, 3, 2, np.array([.74, .70, .84])); pile(566, 322, 4, 2, np.array([.74, .70, .84])); pile(150, 344, 2, 2, np.array([.88, .84, .92]))
    f32(s); s.glow(330, 220, 260, 280, 'ffe8b0', .30); big(s, seat(1), 322, 352, 3)
    im, ox, oy = story.baron('watch'); big(s, (im, ox, oy), 470, 356, 3)
    f32(s); r = np.random.default_rng(4)                             # a duster, and what has lain on the chair for so long
    c = Canvas(60, 60, 30, 30, yaw=0, pitch=0); c.tube([(20, -8, 0), (0, 2, 0)], [1.6], 'wood'); [c.tube([(2, 1, 0), (-8 + 1.5 * np.sin(i * 2.4), 6 + 9 * np.sin(i * .9), 3 * np.cos(i)), (-15 + 2 * np.sin(i), 3 + 13 * np.sin(i * .9), 0)], [2.6, 3.6, 1.6], ('plum1', 'plum2')[i % 2]) for i in range(-2, 3)]
    big(s, (c.finish({'wood': (R('4c2838', '8c5834', 'd09840', 'f8d470'), .2), 'plum1': (R('8c7c98', 'c8b8c8', 'f4e8e4', 'ffffff'), 0), 'plum2': (R('6c5c84', 'a898b4', 'dcd0d8', 'f8f0ec'), 0)}, front=1)[0], 30, 30), 366, 196, 3)
    for _ in range(60): x, y = r.normal(322, 44), 210 - abs(r.normal(0, 40)); rect(s, x, y, x + 2 + 2 * (r.random() < .3), y + 2, 'fff0c8')
    s.vignette(); dark(s, 346, 398, .12); return s


# ---------------------------------------------------------------- 2: a mast without a sea

BRINE = story_low.MATS | {'ash': (R('5c4438', '8c6c50', 'bc9870', 'e4c89c'), .1), 'glass': (R('1c4c4c', '2c8078', '5cbca4', 'a8ecd0', 'f0fff8'), .8), 'note': (R('b09880', 'e4d0ac', 'fcf0d4', 'ffffff'), 0), 'cork_': (R('6c4430', 'a87450', 'd8a878'), 0)}


def bottle(seed=0, tilt=0):
    """A letter in a bottle, with a cork and a string round its neck."""
    c = Canvas(40, 84, 20, 76, yaw=16, pitch=6); D = rot('z', tilt); g = lambda x, y, z=0: D @ np.array([x, y, z], float); c.tube([g(0, 6), g(0, -8)], [.9], 'rope'); c.hull(g(0, -11), drum(3, 2.6, 14), 'cork_', R=D); c.tube([g(0, -13), g(0, -22)], [3.4, 3.8], 'glass'); c.tube([g(0, -26), g(0, -58)], [9.6, 10], 'glass'); c.tube([g(-4, -9.6, 3), g(4, -9.6, 3)], [1.1], 'rope'); c.new()
    c.tube([g(-2, -30, 9), g(3, -54, 9)], [4.6], 'note', new=False); c.tube([g(-4.4, -41, 13), g(5, -43, 13)], [.9], 'cloth'); [c.tube([g(-6.6, -28, 9), g(-6.6, -50, 9)], [.7], 'note', new=False)]
    return c.finish(BRINE, front=1)[0], 20, 8


def quill_hand():
    """An old hand in a cuff with golden buttons. It has written for a long time, and it is in no hurry."""
    c = Canvas(150, 90, 40, 24, yaw=0, pitch=0); q = lambda x, y, z=0: np.array([x, y, z], float)
    c.tube([q(100, 34, -4), q(44, 14, 0)], [19, 14], 'coat'); c.tube([q(50, 16, 1), q(40, 12.6, 1)], [15.4, 15], 'gold'); c.tube([q(39, 12, 1), q(35, 11, 1)], [12.6, 12], 'white')
    for i in range(3): c.blob(q(62 + 9 * i, 12 + 3.4 * i, 15), 2.3, 'gold')
    c.blob(q(22, 7, 2), (13, 9.4, 8), 'skin'); [c.tube([q(16 - 1.5 * i, 9 - 4.4 * i, 5), q(5 - .6 * i, 8 - 4.6 * i, 7), q(-1 + 1.6 * i, 1.6 - 3 * i, 7)], [3.7, 3.4, 2.8], 'skin') for i in range(3)]; c.tube([q(20, 13, 8), q(8, 13, 11), q(0, 5, 10)], [3.8, 3.4, 2.8], 'skin')
    [c.tube([q(17 + 3 * i, 12 - 4 * i, 10), q(26 + 2 * i, 13 - 4 * i, 9)], [.5], 'face') for i in range(3)]
    c.tube([q(-9, -9, 8), q(1, 4, 10), q(18, 31, 8)], [.8, 1.4, 1.2], 'white'); c.tube([q(-11, -12, 8), q(-9, -9, 8)], [.5, 1.1], 'dark')
    for t in np.linspace(.15, 1, 14): p = q(6 + 14 * t, 12 + 25 * t, 8); w = 8 * np.sin(np.pi * min(t * .8 + .12, 1)) + 1; [c.tube([p, p + (e * w * .9, w * .75 + 2, -1)], [1.4, .6], 'cloud', new=False) for e in (-1, 1)]
    return c.finish(BRINE | {'coat': BRINE['navy']}, front=1)[0], 40, 66


def successor():
    """Two folding chairs in a crow's nest, and one of them has always been free. The bottles hang there because nothing can carry them away."""
    s = story_low.sky(40, .5, 'mast'); yy, xx = grid(); n = noise(480, 640, 60, 4, 8); m = yy > 250 + 24 * (n - .5) * 2; s.a[m] = ramp(np.clip((yy - 244) / 110 + (n - .5), 0, 1), [(0, 'f0c8b8'), (.4, 'a898c0'), (1, '4c4878')])[m]; f32(s); s.glow(230, 120, 620, 300, 'ffc890', .28)
    c = Canvas(230, 190, 115, 8, yaw=0, pitch=12); c.tube([(-52, 0, -10), (-52, 184, -10)], [6, 5], 'wood'); [c.tube([(-58.4, y, -6), (-46, y + 1.4, -4)], [1.3], 'rope') for y in (96, 99, 102, 150, 153)]
    big(s, (c.finish(BRINE, front=1)[0], 115, 182), 300, 470, 3)
    rope = np.linspace(152, 640, 240); [rect(s, x, 58 + 26 * np.sin((x - 152) / 488 * np.pi), x + 4, 62 + 26 * np.sin((x - 152) / 488 * np.pi), '6c4838') for x in rope]
    for i, (x, t) in enumerate(((272, -4), (366, 3), (460, -2))): y = 62 + 26 * np.sin((x - 152) / 488 * np.pi); big(s, bottle(i, t), x, y, 2)
    c = Canvas(84, 84, 42, 8, yaw=26, pitch=10)                      # the free one: a chair of canvas and two frames
    for z in (-13, 13): c.tube([(-15, 0, z), (13, 32, z)], [1.9], 'wood'); c.tube([(15, 0, z), (-12, 32, z), (-19, 62, z)], [1.9], 'wood')
    c.hull((0, 31, 0), slab(14, 1.2, 12, .4), 'cloth'); c.hull((-17, 52, 0), slab(1.2, 9, 12, .4), 'cloth', R=rot('z', 12)); [c.tube([(x, 32.6, -12), (x, 32.6, 12)], [.8], 'hem') for x in (-7, 7)]
    big(s, (c.finish(BRINE | {'cloth': BRINE['turq'], 'hem': BRINE['cream']}, front=1)[0], 42, 76), 96, 352, 3)
    f32(s); m = yy > 262 + .05 * np.abs(xx - 400); m &= xx > 170 - .5 * (yy - 262); g = np.floor((xx + (yy - 262) * .9) / 74) % 3; plank = ramp(clip(.62 + .10 * (g - 1) + .22 * (noise(480, 640, 26, 3, 5) - .5) - (yy - 262) / 500), [(0, '4c2c34'), (.5, '9c6448'), (1, 'dca070')]); s.a[m] = plank[m]; e = m & (np.floor((xx + (yy - 262) * .9) / 1) % 74 < 3); s.a[e] *= .62; e = m & (yy < 268 + .05 * np.abs(xx - 400)); s.a[e] = hx('f4c490'); f32(s)
    y0, y1, x0, x1 = 276, 372, 236, 470; t = clip((yy - y0) / (y1 - y0)); L, Q = x0 + 34 - 50 * t, x1 - 6 + 16 * t; m = (yy >= y0) & (yy <= y1) & (xx > L) & (xx < Q); sh = np.roll(m, (6, 6), (0, 1)) & ~m; s.a[sh] *= .5; s.a[m] = (hx('fcf0d4') * (.95 + .10 * (noise(480, 640, 50, 3, 9) - .5))[..., None])[m]; f32(s)
    write(s, 'To my', 288, 304, 9.4, '3c3468', 4, k=2.4); write(s, 'successor', 280, 334, 9.4, '3c3468', 6, k=2.4)
    big(s, quill_hand(), 432, 340, 3); s.vignette(); dark(s, 352, 396, .12); return s


# ---------------------------------------------------------------- 3: a square of meadow

def rolled():
    """The meadow by the yard, with the flowers still on it."""
    M = {'sod': (R('3c2420', '6c4030', '9c6444', 'c89064'), 0), 'lawn': (R('1c5c3c', '34884c', '5cb45c', '94d870', 'd0f498'), 0), 'petal': (R('c8a0b8', 'f4dce4', 'ffffff'), 0), 'yolk': (R('c88020', 'fcc83c', 'fff08c'), 0), 'tape': (R('74584c', 'b8987c', 'ecd8b4', 'fff8e4'), 0)}
    c = Canvas(230, 92, 92, 14, yaw=14, pitch=16); X = rot('z', 90); c.hull((0, 21, 0), drum(66, 21, 26), 'lawn', R=X); c.hull((66.4, 21, 0), drum(.8, 20, 26), 'sod', R=X); c.tube([(68, 21 + (18 - .92 * a) * np.sin(a), (18 - .92 * a) * np.cos(a)) for a in np.linspace(0, 17, 60)], [1.5], 'lawn')
    r = np.random.default_rng(6)
    for i in range(84):
        a, x = r.uniform(-.3, 2.6), r.uniform(-64, 64); p = np.array([x, 21 + 21 * np.sin(a), 21 * np.cos(a)]); d = np.array([0, np.sin(a), np.cos(a)]); c.tube([p, p + d * r.uniform(2, 5) + (r.uniform(-2, 2), 0, 0)], [1.1, .4], 'lawn', new=False)
        if i % 8 == 0: c.tube([p, p + d * 6], [.6], 'lawn', new=False); [c.blob(p + d * 6 + (1.7 * np.cos(b), 1.7 * np.sin(b), .6), 1.2, 'petal') for b in np.arange(5) * 1.257]; c.blob(p + d * 7, 1.1, 'yolk')
    for x in (-40, 34): c.tube([(x, 21 + 22.6 * np.sin(a), 22.6 * np.cos(a)) for a in np.linspace(-1.2, 3.4, 26)], [2.6], 'tape')
    c.hull((90, 1.4, 0), slab(26, 1.6, 20, .4), 'sod'); return c.finish(M, front=1)[0], 92, 78


def meadow_square():
    """Somebody very polite is at work. One sees a hat and a stamp, and neither of them looks down."""
    s = place('meadow', sky=(1, .97, .93), rays=.6, show=lambda x, k: k < .45); yy, xx = grid(); f32(s); story_case.hole(s, 386, 262, 420, 170, 330); s.a = s.a.astype(np.float32)
    big(s, figure('inspector', 'idle', 1), 420, 354, 2)                  # behind the roll, up to his moustache
    f32(s); s.sprite(*rolled(), 270, 336, 3); s.sprite(*figure('hopper', 'idle', 0), 150, 214, 2, True)
    s.vignette(); dark(s, 344, 398, .14); return s


# ---------------------------------------------------------------- 4: in the dark

def forearm():
    """Her arm from the elbow on, upright, with the fist where another one should be. Everything on it has been in use for years."""
    import partner as P
    M = P.MATS | {'red': (R('5c1028', '9c1c34', 'd4343c', 'f4684c', 'ffb48c'), 0), 'bolt': (R('54607c', 'a8b4cc', 'f0f4ff'), .6)}
    c = Canvas(150, 236, 74, 12, yaw=-24, pitch=4); q = lambda x, y, z=0: np.array([x, y, z], float); k = 2.6; ink = hexc('1c1c34')
    c.blob(q(0, 4), (13, 12, 13), 'iron'); c.tube([q(0, 8), q(0, 34)], [8.4], 'dark')
    for i in (-1, 1): c.tube([q(7 * i, 6, 5), q(6 * i, 40, 6)], [2.6, 2.2], 'iron'); c.tube([q(7 * i, 6, 5), q(6.6 * i, 22, 5.6)], [3.6], 'plate')          # two pistons
    for y, r, h in ((30, 13, 6), (52, 14.6, 11), (78, 15.8, 11)):
        c.hull(q(0, y), drum(h, r, 28, r + .8), 'plate'); c.hull(q(0, y + h), drum(1, r + 1.6, 28), 'iron'); [c.blob(q((r + .8) * np.sin(a), y - h * .4, (r + .8) * np.cos(a)), 1.3, 'bolt') for a in np.arange(-1.2, 1.5, .52)]
    for x0, y0, x1, y1 in ((-4, 86, 5, 78), (-6, 60, -1, 54), (6, 70, 10, 74)): c.tube([q(x0, y0, 17), q(x1, y1, 17)], [.7], 'dark')                          # scratches
    c.hull(q(0, 96), drum(4.6, 17, 28), 'teal'); [c.blob(q(17.4 * np.sin(a), 96, 17.4 * np.cos(a)), 1.7, 'lamp') for a in (-.9, -.3, .3, .9)]
    c.hull(q(0, 113), slab(16, 11, 12.4, 5), 'iron'); [c.hull(q(-11.6 + 7.8 * i, 129.5 + (0, 2.4, 1.8, -1)[i], 1.6), slab(3.5, 9.6, 12.6, 2.6), 'fist') for i in range(4)]
    for i in range(4): x = -11.6 + 7.8 * i; y = 120 + (0, 2.4, 1.8, -1)[i]; c.hull(q(x, y, 13.4), slab(3.4, 6.4, 4, 2), 'fist'); c.tube([q(x - 2.4, y + 9.6, 14.6), q(x + 2.4, y + 9.6, 14.6)], [.8], 'dark')
    c.tube([q(16, 108, 8), q(14.6, 117, 17), q(2, 119, 20.4)], [5, 4.8, 4.2], 'plate'); c.blob(q(14.6, 117, 17), 4.6, 'iron')
    return c, M


def practice():
    """Nothing but dark, and what practises in it. There is a tip of red at the elbow, and one small spark."""
    s = Stage(); yy, xx = grid(); f32(s); story_depot.shelf(s, 150, 22, 496, 330, 38, 44, 5); inner = s.a.copy(); story_depot.shelf(s, -30, 10, 160, 480, 78, 88, 3); story_depot.shelf(s, 486, 10, 680, 480, 78, 88, 8); n = noise(480, 640, 90, 3, 3)
    d = np.hypot((xx - 330) / 330, (yy - 210) / 270); lit = clip(.34 - .32 * d)[..., None]; m = (xx > 164) & (xx < 482); s.a = np.where(m[..., None], ramp(clip(.4 + .5 * (n - .5) - .3 * d), [(0, '080a18'), (1, '1c2444')]) * .72 + np.where((yy < 326)[..., None], inner * hx('5c68a8') * clip(.40 - .30 * d)[..., None], 0), s.a * hx('8c98d8') * lit * 2.0); f32(s)
    s.glow(352, 142, 300, 300, 'ffb868', .22); c, M = forearm(); im = c.finish(M, front=1)[0]; big(s, (im, 74, 224), 316, 404, 2, tint=np.array([.66, .66, .80]))
    f32(s); h, w = im.shape[:2]                                       # the light of the spark on the side that is turned to it
    for y in range(h):
        for x in np.nonzero(im[y, :, 3])[0][-3:-1]: X, Y = 316 + (x - 74) * 2, 404 + (y - 224) * 2; k = np.exp(-((Y - 150) / 74.) ** 2); s.a[max(Y, 0):Y + 2, X:X + 2] = s.a[max(Y, 0):Y + 2, X:X + 2] * (1 - .7 * k) + hx('ffd088') * .7 * k
    story_depot.cloth(s, ((300, 384), (276, 392), (246, 380), (222, 394), (204, 424), (200, 440)), (22, 6)); f32(s)
    for a, L in ((-.9, 22), (-.1, 30), (.7, 18), (2.3, 13), (-2., 15)):
        for q in np.arange(5, L, 2): x, y = 392 + np.cos(a) * q, 140 + np.sin(a) * q; rect(s, x, y, x + 2 + 2 * (q < L * .5), y + 2 + 2 * (q < L * .5), 'fff4c8' if q < L * .6 else 'ffb050')
    rect(s, 388, 136, 398, 146, 'ffffff'); s.glow(392, 140, 90, 90, 'ffd888', .8); s.glow(392, 140, 26, 26, 'fff8e0', .8); return s


# ---------------------------------------------------------------- 5: the door from outside

def unstamped():
    """The door has no sign any more. Somebody very slow has read that there is nobody to ask, and has come to a decision about it."""
    s = story_depot.mist(); yy, xx = grid(); f32(s)
    for x0, y, h, k in ((-30, 252, 150, .74), (470, 252, 170, .72)): story_depot.shelf(s, x0, y - h, x0 + 180, y, 30, 34, int(h), k * .8, (('8c5c94', 'd094b4', 'ffd8b0'), ('4c64a8', '7c98dc', 'c8dcff'), ('14789c', '30b4c4', 'a8f4e8'), ('8c6434', 'd8a450', 'ffe8a0')))
    m = yy > 268; t = np.clip((yy - 268) / 200, 0, 1); s.a[m] = ramp(np.clip(.9 - t * .9, 0, 1), [(0, '4c587c'), (.6, '8c98b4'), (1, 'ccd4e0')])[m]; f32(s); s.glow(250, 170, 460, 420, 'fff4d8', .34); story_refund.bare_door(s, 236, 322); f32(s)
    P = np.array(bezier([np.array(p, float) for p in ((150, 318, 0), (170, 372, 0), (330, 372, 0), (470, 356, 0))], 160))[:, :2]; w = np.interp(np.arange(len(P)), [0, len(P)], [5, 17])
    D = np.full((480, 640), 9.); T = np.zeros((480, 640))
    for i, (p, q) in enumerate(zip(P, w)): d = np.hypot((xx - p[0]), (yy - p[1]) * 2.2) / (q * 1.6); near_ = d < D; T = np.where(near_, i, T); D = np.minimum(D, d)
    m = D < 1; s.a[m] = (s.a[m] * .25 + ramp(clip(.35 + .55 * (1 - D) + .16 * np.sin(T * .33) + .3 * (noise(480, 640, 9, 2, 4) - .5)), [(0, '8ca4c8'), (.5, 'd4e4f4'), (1, 'ffffff')])[m] * .75); f32(s); r = np.random.default_rng(3)
    for i in range(14, 150, 17): x, y = P[i] + r.uniform(-6, 6, 2) * (1, .3); rect(s, x - 6, y, x + 8, y + 2, 'ffffff'); rect(s, x, y - 6, x + 2, y + 8, 'ffffff')
    big(s, snail(), 566, 366, 3, True); s.vignette(); dark(s, 356, 400, .14); return s


ALL = ('bidder', 'successor', 'meadow_square', 'practice', 'unstamped')
