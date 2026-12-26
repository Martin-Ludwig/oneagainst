"""Key scenes of the fifteenth act, painted by art/concept/shelf.py and meant as drafts for its stills.

She wants to be back for bed, she has soup with her, and she leaves by accident: everything in these pictures says so."""
import numpy as np
from PIL import Image
import oldcobalt, partner, ship, somebody, story_low as low, story_yesterday as past, undertow
from clock import disc, drum
from galley import GLASS, HOB, WINDOW, kitchen
from husk import HUSK, husk
from raster import Canvas, bezier, hexc, rot, slab
from scene import noise, ramp
from stage import *
from story import big, dark, place
from story_august import rect
from story_home import steam
from story_low import grid, pool, soften
from story_post import f32
from story_yesterday import arc, clip, galley, paper, spare, table, write

past.GLYPHS |= dict(E=(1., [[(.9, 1.75), (.04, 1.72), (.02, .02), (.94, 0)], [(.04, .9), (.74, .94)]]), R=(1., [[(0, 1.75), (.02, 0)], [(0, 1.72)] + arc(.35, 1.28, .5, .45, 80, -90, 9) + [(.04, .84), (.9, 0)]]),
    M=(1.4, [[(0, 0), (.06, 1.75), (.6, .7), (1.16, 1.78), (1.22, 0)]]), N=(1.2, [[(0, 0), (.02, 1.75), (.94, .02), (.98, 1.76)]]))
MATS = past.MATS | HUSK | {'plank': ([hexc(q) for q in ('3c2430', '6c4038', '9c6444', 'c89058', 'ecc484')], .1, .05), 'paint': ([hexc(q) for q in ('1c4c5c', '2c7484', '4ca4ac', '88d4cc', 'd0f8ec')], .2, .05), 'china': ([hexc(q) for q in ('8c8cac', 'b8b8d0', 'dcdce8', 'f4f4f8', 'ffffff')], .5, .08), 'foot': ([hexc(q) for q in ('8c8498', 'b4acb8', 'dcd4d4', 'f4ece4')], .1, .05),
    'flame': ([hexc(q) for q in ('ffc850', 'fff0a0', 'ffffff')], 'glow'), 'quilt': ([hexc(q) for q in ('2c4c5c', '447c84', '6cacA4'.lower(), 'a4d8c0', 'e0f8e4')], .02, .06), 'yarn': ([hexc(q) for q in ('8c6424', 'c89838', 'f0c864', 'fff0a8')], .02, .08), 'pail': ([hexc(q) for q in ('3c4460', '6c7894', 'a0b0c4', 'd4e0e8', 'ffffff')], .8, .04), 'leather': ([hexc(q) for q in ('38202c', '644030', '946444', 'c49468')], .3, .05)}
HF, PF = past.HF, past.PF
tau = lambda pose='rest', i=1, look='stamp', **kw: past.tau(pose, i, look, **kw)
riva = lambda pose='rest', i=1, look='house', **kw: past.riva(pose, i, look, **kw)


def made(w, h, paint, yaw=0, pitch=10, oy=8): c = Canvas(w, h, w // 2, oy, yaw=yaw, pitch=pitch); paint(c); return c.finish(MATS, front=1)[0], c.ox, c.h - c.oy


# ---------------------------------------------------------------- things that go to sea, and things that stay

def lantern(c, o=(0, 0, 0), lit=True):
    o = np.array(o, float); c.hull(o + (0, 1.4, 0), drum(1.4, 5, 14), 'brass'); c.blob(o + (0, 7.6, 0), (3.4, 4.8, 3.4), 'flame' if lit else 'pail'); [c.tube([o + (4.2 * np.cos(a), 2, 4.2 * np.sin(a)), o + (4.2 * np.cos(a), 13, 4.2 * np.sin(a))], [.7], 'brass') for a in np.arange(5) * 1.257 + .3]
    c.hull(o + (0, 14.4, 0), drum(1.6, 5.4, 14, 2.4), 'brass'); c.tube(bezier([o + (-3.4, 15, 0), o + (-3, 22, 0), o + (3, 22, 0), o + (3.4, 15, 0)], 9), [.7], 'brass')


def kettle(c, o=(0, 0, 0)):
    """The pot of the soup, with its lid tied down for the trip."""
    o = np.array(o, float); c.hull(o + (0, 6, 0), drum(6, 8, 18), 'tin'); c.hull(o + (0, 12.6, 0), drum(.9, 8.8, 18), 'tin'); c.blob(o + (0, 13.6, 0), (7.6, 2.2, 7.6), 'tin'); c.blob(o + (0, 16.4, 0), 1.6, 'black'); [c.tube([o + (7.6 * k, 9, 0), o + (11, 10, 0) * np.array([k, 1, 1]), o + (7.6 * k, 6, 0)], [1.1], 'black') for k in (-1, 1)]


def slipper(c, o, T):
    g = lambda x, y, z=0.: np.array(o, float) + T @ np.array([x, y, z], float); c.tube([g(-4, 2.4), g(4, 2.4)], [3, 3.2], 'yarn'); c.tube([g(-5, .8), g(6, .8)], [1.6], 'leather', new=False); c.blob(g(-3.4, 5), (2.4, 1.2, 2.2), 'black'); c.blob(g(4, 5.8), 2, 'cream')


def boot(c, o, T):
    g = lambda x, y, z=0.: np.array(o, float) + T @ np.array([x, y, z], float); c.tube([g(0, 13), g(0, 3)], [4.4, 3.6], 'leather'); c.tube([g(0, 2.6), g(7.4, 2)], [3.4, 3.1], 'leather', new=False); c.tube([g(-2.6, .2), g(9.4, .2)], [1.3], 'black'); c.hull(g(0, 14), drum(1.4, 5, 14), 'cream', R=T); c.hull(g(0, 15.2), drum(.4, 3.8, 14), 'black', R=T); [c.tube([g(3.4 - .1 * j, 6 + 2.2 * j, -2), g(3.8 - .1 * j, 6.4 + 2.2 * j, 2)], [.5], 'cream') for j in range(3)]


def upturned(c, o=(0, 0, 0), S=1., tip=0.):
    """A bowl with its foot up. Whoever eats from it has the name written there."""
    T = rot('x', tip); g = lambda x, y, z=0.: np.array(o, float) + T @ np.array([x, y, z], float) * S
    for y0, r0, r1 in ((0, 20, 19.6), (3, 19.4, 17.6), (6, 17.4, 14.6), (9, 14.2, 10.6)): c.hull(g(0, y0 + 1.5), drum(1.7 * S, r0 * S, 36, r1 * S), 'china', R=T, new=y0 == 0)
    c.tube([g(20 * np.cos(a), .4, 20 * np.sin(a)) for a in np.linspace(0, 6.283, 41)], [1 * S], 'paint'); c.hull(g(0, 11.2), drum(1.5 * S, 9.4 * S, 32, 9 * S), 'china', R=T); c.hull(g(0, 12.8), drum(.3 * S, 7.6 * S, 32), 'foot', R=T)
    return g(0, 13)


def foot_up(s, x, y, R, name='', size=0, seed=4, ink='34507c'):
    """An upturned bowl from near: its foot is a ring, and in this ring stands a name, or nothing."""
    yy, xx = grid(); X, Y = (xx - x) / R, (yy - y) / R; n = noise(480, 640, 40, 3, int(x)) - .5; f32(s); s.a[(X / 1.12) ** 2 + ((Y - .50) / .34) ** 2 < 1] *= .62
    top, rim = -.62, .34; w = np.where(Y < rim, np.sqrt(clip(1 - np.clip((rim - Y) / (rim - top), 0, 2) ** 2.5)), np.sqrt(clip(1 - ((Y - rim) / .28) ** 2))); body = (np.abs(X) < w) & (Y > top) & (Y < rim + .28); lit = clip(.92 - .42 * (X + .28) ** 2 - .34 * clip(Y + .1) ** 1.4 - .10 * (X > .5) + .10 * n); lit = np.round(lit * 14) / 14
    s.a[body] = ramp(lit, [(0, '8088ac'), (.45, 'b4b8d0'), (.72, 'e0dce8'), (.92, 'fffaf4')])[body]; g = np.abs(np.hypot(X, (Y - rim) / .28) - .955) < .045; s.a[g & body & (Y > rim - .06)] = hx('3c8c94'); g = np.abs(np.hypot(X, (Y - rim) / .28) - .86) < .014; s.a[g & body & (Y > rim)] = hx('3c8c94')
    edge = body & ~(np.roll(body, 2, 0) & np.roll(body, -2, 0) & np.roll(body, 2, 1) & np.roll(body, -2, 1)); s.a[edge] = hx('3c3c60')
    e = lambda r, dy=0.: np.hypot(X / r, (Y + .30 + dy) / (r * .60)); m = e(.56, -.07) < 1; s.a[m] = hx('9498b8'); m = e(.56) < 1; s.a[m] = (hx('fffcf8') * (1 - .10 * clip(X + .2))[..., None])[m]; m = (e(.56) >= .965) & (e(.56) < 1.01) & (Y < -.3); s.a[m] = hx('b0acc8'); m = e(.47) < 1; s.a[m] = hx('8c88a8'); m = (e(.47, -.035) < 1) & (e(.47) < 1); s.a[m] = (hx('ece0d8') * (1 + .10 * n)[..., None])[m]                        # the foot, and the unglazed ground in it
    m = np.hypot((X + .58) / .07, (Y + .04) / .17) < 1; s.a[m] = hx('ffffff'); f32(s)
    if name: write(s, name, x - past.wide(name, size) / 2 + size * .16, y - .28 * R + size * .72, size * .88, ink, seed, k=max(2.4, size * .17))
    return f32(s)


def room_(gone=False, back=None, lamp=.42):
    """The galley of this evening. gone: pot and lantern have left, and their places are empty."""
    s = galley(back=back, lamp=lamp); x, y = 60, 158; rect(s, x - 6, y - 8, x + 6, y, 'c0943c'); rect(s, x - 2, y, x + 2, y + 8, 'e8bc50')
    if not gone: s.sprite(*made(28, 34, lambda c: lantern(c), 0, 6, 4), x, y + 78, 3); f32(s); s.glow(x, y + 46, 190, 170, 'ffc870', .5); s.sprite(*made(40, 34, kettle, 0, 10, 4), HOB[0] + 4, HOB[1] + 2, 3)
    return f32(s)


# ---------------------------------------------------------------- she leaves

def spare_bowl():
    """Everybody's name is under a bowl. One is left over, and under that one there is nothing."""
    s = soften(room_(), 3.2); s.a *= .74; f32(s); rect(s, 0, 262, 640, 480, 'a87048'); rect(s, 0, 262, 640, 270, 'dca470'); rect(s, 0, 270, 640, 274, '744838'); r = np.random.default_rng(3); yy, xx = grid()
    for i in range(70): x, y, l = r.integers(0, 640), r.integers(282, 480), r.integers(20, 120); rect(s, x, y, x + l, y + 2, '94603e' if i % 2 else 'bc8458')
    s.glow(300, 300, 700, 260, 'ffd090', .24); f32(s); big(s, riva('rest', 1, nod=10, handL=(12, 22, -4)), 560, 440, 6, True); f32(s)
    foot_up(s, 78, 296, 66, 'Emil', 13); foot_up(s, 206, 292, 66, 'Tau', 16); foot_up(s, 356, 330, 124)
    s.vignette(); dark(s, 410, 452, .25); return s


def rinse():
    """She has washed it twice, and it stands a little further away than the others."""
    s = room_(); T = table(17, at=-90, knot=8, bowls=()); big(s, riva('rest', 1, nod=6, handR=(20, 22, 10)), 250, 404, 4); f32(s); big(s, T, 330, 432, 3)
    def tub(c):
        c.hull((0, 6, 0), drum(6, 13, 22, 16), 'china'); c.tube([(16 * np.cos(a), 12, 16 * np.sin(a)) for a in np.linspace(0, 6.283, 33)], [1.1], 'paint'); r = np.random.default_rng(2); [c.blob((r.uniform(-12, 12), 13 + r.uniform(0, 3), r.uniform(-9, 9)), r.uniform(2, 4.4), 'cream') for _ in range(18)]
    big(s, made(44, 34, tub, 0, 16, 4), 318, 346, 3); r = np.random.default_rng(5); yy, xx = grid()
    for x, y, q in ((300, 268, 9), (340, 244, 6), (328, 286, 5), (366, 268, 4), (286, 236, 4)): d = np.hypot(xx - x, yy - y); s.a[np.abs(d - q) < 1.6] = hx('d8f0f8'); s.a[np.hypot(xx - x + q * .4, yy - y + q * .4) < 2.4] = hx('ffffff')
    f32(s)
    for i, x in enumerate((206, 226, 246)): big(s, made(36, 26, lambda c: upturned(c, S=.62), 0, 12, 4), x - 6, 350 - 14 * i, 3)                        # those with names stand close together
    big(s, made(36, 26, lambda c: upturned(c, S=.62), 0, 12, 4), 456, 350, 3); f32(s); s.glow(456, 330, 120, 80, 'ffe8c0', .2); s.vignette(); dark(s, 420, 452, .2); return s


def dark_window():
    """She tries a smile on in the dark window, as one tries on a hat."""
    s = Stage(); yy, xx = grid(); n, f = noise(480, 640, 70, 3, 5), noise(480, 640, 5, 2, 9); s.a[:] = hx('565a7c') * (.92 + .10 * (f - .5) + .24 * (n - .5) - .16 * yy / 480)[..., None]
    for x in (128, 590): rect(s, x, 0, x + 4, 480, '34344c'); rect(s, x + 4, 0, x + 6, 480, '8c8cac')
    cx, cy, R0 = 404, 188, 152; d = np.hypot(xx - cx, yy - cy)
    for r, col in ((R0 + 34, '2c2844'), (R0 + 30, '6c6484'), (R0 + 26, 'a89cac'), (R0 + 10, '7c7490'), (R0 + 4, '342c4c')): s.a[d < r] = hx(col)
    for a in np.arange(12) * .5236 + .2: x, y = cx + (R0 + 19) * np.cos(a), cy + (R0 + 19) * np.sin(a); rect(s, x - 4, y - 4, x + 4, y + 4, 'e8d8c8'); rect(s, x - 4, y + 2, x + 4, y + 4, '74688c')
    g = d < R0; s.a[g] = ramp(clip(yy / 340), [(0, '0c1030'), (.6, '1c2450'), (1, '3c3c68')])[g]; r = np.random.default_rng(8)
    for _ in range(26): x, y = r.integers(cx - R0, cx + R0), r.integers(30, 220); np.hypot(x - cx, y - cy) < R0 - 8 and rect(s, x, y, x + 2, y + 2, 'd8dcfc')
    m = g & (yy > 290 + 8 * np.sin(xx / 34)); s.a[m] = hx('14183c'); f32(s)
    keep = s.a.copy(); im, ox, oy = riva('rest', 1, eyes='open', handL=(14, 30, 3)); im = im.copy(); mouth(im, 1.); big(s, (im, ox, oy), 474, 408, 6, True, tint=np.array([.74, .86, 1.08], np.float32)); a = keep * .16 + s.a * .84; s.a = np.where((d < R0 - 1)[..., None], a, keep).astype(np.float32)                       # she is in there as well, a little bluer
    m = g & (np.abs(xx + yy * .8 - 430) < 15); s.a[m] = np.minimum(s.a[m] + .10, 1); m = g & (np.abs(xx + yy * .8 - 466) < 4); s.a[m] = np.minimum(s.a[m] + .10, 1)
    for k in (0, 1, 2, 3, 4): x = 196 - 30 + 14 * k; m = (xx >= x + 14 * np.exp(-((yy - 240) / 60) ** 2) * (2 - k)) & (xx < x + 15 + 14 * np.exp(-((yy - 240) / 60) ** 2) * (2 - k)) & (yy < 372 + 6 * (k % 2)); s.a[m] = hx('a0546a') * (.66 + .16 * (k % 3)); s.a[m & (yy > 358)] = hx('34a49c')
    rect(s, 150, 0, 640, 12, 'c89868'); rect(s, 150, 10, 640, 14, '74484c'); f32(s); im, ox, oy = riva('rest', 1, nod=2, handL=(14, 30, 3)); im = im.copy(); mouth(im, .5); big(s, (im, ox, oy), 120, 432, 6); s.glow(60, 220, 420, 460, 'ffc070', .30); s.vignette(); dark(s, 404, 446, .2); return s


def mouth(im, k):
    """She has no mouth in the game, for it is too small. From near one sees the corner of it. k: how wide the smile is."""
    a = im[..., :3].astype(int); W_ = (np.abs(a - np.array([24, 72, 80])).sum(-1) < 12) & (im[..., 3] > 0); ys, xs = np.nonzero(W_)
    if not len(ys): return im
    y, x = ys.max() + 2, int(xs[ys > ys.max() - 3].min()); lip = (112, 40, 48); wide_ = k > .7
    im[y + wide_, x:x + 3 + 2 * wide_, :3] = lip; im[y - 1, x - 1, :3] = lip
    if wide_: im[y, x - 1, :3] = lip; im[y, x:x + 5, :3] = (255, 250, 244); im[y - 1, x + 5, :3] = lip; im[y - 1, x - 3:x - 1, :3] = (244, 140, 120)
    return im


def note():
    """Pot, lantern and slippers are gone, and the boots lie where they fell. So it is clear who has left, and for how long."""
    s = room_(True, lamp=.30); yy, xx = grid(); y0 = 330; f = noise(480, 640, 4, 2, 6); m = yy >= y0; z = 1 / np.clip((yy - y0 + 26) / 150, .1, 2); b = np.floor((xx - 320) * z / 60 + 40); s.a[m] = (hx('6c4c4c') * (1.16 - .10 * (b % 2) + .12 * (f - .5) - .3 * clip((yy - y0) / 150))[..., None])[m]; rect(s, 0, y0 - 6, 640, y0, '3c2834'); f32(s); spare(s); f32(s); s.a *= .9
    def mat(c): c.hull((0, .8, 0), slab(26, .8, 11, .4), 'crust'); [c.hull((x, 1.8, 0), slab(1, .3, 10), 'bake') for x in np.arange(-22, 23, 5)]; [c.hull((-6, 2.2, z), slab(6.4, .3, 2.8, 1.4), 'cream') for z in (-4.4, 4.4)]                       # the two lighter spots are where her slippers always stand
    big(s, made(64, 30, mat, -10, 24, 8), 76, 386, 3); T = table(17, at=200, knot=8, bowls=(), pot_=False); big(s, T, 500, 424, 3); f32(s)
    def slip(c): c.hull((0, 9, 0), slab(8, 10, .4, .1), 'cream', R=rot('x', -8)); [c.mark((x, 14 - 3.4 * j, 1.4 + .3 * j), hexc('5c4468'), 4) for j in range(3) for x in np.arange(-6, 6 - 2 * j, .5) if int(x * 2.1 + j) % 5]
    big(s, made(26, 28, slip, 0, 10, 4), 476, 340, 4); big(s, made(30, 24, lambda c: (c.hull((0, 2, 0), drum(2, 4, 14, 5), 'brass'), c.tube([(0, 4, 0), (0, 11, 0)], [2], 'cream'), c.blob((0, 14.4, 0), (1.5, 2.6, 1.5), 'flame')), 0, 8, 3), 572, 346, 3); f32(s); s.glow(520, 300, 420, 300, 'ffd088', .42)
    big(s, tau('hurt', 0, lean=34, eyes='open', handR=(28, 34, 10), handL=(26, 30, -10), footR=(-16, 12, 5), nod=-8), 318, 396, 4); f32(s)
    big(s, made(52, 40, lambda c: boot(c, (6, 4.4, 0), rot('y', 24) @ rot('z', 94)), 0, 12, 6), 92, 428, 4); big(s, made(52, 48, lambda c: boot(c, (0, 17, 0), rot('y', -16) @ rot('z', 142)), 0, 12, 6), 206, 424, 4); [rect(s, x, y, x + 14, y + 2, 'e4dcf0') for x, y in ((146, 336), (138, 348), (148, 360))]; f32(s); s.vignette(); dark(s, 424, 456, .22); return s


# ---------------------------------------------------------------- the boat

def rowboat(c, o=(0, 0, 0), S=1., near=True, far=True, inside=True):
    """A rowing boat of eight planks on each side, painted once and then used. near and far: its two halves, so that somebody can sit between them."""
    L, B, H_ = 46, 17, 17; g = lambda x, y, z=0.: np.array(o, float) + np.array([x, y, z], float) * S
    def side(j, s, n=25):
        t = j / 6; out = []
        for u in np.linspace(-1, 1, n): full = (1 - abs(u) ** (2.6 if u < 0 else 2.1)); out.append(g(L * u * (.84 + .16 * t) + 3 * t * (u > .8), 2 + H_ * t * .82 + 6.5 * abs(u) ** 3 * t, s * (3 + (B - 3) * np.sin(t * 1.45)) * (.10 + .90 * full)))
        return out
    c.new()
    for s in (-1, 1):
        if not (near if s > 0 else far): continue
        for j in range(7): c.tube(side(j, s), [1.9 * S], 'paint' if j in (4, 5) else 'plank', new=True)
        c.tube(side(6.7, s), [1.7 * S], 'bake', new=True)
        for x in (-9, 13): q = g(x, 18.6, s * B * .98); c.tube([q, q + np.array([0, 3.4, 0]) * S], [.8 * S], 'brass')
    if far: c.tube([g(-L * .86, 3), g(-L * 1.0, 14), g(-L * 1.01, 25)], [2.2 * S, 2 * S], 'bake'); c.tube([g(L * .84, 3), g(L * 1.04, 14), g(L * 1.08, 27)], [2.2 * S, 2 * S, 1.6 * S], 'bake')
    if inside and far:
        for x in (-24, 2, 25): c.hull(g(x, 12), slab(3.6 * S, 1.1 * S, 13.6 * S * (1 - (abs(x) / 52) ** 2)), 'plank')


def afloat(s, x, y, k, tip=0.):
    """Her in the boat, asleep over her arms, with a blanket, the soup and the lantern. tip: how far it leans with this snore."""
    W0, H0 = 150, 112; img = np.zeros((H0, W0, 4), np.float32)
    def lay(im, ox, oy, X, Y, flip=False):
        im = im[:, ::-1] if flip else im; ox = im.shape[1] - ox if flip else ox; a = im.astype(np.float32) / 255; x0, y0 = int(X - ox), int(Y - oy); h, w = a.shape[:2]; u0, v0 = max(0, -x0), max(0, -y0); u1, v1 = min(w, W0 - x0), min(h, H0 - y0); D = img[y0 + v0:y0 + v1, x0 + u0:x0 + u1]; P = a[v0:v1, u0:u1]; al = P[..., 3:]; D[..., :3] = D[..., :3] * (1 - al) + P[..., :3] * al; D[..., 3:] = np.maximum(D[..., 3:], al)
    back = lambda c: (rowboat(c, near=False), c.tube([(41, 20, 0), (43, 50, 0), (36, 53, 0)], [1.3], 'bake'), lantern(c, (34, 30, 0)), kettle(c, (18, 13, -1)))
    lay(*made(W0, H0, back, 14, 13, 14), 75, 98)
    lay(*riva('sit', 0, eyes='shut', nod=30, lean=16, handR=(17, 17, 9), handL=(16, 18, -6)), 58, 92)
    def rug(c): [c.tube([(-22 + 4 * i, 23 + 1.6 * np.sin(i), 6), (-20 + 4 * i, 17, 15), (-20 + 4 * i, 9 - (i % 2), 19.4)], [2.7, 2.9, 2.3], ('quilt', 'yarn', 'quilt', 'cream')[i % 4]) for i in range(8)]; slipper(c, (20, 20, 14), rot('y', -60) @ rot('z', 72)); slipper(c, (27, 20, 12), rot('y', -80) @ rot('z', 60))
    lay(*made(W0, H0, lambda c: rowboat(c, far=False), 14, 13, 14), 75, 98); lay(*made(W0, H0, rug, 14, 13, 14), 75, 98)
    big_ = Image.fromarray((np.clip(img, 0, 1) * 255).astype(np.uint8)).rotate(tip, Image.NEAREST, center=(75, 90)); big(s, (np.asarray(big_), 75, 94), x, y, k); f32(s); return s


def sea(s, y0, night=True, seed=3):
    """Water right up to the front, with a path of light."""
    yy, xx = grid(); d = clip((yy - y0) / (480 - y0)); m = yy >= y0; n = noise(480, 640, 26, 3, seed); s.a[m] = (ramp(d, [(0, '8c7cb4'), (.12, '4c5898'), (.5, '28386c'), (1, '101c3c')] if night else [(0, 'fce0c4'), (.12, 'b4c8cc'), (.45, '6ca4b4'), (1, '2c5c78')]) * (.90 + .24 * (n - .5))[..., None])[m]; r = np.random.default_rng(seed); f32(s)
    for _ in range(230): t = r.random() ** 1.7; y = y0 + 3 + t * (474 - y0); l = 5 + 34 * t * r.random(); x = r.integers(-20, 640); rect(s, x, y, x + l, y + 2, ('a49ccc', '5c70b0', '1c2c5c') [int(r.integers(3))] if night else ('fff0dc', 'a0ccd0', '4c8498')[int(r.integers(3))])
    return f32(s)


def rings(s, x, y, w, h, n=3, col='c8d0f0'):
    yy, xx = grid()
    for i in range(n): q = np.hypot((xx - x) / (w * (1 + .32 * i)), (yy - y) / (h * (1 + .36 * i))); s.a[(np.abs(q - 1) < .028 - .005 * i) & (np.sin(xx * .13 + i) > -.6)] = hx(col) * (1 - .18 * i)
    f32(s)


def snore():
    """She only wanted to look. The boat has got loose, and it rocks each time she snores."""
    s = low.sky(6); s.a *= np.array([.72, .74, .98], np.float32); sea(s, 226); s.glow(396, 230, 420, 340, 'ffc878', .42); f32(s); yy, xx = grid(); r = np.random.default_rng(6)
    for i in range(40): y = 330 + i * 3; w = 60 - i * .8 + 10 * np.sin(i * 1.7); x = 470 + 6 * np.sin(i * .9); rect(s, x - w * r.random(), y, x + w * r.random(), y + 2, 'fcd890')                     # the light of the lantern on the water
    rings(s, 384, 312, 150, 19); afloat(s, 384, 322, 3, 5); m = ((xx - 384) / 118) ** 2 + ((yy - 322) / 10) ** 2 < 1; s.a[m & (yy > 318)] = s.a[m & (yy > 318)] * .4 + hx('28386c') * .6; rect(s, 280, 320, 486, 322, 'c8d0f0'); f32(s)
    for x, y, k in ((336, 112, 5), (366, 80, 4), (386, 54, 3)): s.text('z', x, y, 'fff4dc', k)
    sand = yy > 392 + 26 * np.sin((xx + 60) / 160) + .16 * xx; f = noise(480, 640, 4, 2, 6); s.a[sand] = (hx('8c7088') * (.8 + .3 * f)[..., None])[sand]; e = np.abs(yy - 392 - 26 * np.sin((xx + 60) / 160) - .16 * xx) < 3; s.a[e] = hx('e8e4f8'); f32(s)
    big(s, tau('rest', 1, nod=-4, handR=(18, 26, 8)), 84, 414, 4, tint=np.array([.84, .84, 1.0], np.float32)); s.vignette(); dark(s, 418, 456, .22); return s


def pail(c, o=(0, 0, 0), T=np.eye(3), S=1., handle=1):
    g = lambda x, y, z=0.: np.array(o, float) + T @ np.array([x, y, z], float) * S
    for i in range(4): c.hull(g(0, 2.6 + 5 * i), drum(2.7 * S, (8.6 + 1.1 * i) * S, 24, (9.7 + 1.1 * i) * S), 'pail', R=T, new=i == 0)
    for y, r in ((.6, 9), (9.6, 11.2), (20, 13.4)): c.tube([g(r * np.cos(a), y, r * np.sin(a)) for a in np.linspace(0, 6.283, 33)], [.9 * S], 'pail')
    c.hull(g(0, 20.4), drum(.4 * S, 12 * S, 24), 'black', R=T); c.tube(bezier([g(-13.4, 19, 0), g(-13, 20 + 17 * handle, 0), g(13, 20 + 17 * handle, 0), g(13.4, 19, 0)], 15), [.8 * S], 'black'); c.tube([g(-3.4, 19.6 + 13 * handle, 0), g(3.4, 19.6 + 13 * handle, 0)], [1.5 * S], 'bake')


def shipside(s):
    """The ship at the left edge, near enough to see its rivets, and its little crane."""
    im = ship.finish(ship.ship(ship.ORDER, turn=0, words=False)); big(s, (im, 150, 162), 20, 392, 3); return f32(s)


def bucket(on=False):
    """The ship has thought about it. It has not got a helmet, but it has got a bucket."""
    s = low.sky(4); s.a *= np.array([.80, .80, 1.], np.float32); sea(s, 246); yy, xx = grid(); f = noise(480, 640, 4, 2, 6); line = 300 + .10 * xx + 8 * np.sin(xx / 60); sand = yy > line; s.a[sand] = (hx('9c7c8c') * (.76 + .34 * f)[..., None])[sand]; s.a[np.abs(yy - line) < 3] = hx('e8e4f8'); f32(s); s.glow(556, 238, 40, 26, 'ffe0a0', .9); rect(s, 548, 238, 564, 242, '3c2c44'); rect(s, 558, 232, 560, 236, 'fff0b0'); f32(s)
    shipside(s); s.glow(250, 210, 380, 340, 'ffc888', .24); f32(s)
    def arm(c): c.tube([(-40, 60, 0), (-14, 66, 0), (10, 62, 0)], [3, 2.6, 2.2], 'pail'); c.blob((-14, 66, 0), 4, 'brass'); c.blob((10, 62, 0), 3.4, 'brass'); c.tube([(10, 60, 0), (10, 40 if not on else 52, 0)], [.9], 'cream'); on or pail(c, (10, 4, 0))
    im, ox, oy = tau('rest', 1, nod=-4, handR=(19, 27, 8) if not on else (12, 38, 12), eyes='open'); big(s, made(120, 90, arm, 0, 8, 8), 336, 352, 3); f32(s); big(s, (im, ox, oy), 508, 410, 4, True); f32(s)
    if on: ys, xs = np.nonzero(im[..., 3] > 0); top = ys.min(); cx = xs[ys < top + 12].mean(); big(s, made(70, 70, lambda c: pail(c, (0, 34, 0), rot('z', 176), 1.16, .56), 0, -6, 6), 508 - int((cx - ox) * 4), 410 - int((oy - top - 19) * 4) + 22, 4); f32(s)                    # upside down, so that the air stays in it
    s.vignette(); dark(s, 420, 456, .22); return s


ALL = ('spare_bowl', 'rinse', 'dark_window', 'note', 'snore', 'bucket')
