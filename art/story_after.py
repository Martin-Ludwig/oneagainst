"""One short scene after the end of every act: something that Tau and Riva do not see. Painted by art/story.py, one still each.

Whoever is in them does not know that somebody watches, so nobody looks at the viewer. Nothing in them is a gift or a fight."""
import numpy as np
import inspector, mother, scene_case, scene_roof, ship, story, story_case, story_depot, story_low, story_refund, story_yesterday as past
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
    c = Canvas(210, 306, 130, 80, yaw=-24, pitch=4); q = lambda x, y, z=0: np.array([x, y, z], float); k = 2.6; ink = hexc('1c1c34')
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


def lit_by(im, ox, oy, x, y, k, spark, near, dim):
    """The same picture in the light of one spark: what is far from it goes over into the dark, and only the edge that is turned to it shines."""
    F = getattr(im, 'F', 1); im = np.asarray(im).astype(np.float32) / 255; h, w = im.shape[:2]; Y, X = np.mgrid[0:h, 0:w] / F; dx, dy = spark[0] - x - (X - ox) * k, spark[1] - y - (Y - oy) * k; d = np.hypot(dx, dy); f = dim + (1 - dim) * np.exp(-(d / near) ** 2); on = im[..., 3] > 0
    gone = lambda sx, sy: ~np.roll(np.pad(on, 2), (sy, sx), (0, 1))[2:-2, 2:-2]; rim = on & (gone(-1, 0) & (dx > 0) | gone(0, 1) & (dy < 0)); out = im.copy(); out[..., :3] *= f[..., None] * np.array([.86, .86, 1.04]); g = (np.exp(-d / (near * 1.5)) * .9 + .05)[rim][:, None]; out[rim, :3] = out[rim, :3] * (1 - g) + hx('ffce88') * g
    import raster; return raster.painted((np.clip(out, 0, 1) * 255).astype(np.uint8), F), ox, oy


def shoulder(c, M):
    """What the arm belongs to. It is all still there, only the light does not reach that far."""
    q = lambda x, y, z=0: np.array([x, y, z], float); c.tube([q(0, 4), q(-26, -18, -4), q(-46, -30, -8)], [10, 10.6, 11.4], 'dark'); c.tube([q(-6, 6, 6), q(-38, -20, 2)], [3.6], 'iron')
    for t in (.36, .62): c.blob(q(-46 * t, 4 - 34 * t, -8 * t), (12.6, 12.6, 12.6), 'plate')
    c.blob(q(-54, -30, -8), (22, 20, 20), 'plate'); c.blob(q(-52, -31, 11), (5, 5, 2.4), 'trim' if 'trim' in M else 'bolt')
    for i in range(7):                                               # the cloth lies on her shoulder and falls down behind it
        u = i / 6; c.tube([q(-46 - 30 * u, -13 + 5 * np.sin(u * 5), -16 + 8 * np.sin(i * 1.9)), q(-54 - 34 * u, -34, -20 + 9 * np.sin(i * 1.9)), q(-52 - 44 * u, -96, -22 + 10 * np.sin(i * 1.9))], [8, 9, 10], 'red', new=i % 2 == 0)
    c.tube([q(-38, -18, 6), q(-54, -10, 10), q(-78, -12, 4), q(-96, -20, -6)], [6.4, 8, 8, 7], 'red')


def practice():
    """Nothing but dark, and what practises in it. One sees her arm, a shoulder and a fold of red, and nothing that says where she is."""
    s = Stage(); yy, xx = grid(); f32(s); far = Stage(); f32(far); story_depot.shelf(far, 96, 6, 560, 352, 38, 44, 5); near_ = Stage(); f32(near_); story_depot.shelf(near_, -30, 10, 160, 480, 78, 88, 3); story_depot.shelf(near_, 486, 10, 680, 480, 78, 88, 8)
    d = np.hypot((xx - 330) / 330, (yy - 190) / 280); e = np.maximum(np.abs(xx - 324) - 100, 0) / 88; t = np.clip(e, 0, 1); t = t * t * (3 - 2 * t); hall = clip(.40 - .36 * d) * (1 - t) ** 1.3 * clip((372 - yy) / 90); side = clip(.34 - .32 * d) * clip((np.abs(xx - 324) - 158) / 74) ** 1.2; n = noise(480, 640, 90, 3, 3)
    s.a = ramp(clip(.34 + .4 * (n - .5) - .3 * d), [(0, '060816'), (1, '161c3a')]) + far.a * hx('5c68a8') * hall[..., None] * 1.1 + near_.a * hx('8c98d8') * side[..., None] * 1.7; f32(s)              # far shelves at the end, near ones at both sides, and nothing but dark where they meet
    spark = (404, 88); s.glow(*spark, 340, 320, 'ffb868', .24); c, M = forearm(); shoulder(c, M); im = c.finish(M, front=1)[0]; big(s, lit_by(im, 130, 226, 330, 342, 2, spark, 210, .10), 330, 342, 2); f32(s)
    for a, L in ((-.9, 22), (-.1, 30), (.7, 18), (2.3, 13), (-2., 15)):
        for q in np.arange(5, L, 2): x, y = spark[0] + np.cos(a) * q, spark[1] + np.sin(a) * q; rect(s, x, y, x + 2 + 2 * (q < L * .5), y + 2 + 2 * (q < L * .5), 'fff4c8' if q < L * .6 else 'ffb050')
    rect(s, spark[0] - 4, spark[1] - 4, spark[0] + 6, spark[1] + 6, 'ffffff'); s.glow(*spark, 90, 90, 'ffd888', .8); s.glow(*spark, 26, 26, 'fff8e0', .8); return s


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


# ---------------------------------------------------------------- 6 to 9

DARK = np.array([.62, .64, .92], np.float32)


def starry(s, y1, n=60, seed=3):
    r = np.random.default_rng(seed); [rect(s, x, y, x + 2, y + 2, ('c8c8f8', 'fff4d0')[i % 2]) for i, (x, y) in enumerate(zip(r.uniform(0, 640, n), r.uniform(0, y1, n)))]; return f32(s)


def lamp_(s, x, y, k=3, r=300):
    """A lantern that stands on something, and its light."""
    from story_shelf import lantern, made
    s.glow(x, y - 9 * k, r, r * .8, 'ffc070', .55); big(s, made(24, 34, lantern, 10, 12, 4), x, y, k); s.glow(x, y - 8 * k, 50, 50, 'fff0b8', .5); return f32(s)


def oldest_letter():
    """Every evening he empties his bag, and every evening one letter is left over. It is always the same."""
    from story_yesterday import MATS as M, made
    s = place('july', rays=.1, show=lambda x, k: k < .5); tinted(s, '6470b8', .62); starry(s, 120); y0 = 300; yy, xx = grid(); n = noise(480, 640, 40, 3, 6); f = noise(480, 640, 5, 2, 3)
    big(s, snail('idle'), 512, 336, 3, tint=np.array([.80, .80, .98], np.float32)); f32(s)
    m = yy > y0; plank = np.floor((yy - y0) / 34) + 0; s.a[m] = (ramp(clip(.72 + .3 * (n - .5) - (yy - y0) / 330 + .06 * (plank % 2) + .10 * (f - .5)), [(0, '2c1c34'), (.5, '7c4c48'), (1, 'c08c68')]))[m]; m = (yy > y0) & (yy < y0 + 5); s.a[m] = hx('e8b888'); m = (yy > y0 + 5) & ((yy - y0) % 34 < 3); s.a[m] *= .6; f32(s)      # the top of a chest beside his house
    def bag(c):                                                      # empty, and it lies on its side
        c.hull((0, 11, 0), slab(26, 10, 13, 5), 'crust'); c.hull((27, 11, 0), slab(1.2, 8.4, 11, 4), 'black'); c.tube([(26, 20, -11), (29, 20.6, 0), (26, 20, 11)], [1.6], 'bake'); c.tube([(26, 2, -11), (30, 1.6, 0), (26, 2, 11)], [1.6], 'bake')
        T = rot('z', -62); c.hull((-1, 21.4, 2), slab(20, 1.1, 13.6, 1), 'bake'); c.hull((-20, 12, 13), slab(3, 9, 1.2, .8), 'bake'); c.blob((8, 22.8, 6), (2.6, 1.2, 2.6), 'brass'); c.tube([(-24, 20, 6), (-38, 26, 4), (-44, 8, 8), (-30, 1.6, 15), (-10, 1.4, 18)], [1.7], 'bake')
        [c.blob((x, 2.2, 13.4), .7, 'cream') for x in range(-22, 24, 4)]
    big(s, made(110, 56, bag, 24, 16, 10), 150, 338, 3); lamp_(s, 392, 330, 3, 330)
    c = Canvas(90, 60, 44, 14, yaw=18, pitch=34); r = np.random.default_rng(4); M = M | {'old': (R('7c5424', 'b88438', 'e0b458', 'f8dc8c', 'fff4c0'), 0), 'ink_': (R('4c3454', '6c4c6c'), 0), 'seal_': (R('2c6470', '4c98a0', '8cd0c8', 'd8f8ec'), .2)}
    c.hull((0, 1.4, 0), slab(25, 1.2, 16, 1.4), 'old'); [c.tube([(x0, 2.8, z), (x1, 2.8, z)], [.55], 'ink_') for x0, x1, z in ((-14, 7, 1), (-14, 3, 6))]; c.hull((17, 2.9, -8), slab(4.6, .4, 5, .3), 'seal_'); [c.tube([(-23 + 2 * i, 2.8, 13 - 3 * i), (-20 + 2 * i, 2.8, 15 - 3 * i)], [.5], 'ink_') for i in range(2)]; c.tube([(-25, 2.4, -2), (-12, 2.9, -1), (4, 2.8, -3), (25, 2.4, -2)], [.4], 'old')
    big(s, (c.finish(M, front=1)[0], 44, 46), 296, 350, 3); f32(s); s.glow(296, 326, 170, 80, 'fff0b0', .28); s.vignette(); dark(s, 352, 398, .14); return s


def dusting():
    """He has kept a list of everything on it. This one is not on the list."""
    from story_post import emil_, made, parcel
    s = Stage(); f32(s); story_depot.shelf(s, -20, -30, 660, 344, 112, 124, 7, 0., (('3c4478', '6470a8', '98a4d4'), ('5c4470', '8c6c98', 'c4a4c0'), ('6c5058', '9c7c78', 'd0b0a0'), ('345868', '5c8c94', '98c4bc'))); tinted(s, '7c80c8', .66)
    yy, xx = grid(); cx, cy = 372, 158; z = np.maximum(np.abs(xx - cx) / 112, np.abs(yy - cy) / 92); m = z < 1; wood = ramp(clip(.10 + .62 * z ** 2.4 + .10 * (noise(480, 640, 20, 3, 5) - .5)), [(0, '141430'), (.6, '4c4470'), (1, '8c80a8')]); s.a[m] = wood[m]; e = m & (np.abs(np.abs(xx - cx) / 112 - np.abs(yy - cy) / 92) < .02) & (z > .42); s.a[e] = hx('14122c'); q = (z > .40) & (z < .425); s.a[q] = hx('14122c'); f32(s)      # how deep it goes
    s.glow(cx, cy + 14, 210, 150, 'ffd890', .50); big(s, made(40, 34, lambda c: parcel(c, leaf_=True), -18, 14), cx + 6, cy + 42, 2); f32(s)
    def stuff(c, d):                                                  # what stood in front of it is pushed aside
        c.hull((0, 15, 0), slab(17, 15, 13, 1), 'kraft', R=rot('y', 12 * d)); c.hull((3 * d, 38, -2), slab(12, 8, 10, 1), 'mint', R=rot('y', -9 * d)); c.hull((0, 15, 14.4), slab(6, 4, .6), 'white', R=rot('y', 12 * d)); [c.tube([(-3, 16.6 - 2.6 * i, 15.6), (3 - 2 * i, 16.6 - 2.6 * i, 15.6)], [.5], 'black') for i in range(2)]
    t = np.array([.62, .58, .80], np.float32); big(s, made(60, 66, lambda c: stuff(c, 1), 14, 12), 284, 262, 3, tint=t); big(s, made(60, 66, lambda c: stuff(c, -1), -14, 12), 470, 262, 3, tint=t); f32(s)
    rect(s, -4, 252, 640, 262, 'a498c0'); rect(s, -4, 252, 640, 255, 'dcd0e8'); rect(s, -4, 262, 640, 268, '241c40'); f32(s); m = yy > 268; s.a[m] *= .62
    def steps(c):                                                     # a small ladder, for he is small as well
        for z_ in (-9, 9): c.tube([(-15, 0, z_), (4, 58, z_)], [2], 'crust'); c.tube([(19, 0, z_), (6, 58, z_)], [1.6], 'crust')
        [c.hull((-15 + 19 * h / 58, h, 0), slab(4, 1.2, 10), 'bake') for h in (13, 27, 41)]; c.hull((6, 58, 0), slab(9, 1.4, 11), 'bake')
    big(s, made(70, 80, steps, 24, 10, 8), 168, 402, 3); lamp_(s, 176, 224, 2, 280)
    im, ox, oy = emil_('stand', 0, nod=-2, turn=30, handN=(17, 21, 6)); big(s, (im, ox, oy), 196, 232, 3, True)
    def duster(c): c.tube([(-14, -6, 0), (2, 1, 0)], [1.4], 'crust'); [c.tube([(1, 1, 0), (8 + 2 * np.sin(i * 1.7), 3 + 9 * np.sin(i * .8), 3 * np.cos(i)), (13, 3 + 12 * np.sin(i * .8), 0)], [2.4, 3.2, 1.4], ('cream', 'pillow')[0]) for i in range(-2, 3)]
    big(s, made(44, 44, duster, 0, 0, 22), 272, 176, 3); r = np.random.default_rng(5); [rect(s, x, y, x + 2, y + 2, 'fff4d8') for x, y in zip(r.normal(318, 26, 34), r.normal(168, 28, 34))]
    f32(s); s.vignette(); dark(s, 356, 400, .14); return s


def echo_sleeps():
    """It is late, and only one is still on the bridge. What comes out of the cave is not her own voice this time."""
    import story_rounds as rounds
    def within(q): im, ox, oy = rounds.sound('down', 3); q.sprite(im, ox, oy, 452, 366, 2); f32(q)
    s = rounds.mouth(within, .34); yy, xx = grid(); f32(s)
    c = Canvas(200, 80, 100, 8, yaw=0, pitch=12)                     # the end of the bridge, and the water below it
    for i, x in enumerate(range(-90, 60, 7)): c.hull((x, 24, 0), slab(3.2, 1.6, 15), 'wood')
    for x in (-80, -40, 0, 40): c.tube([(x, -8, 12), (x, 24, 12)], [2.4], 'wood'); c.tube([(x, 24, -13), (x, 46, -13)], [1.7], 'edge')
    c.tube([(-90, 46, -13), (56, 46, -13)], [1.6], 'edge'); m = (yy > 336) & (xx < 292 + 30 * noise(480, 640, 30, 2, 5)); w = np.sin(yy / 3 + 3 * np.sin(xx / 60)); s.a[m] = (ramp(clip((yy - 336) / 90), [(0, '7c6ca0'), (.3, '4c4c88'), (1, '141c48')]) * (.94 + .08 * w)[..., None])[m]; f32(s)
    big(s, rounds.done(c), 190, 398, 2)
    im, ox, oy = rounds.neighbor.draw('woman', 'hush'); big(s, (im, ox, oy), 128, 344, 4)
    big(s, (lambda q: q)(rounds.done((lambda k: (k.tube([(0, 0, 0), (0, 3, 0)], [4.4], 'soot'), k.hull((0, 7, 0), slab(3.6, 4.6, 3.6, .8), 'air'), k.hull((0, 12.4, 0), slab(4.6, 1, 4.6), 'soot'), k)[-1])(Canvas(24, 28, 12, 5, yaw=20, pitch=10)))), 214, 344, 3)
    s.glow(214, 322, 240, 200, 'ffc060', .5); s.glow(214, 322, 40, 40, 'fff4c0', .6); f32(s)
    rounds.ripple(s, 420, 268, (70, 104, 140, 178), .8, 'b0fff0', .62, 2.2, 4.0, 3., .26); f32(s); s.vignette(); dark(s, 356, 402, .14); return s


def old_stain():
    """His hand knows how large it was, and where its edges are. There is only air below it."""
    import oldking, story_picnic as P
    s = P.grave(); tinted(s, 'd8b4d8', 1.02); f32(s); yy, xx = grid()
    s.glow(150, 120, 520, 260, 'ff9c70', .28); f32(s)
    big(s, P.prop(170, 70, P.bench), 214, 402, 4)
    im, ox, oy = oldking.draw('wait', lean=17, nod=9, handR=(28, 13.5, 11), handL=(27, 14.5, -6), open=True); big(s, (im, ox, oy), 240, 398, 4)
    q = np.hypot((xx - 432) / 118, (yy - 282) / 30); e = (np.abs(q - .97) < .035) & (np.sin(np.arctan2((yy - 282) / 30, (xx - 432) / 118) * 22) > -.1) & (xx > 372); s.a[e] = s.a[e] * .35 + hx('fff0d8') * .65; f32(s)      # where its edge would be
    for x, y, l in ((384, 262, 60), (396, 280, 96), (392, 298, 70)):  # three strokes in the air: from left to right, and once more
        for u in range(0, l, 4): rect(s, x + u, y - 3 * np.sin(u / l * np.pi), x + u + 4, y + 2 - 3 * np.sin(u / l * np.pi), 'fff4e0')
    f32(s); s.vignette(); dark(s, 372, 412, .15); return s


# ---------------------------------------------------------------- 10 to 13

def chuckle():
    """Tau's slippers are where he has left them. On the shelf stands a crate that cannot keep still."""
    from story_guffaw import crate, ha
    from story_shelf import made, slipper
    s = Stage(); yy, xx = grid(); n, f = noise(480, 640, 60, 3, 9), noise(480, 640, 5, 2, 3); s.a[:] = ramp(clip(.60 + .16 * (n - .5) - yy / 900 - .5 * np.abs(xx / 640 - .56) + .05 * (f - .5)), [(0, '10102c'), (.5, '2c3064'), (1, '6470a8')])
    for x in range(-40, 640, 122): rect(s, x, 0, x + 3, 330, '14143c'); rect(s, x + 3, 0, x + 5, 330, '5460a0'); [rect(s, x + 12, y, x + 16, y + 4, '8490c4') for y in (24, 116, 208, 300)]
    m = yy > 326; v = (yy - 326) / 100; s.a[m] = ramp(clip(.7 - .5 * v + .2 * (n - .5)), [(0, '1c1434'), (.5, '4c3454'), (1, '8c6070')])[m]; e = m & (np.abs((xx - 320) / (1 + np.clip(v, 0, 2)) % 58) < 3); s.a[e] *= .62; rect(s, 0, 322, 640, 328, 'a07c88'); f32(s)
    d = np.hypot(xx - 118, yy - 130); s.a[d < 62] = hx('a87840'); s.a[d < 57] = hx('5c3c38'); g = ramp(clip((yy - 80) / 110), [(0, '101840'), (1, '34509c')]); s.a[d < 50] = g[d < 50]; f32(s); starry_ = np.random.default_rng(3); [rect(s, x, y, x + 2, y + 2, 'e8f0ff') for x, y in zip(starry_.uniform(84, 150, 9), starry_.uniform(92, 166, 9))]; s.a[np.hypot(xx - 132, yy - 118) < 13] = hx('fff4d0'); f32(s)
    m = np.abs((xx - 118) * .9 - (yy - 130) * .9) < 46; m &= (d > 58) & (xx > 118) & (yy < 330); s.a[m] = s.a[m] * 1.0 + hx('283c70') * .5; f32(s); m = ((xx - 300) / 74) ** 2 + ((yy - 356) / 13) ** 2 < 1; s.a[m] += hx('283c70') * .7; f32(s)            # the moon through the round window
    for y in (112, 268): rect(s, 232, y, 640, y + 10, '7c5c78'); rect(s, 232, y, 640, y + 3, 'c09cac'); rect(s, 232, y + 10, 640, y + 15, '1c1434'); [rect(s, x, y + 10, x + 6, y + 34, '4c3454') for x in (250, 430, 612)]
    f32(s); t = np.array([.62, .62, .86], np.float32)
    def box(c, w, h, m1): c.hull((0, h, 0), slab(w, h, 12, 1), m1); [c.hull((x, h, .4), slab(1.6, h + .6, 12.4, .3), 'cream') for x in (-w * .6, w * .6)]; c.hull((0, h, 12.8), slab(5, 3.4, .4), 'white')
    for x, y, w, h, m1 in ((292, 112, 16, 12, 'plum'), (376, 112, 13, 16, 'bake'), (458, 112, 20, 9, 'crust'), (560, 112, 14, 14, 'plum'), (282, 268, 12, 17, 'crust'), (590, 268, 16, 13, 'plum')): big(s, made(60, 50, lambda c: box(c, w, h, m1), 12, 10, 6), x, y + 2, 2, tint=t)
    s.glow(436, 214, 330, 260, 'ffc870', .34); big(s, crate(False, 5.), 436, 268, 3); f32(s); ha(s, 436, 196, 84, 7, 200, 340); ha(s, 436, 230, 92, 2, 168, 176); ha(s, 436, 230, 92, 2, 4, 12); f32(s)
    big(s, made(56, 26, lambda c: (slipper(c, (-12, 0, 6), rot('y', 14)), slipper(c, (12, 0, -4), rot('y', -26))), 0, 14, 6), 184, 380, 5); f32(s); s.vignette(); dark(s, 372, 408, .16); return s


def porthole():
    """The lamp is out, and the log book is still open. Somebody outside reads it, and he takes his time."""
    s = Stage(); yy, xx = grid(); n, f = noise(480, 640, 60, 3, 9), noise(480, 640, 5, 2, 3); s.a[:] = ramp(clip(.44 + .16 * (n - .5) + .05 * (f - .5) - .4 * np.hypot((xx - 330) / 480, (yy - 170) / 380)), [(0, '0c0c24'), (.5, '2c2c5c'), (1, '6c70a8')])
    for x in range(-20, 660, 132): rect(s, x, 0, x + 3, 300, '10102c'); rect(s, x + 3, 0, x + 5, 300, '50548c'); [rect(s, x + 12, y, x + 17, y + 5, '8088b4') for y in (18, 124, 230)]
    f32(s); d = np.hypot(xx - 352, yy - 142); keep = s.a.copy(); sky_ = ramp(clip((yy - 10) / 270), [(0, '1c2860'), (.6, '4c70b4'), (1, 'a4d0ec')]); s.a[d < 122] = sky_[d < 122]; f32(s); s.glow(352, 160, 330, 300, 'a8d8ff', .28); r = np.random.default_rng(6)
    for _ in range(40): x, y = r.uniform(230, 474), r.uniform(20, 262); rect(s, x, y, x + 2, y + 2, 'f4f8ff')
    im, ox, oy = snail('idle'); h = im.shape[0]; big(s, (im, ox, oy), 572, 306, 6); f32(s); hole = d < 122; s.a[~hole] = keep[~hole]; e = hole & (np.abs((xx + yy) % 260 - 60) < 9); s.a[e] = clip(s.a[e] * .8 + .16); f32(s)
    ring_ = (d >= 120) & (d < 142); an = np.arctan2(yy - 142, xx - 352); s.a[ring_] = ramp(clip(.55 - .45 * np.sin(an + .6) * np.sign(131 - d) + .1), [(0, '4c2c34'), (.4, 'a86c38'), (.75, 'e8b050'), (1, 'fff0a8')])[ring_]; m = (np.abs(d - 143) < 2) | (np.abs(d - 120) < 2); s.a[m] = hx('2c1828'); f32(s)
    for a in np.arange(12) * np.pi / 6 + .2: x, y = 352 + 131 * np.cos(a), 142 + 131 * np.sin(a); s.a[np.hypot(xx - x, yy - y) < 5] = hx('fff0b8'); s.a[np.hypot(xx - x - 1, yy - y - 1) < 3] = hx('a87038')
    m = yy > 292; s.a[m] = ramp(clip(.6 - (yy - 292) / 260 + .2 * (n - .5)), [(0, '1c1028'), (.5, '5c3c48'), (1, 'a87858')])[m]; m = (yy > 292) & (yy < 297); s.a[m] = hx('c89878'); f32(s)
    for k in (-1, 1):                                                 # two pages, a little curved, in the light of the window
        t = clip((yy - 262) / 92); u = (xx - 236) * k / (118 + 34 * t); lift = 9 * np.sin(clip(u) * np.pi); m = (u > 0) & (u < 1) & (yy > 262 - lift) & (yy < 356 - lift * .7); cov = (u > -.02) & (u < 1.05) & (yy > 264 - lift) & (yy < 364 - lift * .5); s.a[cov & ~m] = hx('28407c'); s.a[m] = (hx('f0e4c8') * (.98 - .34 * np.exp(-((u - .02) / .10) ** 2) - .10 * u + .06 * (n - .5))[..., None])[m]
    f32(s); [rect(s, 106 + 5 * j, 296 + 16 * j, 214 - 26 * (j == 2), 298 + 16 * j, 'a898a4') for j in range(4)]; write(s, 'behind', 258, 298, 9., '34509c', 4, k=2.4); write(s, 'glass', 262, 328, 9., '34509c', 6, k=2.4)
    s.vignette(); dark(s, 350, 396, .14); return s


def plenty_of_time():
    """The house stands on its toes to see further. Down there something silver is on its way, and it is not in a hurry."""
    import lodger, number44
    from story_view import far_away, garden, of, small_
    s = far_away(); yy, xx = grid(); n, f = noise(480, 640, 60, 3, 8), noise(480, 640, 5, 2, 7)
    P = np.array(bezier([np.array(p, float) for p in ((660, 262, 0), (560, 300, 0), (640, 326, 0), (476, 318, 0))], 200))[:, :2]
    for i, (x, y) in enumerate(P): w = 1 + 3.4 * i / 200; rect(s, x - 2, y - w / 2, x + 4, y + w / 2 + 1, 'f4faff' if i % 9 else 'ffffff'); i % 25 == 12 and (rect(s, x - 5, y, x + 7, y + 2, 'ffffff'), rect(s, x, y - 5, x + 2, y + 7, 'ffffff'))
    f32(s); s.glow(470, 312, 90, 60, 'ffffff', .4); small_(s, 468, 312); f32(s)
    t = 330 + 58 * clip((xx - 250) / 190) ** 1.6 * 3 + 5 * (f - .5); m = yy > t; s.a[m] = (ramp(clip((yy - t) / 110 + (n - .5) * .3), [(0, 'c8ec88'), (.1, '74b45c'), (1, '24543c')]) * (.9 + .2 * f)[..., None])[m]; f32(s)          # the edge of their hill
    big(s, of(number44, 'edge', 1, lean=9., tiptoe=1.5, cap=.3, door=.4, flap=1., eyes='open'), 170, 346, 3); f32(s)
    big(s, of(lodger, 'look', 1), 338, 366, 3); s.vignette(); dark(s, 372, 414, .15); return s


def collector():
    """Behind the glass it is still August. He has brought a carton, and there is nothing in it yet."""
    import story_august as A
    from story_yesterday import dome, made
    s = place('july', rays=.5, show=lambda x, k: k < .5); f32(s); yy, xx = grid(); m = clip((1.25 - np.maximum(np.abs(xx - 330) / 56, np.abs(yy - 166) / 40)) * 4)[..., None]; s.a = s.a * (1 - m) + np.roll(s.a, -112, 1) * m; f32(s); cx, y1, w, h = 472, 330, 151, 206; q = np.where(yy > y1 - 96, np.abs(xx - cx) / w, np.hypot((xx - cx) / w, (yy - y1 + 96) / (h - 96))); m = (q < 1) & (yy < y1); s.glow(cx, 250, 520, 420, 'd8ff90', .30)
    s.a[m] = ramp(clip((yy - 130) / 210), [(0, '8cd8f0'), (.45, 'd4f4d0'), (.72, 'fff4b0'), (1, '98cc58')])[m]; s.a[m & (np.hypot(xx - 548, yy - 182) < 18)] = hx('fffce0'); f32(s)
    r = np.random.default_rng(5)
    for _ in range(46): x, y, a = r.uniform(cx - 136, cx + 136), r.uniform(y1 - 26, y1), r.uniform(9, 20); g = m & (((xx - x) / a) ** 2 + ((yy - y) / (a * .8)) ** 2 < 1); s.a[g] = hx(('4c9c50', '6cb858', '8cd068')[_ % 3])
    for _ in range(26): x, y = r.uniform(cx - 130, cx + 130), r.uniform(y1 - 30, y1 - 6); rect(s, x, y, x + 6, y + 6, ('f890a8', 'fcd44c', 'ffffff', 'f89850')[_ % 4])
    e = m & (np.abs((xx + yy * .7) % 190 - 60) < 9); s.a[e] = s.a[e] * .78 + .22; f32(s); big(s, made(116, 100, dome, 0, 8, 6), cx, y1, 3)
    big(s, A.folk(1, .8, .6, sad=False), 74, 392, 3); big(s, snail('idle'), 268, 384, 2)
    def carton(c):                                                    # as large as he is, with all four flaps open
        c.hull((0, 15, 0), slab(23, 15, 17, .6), 'kraft'); c.hull((0, 30.4, 0), slab(21, .5, 15, .2), 'black'); c.hull((0, 15, 17.4), slab(4, 15, .4, .1), 'cream')
        for z, a in ((17, 58), (-17, -40)): c.hull((0, 32 + 5 * np.cos(np.radians(a)), z + 7 * np.sign(z)), slab(22.4, .7, 9, .2), 'kraft', R=rot('x', a))
        for x, a in ((23, -32), (-23, 32)): c.hull((x + 8 * np.sign(x), 33, 0), slab(9, .7, 16, .2), 'kraft', R=rot('z', a))
    import story_post
    big(s, story_post.made(100, 74, carton, -22, 20, 8), 404, 392, 2); f32(s); s.vignette(); dark(s, 378, 414, .15); return s


# ---------------------------------------------------------------- 14 and 16

CLOTHES = (('coat', ('2c5c9c', '5c94d0', '9cccf0'), 'fcd468'), ('gown', ('8c4c7c', 'd07cac', 'fcb8d4'), 'fff4e0'), ('stripes', ('4c9c94', '84d0bc', 'd0f8e4'), 'fff8e8'), ('suit', ('242c50', '44508c', '7c8cc0'), '5cc0b8'), ('tunic', ('8c6420', 'd4a038', 'fce08c'), '5c4470'), ('gown', ('3c6c4c', '6ca46c', 'b0d898'), 'fcd468'), ('stripes', ('6c5498', 'a084d0', 'd8c4f8'), 'fff8e8'))


def on_the_line(s, x, y, kind, tones, trim, k=1., blow=0.):
    """A costume on the line with nobody in it. blow: how far the wind lifts its hem."""
    yy, xx = grid(); v = (yy - y) / (128 * k); u = (xx - x - blow * 46 * clip(v) ** 1.7) / (40 * k); wave = .10 * np.sin(v * 7 + x) * clip(v); u = u + wave
    side = dict(coat=.50 + .34 * v, gown=np.where(v < .42, .52 - .22 * v, .43 + 1.0 * (v - .42)), stripes=.54 + .06 * v, suit=.56 - .04 * v, tunic=.52 + .20 * v)[kind]; end = dict(coat=1.02, gown=1.12, stripes=.86, suit=.78, tunic=.74)[kind] + .035 * np.sin(u * 9 + x)
    body_ = (v > 0) & (v < end) & (np.abs(u) < side); neck = (np.hypot(u / .24, v / .10) < 1); a = np.abs(u); arm = (v > .02) & (np.abs(a - .60 - .36 * v) < .17) & (v < (.62 if kind != 'gown' else .22)); cuff = arm & (v > (.54 if kind != 'gown' else .15)); m = (body_ | arm) & ~neck
    if kind == 'suit': legs = (v >= .74) & (v < 1.18) & (np.abs(a - .29) < .20); m |= legs
    if kind == 'stripes': legs = (v >= .82) & (v < 1.0) & (np.abs(a - .30) < .22); m |= legs
    fold = .5 + .5 * np.sin(u * 8.6 + 2.4 * v + x); tone = clip(.52 + .30 * (fold - .5) * (1 + v) - .22 * u); col = ramp(tone, [(0, tones[0]), (.5, tones[1]), (1, tones[2])]); edge = (np.roll(m, 2, 0) & np.roll(m, -2, 0) & np.roll(m, 2, 1) & np.roll(m, -2, 1)) ^ m
    s.a[m] = col[m]; T = hx(trim)
    if kind == 'stripes': q = m & (np.floor(v * 9) % 2 == 0); s.a[q] = (T * (.82 + .2 * tone)[..., None])[q]
    if kind == 'coat': q = body_ & ~neck & (np.abs(u) < .025); s.a[q] = hx(tones[0]); [s.a.__setitem__(m & (np.hypot(u - .10, (v - g) * 3) < .055), T) for g in (.24, .38, .52)]
    if kind == 'gown': q = body_ & (np.abs(v - .42) < .035); s.a[q] = T; q = body_ & (v > end - .07); s.a[q] = T
    if kind == 'suit': q = body_ & (np.abs(u) < .13 * (1 - v / .40)) & (v < .40); s.a[q] = hx('fff8f0'); q = body_ & (np.abs(u) < .045) & (v < .36) & (v > .08); s.a[q] = T
    if kind == 'tunic': q = body_ & ((np.abs(v - .50) < .035) | (v > end - .06)); s.a[q] = T; q = body_ & (np.abs(u) + np.abs(v - .27) * 2.6 < .16); s.a[q] = T
    q = cuff & m; s.a[q] = (T * (.86 + .2 * tone)[..., None])[q]; s.a[edge] = hx('2c2040'); f32(s)
    for d in (-.40, .40): X = x + d * 40 * k; rect(s, X - 3, y - 9, X + 3, y + 9, 'b07848'); rect(s, X - 3, y - 9, X - 1, y + 9, 'f0c088')


def wash_day():
    """All of them are washed, and the wind tries them on. She holds the only hanger that nothing hangs on."""
    from story_guffaw import deck
    s = deck(); line_ = lambda x, a: a + 22 * np.sin(np.clip(x / 640, 0, 1) * np.pi)
    for row, (a, k, n, x0, gap) in enumerate(((60, .62, 9, 26, 74), (72, 1.18, 6, 58, 108))):
        for x in range(0, 640, 2): y = line_(x, a); rect(s, x, y, x + 2, y + 3, '6c5060')
        for i in range(n):
            x = x0 + gap * i
            if row and i == 4: continue
            kind, tones, trim = CLOTHES[(i * 3 + 2 * row) % len(CLOTHES)]; on_the_line(s, x, line_(x, a), kind, tones, trim, k, .5 + .25 * np.sin(i * 2.1 + row))
        if not row: s.a = s.a * .74 + hx('c8dcec').astype(np.float32) * .26; f32(s)
    def hanger(c): c.tube([(0, 8, 0), (0, 13, 0), (3, 16, 0), (2, 20, 0), (-2, 20, 0)], [1.1], 'steel_'); c.tube([(-21, -1, 0), (-12, 5, 0), (0, 8, 0), (12, 5, 0), (21, -1, 0)], [2, 2.4, 2.6, 2.4, 2], 'wood_'); c.tube([(-19, -2, 0), (19, -2, 0)], [1.1], 'wood_')
    c = Canvas(60, 40, 30, 12, yaw=0, pitch=0); hanger(c); im = c.finish({'steel_': (R('4c5474', '8c9cbc', 'd4e0f0', 'ffffff'), .5), 'wood_': (R('5c3430', 'a06844', 'd8a468', 'fce0a8'), .2)}, front=1)[0]
    big(s, past.riva('rest', 1, handR=(23, 33, 8), nod=2, eyes='open'), 452, 388, 4); big(s, (im, 30, 28), 560, 252, 3); f32(s); s.vignette(); dark(s, 372, 410, .16); return s


def flat():
    """The ladle is down, and nothing hisses. Two lights go over the chimneys, and she knows what they hum."""
    from story_evenfield import hum
    s = place('cinder', rays=.4, show=lambda x, k: k < .5); tinted(s, 'a8a4e0', .92); yy, xx = grid(); m = clip((190 - yy) / 150)[..., None]; s.a = s.a * (1 - m * .62) + hx('141440') * m * .62; starry(s, 120, 46)
    im = mother.draw(mother.pose(lean=-10, pos=(-2, 0, 0), handF=(30, 26, -34), ladle=(-52, 0), handN=(18, 12, 42), lids=.12, pipes=.28, heat=.5, face=26))[0]; big(s, (im, mother.OX, mother.H - mother.OY), 236, 352, 3, True)                # she leans back to see them
    f32(s); s.glow(214, 230, 420, 300, 'ff8040', .22)
    for x, y, c, q in ((512, 92, 'ffd890', 1.), (572, 66, 'c8fff0', .9)): s.glow(x, y, 120, 100, c, .5); rect(s, x - 4, y - 4, x + 6, y + 6, 'ffffff'); rect(s, x - 10, y, x + 12, y + 2, c); rect(s, x, y - 10, x + 2, y + 12, c); hum(s, x - 4, y + 44, .62 * q, 2)
    f32(s); s.vignette(); dark(s, 356, 402, .15); return s


ALL = ('bidder', 'successor', 'meadow_square', 'practice', 'unstamped', 'oldest_letter', 'dusting', 'echo_sleeps', 'old_stain', 'chuckle', 'porthole', 'plenty_of_time', 'collector', 'wash_day', 'flat')
NAMES = {'after_' + n: n for n in ALL}                                 # in the game they are called after their place, since some words are taken
ALL = tuple(NAMES)
