"""The stills of the acts 21 to 23, on three ships that are never of one opinion.

What counts lies above y 335, for below it stands what is said. Riva wears the hatband. The clothes that the acts before bring are not
drawn yet: whoever builds these acts puts them into tau() and riva(), and every still has them."""
import functools
import numpy as np
import actually, agreeable as white, board as plank, emil, footnote, hero, inspector, needle, partner, scene_ships as sc, ship
from clock import R, drum
from raster import Canvas, bezier, hexc, rot, slab
from scene import noise, ramp
from stage import *
from story import big, place
from story_august import rect
from story_home import MATS as HOME, board, bowl_, pot, seat, steam
from story_low import grid
from story_passage import done, leant, low, seg
from story_post import f32
from story_shelf import MATS as SHELF, lantern
from story_yesterday import GLYPHS, arc, clip, mouse, paper, planks, write
from galley import WINDOW, kitchen
from threeships import SHIPS, coin

MATS = SHELF | HOME | white.MATS | plank.MATS | SHIPS | sc.low.SEA
HF, PF = hero.frames() | hero.stills(), partner.frames() | partner.stills()
pick = lambda F, k, i: F[k] if isinstance(F[k], dict) else F[k][min(i, len(F[k]) - 1)]
TAU, RIVA = hero.draw_scorch, partner.draw_band                                                                       # the clothes of the two


def tau(pose='rest', i=1, look=None, **kw): return (look or TAU)(pick(HF, pose, i) | dict(sheathed=True, bare=True) | kw)[0], hero.OX, hero.H - hero.OY
def riva(pose='rest', i=1, look=None, **kw): return (look or RIVA)(pick(PF, pose, i) | dict(tool=False) | kw)[0], partner.OX, partner.H - partner.OY


@functools.cache
def moves(m): return __import__(m).frames()


def of(m, pose='idle', i=0, **kw): M = __import__(m); f = moves(m)[pose]; return M.draw((f if isinstance(f, dict) else f[min(i, len(f) - 1)]) | kw)[0], M.OX, M.H - M.OY


def made(w, h, paint, yaw=0, pitch=10, oy=8, k=1.):
    c = Canvas(int(w * k), int(h * k), int(w * k) // 2, oy, yaw=yaw, pitch=pitch)
    if k != 1: c.world = np.eye(3) * k; c.stretched = True
    paint(c); return c.finish(MATS, front=1)[0], c.ox, c.h - c.oy


def prop(fn, *a, k=1.): w, h, y, p, paint, _ = fn(*a); return made(w + 14, h + 16, paint, y, p, k=k)
def tie(**kw): return ship.finish(ship.ship(ship.ALL, turn=0, name=True, **kw)), 150, 162
def her(left=False, legs=False, eyes=.45): im = white.finish(white.agreeable(legs=legs, eyes=eyes, mirror=left)); w, h = im.shape[1], im.shape[0]; return (im[:, ::-1], w - white.OX, h - white.OY) if left else (im, white.OX, h - white.OY)


def heaven(cols=((0, '3c7cc0'), (.5, '8cc4e4'), (.8, 'dcf0f4'), (1, 'f4f4ec')), seed=5, high=.5):
    """Only sky, and clouds with a lit edge."""
    s = Stage(); yy, xx = grid(); s.a[:] = ramp(clip(yy / 420), list(cols)); n = noise(480, 640, 120, 5, seed); m = clip((n - high) * 7 * np.interp(yy, [0, 120, 400], [.4, .8, 1.3])); top = clip((n - np.roll(n, -12, 0)) * 9 + .55); s.a = s.a * (1 - m[..., None]) + ramp(np.round(top * 6) / 6, [(0, 'a4b8d8'), (.5, 'e0e8f0'), (1, 'ffffff')]) * m[..., None]; return f32(s)


def alley(s, vx=320, vy=168, cols=('e4ecf0', '9cb0c8', 'f4f8f8', '3c6484', '3c5c8c'), dim=1., every=1., doors=True, end='fff8dc', numbers=True):
    """A corridor in which one door looks like the other. cols: wall, its far end, ceiling, runner, doors."""
    yy, xx = grid(); wall, far, roof, run, door = map(hx, cols); X, B, T = 320., 236., 168.; side = np.abs(xx - vx) / X; dy = np.where(yy > vy, (yy - vy) / B, (vy - yy) / T); d = np.maximum(np.maximum(side, dy), .035); w = side >= dy; z = 1 / d; k = clip((z - 1) / 15)[..., None] ** .7; n = noise(480, 640, 8, 2, 3)[..., None] - .5
    lit = 1 - .16 * (np.floor(z * every * 2) % 2)[..., None] * (1 - k); s.a[:] = np.where(w[..., None], (wall * (1 - k) + far * k), np.where((yy > vy)[..., None], hx('6c5c64') * (1 - k) + far * k, (roof * (1 - k) + far * k) * lit)) + .03 * n
    m = ~w & (yy > vy) & (side < .52 * d); s.a[m] = ((run * (1 - k) + far * k) * (.94 + .1 * n))[m]; m &= side > .46 * d; s.a[m] = (hx('ecc868') * (1 - k) + far * k)[m]; high = (vy + B * d - yy) / ((B + T) * d); u = (z * every) % 1
    m = w & (high < .10); s.a[m] = (door * .7 * (1 - k) + far * k)[m]; m = w & (np.abs(high - .84) < .012); s.a[m] = (door * (1 - k) + far * k)[m]
    if doors:
        q = lambda a, b, c, e: w & (u > a) & (u < b) & (high > c) & (high < e); put = lambda m, c: s.a.__setitem__(m, (hx(c) * (1 - k) + far * k)[m]) if isinstance(c, str) else s.a.__setitem__(m, (c * (1 - k) + far * k)[m])
        put(q(.18, .66, 0, .75), 'fcfcf8'); put(q(.22, .62, 0, .725), door); put(q(.22, .26, 0, .725), door * 1.4); m = w & (np.hypot((u - .42) / .10, (high - .59) / .062) < 1); put(m, 'f4e4b0'); m = w & (np.hypot((u - .42) / .072, (high - .59) / .045) < 1); put(m, '24385c'); numbers and put(q(.32, .52, .42, .48), 'fcf8ec'); numbers and put(q(.36, .48, .44, .46), 'b83c50'); m = w & (np.hypot((u - .56) / .024, (high - .34) / .014) < 1); put(m, 'fcd468')
    m = d < .05; s.a[m] = hx(end); s.a = s.a * dim; f32(s); s.glow(vx, vy, 150, 150, end, .5 * dim); return f32(s)


def seated(s, look='sit', t=None, r=None, things=lambda c: None): seat(s, t or tau(look), 104, False); seat(s, r or riva(look), 540, True); board(s, things)


# ---------------------------------------------------------------- twenty-first act, arrival

def third_ship():
    """The two who know each other, and somebody very narrow who comes in from the right."""
    s = heaven(); big(s, tie(), 118, 334, 1); big(s, her(eyes=.62), 312, 204, 1, tint=np.array([.96, .98, 1.])); f32(s); im, ox, oy = needle.picture(wind=.6); big(s, (im[:, ::-1], im.shape[1] - ox, oy), 690, 372, 2); return done(f32(s))


def into_wind():
    """She turns into the wind so that one sees all of her. Nobody has ever seen a scratch."""
    s = heaven(seed=9, high=.54); yy, xx = grid()
    for x, y, l in ((30, 66, 120), (420, 40, 170), (500, 238, 110), (90, 250, 90)): m = (np.abs(yy - y - 3 * np.sin(xx / 26)) < 1.2) & (xx > x) & (xx < x + l); s.a[m] = s.a[m] * .3 + .7
    im = needle.picture(wind=1.3)[0]; big(s, (im, needle.OX, needle.H - needle.OY), 344, 268, 1); f32(s); ys = 322; rect(s, 0, ys, 640, 480, '5c4454'); rect(s, 0, ys, 640, ys + 4, 'e8c078'); [rect(s, x, 292, x + 4, ys, 'c89858') for x in range(18, 640, 84)]; rect(s, 0, 288, 640, 293, 'fcdc90'); rect(s, 0, 293, 640, 295, '6c4444')
    big(s, riva('away'), 92, 336, 3); big(s, tau(), 176, 336, 3); return done(f32(s))


def cabins(empty=False):
    """Two hundred and four doors. Every one of them has been opened from the inside, once."""
    s = alley(Stage()) if not empty else alley(Stage(), cols=('8c98b8', '5c6c94', '8490b4', '3c4c78', '34486c'), end='c8d4f0'); empty or [big(s, riva('rest', 1), 268, 330, 3), big(s, tau('rest', 1), 372, 334, 3, True)]; return done(f32(s))


def not_soup():
    """He holds it up to a pipe, because that is where her voice comes out."""
    s = f32(place('emptydeck', rays=.35, show=lambda x, k: k < .45)); big(s, prop(sc.funnel, 1, k=2.1), 472, 330, 2, True); big(s, mouse('stand', 0, handN=(12, 15, 6), handF=(12, 15, -4), lean=-6, nod=-14), 208, 326, 4, True); f32(s); big(s, made(30, 24, lambda c: (bowl_(c, 0, 0), None), 0, 10, -14), 262, 292, 4); steam(s, (262, 196)); return done(f32(s))


def sleeve():
    """She rolls up what she has got to roll up. That is how one knows that she means it."""
    s = f32(place('emptydeck', rays=.5, show=lambda x, k: k < .4)); big(s, riva('arm', 1), 398, 334, 5, True); big(s, tau('rest', 1), 214, 334, 5); return done(f32(s))


# ---------------------------------------------------------------- the end

def turns_round():
    s = f32(place('bow', rays=.4, show=lambda x, k: k < .5)); big(s, riva('rest', 1), 74, 326, 3); big(s, tau('rest', 1), 160, 330, 3); big(s, of('actually', 'idle'), 452, 332, 2); s.glow(470, 120, 260, 260, 'ffe8b0', .16); return done(f32(s))


def nobody(): return cabins(True)


def finger_sinks():
    """For the first time in twenty years her finger points at nobody."""
    s = f32(place('bow', sky=(.92, .86, 1.), land=(.92, .88, 1.), rays=.3, show=lambda x, k: k < .5)); big(s, of('actually', 'soft'), 420, 332, 2); big(s, tau('rest', 1), 258, 332, 3); big(s, riva('rest', 1), 168, 330, 3); s.glow(420, 160, 330, 300, 'ffe0b0', .2); return done(f32(s))


def in_window(pose='soft', i=0, cols=((0, '2c3c78'), (.6, '9080b0'), (1, 'f0b8a0'))):
    """What one sees in the round window of the galley: evening, and a pointed nose with somebody on it who does not want to come in."""
    s = heaven(cols, 7, .56); big(s, of('actually', pose, i), 302, 332, 2, True); return f32(s).a


def round_table():
    """She has not come in. She has only come very near to the window."""
    s = kitchen(in_window('correct', 1), .4)
    def things(c): bowl_(c, -21, crack=True); bowl_(c, 21); pot(c, 0)
    big(s, mouse('stand', 0), 214, 300, 3, True); seated(s, things=things); steam(s, (322, 178)); s.glow(322, 210, 420, 260, 'ffc080', .2); return done(f32(s))


def nothing_to_add():
    """The potato is in. Everybody waits for what she says, and she waits as well."""
    s = kitchen(in_window('soft'), .4)
    def things(c): pot(c, 0); c.blob((-18, 25.4, 3), (4.6, 2.6, 3.4), 'crust'); c.hull((-18, 26.6, 5), slab(3.4, .6, .6), 'pillow'); c.tube([(14, 23.6, 5), (22, 23.8, 2)], [.8], 'tin')
    seated(s, t=tau('sit', nod=-10), r=riva('sit', nod=-8), things=things); steam(s, (322, 168), (306, 150), (340, 144)); s.glow(322, 190, 420, 300, 'ffc080', .24); return done(f32(s))


def second_helping():
    """Later. The window is dark, the pot is empty, and one of the two says what has been true for a long time."""
    s = kitchen(heaven(((0, '0c1030'), (1, '2c3468')), 4, .7).a * .8, .16); s.a *= np.array([.74, .72, .94], np.float32)
    def things(c): bowl_(c, -13, crack=True); bowl_(c, 13)
    seat(s, tau('sit', nod=8), 154, False); seat(s, riva('sit', nod=4), 488, True); board(s, things); s.glow(322, 210, 400, 260, 'ffb060', .42); return done(f32(s))


def in_the_queue():
    """In front of the pot everybody stands as they come, and next to the inspector somebody whom one only sees when one looks down."""
    s = f32(place('emptydeck', sky=(.62, .58, .84), land=(.70, .64, .82), rays=.2, show=lambda x, k: k < .4)); big(s, prop(sc.tureen, 1, k=2.), 92, 328, 2); s.glow(92, 236, 240, 220, 'ffd090', .5); f32(s); steam(s, (92, 150), (112, 164)); big(s, of('inspector'), 300, 332, 2, True); big(s, of('footnote'), 470, 332, 2, True); return done(f32(s))


GLYPHS.setdefault('I', (.4, [[(.16, 1.78), (.16, .02)]])); GLYPHS.setdefault('1', (.7, [[(.1, 1.4), (.4, 1.78), (.4, .02)]])); GLYPHS.setdefault('O', (1.1, [arc(.5, .9, .5, .9, 90, 450, 18)])); GLYPHS.setdefault('W', (1.6, [[(0, 1.75), (.4, 0), (.78, 1.3), (1.15, 0), (1.55, 1.75)]])); GLYPHS.setdefault('q', (1., [arc(.45, .5, .45, .5, 90, 450, 14), [(.92, 1.), (.9, -.7)]])); GLYPHS.setdefault('L', (.9, [[(0, 1.78), (.02, .02), (.84, .04)]]))


def book(lines, draw):
    """The page of a day in the logbook: on the right what Tau writes, on the left what Riva draws. lines: (text, row)."""
    s = Stage(); s = planks(s); s.a = s.a * .5; yy, xx = grid(); f32(s); rect(s, 70, 24, 572, 336, '34508c'); rect(s, 70, 332, 572, 338, '1c2c5c'); [paper(s, *b, 'fbf0d4', (), 4 + i) for i, b in enumerate(((82, 32, 320, 326), (320, 32, 560, 326)))]; m = (np.abs(xx - 320) < 26) & (yy > 32) & (yy < 328); s.a[m] *= (1 - .34 * np.exp(-(np.abs(xx - 320) / 9)))[..., None][m]; f32(s)
    for y in range(66, 320, 34): rect(s, 98, y, 304, y + 2, 'd4c8c8'); rect(s, 338, y, 544, y + 2, 'd4c8c8')
    for j, (line, r) in enumerate(lines): write(s, line, 344, 98 + 34 * r, 12.4, '3c4c80', 3 + j, k=2.6)
    def pen(pts, c='3c4c80', w=1.5): [s.a.__setitem__(seg(xx, yy, p, r) < w, hx(c)) for p, r in zip(pts, pts[1:])]
    def loop(x, y, r, c='3c4c80', w=1.5, k=1.): s.a[np.abs(np.hypot((xx - x) / k, yy - y) - r) < w] = hx(c)
    draw(s, pen, loop); f32(s); s.glow(320, 180, 640, 380, 'ffe8b8', .12); s.vignette(); return low(f32(s), 340, 360)


def logbook():
    def draw(s, pen, loop):                                                                                        # a very long ship, all windows empty, and one of them is not
        pen([(94, 196), (120, 172), (262, 172), (312, 184), (262, 206), (120, 210), (94, 196)]); pen([(128, 172), (128, 156), (206, 156), (206, 172)]); pen([(306, 182), (306, 164), (300, 158)], w=1.8)
        for i in range(9): loop(122 + 17 * i, 189, 4.4, 'a884e0' if i == 5 else '3c4c80', 2. if i == 5 else 1.3)
        yy, xx = grid(); s.a[np.hypot(xx - 207, yy - 189) < 3.4] = hx('f8c860'); pen([(207, 214), (207, 232)], 'a884e0'); pen([(202, 219), (207, 213), (212, 219)], 'a884e0')
    return book((('Two hundred', 0), ('and four', 1), ('cabins.', 2), ('One is taken.', 4)), draw)


def lovly():
    """One door in the long corridor stands open a little, and there is light behind it. What is written on it nobody has corrected."""
    s = Stage(); yy, xx = grid(); n = noise(480, 640, 60, 3, 5)[..., None] - .5; s.a[:] = hx('4c5c88') + .06 * n; rect(s, 0, 300, 640, 480, '342c50'); rect(s, 0, 288, 640, 300, '2c3c68'); [rect(s, x, 0, x + 3, 288, '3c4c78') for x in range(26, 640, 118)]; f32(s)
    for x, on in ((70, 0), (320, 1), (570, 0)):
        rect(s, x - 74, 26, x + 74, 300, 'a8b8d4'); rect(s, x - 64, 36, x + 64, 300, '24385c')
        if on:
            m = (np.abs(xx - x) < 64) & (yy > 36) & (yy < 300); s.a[m] = ramp(clip((yy - 36) / 264), [(0, 'fff0b8'), (1, 'ffc868')])[m]; rect(s, x + 34, 150, x + 64, 300, 'e8a858'); rect(s, x + 38, 196, x + 64, 204, 'fffaf0'); f32(s)                                              # a bed with a turned down sheet
            m = (xx > x - 64) & (xx < x + 34) & (yy > 36 + (xx - x + 64) * .10) & (yy < 300 + (xx - x + 64) * .14); s.a[m] = hx('3c5c8c'); m &= xx > x + 28; s.a[m] = hx('6c8cb8'); m = np.hypot((xx - x + 16) / .86, yy - 96) < 23; s.a[m] = hx('ecc458'); m = np.hypot((xx - x + 16) / .86, yy - 96) < 17; s.a[m] = hx('fff0b8'); f32(s)
            paper(s, x - 60, 142, x + 24, 190, 'fffaf0', (), 3); write(s, 'Lovly.', x - 54, 173, 11.4, '34508c', 5, k=2.6); rect(s, x - 34, 214, x + 2, 232, 'fcf8ec')
            for i, d in enumerate('117'): [rect(s, x - 29 + 10 * i + 2 * a, 218 + 2 * b, x - 27 + 10 * i + 2 * a, 220 + 2 * b, 'b83c50') for b in range(5) for a in range(3) if sc.DIGITS[d].replace('\n', '')[b * 3 + a] == '1']
        else: rect(s, x - 64, 36, x - 58, 300, '3c5480'); m = np.hypot(xx - x, yy - 96) < 23; s.a[m] = hx('a08c58'); m = np.hypot(xx - x, yy - 96) < 17; s.a[m] = hx('141c3c')
    m = (yy > 300) & (np.abs(xx - 330) < 60 + (yy - 300) * 1.2); s.a[m] = s.a[m] * .4 + hx('f8c070') * .6 * np.interp(yy, [300, 420], [1, .3])[..., None][m]; f32(s); s.glow(330, 180, 330, 380, 'ffd080', .3); return done(f32(s))


def place_cards():
    """The other white one lays a table, all by herself. It is longer than anybody can see, and there is a card at every plate."""
    s = Stage(); s.a[:] = np.kron(np.clip(sc.far_longtable(False, False), 0, 1)[::2, ::2], np.ones((2, 2, 1)))[30:480 + 30, 40:680] if sc.H >= 510 else np.pad(np.clip(sc.far_longtable(False, False), 0, 1)[30:, 40:680], ((0, 510 - sc.H), (0, 0), (0, 0)), 'edge'); f32(s); yy, xx = grid(); hy = 82
    half = 4 + (yy - hy) * 1.24; on = (yy > hy) & (np.abs(xx - 320) < half); v = clip((yy - hy) / 250); m = (yy > hy) & ~on & (yy > 190); s.a[m] = hx('746888'); s.a[on] = ramp(v, [(0, 'fffaf0'), (.5, 'f0e4e4'), (1, 'd4c8d0')])[on]; m = (yy > hy) & (np.abs(np.abs(xx - 320) - half) < 1 + 3 * v); s.a[m] = hx('d8b060'); f32(s)
    for i in range(16)[::-1]:
        k = 1.5 / (1 + .36 * i); y = hy + 236 * k / 1.5
        for q in (-1, 1):
            x = 320 + q * (y - hy) * .86
            for r, c in ((44, 'b8acb8'), (42, 'ffffff'), (30, 'dcd4dc'), (28, 'fcf8f4')): s.a[np.hypot(xx - x, (yy - y) * 2.6) < r * k] = hx(c)
            cx, cy = 320 + q * (y - hy) * .48, y + 4 * k; i == 2 and q == 1 or (rect(s, cx - 17 * k, cy - 24 * k, cx + 17 * k, cy, '9c8c9c'), rect(s, cx - 15 * k, cy - 22 * k, cx + 15 * k, cy - 2 * k, 'fffcf0'), k > .5 and [rect(s, cx - 10 * k, cy - (16 - 6 * j) * k, cx + (9 - 5 * j) * k, cy - (13.6 - 6 * j) * k, '7c98b8') for j in range(2)])
    f32(s); arm = lambda c: (c.tube([(52, 40, -4), (34, 32, -2), (14, 20, 0)], [11, 10, 7.4], 'milk'), c.tube([(20, 24, 0), (15, 20.6, 0)], [8.8, 8.8], 'satin'), c.blob((6, 14, 0), (9, 7.4, 8), 'milk'), [c.tube([(2, 13 + 2.4 * z, 3 * z), (-6, 10 + 1.4 * z, 3 * z), (-9, 4, 2.6 * z)], [3.4, 3, 2.6], 'milk') for z in (-1, 0, 1)], c.tube([(4, 12, 7), (-3, 6, 7), (-8, 3, 4)], [3.2, 2.6], 'milk'), c.hull((-11, -3, 1), slab(9, 7, .7, .2), 'page', R=rot('z', 8)), [c.hull((-12 + 2 * j, -1 - 4 * j, 2), slab(5 - 2 * j, .6, .3), 'sea', R=rot('z', 8)) for j in range(2)])
    big(s, made(140, 80, arm, 0, 10, 20), 440, 208, 3); s.glow(320, 110, 360, 220, 'fff4dc', .2); return done(f32(s))


# ---------------------------------------------------------------- twenty-second act: one night

def pj(pose='rest', i=1, **kw): return tau(pose, i, hero.draw_night, **kw)                                       # both in what they sleep in
def pr(pose='rest', i=1, **kw): return riva(pose, i, partner.draw_night, **kw)


def pillow_(c, x=0, y=0, w=20, fat=8, a=0., mat='milk'):
    """A pillow, fat or thin: a cushion with four corners and a border in the color of her thread."""
    R = rot('z', a); q = lambda u, v, z: np.array([x, y, 0]) + R @ np.array([u, v, z], float); c.blob(q(0, 0, 0), (w * .86, fat, 13), mat, R=R); c.blob(q(0, 0, 0), (w * .96, fat * .62, 15), mat, R=R, new=False); [c.blob(q(w * .92 * i, 0, 13 * j), (3.4, fat * .4 + 1, 3.4), mat, R=R, new=False) for i in (-1, 1) for j in (-1, 1)]
    [c.mark(q(w * (.98 - .05 * abs(z) / 14), .4, z), hexc('34b0a8'), 3) for z in np.arange(-12, 13, .8)]


def bed_(c, pillow=8., cover='lilac', end='wood'):
    c.hull((0, 9, 0), slab(56, 5, 22, 1.5), end); c.hull((-57, 19, 0), slab(3, 19, 23, 1.5), end); c.hull((57, 13, 0), slab(3, 13, 23, 1.5), end); c.blob((0, 16, 0), (54, 6, 20), 'milk')
    if pillow: pillow_(c, -38, 21 + pillow * .7, 15, pillow, -14)
    [c.blob((x, 17.4, 1), (12, 7, 22), cover, new=x == -12) for x in (-12, 4, 20, 36, 46)]; c.tube([(-18, 23.6, 14), (-18, 24.6, 4), (-18, 23.4, -10)], [2.6], 'milk')


@functools.cache
def plume(turn, small=False):
    """One feather: a little bent, with a quill that looks out at its end."""
    R = rot('z', turn); q = lambda x, y, z=0: R @ np.array([x, y, z], float)
    def paint(c): c.tube([q(-7, -1), q(-2, .8), q(4, .8), q(8, -1)], [2.2, 3.6, 3.2, .6], 'milk'); c.tube([q(8, -1), q(12, -3)], [.7], 'satin2'); [c.mark(q(x, .8 + .3 * (x < 0), 3.6), hexc('a8b4d4'), 5) for x in np.arange(-5, 8, .6)]
    return made(32, 32, paint, 0, 0, 16, k=.62 if small else .9)


def plumes(s, n, x0, y0, x1, y1, seed=1, k=2, small=True):
    """Feathers wherever one looks."""
    r = np.random.default_rng(seed)
    for _ in range(n): big(s, plume(int(r.integers(0, 12)) * 30, small), int(r.uniform(x0, x1)), int(y0 + (y1 - y0) * r.uniform() ** .8), k)
    return f32(s)


def heap(s, x, y, w, h, seed=2, k=2):
    """A heap of feathers: the ones behind first, soft at its edge."""
    yy, xx = grid(); r = np.random.default_rng(seed); m = ((xx - x) / w) ** 2 + ((yy - y) / h) ** 2 < 1; m &= yy < y + 4; s.a[m] = (hx('b4b8d8') + (hx('f8f8ff') - hx('b4b8d8')) * clip((y - yy) / h)[..., None])[m]; f32(s)
    for i in range(int(w * h / 90)): a, q = r.uniform(0, np.pi), r.uniform(.3, 1.02) ** .5; big(s, plume(int(r.integers(0, 12)) * 30, True), int(x + w * q * np.cos(a)), int(y - h * q * np.sin(a) + 4), k)
    return f32(s)


def room(cols=('34486c', '26365c', '4c6890'), floor='3c3450', window=((0, '101c44'), (.7, '283c74'), (1, '4c5c94')), lit=.5, wx=440):
    """His cabin. The window is here, and the lamp, and the warm pipe."""
    s = Stage(); yy, xx = grid(); a, b, c = map(hx, cols); n = noise(480, 640, 8, 2, 5)[..., None] - .5; s.a[:] = a + .05 * n; m = xx % 66 < 3; s.a[m] = b; m = (xx % 66 > 2) & (xx % 66 < 5); s.a[m] = c; rect(s, 0, 214, 640, 220, cols[2]); m = yy > 220; s.a[m] = (s.a * .86)[m]; rect(s, 0, 292, 640, 480, floor); rect(s, 0, 286, 640, 293, cols[1])
    for y in (322, 360, 410): rect(s, 0, y, 640, y + 2, '28223c')
    d = np.hypot(xx - wx, yy - 106); s.a[d < 66] = hx('1c2444'); s.a[d < 62] = hx('b88c50'); s.a[d < 50] = hx('6c4830'); m = d < 47; s.a[m] = ramp(clip((yy - 58) / 96), list(window))[m]; f32(s)
    if lit < .9:
        r = np.random.default_rng(3); [rect(s, int(x), int(y), int(x) + 2, int(y) + 2, 'fff4d0') for x, y in zip(r.uniform(wx - 42, wx + 42, 26), r.uniform(66, 146, 26)) if np.hypot(x - wx, y - 106) < 43]
    rect(s, 600, 0, 616, 292, 'a86c40'); rect(s, 602, 0, 606, 292, 'f0b878'); [rect(s, 596, y, 620, y + 10, '7c4830') for y in (60, 190)]                                                 # the warm pipe
    return f32(s)


def doorway(s, x=92, y=300, w=52, h=236, col='ffdca0', inside='c88c58'):
    yy, xx = grid(); rect(s, x - w - 10, y - h - 10, x + w + 10, y, '1c2444'); rect(s, x - w - 6, y - h - 6, x + w + 6, y, '8c98b8'); m = (np.abs(xx - x) < w) & (yy > y - h) & (yy < y); s.a[m] = ramp(clip((yy - y + h) / h), [(0, inside), (1, col)])[m]
    m = (yy >= y) & (yy < y + 70) & (np.abs(xx - x - (yy - y) * .5) < w + (yy - y) * .5); s.a[m] = s.a[m] * .5 + hx(col) * .5 * np.interp(yy, [y, y + 70], [1, .1])[..., None][m]; return f32(s)


def bedroom(pillow=8., him=None, lit=.4):
    s = room(lit=lit); doorway(s); rect(s, 540, 196, 584, 202, 'a86c40'); rect(s, 556, 170, 568, 196, 'd8a860'); yy, xx = grid(); m = (np.abs(xx - 562) < 16 + (yy - 140) * .3) & (yy > 140) & (yy < 172); s.a[m] = hx('ffe8a8'); f32(s); s.glow(562, 166, 280, 220, 'ffc878', .5)
    big(s, made(140, 60, functools.partial(bed_, pillow=pillow), 0, 14, 8), 396, 330, 3)
    if him:                                                                                                       # he sits in it, and his legs are under the blanket
        big(s, him, 356, 316, 3); m = made(140, 60, lambda c: [c.blob((x, 17.4, 1), (12, 7.6, 22), 'lilac', new=x == -10) for x in (-10, 4, 20, 36, 46)], 0, 14, 8); big(s, m, 396, 326, 3)
    return f32(s)


def my_pillow():
    """She stands in his door, and he already sits in his bed. Behind his back is a pillow that knows both of them."""
    s = bedroom(9., pj('sit', nod=6)); big(s, pr('rest', 1), 104, 312, 3); return done(f32(s))


def two_corners():
    """Each of them holds two corners of it, and both are very polite."""
    s = bedroom(0); s.a *= .8; f32(s); cloth = lambda c: (pillow_(c, 0, 14, 30, 9), [c.tube([(26 * i, 16 + 3 * j, 8), (12 * i, 14 + 2 * j, 12)], [.6], 'satin2') for i in (-1, 1) for j in (-1, 0, 1)])
    big(s, pr('rest', 1, handL=(15, 22, -5), handR=(23, 31, 5), elbowR=(-.3, -1, .4), lean=-9, nod=6), 178, 342, 4); big(s, pj('rest', 1, handL=(17, 24, -5), handR=(17, 24, 7), lean=-9, nod=6), 462, 342, 4, True); f32(s); big(s, made(90, 44, cloth, 0, 8, 8), 320, 268, 3)
    s.glow(320, 200, 360, 260, 'ffd8a0', .2); return done(f32(s))


def front(left=1, right=1, dim=1., mid=True, morning=False, four=False):
    """The corridor seen from the front: two doors that belong together, and the wall between them."""
    s = Stage(); yy, xx = grid(); n = noise(480, 640, 8, 2, 3)[..., None] - .5; wall, dark_, lite = ('8494a8', '64748c', 'b4c4cc') if morning else ('3c4870', '283458', '58688c'); s.a[:] = hx(wall) + .05 * n; m = xx % 58 < 2; s.a[m] = hx(dark_); rect(s, 0, 0, 640, 26, dark_); rect(s, 0, 26, 640, 31, lite); rect(s, 0, 288, 640, 480, '4c6c74' if morning else '26425c'); rect(s, 0, 282, 640, 290, dark_); rect(s, 0, 300, 640, 303, '3c5c68' if morning else '3c5c74')
    for x, on, c in ((74, left, '3c5c78'), (236, left, '5c4458'), (404, right, '486858'), (566, right, '78504c')) if four else ((112, left, '3c5c78'), (528, right, '78504c')):
        rect(s, x - 70, 44, x + 70, 290, '1c2444'); rect(s, x - 64, 50, x + 64, 290, '98a0b8'); rect(s, x - 56, 58, x + 56, 290, c); s.a[(np.abs(xx - x + 53) < 3) & (yy > 58) & (yy < 290)] *= 1.35; [rect(s, x - 40, a, x + 40, b, '1c2444') or rect(s, x - 38, a + 2, x + 38, b - 2, c) for a, b in ((150, 206), (216, 272))]; d = np.hypot(xx - x, yy - 104); s.a[d < 30] = hx('1c2444'); s.a[d < 28] = hx('c89c58'); s.a[d < 21] = hx('ffd890' if on else '1c2848'); rect(s, x + 40, 206, x + 50, 214, 'e8c070')
        if on: rect(s, x - 54, 285, x + 54, 291, 'fff0b0')
    f32(s)
    if mid:                                                                                                                                                                                                                                                                # the feast, and it hangs crooked
        a = 0 if morning else np.radians(-7); u, v = (xx - 320) * np.cos(a) + (yy - 126) * np.sin(a), -(xx - 320) * np.sin(a) + (yy - 126) * np.cos(a); q = lambda w, h, c, x=0, y=0: s.a.__setitem__((np.abs(u - x) < w) & (np.abs(v - y) < h), hx(c)); q(82, 50, '1c2444'); q(80, 48, 'b88c50'); q(72, 40, '5c3c58'); q(72, 12, 'c8a47c', 0, 28); q(66, 4, 'fff4e0', 0, 18)
        for i, c in enumerate(('e8a878', '8cc4b0', 'f0d080', 'a88cd0', 'e88c78', '9cc0e8')): m = np.hypot(u + 55 - 22 * i, v - 2 + 3 * (i % 2)) < 8; s.a[m] = hx(c); q(7, 8, c, -55 + 22 * i, 14); q(1.6, 1.4, '281c30', -58 + 22 * i, 0); q(1.6, 1.4, '281c30', -52 + 22 * i, 0); q(3, 1.6, '5c2434', -55 + 22 * i, 6)
    f32(s); [on and s.glow(x, 296, 230, 80, 'ffc878', .5) for x, on in (((74, left), (236, left), (404, right), (566, right)) if four else ((112, left), (528, right)))]; s.a = s.a * dim; return f32(s)


def two_doors():
    """Two doors have been shut, both at the same moment, and the picture between them still swings."""
    s = front(); yy, xx = grid()
    for x, k in ((112, 1), (528, -1)):
        for i, a in enumerate((-.5, 0, .5)): m = seg(xx, yy, (x + k * 84, 170 + 60 * a), (x + k * (112 + 8 * (i == 1)), 170 + 100 * a)) < 2; s.a[m] = hx('c8d4f0')
    return done(f32(s))


def round_the_corner():
    """First comes a hat, and then for a long time nothing."""
    s = front(dim=.84); big(s, of('emil', 'idle', 0), 548, 338, 4, False); f32(s); yy, xx = grid(); m = xx > 566; s.a[m] = (hx('28305c') + .04 * (noise(480, 640, 8, 2, 9)[..., None] - .5))[m]; rect(s, 562, 0, 568, 480, '6c7ca4'); rect(s, 556, 0, 562, 480, '181e40'); s.glow(520, 200, 200, 240, 'ffd8a0', .22); return done(f32(s))


NIGHT = ('4c5c8c', '8c94bc', '38447c', '28706c', '5c4a70')


def grown():
    """It were four steps. Now nobody can see the other end, and something runs over the floor that has no feet."""
    s = Stage(); alley(s, 372, 150, NIGHT, .8, 1.2, end='fff0c0', numbers=False); big(s, of('slipper', 'slash', 0), 470, 312, 2, False); yy, xx = grid(); [rect(s, 540 + 14 * i, 262 + 9 * i, 588 + 20 * i, 265 + 9 * i, 'a8b4dc') for i in range(3)]; big(s, pj('rest', 1, nod=-4), 150, 336, 4); s.glow(372, 150, 200, 180, 'ffe0a0', .3); return done(f32(s))


def armful(s, x, y, k=2, seed=5):
    """The empty case, and what was in it."""
    big(s, made(60, 40, lambda c: (c.blob((0, 9, 0), (21, 6, 12), 'milk'), c.blob((12, 5, 4), (13, 5, 11), 'milk', new=False), c.tube([(-16, 12, 8), (0, 15, 9), (18, 10, 9)], [1.], 'teal')), 0, 10, 6), x, y, k); f32(s); heap(s, x, y - 16 * k // 2 - 4, 44, 40, seed, 2); return s


def one_knock():
    """He carries everything that is left of it through the corridor, and at every step he loses some."""
    s = f32(place('corridor', rays=.2, show=lambda x, k: k < .4)); plumes(s, 34, 0, 296, 300, 332, 4); big(s, pj('rest', 1, handL=(14, 20, -6), handR=(13, 18, 8)), 330, 334, 4); armful(s, 392, 254); plumes(s, 9, 170, 90, 420, 230, 8); s.glow(400, 200, 330, 280, 'ffd8a0', .22); return done(f32(s))


def already_there():
    """She stands there already, with a needle, a thread and a second case. So she has thought about it as well."""
    s = front(right=0, mid=False); doorway(s, 472, 292, 74, 246); s.glow(472, 180, 300, 330, 'ffc878', .4); big(s, pj('rest', 1, handL=(14, 20, -6), handR=(13, 18, 8)), 180, 336, 4); armful(s, 242, 256); plumes(s, 14, 40, 300, 330, 332, 4)
    big(s, pr('rest', 1, handL=(16, 24, -6), handR=(8, 15, 11), nod=4), 486, 334, 4, True); f32(s); yy, xx = grid(); big(s, made(40, 34, lambda c: (c.blob((0, 12, 0), (15, 11, 3), 'lilac'), c.blob((3, 10, 1), (12, 11, 3), 'lilac', new=False)), 0, 4, 4), 516, 288, 3); f32(s)
    x, y = 404, 226; m = seg(xx, yy, (x - 9, y - 22), (x + 3, y + 8)) < 1.7; s.a[m] = hx('f4f8ff'); P = [(x - 9 + t * 74, y - 20 + 46 * np.sin(t * 3.1) + 4 * np.sin(t * 9)) for t in np.linspace(0, 1, 20)]; [s.a.__setitem__(seg(xx, yy, a, b) < 1.6, hx('58dccc')) for a, b in zip(P, P[1:])]; return done(f32(s))


def sewing(on=(1, 1), out=False):
    """Both sit on the floor of the corridor, where the bed of nobody is, and sew. All around them it has snowed."""
    s = front(*on, dim=.6 if out else .84, mid=False, four=True); yy, xx = grid()
    s.glow(320, 236, 520, 330, 'ffb868', .62 if not out else .7); plumes(s, 46, 20, 292, 620, 338, 6); big(s, pj('sit', nod=-12, handL=(16, 18, -7), handR=(15, 17, 9)), 214, 348, 4); big(s, pr('sit', nod=-12, handL=(15, 21, -7), handR=(15, 17, 10)), 430, 348, 4, True); f32(s)
    big(s, made(20, 32, lantern, 0, 8, 4), 326, 292, 4); f32(s); s.glow(326, 226, 200, 180, 'ffd080', .5)
    big(s, made(70, 34, lambda c: (c.blob((0, 9, 0), (29, 6, 11), 'milk'), c.blob((-16, 9, 3), (13, 7, 10), 'milk', new=False), c.blob((17, 8, 3), (13, 6, 10), 'milk', new=False), c.tube([(x, 14.6 + .8 * np.sin(x), 6) for x in np.linspace(-4, 24, 15)], [.9], 'teal')), 0, 10, 6), 322, 296, 3); f32(s)
    P = [(388 + 26 * t, 262 - 60 * np.sin(np.pi * t * .8) + 10 * t) for t in np.linspace(0, 1, 16)]; [s.a.__setitem__(seg(xx, yy, a, b) < 1.7, hx('58dccc')) for a, b in zip(P, P[1:])]
    for x, w, h, k in ((196, 84, 26, 3), (446, 84, 26, 5), (322, 70, 18, 7)): heap(s, x, 348, w, h, k, 2)
    plumes(s, 12, 120, 60, 520, 200, 12)
    if out: s.a = s.a * np.array([.66, .66, .84], np.float32); s.glow(326, 236, 330, 230, 'ffb860', .4)
    return done(f32(s))


def lights_out():
    """The same picture, only later. Under all doors it has become dark, and nobody has said good night too early."""
    return sewing((0, 0), True)


def two_thin_ones():
    """The morning. Two beds, a wall between them, and on each a pillow that has only half of everything."""
    s = Stage(); yy, xx = grid(); n = noise(480, 640, 8, 2, 5)[..., None] - .5; s.a[:] = np.where((xx < 320)[..., None], hx('9cb4c8'), hx('c8a8a8')) + .05 * n; m = xx % 64 < 2; s.a[m] *= .84; rect(s, 0, 292, 640, 480, '8c6c64'); rect(s, 0, 286, 640, 293, '6c5460'); rect(s, 304, 0, 336, 480, '4c5478'); rect(s, 304, 0, 308, 480, '98a4c4'); rect(s, 332, 0, 336, 480, '98a4c4')
    for x in (160, 480): d = np.hypot(xx - x, yy - 92); s.a[d < 58] = hx('4c3c58'); s.a[d < 55] = hx('d8a860'); m = d < 43; s.a[m] = ramp(clip((yy - 48) / 88), [(0, '90c0e8'), (.6, 'fce0c0'), (1, 'ffd090')])[m]
    f32(s); big(s, made(140, 60, lambda c: bed_(c, 3., 'lilac'), 0, 16, 8), 164, 334, 2 + 0); big(s, made(140, 60, lambda c: bed_(c, 3., 'teal'), 0, 16, 8), 478, 334, 2, True); f32(s)
    for x in (160, 480): m = (yy > 60) & (yy < 330) & (np.abs(xx - x - (yy - 92) * .32) < 34 + (yy - 92) * .10); s.a[m] = s.a[m] * .84 + hx('fff0c8') * .16
    plumes(s, 5, 30, 306, 290, 334, 3); plumes(s, 4, 350, 306, 610, 334, 4); s.glow(320, 140, 640, 330, 'ffe8b8', .24); return done(f32(s))


def logbook22():
    def draw(s, pen, loop):                                                                                        # two pillows side by side, and a thread that goes from one to the other
        for x, y in ((106, 150), (212, 196)): pen([(x, y), (x + 40, y - 7), (x + 80, y), (x + 86, y + 26), (x + 80, y + 52), (x + 40, y + 46), (x, y + 52), (x - 5, y + 26), (x, y)]); pen([(x + 14, y + 14), (x + 30, y + 20)]); pen([(x + 60, y + 34), (x + 72, y + 30)])
        pen([(176, 188), (196, 176), (208, 214), (232, 206)], '34b0a8', 2.); pen([(140, 262), (150, 252), (162, 250), (154, 260), (140, 262)]); pen([(238, 124), (250, 114), (262, 113), (252, 122), (238, 124)])
    return book((('One pillow,', 0), ('two sides.', 1), ('Now it is', 3), ('two pillows.', 4)), draw)


def no_prices():
    """The shop of the Baron. All the price tags lie on the floor, and he reads a white card."""
    import magpie
    s = Stage(); yy, xx = grid(); n = noise(480, 640, 8, 2, 5)[..., None] - .5; s.a[:] = hx('4c3450') + .05 * n; m = xx % 54 < 2; s.a[m] = hx('382440'); rect(s, 0, 292, 640, 480, '6c4844'); [rect(s, 0, y, 640, y + 2, '50343c') for y in (318, 350, 396)]; rng = np.random.default_rng(8); f32(s)
    for y in (96, 176, 256):
        rect(s, 24, y, 616, y + 10, '8c5c40'); rect(s, 24, y, 616, y + 3, 'c08858'); x = 34
        while x < 590:
            w, h, c = int(rng.integers(16, 36)), int(rng.integers(20, 54)), ('9c6c84', '5c8c94', 'c89c5c', '7c74ac', '6c9474', 'b87c5c')[int(rng.integers(6))]; (rect(s, x, y - h, x + w, y, '281830'), rect(s, x + 2, y - h + 2, x + w - 2, y, c), rect(s, x + 4, y - h + 4, x + 7, y - 4, 'f0dcc0'), rng.random() < .4 and rect(s, x + w // 2 - 4, y - h - 6, x + w // 2 + 4, y - h, '281830')); x += w + int(rng.integers(4, 16))
    s.a[:292] *= .62; f32(s); s.glow(330, 60, 460, 420, 'ffb868', .55); big(s, magpie_(), 330, 334, 3); f32(s); paper(s, 216, 190, 262, 222, 'fffdf4', (), 3); [rect(s, 224, y, 254 - 8 * (y > 208), y + 2, '8ca4c0') for y in (200, 206, 212)]
    for i in range(26):
        x, y, a = int(rng.uniform(20, 610)), int(rng.uniform(302, 334)), rng.uniform(-.5, .5); u, v = (xx - x) * np.cos(a) + (yy - y) * np.sin(a) * 1.6, -(xx - x) * np.sin(a) + (yy - y) * np.cos(a) * 1.6
        if abs(x - 330) < 60 and y < 316: continue
        m = (np.abs(u) < 13) & (np.abs(v) < 8); s.a[m] = hx('4c3040'); m = (np.abs(u) < 11.4) & (np.abs(v) < 6.4); s.a[m] = hx(('f8e4b0', 'fff4d4', 'f0d090')[i % 3]); m = (np.abs(u - 2) < 5) & (np.abs(v) < 1.4); s.a[m] = hx('a84c58'); m = np.hypot(u + 8, v) < 2; s.a[m] = hx('4c3040')
    return done(f32(s))


def magpie_(): import magpie; return magpie.draw(magpie.stills()['reach'] | dict(pos=(0, 0, 0), lean=4, reach=0, handN=(34, 44, 14), eyes='sly', nod=-6, up=.1, tip=0))[0], magpie.OX, magpie.H - magpie.OY


# ---------------------------------------------------------------- twenty-third act: the table of everybody

def guest_t(pose='rest', i=1, **kw): return tau(pose, i, hero.draw_napkin, spoon=False, **kw)
def guest_r(pose='rest', i=1, **kw): return riva(pose, i, partner.draw_napkin, **kw)
def after_t(pose='rest', i=1, **kw): return tau(pose, i, hero.draw_dinner, spoon=False, **kw)                    # with their cloth where it belongs
def after_r(pose='rest', i=1, **kw): return riva(pose, i, partner.draw_dinner, **kw)


# The friends at the table, each of them once quiet and once loud. Loud is how one knows them.
QUIET = dict(magpie=dict(pose='sit', handN=(27, 33, 18), handF=(27, 34, 6), eyes='shut', nod=4, pos=(0, 0, 0)), hush=dict(pose='idle', lean=0, squash=1.08, wing=-.25, eyes='open', nod=0, handL=(-13, 30, 26), handR=(13, 30, 26)),
    inspector=dict(pose='idle', eyes='shut', nod=9, lean=3), puddle=dict(pose='idle', eyes='shut', handN=(24, 56, 20), handF=(26, 58, -8), aimN=80.))
LOUD = dict(magpie=dict(pose='call'), hush=dict(pose='final', i=2), inspector=dict(pose='raise', i=2, eyes='fierce'), puddle=dict(pose='raise', i=2))


def friend(name, loud=False):
    """Who sits there."""
    k = dict((LOUD if loud else QUIET)[name]); pose, i = k.pop('pose'), k.pop('i', 0); m = __import__(name); F = moves(name) | (m.stills() if hasattr(m, 'stills') else {}); f = F[pose]; p = (f if isinstance(f, dict) else f[min(i, len(f) - 1)]) | k; q = m.draw(p); return (q[0] if isinstance(q, tuple) else q), m.OX, m.H - m.OY


def host(pose='idle', i=0, **kw): return of('hostess', pose, i, **kw)


def hall():
    """The hall behind the table, without anybody in it, a little out of focus."""
    s = Stage(); im = np.clip(back_of_hall(), 0, 1); s.a[:] = np.kron(im, np.ones((2, 2, 1)))[:480, 40:680]; rect(s, 0, 300, 640, 480, '4c4464'); return f32(s)


@functools.cache
def back_of_hall():
    img = np.zeros((sc.H, sc.W, 3)); sc.hall_(img); [sc.curtain(img, x, 24, 22, sc.Y0, '6c5c94', 'a498c8', '443868') for x in (30, 178, 542, 690)]; return img


def spread(s, y=256, x0=0, x1=640, plates=(), candles=(), bottom=338):
    """The white cloth of the long table, from in front. Whoever sits behind it has no legs."""
    yy, xx = grid(); on = (xx >= x0) & (xx < x1); m = on & (yy > y - 12) & (yy < y + 6); s.a[m] = hx('fcf4ec'); m = on & (yy >= y + 6) & (yy < bottom + 5 * np.sin(xx / 23)); f = .5 + .5 * np.sin(xx / 17 + .9 * np.sin(xx / 61)); s.a[m] = (hx('a8a0b8') * (1 - f)[..., None] + hx('d4ccd4') * f[..., None])[m]; m = on & (np.abs(yy - y - 18 - 8 * np.abs(np.sin(xx / 46))) < 2); s.a[m] = hx('d8b060'); m = on & (np.abs(yy - y - 6) < 1.5); s.a[m] = hx('ecdcd4')
    for x in plates:
        for r, c in ((34, 'b8acbc'), (32, 'ffffff'), (22, 'd8d0dc'), (20, 'e8b46c')): m = np.hypot(xx - x, (yy - y + 3) * 4.4) < r; s.a[m] = hx(c)
    f32(s)
    for x in candles: big(s, prop(sc.candelabra, 1), x, y + 2, 2); s.glow(x, y - 120, 190, 170, 'ffd890', .3)
    return f32(s)


def no_end():
    """A hall without an end, one single table, and nobody says a word."""
    s = f32(place('longtable', rays=.4, show=lambda x, k: False)); big(s, tau('rest', 1), 118, 334, 3); big(s, riva('rest', 1, partner.draw_feather), 46, 330, 3); s.glow(360, 110, 420, 220, 'fff0dc', .2); return done(f32(s))


def folded_hands():
    """He has folded his hands. Nobody has ever seen both of them so far from a price."""
    s = hall(); big(s, friend('magpie'), 400, 300, 4); f32(s); spread(s, 262, plates=(250, 410, 570), candles=(560,)); big(s, tau('rest', 1, handR=(12, 24, 8)), 130, 336, 4); f32(s); yy, xx = grid(); x, y = 186, 226
    m = (np.abs(xx - x) < 2.4) & (yy > y - 34) & (yy < y + 6); s.a[m] = hx('fcfcff'); [s.a.__setitem__((np.abs(xx - x - d) < 1.6) & (yy > y - 54) & (yy < y - 32), hx('fcfcff')) for d in (-7, 0, 7)]; m = (np.abs(xx - x) < 9) & (yy > y - 36) & (yy < y - 32); s.a[m] = hx('c4ccdc'); return done(f32(s))


def bolt_upright():
    """The one sits as straight as a candle, the other nods at everything that is said."""
    s = hall(); big(s, friend('hush'), 312, 322, 2); big(s, friend('inspector'), 514, 326, 2); f32(s); spread(s, 266, plates=(306, 500), candles=(410,)); big(s, riva('rest', 1, partner.draw_feather), 78, 334, 4); big(s, tau('rest', 1), 172, 338, 4); return done(f32(s))


def above_the_table():
    """She stands at the head of it and is friendly to everybody, all the time."""
    s = f32(place('tablehead', rays=.3, show=lambda x, k: False)); big(s, host('idle', 1), 336, 352, 3); f32(s); spread(s, 262, plates=(60, 180, 460, 580), candles=(116, 524), bottom=364); s.glow(336, 120, 330, 300, 'fff0d4', .24); return done(f32(s))


def folded_in():
    """It lies in his collar, folded three times, and it was done with so much love."""
    s = hall(); s.a *= .82; f32(s); spread(s, 270, plates=(70, 560), candles=(130, 500)); big(s, guest_r('rest', 1), 410, 338, 4, True); big(s, guest_t('rest', 1, nod=-16), 236, 340, 4); s.glow(250, 200, 300, 300, 'ffe0b0', .26); return done(f32(s))


def this_far_apart():
    """Two free chairs, one at either end, and in between is everything that makes it nice."""
    s = f32(place('tablehead', rays=.2, show=lambda x, k: False)); big(s, host('idle', 0), 330, 292, 2); f32(s); spread(s, 264, 96, 548, plates=(150, 230, 420, 500), candles=(196, 330, 464))
    big(s, guest_t('sit'), 46, 334, 3); big(s, guest_r('sit'), 598, 334, 3, True); s.glow(330, 130, 300, 260, 'fff0d4', .2); return done(f32(s))


def held_breath():
    """For the first time she has an opinion, and the whole table hears it."""
    s = f32(place('tablehead', rays=.3, show=lambda x, k: False)); big(s, host('contradict', 0), 338, 356, 3); big(s, friend('hush'), 480, 330, 2); big(s, friend('magpie'), 600, 322, 2); f32(s); spread(s, 266, plates=(480, 590), bottom=368); big(s, after_t('rest', 1), 72, 336, 3); big(s, after_r('rest', 1, nod=-14), 162, 334, 3); s.glow(336, 130, 330, 300, 'ffe8b8', .3); return done(f32(s))


def small_table(c, seed=0):
    c.hull((0, 24, 0), drum(1.4, 22, 26), 'milk'); c.hull((0, 19, 0), drum(4.6, 21, 26, 22), 'milk2'); c.tube([(0, 16, 0), (0, 3, 0)], [2.6], 'wood'); c.hull((0, 1.6, 0), drum(1.6, 9, 18), 'wood'); r = np.random.default_rng(seed); [(c.hull((x, 26, z), drum(.8, 5, 14), 'enamel'), c.blob((x, 27.4, z), (3.2, 1.2, 3), ('copper', 'crust', 'teal')[int(r.integers(3))])) for x, z in ((-11, 6), (9, 8), (1, -10))]


def tables_apart():
    """The long table is many small ones now. At each of them somebody is wrong, and says so."""
    s = f32(place('concord', rays=.5, show=lambda x, k: False)); t = lambda x, y, k, n: big(s, made(60, 44, functools.partial(small_table, seed=n), 0, 14, 6), x, y, k)
    t(330, 252, 1, 5); t(60, 256, 1, 6); t(520, 250, 1, 7)
    big(s, friend('puddle', True), 330, 306, 1); big(s, friend('hush', True), 214, 322, 1); t(262, 326, 2, 2); big(s, friend('inspector', True), 92, 330, 2, True); t(112, 340, 2, 1); big(s, friend('magpie', True), 584, 334, 3); t(478, 340, 3, 3); big(s, host('joy', 0), 402, 320, 2); s.glow(330, 190, 560, 330, 'ffe0a8', .34); return done(f32(s))


def from_below():
    """The little oven far below, and somebody large who listens to the noise from above and is content."""
    import mother
    s = Stage(); yy, xx = grid(); n = noise(480, 640, 40, 3, 5)[..., None] - .5; s.a[:] = hx('3c3454') + .10 * n; m = (xx % 88 < 3) | (yy % 74 < 3); s.a[m] = hx('2c2444'); rect(s, 0, 292, 640, 480, '4c3c4c'); rect(s, 0, 288, 640, 294, '2c2444'); rect(s, 0, 0, 640, 40, '241c38'); rect(s, 0, 40, 640, 46, '6c5c7c'); rect(s, 380, 0, 520, 40, 'ffe0a0'); [rect(s, x, 0, x + 4, 40, '4c3c58') for x in range(396, 520, 20)]; f32(s)
    m = (yy > 40) & (yy < 292) & (np.abs(xx - 450) < 70 + (yy - 40) * .26); s.a[m] = s.a[m] * .80 + hx('ffd890') * .20
    big(s, prop(sc.low.crane, 74), 548, 330, 2, True); f32(s)
    big(s, (mother.draw(moves('mother')['idle'][1] | dict(eyes='shut', lids=.1))[0], mother.OX, mother.H - mother.OY), 236, 334, 3, True); f32(s)
    def stove(c): c.hull((0, 14, 0), slab(13, 11, 10, 1.4), 'dark'); c.hull((0, 26, 0), slab(15, 1.4, 12, .4), 'brass'); c.hull((0, 13, 10.4), slab(7, 5, .8, .6), 'flame'); [c.tube([(x, 3, z), (x, 0, z)], [1.4], 'brass') for x in (-10, 10) for z in (-7, 7)]; c.tube([(8, 27, -5), (8, 52, -5), (16, 60, -5)], [2.6], 'dark'); pot(c, -3, 27)
    big(s, made(50, 74, stove, 14, 10, 6), 396, 334, 2); f32(s); steam(s, (392, 214)); s.glow(396, 306, 200, 120, 'ff9848', .5); s.glow(270, 180, 380, 330, 'ffb868', .24); return done(f32(s))


def three_at_night():
    """Three ships side by side, all of them awake. One hears them argue from far away, and nobody casts off."""
    s = heaven(((0, '0c1030'), (.45, '1c2454'), (.8, '4c4c8c'), (1, '8c6ca0')), 9, .60); yy, xx = grid(); s.a *= .92; r = np.random.default_rng(6); f32(s)
    for x, y, b in zip(r.uniform(0, 640, 150), r.uniform(0, 210, 150) ** 1., r.uniform(0, 1, 150)): rect(s, int(x) // 2 * 2, int(y) // 2 * 2, int(x) // 2 * 2 + 2 + 2 * (b > .93), int(y) // 2 * 2 + 2 + 2 * (b > .93), 'fff8e0' if b > .6 else '8c98d0')
    f32(s)
    def moored(q, x, y, lights, tone=(.50, .54, .84)):
        im, ox, oy = q; a = np.array(im).astype(np.float32); c = a[..., :3]; Y, X = np.mgrid[0:a.shape[0], 0:a.shape[1]]; m = np.zeros(X.shape, bool)
        for u, v, p, r in lights: m |= ((X - u) / p) ** 2 + ((Y - v) / r) ** 2 < 1
        a[..., :3] = np.where(m[..., None], c * .35 + c.mean(-1, keepdims=True) * np.array([.78, .62, .30]), c * np.array(tone)); big(s, (np.minimum(a, 255).astype(np.uint8), ox, oy), x, y, 1); f32(s)
        for u, v, p, r in lights: s.glow(x - ox + u, y - oy + v, 7 * p ** .8 + 26, 7 * r ** .8 + 26, 'ffc060', .5)
        f32(s)
    def rope(a, b, sag): P = [(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t + sag * 4 * t * (1 - t)) for t in np.linspace(0, 1, 24)]; [s.a.__setitem__(seg(xx, yy, p, q) < 1.3, hx('b88c6c')) for p, q in zip(P, P[1:])]
    rope((326, 142), (372, 150), 16); rope((196, 176), (170, 244), 20); rope((470, 206), (430, 262), 18)
    moored(her(eyes=.62), 180, 196, [(110, 145, 13, 16), (147, 145, 13, 16), (183, 145, 13, 16), (218, 143, 13, 16), (286, 164, 26, 29), (173, 82, 46, 9), (345, 137, 20, 20)]); moored(tie(), 486, 206, [(127, 118, 12, 13), (163, 118, 12, 13), (120, 58, 36, 7), (207, 109, 8, 7), (274, 92, 22, 24)], (.62, .62, .90))
    moored(needle.picture(lit=tuple(range(40)), wind=.3), 330, 318, [(60 + 19.8 * i, 109 - .05 * max(0, i - 8) ** 2 * 3.4, 7, 7) for i in range(15)] + [(150, 60, 14, 5), (166, 70, 44, 5), (180, 84, 84, 5)], (.52, .58, .88))
    n = noise(480, 640, 70, 5, 12); m = clip((yy - 292 - 60 * (n - .5)) / 30); s.a = s.a * (1 - m[..., None]) + ramp(clip(1.1 - (yy - 280) / 150 + .5 * (n - .5)), [(0, '141838'), (.5, '34386c'), (1, '7c74ac')]) * m[..., None]; return done(f32(s))


def doors_open():
    """Night, and both doors stand open. So one can hear the other, and that is what they are for."""
    s = Stage(); yy, xx = grid(); n = noise(480, 640, 8, 2, 5)[..., None] - .5; s.a[:] = np.where((xx < 320)[..., None], hx('34486c'), hx('5c4458')) + .05 * n; m = xx % 64 < 2; s.a[m] *= .8; rect(s, 0, 292, 640, 480, '342c48'); rect(s, 0, 286, 640, 293, '241e38')
    for a, b in ((256, 278), (362, 384)): rect(s, a, 0, b, 292, '1c2444'); rect(s, a, 0, a + 4, 292, '6c7ca4'); rect(s, b - 4, 0, b, 292, '6c7ca4')
    rect(s, 278, 0, 362, 292, '3c4870'); rect(s, 278, 286, 362, 480, '26425c')
    for a, b, d in ((252, 282, -1), (358, 388, 1)): rect(s, a, 66, b, 292, 'c88c50' if d < 0 else 'a86c58'); rect(s, a + 4, 72, b - 4, 292, '3c4870')                                                              # both of them are open
    for x in (112, 528): d = np.hypot(xx - x, yy - 92); s.a[d < 56] = hx('1c2444'); s.a[d < 53] = hx('b88c50'); m = d < 42; s.a[m] = ramp(clip((yy - 50) / 84), [(0, '101c44'), (1, '4c5494')])[m]; r = np.random.default_rng(x); [rect(s, int(u), int(v), int(u) + 2, int(v) + 2, 'fff4d0') for u, v in zip(r.uniform(x - 38, x + 38, 16), r.uniform(54, 128, 16)) if np.hypot(u - x, v - 92) < 38]
    f32(s)
    for x, who, c, fl in ((124, pj('sit', nod=4), 'lilac', False), (516, pr('sit', nod=4), 'teal', True)):
        big(s, made(140, 60, lambda q: bed_(q, 3., c), 0, 14, 8), x, 334, 2, fl); big(s, who, x - 34 if not fl else x + 34, 326, 3, fl); big(s, made(140, 60, lambda q: [q.blob((v, 17.4, 1), (12, 8.6, 22), c, new=v == -10) for v in (-10, 4, 20, 36, 46)], 0, 14, 8), x, 332, 2, fl)
    s.glow(320, 200, 200, 330, 'ffc878', .5); return done(f32(s))


def night_kitchen(): s = kitchen(heaven(((0, '0c1030'), (1, '2c3468')), 4, .7).a * .8, .2); s.a *= np.array([.80, .76, .94], np.float32); return f32(s)


def saltbox(c, x, z=0, full=True): c.hull((x, 25, z), drum(4, 5, 16, 4.4), 'enamel'); c.hull((x, 29.4, z), drum(.6, 5, 16), 'teal'); full and c.blob((x, 30, z), (4, 2, 4), 'milk')


def half_back():
    """Nobody sees her. She has the salt in her hand and pours half of it back."""
    s = night_kitchen(); board(s, lambda c: (pot(c, 10), saltbox(c, -12))); f32(s); steam(s, (362, 176)); big(s, riva('rest', 1, partner.draw_feather, handL=(18, 27, 6), handR=(-3, 16, 10), nod=-14), 196, 380, 5); f32(s); yy, xx = grid(); r = np.random.default_rng(2)
    for i in range(46): t = r.uniform(); x, y = 278 + 4 * np.sin(t * 5) + r.uniform(-3, 3) * (1 + 2 * t), 246 + 28 * t; rect(s, int(x) // 2 * 2, int(y), int(x) // 2 * 2 + 3, int(y) + 3, 'ffffff')
    s.glow(330, 210, 360, 260, 'ffb868', .4); return done(f32(s))


def tastes():
    """He tastes. And for the first time he does not say at once that it is good."""
    s = kitchen(heaven(((0, '7cb0dc'), (.6, 'fce0c0'), (1, 'ffd090')), 4, .6).a, .1); t = tau('sit', 1, hero.draw_towel, nod=-14, handR=(12, 30, 9)); seat(s, t, 130, False); seat(s, riva('sit', 1, partner.draw_feather, nod=-4), 520, True); board(s, lambda c: (pot(c, 2), saltbox(c, 16, 2), bowl_(c, -16, crack=True))); f32(s); yy, xx = grid()
    m = seg(xx, yy, (178, 268), (196, 252)) < 2.4; s.a[m] = hx('d8a868'); m = np.hypot((xx - 200) / 8, (yy - 250) / 5) < 1; s.a[m] = hx('e8b878'); m = np.hypot((xx - 200) / 5, (yy - 249) / 2.6) < 1; s.a[m] = hx('e08c3c'); f32(s); steam(s, (330, 180)); return done(f32(s))


def in_the_middle():
    """The salt in the middle of the table, where both can reach it, and beside it a second bell."""
    s = Stage(); w = kitchen(heaven(((0, '7cb0dc'), (.6, 'fce0c0'), (1, 'ffd090')), 4, .6).a, .1).a; s.a[:] = np.kron(w[60:300:1, 160:480:1], np.ones((2, 2, 1)))[:480, :640]; s.a *= .8; f32(s)
    from scipy.ndimage import gaussian_filter; s.a = np.stack([gaussian_filter(s.a[..., i], 4) for i in range(3)], -1); f32(s); yy, xx = grid(); n = noise(480, 640, 5, 2, 9); g = noise(480, 640, 48, 3, 2); m = yy > 250; v = clip((yy - 250) / 230); s.a[m] = ramp(clip(.72 - .5 * v + .24 * (n - .5) + .2 * np.sin(yy / 7 + 5 * g)), [(0, '4c2c2c'), (.5, '9c6444'), (1, 'd8a068')])[m]; rect(s, 0, 248, 640, 253, 'f0c088'); f32(s)
    def salt(c): c.hull((0, 10, 0), drum(9, 14, 26, 12), 'enamel'); c.hull((0, 20, 0), drum(1.4, 14.6, 26), 'teal'); c.blob((0, 21, 0), (12, 5, 12), 'milk'); c.tube([(3, 24, 3), (16, 36, 6)], [1.2], 'wood'); c.blob((2, 24, 3), (3.4, 2, 3), 'wood')
    def bell_(ribbon):
        def f(c):
            prof = ((0, 10.6), (2, 10.4), (5, 8.4), (10, 7), (14, 5.4), (16.4, 2.6)); [c.hull((0, 3 + a + (b - a) * t, 0), drum(.7, r0 + (r1 - r0) * t, 24), 'brass', new=a == 0 and t == 0) for (a, r0), (b, r1) in zip(prof, prof[1:]) for t in np.linspace(0, 1, 5)[:-1]]
            c.tube([(0, 19, 0), (0, 32, 0)], [1.6, 2.4], 'wood'); c.blob((0, 33, 0), 2.8, 'wood'); c.hull((0, 20.6, 0), drum(1, 3.4, 14), ribbon); [c.tube([(0, 20.6, 3), (5 * k, 24, 4), (6 * k, 18, 4), (0, 20.6, 3)], [1.1], ribbon) for k in (-1, 1)]
        return f
    big(s, made(60, 54, salt, 0, 16, 10), 318, 316, 4); big(s, made(40, 54, bell_('teal'), 0, 16, 10), 452, 322, 4); f32(s)
    for x, crack in ((96, True), (584, False)): big(s, made(40, 30, lambda c: bowl_(c, 0, crack=crack), 0, 22, -16, k=1.8), x, 414, 4)
    s.glow(320, 150, 560, 330, 'ffe8b8', .22); return done(f32(s))


def no_tin():
    """The morning. The mat lies where it always lies, and nothing lies on it."""
    s = front(0, 0, mid=False, morning=True); yy, xx = grid(); rect(s, 214, 24, 426, 292, '4c5478'); rect(s, 220, 30, 420, 292, 'c4ccdc'); m = (np.abs(xx - 320) < 90) & (yy > 40) & (yy < 292); s.a[m] = ramp(clip((yy - 40) / 250), [(0, '90c0e8'), (.6, 'f4e4d0'), (1, 'fff8ec')])[m]; f32(s)
    c = noise(480, 640, 60, 4, 8); m &= (yy > 214 + 50 * (c - .5)); s.a[m] = hx('fcfcff'); m = (yy >= 292) & (yy < 340) & (np.abs(xx - 320) < 90 + (yy - 292) * .8); s.a[m] = s.a[m] * .62 + hx('fff0d0') * .38; f32(s)
    m = (yy > 300) & (yy < 326) & (np.abs(xx - 330) < 76 + (yy - 300) * .5); s.a[m] = hx('8c6448'); m = (yy > 303) & (yy < 323) & (np.abs(xx - 330) < 71 + (yy - 300) * .5); s.a[m] = hx('b88858'); m &= (xx // 4 + yy // 4) % 3 == 0; s.a[m] = hx('a07448'); f32(s); big(s, of('emil', 'stand', 0), 478, 334, 4, False); s.glow(320, 150, 330, 330, 'fff4d8', .3); return done(f32(s))


def logbook23():
    def draw(s, pen, loop):                                                                                        # three ships that lie side by side, and the smoke of three stoves that becomes one
        a = np.linspace(0, 6.3, 25); pen([(104, 236), (112, 212), (164, 208), (186, 226), (178, 244), (116, 246), (104, 236)]); loop(130, 228, 5); loop(150, 226, 5); pen([(220 + 38 * np.cos(t), 206 + 26 * np.sin(t)) for t in a]); loop(208, 204, 5); loop(230, 204, 5); pen([(110, 172), (140, 152), (250, 152), (296, 162), (250, 172), (140, 176), (110, 172)]); [loop(150 + 18 * i, 163, 3.6) for i in range(5)]
        for x, y in ((132, 208), (222, 180), (200, 152)): pen([(x + (200 - x) * t * t + 5 * np.sin(t * 9), y - (y - 78) * t) for t in np.linspace(0, 1, 14)], '8c98c0', 1.4)
        pen([(268, 262), (276, 254), (284, 262), (276, 270), (268, 262)], '34b0a8')
    return book((('Three ships,', 0), ('one breakfast.', 1), ('We are still', 3), ('arguing.', 4)), draw)


def three_hats():
    """Three hats, one on top of the other, and the snow of a whole night on the uppermost."""
    s = Stage(); yy, xx = grid(); n = noise(480, 640, 90, 4, 3); s.a[:] = ramp(clip(yy / 300), [(0, '3c4c84'), (.6, '8c94c4'), (1, 'e0c8d0')]); hill = 218 + 26 * np.sin(xx / 120 + 1) + 14 * (n - .5); m = yy > hill; s.a[m] = ramp(clip(.95 - (yy - 218) / 190 + .5 * (n - .5)), [(0, '6c7cb4'), (.5, 'b4c4e8'), (1, 'f8fcff')])[m]; f32(s)
    for i in range(7): x, y = 640 - 50 * i, 262 - 9 * i + 6 * (i % 2); m = np.hypot((xx - x) / (12 - i), (yy - y) / (5 - .4 * i)) < 1; s.a[m] = hx('8c9ccc')                                              # somebody has gone, and only once
    def hats(c):
        c.hull((0, 8, 0), drum(1.4, 25, 30), 'hatgreen'); c.hull((0, 17, 0), drum(8, 15.6, 26, 13.6), 'hatgreen'); c.hull((0, 11.4, 0), drum(2, 16.2, 26), 'brass'); c.tube(bezier([(12, 13, 8), (18, 24, 9), (24, 34, 6), (30, 36, 2)], 12), [1.4, 2.6, .5], 'honeyfeather')
        T = rot('z', 5); o = np.array([-1, 26, 0.]); c.hull(o + T @ np.array([0, 6, 0]), drum(6.4, 15, 26, 14), 'hatpost', R=T); c.hull(o + T @ np.array([0, 13, 0]), drum(1.6, 16.6, 26), 'hatpost', R=T); c.hull(o + T @ np.array([-13, .8, 5]), slab(8, 1.2, 9, .5), 'dark', R=T @ rot('z', 8)); c.hull(o + T @ np.array([-7, 7, 13.4]), slab(4.4, 3, .8, .6), 'brass', R=T)
        o = np.array([-2, 42, 0.]); c.blob(o + (0, 8, 0), (15.4, 13, 15), 'hatwool'); [c.tube([o + (15.2 * np.cos(a), 1, 15 * np.sin(a)), o + (10.8 * np.cos(a), 14.6, 10.6 * np.sin(a)), o + (2 * np.cos(a), 21, 2 * np.sin(a))], [1.6, 1.4, .8], 'hatwool', new=False) for a in np.linspace(0, 6.283, 17)[:-1]]
        c.tube([o + (15.8 * np.cos(a), 1.4, 15.4 * np.sin(a)) for a in np.linspace(0, 6.283, 33)], [3.6], 'hatrib'); [c.tube([o + (15.4 * np.cos(a), y, 15 * np.sin(a)) for a in np.linspace(-.6, 3.6, 21)], [1.1], 'hatrib', new=False) for y in (8,)]; c.blob(o + (0, 23.6, 0), (5.4, 5, 5.4), 'hatrib'); c.blob(o + (-1, 26.8, 0), (5.4, 2.4, 5.2), 'milk'); [c.blob(o + (x, y, z), r, 'milk', new=False) for x, y, z, r in ((-8, 17, 6, (6, 2.6, 5)), (6, 18, 6, (6, 2.4, 5)), (0, 19, 8, (5, 2.2, 4)))]
        [c.blob((x, 10.4, z), (6, 1.8, 4), 'milk') for x, z in ((-19, 8), (19, 9), (-8, 19), (8, 20))]
    big(s, made(100, 96, hats, 0, 12, 10), 306, 322, 4); f32(s); base = 306 + 8 * np.sin(xx / 31) - 10 * np.exp(-((xx - 306) / 150) ** 4) + 4 * (n - .5); m = (yy > base) & (yy < 372); s.a[m] = ramp(clip(1 - (yy - base) / 80), [(0, 'b4c4e8'), (1, 'ffffff')])[m]; f32(s); r = np.random.default_rng(9); [rect(s, int(x), int(y), int(x) + 3, int(y) + 3, 'ffffff') for x, y in zip(r.uniform(0, 640, 70), r.uniform(0, 330, 70))]; s.glow(306, 170, 420, 330, 'ffe8d8', .16); return done(f32(s))


HOME.setdefault('milk', MATS['milk']); MATS |= {'hatgreen': (R('1c4438', '2c6c50', '4c9c6c', '8ccc8c'), .1, .08), 'hatpost': (R('1c2c5c', '2c4c8c', '4c7cc0', '94b8e4'), .1, .08), 'hatwool': (R('7c3c28', 'b06838', 'd8984c', 'f0c880'), 0, .1), 'hatrib': (R('502c34', '7c4438', 'a86444', 'd0946c'), 0, .1), 'honeyfeather': (R('c88c38', 'f0c468', 'fff0b0'), .1, .1)}


def guest_book():
    """The guest book of the third ship. Somebody had a nice time, and somebody else had a red pencil."""
    def draw(s, pen, loop):
        for y, n in ((98, 9), (132, 7)): pen([(104 + 4 * i, y - 5 * abs(np.sin(i * 1.7)) - 2) for i in range(n * 5)], '8c94b4', 1.3)
    s = book((('I had a', 1), ('lovly time.', 2)), draw); yy, xx = grid()
    def red_(pts, w=2.2): [s.a.__setitem__(seg(xx, yy, p, q) < w, hx('d83c68')) for p, q in zip(pts, pts[1:])]
    red_([(342 + 7 * i, 174 + 2 * np.sin(i * 1.9)) for i in range(12)]); red_([(384, 180), (390, 190), (396, 180)]); write(s, 'e', 385, 206, 10, 'd83c68', 4, k=2.6); red_([(478 + 26 * np.cos(a), 254 + 24 * np.sin(a)) for a in np.linspace(0, 6.6, 30)]); write(s, '1', 474, 262, 14, 'd83c68', 5, k=3.); return f32(s)


def cloakroom():
    """What they have had to hand in hangs here on hangers, with a number on each."""
    s = Stage(); yy, xx = grid(); n = noise(480, 640, 8, 2, 5)[..., None] - .5; s.a[:] = hx('4c4464') + .05 * n; rect(s, 0, 296, 640, 480, '3c3454'); rect(s, 0, 288, 640, 297, 'ecdcb8'); rect(s, 0, 0, 640, 22, 'ecdcb8'); rect(s, 0, 50, 640, 58, 'e0b858'); rect(s, 0, 50, 640, 52, 'fff0b0'); f32(s)
    def hung(x, y=58):
        for a, b in (((x, y), (x, y + 18)), ((x, y + 16), (x - 44, y + 42)), ((x, y + 16), (x + 44, y + 42)), ((x - 44, y + 42), (x + 44, y + 42))): m = seg(xx, yy, a, b) < 2.6; s.a[m] = hx('d8a860')
        rect(s, x + 26, y + 44, x + 50, y + 62, '8c5c40'); rect(s, x + 28, y + 46, x + 48, y + 60, 'fff4dc')
    for x in (246, 356, 466, 576): hung(x)
    for r, c in ((30, '4c3c78'), (27, 'c4b4ec'), (20, 'e8dcfc'), (12, '6c4c94')): m = np.hypot((xx - 246) / 1.12, yy - 150) < r; s.a[m] = hx(c)                                                    # a yawn
    for i, (a, b) in enumerate(((284, 128), (296, 116), (306, 106))): m = np.hypot(xx - a, yy - b) < 5 - i; s.a[m] = hx('e8dcfc')
    rect(s, 341, 100, 371, 248, '6c4424'); rect(s, 344, 103, 368, 245, 'f0cc70'); [rect(s, 344, y, 356 if i % 2 else 362, y + 2, '6c4424') for i, y in enumerate(range(110, 244, 9))]                                                                          # a ruler
    u, v = xx - 466, yy - 156; m = (np.abs(u) < 34) & (v > -40 + .8 * np.abs(u)) & (v < 34); s.a[m] = hx('6c4424'); m = (np.abs(u) < 31) & (v > -36 + .8 * np.abs(u)) & (v < 31); s.a[m] = hx('fff0c8'); m = np.hypot(u, v + 24) < 5; s.a[m] = hx('6c4424'); rect(s, 448, 152, 484, 158, 'a84c58'); rect(s, 454, 166, 478, 171, 'a84c58')            # a price
    m = (np.abs(xx - 576) < 40) & (yy > 104) & (yy < 112); s.a[m] = hx('8c5c40')                                                                                                                                                                                         # a very small crew, who sit in a row
    for i, x in enumerate((548, 566, 584, 602)): m = np.hypot(xx - x, yy - 94) < 8; s.a[m] = hx('2c1c38'); m = np.hypot(xx - x, yy - 94) < 6.4; s.a[m] = hx('e87858'); rect(s, x - 9, 82, x + 9, 88, '28407c'); rect(s, x - 4, 78, x + 4, 83, '28407c'); rect(s, x - 3, 93, x - 1, 96, '1c1230'); rect(s, x + 2, 93, x + 4, 96, '1c1230')
    f32(s); s.glow(246, 150, 150, 150, 'c4a8ff', .25); big(s, guest_t('rest', 1), 60, 336, 3); big(s, guest_r('rest', 1, handL=(17, 31, -6)), 150, 334, 3); f32(s); s.glow(330, 90, 560, 240, 'ffe8b0', .2); return done(f32(s))


def like_a_guest(back=False):
    """He looks at the napkin that is his cloth. back: he has taken it back, and it is crooked, and it is his."""
    s = hall(); s.a *= .86; f32(s); spread(s, 292, plates=(96,), candles=(80, 560)); t, r = (after_t, after_r) if back else (guest_t, guest_r)
    big(s, r('rest', 1, nod=-4), 440, 338, 4, True); big(s, t('cloth' if back else 'rest', 1, nod=4 if back else -18), 250, 342, 4); s.glow(260, 200, 330, 320, 'ffe0b0', .26); return done(f32(s))


def crooked_again(): return like_a_guest(True)


# ---------------------------------------------------------------- small things, and what hangs in the galley afterwards

def half_pencil():
    """Half a red pencil. She has broken it herself, and one end of it still looks surprised."""
    def paint(c):
        c.tube([(0, 66, 0), (0, 54, 0)], [.9], 'twine_'); c.hull((0, 38, 0), drum(14, 6, 6), 'pencil_'); c.hull((0, 50, 0), drum(1.8, 6.5, 14), 'brass'); c.hull((0, 53, 0), drum(2.2, 5.4, 14), 'eraser_')
        c.hull((0, 20, 0), drum(4.2, 5.6, 6, 2.6), 'wood'); [c.tube([(x, 24, z), (x * 1.1, 17 + d, z)], [1.3, .3], 'wood') for x, z, d in ((-4, 2, 0), (-1, 5, 3), (3, 4, -1), (4.4, -1, 2))]; c.tube([(0, 24, 2), (0, 15, 2)], [1.7, 1.2], 'pencil_'); c.tube(bezier([(-5, 53, 4), (-9, 60, 0), (0, 64, 0)], 7), [.8], 'twine_')
    return made(34, 78, paint, 24, 8, 4)


def feather_glass():
    """One of the feathers, in a jar with a turquoise thread round its neck."""
    def paint(c):
        c.hull((0, 2, 0), drum(2, 13, 24), 'glassy'); [c.hull((0, 4 + 3 * i, 0), drum(1.7, 13.4, 24), 'glassy', new=i == 0) for i in range(9)]; c.hull((0, 32, 0), drum(2, 10, 20), 'glassy'); c.hull((0, 37, 0), drum(3, 9, 18), 'wood'); c.tube([(10.4 * np.cos(a), 33, 10.4 * np.sin(a)) for a in np.linspace(0, 6.3, 25)], [1.1], 'teal'); c.blob((4, 33, 10.6), 1.7, 'teal'); [c.tube([(4, 33, 11), (4 + d, 26, 12)], [.8], 'teal') for d in (-2, 2)]; c.tube([(0, 60, 0), (0, 40, 0)], [.9], 'twine_')
        c.tube([(-3, 8, 15), (1, 17, 15), (3, 27, 15)], [2.4, 4.4, .8], 'milk'); c.tube([(-5, 5, 15.4), (-1, 14, 19), (3, 26, 16)], [.6], 'satin2'); [c.mark((-8.6, y, 11), hexc('ffffff'), 4) for y in np.arange(8, 27, .7)]
    return made(40, 72, paint, 0, 8, 6)


def second_bell():
    """The second bell. Whoever does not agree may ring it, and so it hangs where everybody can reach it."""
    def paint(c):
        prof = ((0, 13), (2, 12.6), (6, 10), (13, 8.2), (18, 6.4), (21, 2.8)); [c.hull((0, 10 + a + (b - a) * t, 0), drum(.8, r0 + (r1 - r0) * t, 24), 'brass', new=a == 0 and t == 0) for (a, r0), (b, r1) in zip(prof, prof[1:]) for t in np.linspace(0, 1, 6)[:-1]]
        c.blob((0, 8.4, 0), 3, 'wood'); c.tube([(0, 31, 0), (0, 62, 0)], [1.1], 'twine_'); c.blob((0, 33, 0), 2.2, 'brass'); [c.tube([(0, 33, 2), (7 * k, 38, 4), (8 * k, 29, 4), (0, 33, 2)], [1.5], 'teal') for k in (-1, 1)]
    return made(40, 72, paint, 0, 10, 4)


def slate_cloth():
    def paint(c): c.hull((0, 20, 0), slab(20, 15, 1.4, 1), 'slate_', R=rot('z', -7)); [c.mark(rot('z', -7) @ np.array([x, 6 + 1.6 * np.sin(x * .9), 2]) + (0, 20, 0), hexc('e4f4e8'), 4) for x in np.arange(-13, 8, .4)]; [c.mark(rot('z', -7) @ np.array([x, -4 + 1.4 * np.sin(x * 1.2 + 1), 2]) + (0, 20, 0), hexc('9cc0a8'), 4) for x in np.arange(-12, 1, .4)]; c.tube([(-18, 32, 2), (-12, 38, 3), (-4, 35, 2)], [1.2], 'teal')
    return made(56, 50, paint, 0, 6, 6)


def pillow_corner():
    def paint(c): c.hull((0, 20, 0), slab(19, 15, 1.4, 3), 'milk', R=rot('z', 6)); c.tube([(-8, 11, 3), (0, 21, 3.4), (9, 30, 3)], [1.8, 3.6, .6], 'satin2'); c.tube([(-11, 8, 4), (0, 21, 7), (9, 30, 4)], [.6], 'lilac'); [c.mark((x, 5.4 + .1 * x + 1.4 * (int(x) % 2), 2.4), hexc('34b0a8'), 4) for x in np.arange(-17, 18, .8)]
    return made(56, 50, paint, 0, 6, 6)


def half_napkin():
    def paint(c):
        c.hull((-5, 20, 0), slab(13, 15, 1, 1), 'milk'); [c.hull((8 + d, y, 0), slab(2.4, 2.3, .9, .4), 'milk', new=False) for y, d in ((33, 1), (28.4, -1), (23.6, 1.6), (18.8, 0), (14, 2), (9, -.6))]; [c.tube([a, b], [.8], 'grape_') for a, b in (((-15, 32, 1.4), (6, 32, 1.4)), ((-15, 32, 1.4), (-15, 8, 1.4)), ((-15, 8, 1.4), (6, 8, 1.4)))]
        [c.tube([(10 + d, y, 0), (15 + d, y + e, 1)], [.6], 'satin2') for y, d, e in ((33, 1, 1), (28, -1, -1), (23, 1, 1), (18, 0, -1), (13, 2, 1), (9, 0, -1))]
    return made(56, 50, paint, 0, 6, 6)


def place_cards_():
    """Two place cards that touch. From the second run on somebody has written real names on them."""
    out = []
    for named in (False, True):
        s = Stage(260, 120); s.a = np.zeros_like(s.a, dtype=np.float32) + hx('dcd4d4'); yy, xx = np.mgrid[0:120, 0:260]
        for x0, t in ((14, 'Magpie' if named else 'You'), (132, 'Hush' if named else 'You Too')): rect_(s, xx, yy, x0, 26, x0 + 116, 94, '8c7c9c'); rect_(s, xx, yy, x0 + 2, 28, x0 + 114, 92, 'fffcf4'); rect_(s, xx, yy, x0 + 2, 86, x0 + 114, 92, 'd8b060'); s.text(t, x0 + 58, 52, '3c4c80' if named else 'a898b0', 2, None, True)
        out.append(s.a)
    return out


def rect_(s, xx, yy, x0, y0, x1, y1, c): s.a[(xx >= x0) & (xx < x1) & (yy >= y0) & (yy < y1)] = hx(c)


MATS |= {'pencil_': (R('7c1c44', 'c03868', 'f06c94', 'ffb4c8'), .4, .1), 'eraser_': (R('8c8ca8', 'd0d0e0', 'fcfcff'), 0, .1), 'twine_': (R('6c4c34', 'a88054', 'd8b884'), 0, .1), 'glassy': (R('5c8ca0', '8cc0cc', 'b4e0e4', 'e4fcfc', 'ffffff'), .8, .1), 'slate_': (R('143028', '24483c', '346450', '5c8c70'), 0, .06), 'grape_': (R('4c3074', '7c5cb8', 'a88cd8'), 0, .1)}

# The keys of the pictures as the acts call them, and who paints them. art/story.py finds them by NAMES and ALL.
NAMES = dict(last_pointed_ship='third_ship', last_into_the_wind='into_wind', last_cabins='cabins', last_bowl='not_soup', last_sleeve='sleeve', last_lovly='guest_book', last_open_doors='nobody', last_finger_sinks='finger_sinks', last_porthole='round_table', last_steaming_pot='nothing_to_add',
    last_two_at_the_pot='second_helping', last_soup_queue='in_the_queue', last_logbook='logbook', last_cabin_117='lovly', last_place_cards='place_cards',
    night_my_pillow='my_pillow', night_four_corners='two_corners', night_two_doors='two_doors', night_emils_hat='round_the_corner', night_long_corridor='grown', night_her_door='one_knock', night_needle='already_there', night_sewing='sewing', night_lights_out='lights_out', night_thin_pillows='two_thin_ones', night_logbook='logbook22', night_white_card='no_prices',
    table_no_end='no_end', table_magpie='folded_hands', table_hush_and_stamp='bolt_upright', table_opinions='above_the_table', table_folded='folded_in', table_cloakroom='cloakroom', table_napkin='like_a_guest', table_crooked='crooked_again', table_two_chairs='this_far_apart', table_she_laughs='held_breath', table_moved_apart='tables_apart', table_small_oven='from_below',
    table_three_at_night='three_at_night', table_open_doors='doors_open', table_salt_back='half_back', table_a_little_salt='tastes', table_second_bell='in_the_middle', table_no_tin='no_tin', table_logbook='logbook23', table_three_hats='three_hats')
ALL = tuple(NAMES)
SCENES = {a: {f: k for k, f in NAMES.items() if k.startswith(p)} for a, p in ((21, 'last_'), (22, 'night_'), (23, 'table_'))}
SCENES[21]['turns_round'] = 'last_words_before'                                                                    # no slide: a picture for the talk before the last fight, if somebody wants one
