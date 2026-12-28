"""The stills of the acts 21 to 23, on three ships that are never of one opinion.

What counts lies above y 335, for below it stands what is said. Riva wears the hatband. The clothes that the acts before bring are not
drawn yet: whoever builds these acts puts them into tau() and riva(), and every still has them."""
import functools
import numpy as np
import actually, agreeable as white, board as plank, emil, footnote, hero, inspector, needle, partner, scene_ships as sc, ship
from clock import drum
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
TAU, RIVA = hero.draw_cane, partner.draw_band                                                                       # the clothes of the two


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


GLYPHS.setdefault('O', (1.1, [arc(.5, .9, .5, .9, 90, 450, 18)])); GLYPHS.setdefault('W', (1.6, [[(0, 1.75), (.4, 0), (.78, 1.3), (1.15, 0), (1.55, 1.75)]])); GLYPHS.setdefault('q', (1., [arc(.45, .5, .45, .5, 90, 450, 14), [(.92, 1.), (.9, -.7)]])); GLYPHS.setdefault('L', (.9, [[(0, 1.78), (.02, .02), (.84, .04)]]))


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


ACT21 = dict(third_ship='drei-schiffe', into_wind='im-wind', cabins='kabinen', not_soup='die-schuessel', sleeve='aermel-hoch', turns_round='sie-dreht-sich-um', nobody='leerer-gang', finger_sinks='der-finger-sinkt', round_table='am-tisch', nothing_to_add='nichts-hinzuzufuegen', second_helping='nur-die-beiden', in_the_queue='schlange-vor-dem-topf', logbook='logbuch', lovly='licht-in-117', place_cards='nach-dem-ende')
SCENES = {21: ACT21}
