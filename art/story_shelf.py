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
from story_yesterday import arc, clip, galley, mouse, paper, spare, table, write

past.GLYPHS |= dict(E=(1., [[(.9, 1.75), (.04, 1.72), (.02, .02), (.94, 0)], [(.04, .9), (.74, .94)]]), R=(1., [[(0, 1.75), (.02, 0)], [(0, 1.72)] + arc(.35, 1.28, .5, .45, 80, -90, 9) + [(.04, .84), (.9, 0)]]),
    M=(1.4, [[(0, 0), (.06, 1.75), (.6, .7), (1.16, 1.78), (1.22, 0)]]), N=(1.2, [[(0, 0), (.02, 1.75), (.94, .02), (.98, 1.76)]]))
MATS = {k: v for k, v in (low.MATS | partner.MATS).items()} | past.MATS | HUSK | {'plank': ([hexc(q) for q in ('3c2430', '6c4038', '9c6444', 'c89058', 'ecc484')], .1, .05), 'paint': ([hexc(q) for q in ('1c4c5c', '2c7484', '4ca4ac', '88d4cc', 'd0f8ec')], .2, .05), 'china': ([hexc(q) for q in ('8c8cac', 'b8b8d0', 'dcdce8', 'f4f4f8', 'ffffff')], .5, .08), 'foot': ([hexc(q) for q in ('8c8498', 'b4acb8', 'dcd4d4', 'f4ece4')], .1, .05),
    'flame': ([hexc(q) for q in ('ffc850', 'fff0a0', 'ffffff')], 'glow'), 'quilt': ([hexc(q) for q in ('2c4c5c', '447c84', '6cacA4'.lower(), 'a4d8c0', 'e0f8e4')], .02, .06), 'yarn': ([hexc(q) for q in ('8c6424', 'c89838', 'f0c864', 'fff0a8')], .02, .08), 'shell': ([hexc(q) for q in ('0c1440', '182c70', '28489c', '4870c0', '88b4ec')], .5, .06), 'shin': ([hexc(q) for q in ('24304c', '44587c', '6c88a8', 'a0b8c8', 'dce8e8')], .4, .05), 'arm': ([hexc(q) for q in ('28304c', '48587c', '7488a8', 'a8b8cc', 'f0f8ff')], .8, -.04), 'arm2': ([hexc(q) for q in ('1c2038', '343c58', '54607c', '7c8ca8')], .5, 0), 'cuff': ([hexc(q) for q in ('0c4450', '18747c', '34b0a8', '90ecd4')], .3, .04), 'pail': ([hexc(q) for q in ('3c4460', '6c7894', 'a0b0c4', 'd4e0e8', 'ffffff')], .8, .04), 'leather': ([hexc(q) for q in ('38202c', '644030', '946444', 'c49468')], .3, .05)}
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


def window(morning, near, far):
    """The round window of the galley from near, her in front of it, and her in it. near and far: the two sprites."""
    s = Stage(); yy, xx = grid(); n, f = noise(480, 640, 70, 3, 5), noise(480, 640, 5, 2, 9); s.a[:] = hx('565a7c') * (.92 + .10 * (f - .5) + .24 * (n - .5) - .16 * yy / 480)[..., None]
    for x in (128, 590): rect(s, x, 0, x + 4, 480, '34344c'); rect(s, x + 4, 0, x + 6, 480, '8c8cac')
    cx, cy, R0 = 404, 188, 152; d = np.hypot(xx - cx, yy - cy)
    for r, col in ((R0 + 34, '2c2844'), (R0 + 30, '6c6484'), (R0 + 26, 'a89cac'), (R0 + 10, '7c7490'), (R0 + 4, '342c4c')): s.a[d < r] = hx(col)
    for a in np.arange(12) * .5236 + .2: x, y = cx + (R0 + 19) * np.cos(a), cy + (R0 + 19) * np.sin(a); rect(s, x - 4, y - 4, x + 4, y + 4, 'e8d8c8'); rect(s, x - 4, y + 2, x + 4, y + 4, '74688c')
    g = d < R0; s.a[g] = ramp(clip(yy / 340), [(0, '5c6ca4'), (.5, 'b490ac'), (.82, 'f4b494'), (1, 'fcd8a8')] if morning else [(0, '0c1030'), (.6, '1c2450'), (1, '3c3c68')])[g]; r = np.random.default_rng(8)
    for _ in range(0 if morning else 26): x, y = r.integers(cx - R0, cx + R0), r.integers(30, 220); np.hypot(x - cx, y - cy) < R0 - 8 and rect(s, x, y, x + 2, y + 2, 'd8dcfc')
    m = g & (yy > 290 + 8 * np.sin(xx / 34)); s.a[m] = hx('54709c' if morning else '14183c'); f32(s)
    keep = s.a.copy(); big(s, far, 474, 408, 6, True, tint=np.array([.74, .86, 1.08], np.float32)); a = keep * (.34 if morning else .16) + s.a * (.66 if morning else .84); s.a = np.where((d < R0 - 1)[..., None], a, keep).astype(np.float32)                       # she is in there as well, a little bluer
    m = g & (np.abs(xx + yy * .8 - 430) < 15); s.a[m] = np.minimum(s.a[m] + .10, 1); m = g & (np.abs(xx + yy * .8 - 466) < 4); s.a[m] = np.minimum(s.a[m] + .10, 1)
    for k in (0, 1, 2, 3, 4): x = 196 - 30 + 14 * k; m = (xx >= x + 14 * np.exp(-((yy - 240) / 60) ** 2) * (2 - k)) & (xx < x + 15 + 14 * np.exp(-((yy - 240) / 60) ** 2) * (2 - k)) & (yy < 372 + 6 * (k % 2)); s.a[m] = hx('a0546a') * (.66 + .16 * (k % 3)); s.a[m & (yy > 358)] = hx('34a49c')
    rect(s, 150, 0, 640, 12, 'c89868'); rect(s, 150, 10, 640, 14, '74484c'); f32(s); big(s, near, 120, 432, 6); s.glow(60, 220, 420, 460, 'ffc070', .30); s.vignette(); dark(s, 404, 446, .2); return s


def dark_window():
    """She tries a smile on in the dark window, as one tries on a hat."""
    look = lambda k, **kw: mouth(riva('rest', 1, handL=(14, 30, 3), **kw), k); return window(False, look(.5, nod=2), look(1., eyes='open'))


def eye(im):
    """Where her near eye ends, for her mouth is a little below it."""
    a = im[..., :3].astype(int); ys, xs = np.nonzero((np.abs(a - np.array([24, 72, 80])).sum(-1) < 12) & (im[..., 3] > 0)); return ys.max(), int(xs[ys > ys.max() - 3].min())


def mouth(what, k, where=None):
    """She has no mouth in the game, for it is too small. From near one sees the corner of it. k: how wide the smile is, 2 is a laugh. where: her eye, if it is shut."""
    im, ox, oy = what; im = im.copy(); F = getattr(im, 'F', 1); y, x = where or eye(im); y += 2 * F; lip = (112, 40, 48); big_ = k > .7
    def put(y0, y1, x0, x1, c): im[y + y0 * F:y + y1 * F, x + x0 * F:x + x1 * F, :3] = c
    if k > 1.5: put(0, 4, -1, 5, lip); put(0, 1, 0, 5, (255, 250, 244)); put(2, 3, 1, 4, (228, 108, 104)); put(-1, 0, -2, -1, lip); put(-2, 0, -4, -2, (244, 140, 120)); return im, ox, oy
    put(big_, big_ + 1, 0, 3 + 2 * big_, lip); put(-1, 0, -1, 0, lip)
    if big_: put(0, 1, -1, 0, lip); put(0, 1, 0, 5, (255, 250, 244)); put(-1, 0, 5, 6, lip); put(-1, 0, -3, -1, (244, 140, 120))
    return im, ox, oy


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
    import raster; F = raster.FINE; W0, H0 = 150, 112; img = np.zeros((H0 * F, W0 * F, 4), np.float32)
    def lay(im, ox, oy, X, Y, flip=False):
        im = im[:, ::-1] if flip else im; ox = im.shape[1] / F - ox if flip else ox; a = np.asarray(im).astype(np.float32) / 255; x0, y0 = int((X - ox) * F), int((Y - oy) * F); h, w = a.shape[:2]; u0, v0 = max(0, -x0), max(0, -y0); u1, v1 = min(w, W0 * F - x0), min(h, H0 * F - y0); D = img[y0 + v0:y0 + v1, x0 + u0:x0 + u1]; P = a[v0:v1, u0:u1]; al = P[..., 3:]; D[..., :3] = D[..., :3] * (1 - al) + P[..., :3] * al; D[..., 3:] = np.maximum(D[..., 3:], al)
    back = lambda c: (rowboat(c, near=False), c.tube([(41, 20, 0), (43, 50, 0), (36, 53, 0)], [1.3], 'bake'), lantern(c, (34, 30, 0)), kettle(c, (18, 13, -1)))
    lay(*made(W0, H0, back, 14, 13, 14), 75, 98)
    lay(*riva('sit', 0, eyes='shut', nod=30, lean=16, handR=(17, 17, 9), handL=(16, 18, -6)), 58, 92)
    def rug(c): [c.tube([(-22 + 4 * i, 23 + 1.6 * np.sin(i), 6), (-20 + 4 * i, 17, 15), (-20 + 4 * i, 9 - (i % 2), 19.4)], [2.7, 2.9, 2.3], ('quilt', 'yarn', 'quilt', 'cream')[i % 4]) for i in range(8)]; slipper(c, (20, 20, 14), rot('y', -60) @ rot('z', 72)); slipper(c, (27, 20, 12), rot('y', -80) @ rot('z', 60))
    lay(*made(W0, H0, lambda c: rowboat(c, far=False), 14, 13, 14), 75, 98); lay(*made(W0, H0, rug, 14, 13, 14), 75, 98)
    big_ = Image.fromarray((np.clip(img, 0, 1) * 255).astype(np.uint8)).rotate(tip, Image.NEAREST, center=(75 * F, 90 * F)); big(s, (raster.painted(np.array(big_), F), 75, 94), x, y, k); f32(s); return s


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


# ---------------------------------------------------------------- where she sits

def down(show=lambda x, k: k < .62, dim=.86, warm=None):
    """The Quiet Shelf, a little later in the evening. warm: where the lantern shines."""
    s = place('shelf', rays=.34, show=show); s.a *= np.array([dim, dim, dim * 1.02], np.float32); f32(s)
    if warm: s.glow(*warm, 420, 300, 'ffcc80', .42); s.glow(*warm, 190, 130, 'ffe0a0', .30); f32(s)
    return s


COLD = np.array([.86, .96, 1.06], np.float32)
eats = dict(pelvis=(-3, 6.6, 0), lean=4, footR=(9, 1.6, 7), footL=(10, 1.6, -3), handR=(14, 17, 9), handL=(14, 17, -5), elbowR=(-.6, -1, .6), wind=.3)                       # cross-legged, with her slippers under her


def seated(pose='sit', i=0, **kw):
    """Her on the sand. What hangs down lies on the ground and does not go through it."""
    im, ox, oy = riva(pose, i, **eats | kw); im = im.copy(); F = getattr(im, 'F', 1); xs = np.nonzero(im[int(oy) * F][:, 3])[0] / F; cx, w = (xs.min() + xs.max()) / 2, (np.ptp(xs) + 2) / 2; yy, xx = np.mgrid[:im.shape[0], :im.shape[1]] / F; cut = yy - oy - 4 + 3.4 * ((xx - cx) / w) ** 2; im[cut > 0] = 0; im[(cut > -1 / F) & (im[..., 3] > 0), :3] = (28, 22, 44); return im, ox, oy


def shade(s, x, y, w, h=.10, k=.55):
    yy, xx = grid(); s.a[((xx - x) / w) ** 2 + ((yy - y) / (w * h)) ** 2 < 1] *= k; f32(s)


def beached(s, x, y, k=3, lamp=True):
    """The boat lies on the sand as if somebody had put it there, a little on its side. The lantern still burns, for the sea is polite to lanterns."""
    def paint(c):
        rowboat(c)
        if lamp: c.tube([(-36, 18, 0), (-38, 50, 0), (-31, 53, 0)], [1.3], 'bake'); lantern(c, (-29, 30, 0))
    im, ox, oy = made(150, 112, paint, -14, 12, 14); shade(s, x, y - 4, 53 * k); im = np.asarray(Image.fromarray(im).rotate(-5, Image.NEAREST, center=(75, 92))); big(s, (im, ox, oy), x, y, k, tint=COLD); f32(s); lamp and (s.glow(x - 29 * k, y - 38 * k, 130, 120, 'fff0b0', .45), f32(s))


def chained(s, x, y, k=3, to=None):
    """The stone that she has looped herself round before she sat down. to: where her wrist is."""
    from raster import crag
    from partner import links
    def paint(c):
        c.hull((0, 7, 0), crag(4, 24, 9, 15, rough=.34), 'arm2'); c.hull((-7, 13, -2), crag(8, 12, 8, 10, rough=.34), 'arm2', new=False); [links(c, [np.array([(23 - 2 * j) * np.cos(a), 5.4 + 4.6 * j + 1.6 * np.sin(a * 2), 16 * np.sin(a)]) for a in np.linspace(-.3, 3.5, 26)], 4.6) for j in range(2)]
    if to:
        X, Y = (to[0] - x) / k, (y - to[1]) / k; r = lambda c: links(c, bezier([(-15 if X < 0 else 15, 10, 8), (X * .4, 0, 8), (X * .7, 1, 8), (X, Y, 8)], 30), 4.6); w = int(abs(X)) + 30; big(s, made(2 * w, 80, r, 0, 6, 14), x, y, k); f32(s)
    shade(s, x, y - 2, 20 * k); big(s, made(64, 40, paint, 0, 12, 6), x, y, k, tint=COLD); f32(s)


def cobalt(pose='idle', i=0, **kw): return oldcobalt.draw(oldcobalt.frames()[pose][i] | kw)[0], oldcobalt.OX, oldcobalt.H - oldcobalt.OY


def carapace(size, mat='husk', turn=0, dent=False, tail=True, pitch=10):
    w, h = int(150 * size) + 16, int(64 * size) + 14; return made(w, h, lambda c: husk(c, (12 * size, 1, 0), size, mat, turn, dent, tail), 0, pitch, 7)


def row(s, pts, seed=3):
    """All her old armour, one behind the other. Nobody lies about here, they stand in line."""
    mats = ('husk', 'husk2', 'husk3', 'husk')
    for i, (x, y, k, size) in enumerate(pts): shade(s, x, y, 24 * size * k, .14, .62); big(s, carapace(size, mats[(i + seed) % 4], -8 + 7 * np.sin(i * 2.1), i % 5 == 3), x, y, k, tint=COLD)
    return f32(s)


def found():
    """A boat, a lantern, a pot of soup, and somebody in slippers who thinks it is breakfast time."""
    s = down(lambda x, k: k < .5, .84, (456, 220)); beached(s, 540, 292); chained(s, 584, 344, 2, (396, 334)); shade(s, 336, 342, 74); big(s, seated('bowl'), 336, 348, 4, True); f32(s); big(s, made(40, 34, kettle, 0, 12, 4), 232, 344, 3); steam(s, (228, 248), (240, 236)); f32(s)
    shade(s, 96, 356, 56); big(s, tau('rest', 1, look='sail', nod=-2, handR=(20, 28, 9), eyes='open'), 96, 360, 4, tint=COLD); f32(s); s.vignette(); dark(s, 378, 424, .2); return s


def introduce():
    """She introduces her. Behind her stand all that she has been, from a button to a boat."""
    s = down(lambda x, k: k < .3, .80, (92, 250)); n = 8; row(s, [(384 + 206 * (i / (n - 1)) ** 1.1, 212 + 96 * (i / (n - 1)) ** 1.6, 2 if i < 5 else 3, (.10, .16, .24, .34, .46, .40, .50, .66)[i]) for i in range(n)])
    shade(s, 326, 352, 140); im, ox, oy = cobalt('point', 1); big(s, (im, ox, oy), 318, 356, 3); f32(s); shade(s, 84, 350, 66); big(s, seated('bowl'), 84, 356, 4); f32(s); s.vignette(); dark(s, 378, 424, .2); return s


FOUR = (('Small', .50, 'husk3', -10, False), ('Dented', .72, 'husk2', 12, True), ('Pretty', .72, 'husk3', -24, False), ('Big', .94, 'husk', 6, False))


def four(names=False):
    """Four to touch, each in its own quarter of the picture. names: with the buttons, to see how it fits."""
    s = soften(down(lambda x, k: k < .3, .74), 2.2); f32(s); s.glow(320, 200, 760, 260, 'ffcc88', .20); f32(s)
    for i, (name, size, mat, turn, dent) in enumerate(FOUR):
        x, y = 84 + 157 * i, 238
        def paint(c):
            husk(c, (5 * size, 1, 0), size, mat, turn, dent, tail=False)
            if name == 'Pretty':                                                                       # weed like a ribbon, a star that has stayed, and barnacles in a row
                T = rot('y', turn); g = lambda a, e, r=1.04: np.array([6 * size, 1, 0]) + T @ np.array([20 * r * np.cos(a) * np.cos(e) * (1 if np.cos(a) > 0 else .66), 2 + 21 * r * np.sin(e), 21 * r * np.sin(a) * np.cos(e)]) * size
                [c.blob(g(.35 + .30 * j, .34 + .05 * np.sin(j * 2)), 2.1, 'cream') for j in range(8)]; q = g(1.0, .92, 1.08); [c.tube([q, q + np.array([6 * np.cos(b), 6 * np.sin(b), .8])], [2, .9], 'flame') for b in np.arange(5) * 1.257 + .3]
        shade(s, x, y - 2, 74, .13); big(s, made(64, 60, paint, 0, 12, 8), x, y, 3); f32(s)
        if names: button(s, x - 74, 250, 148, 72, name)
    if names: button(s, 10, 332, 620, 72, 'Go on')
    s.vignette(); return s if names else dark(s, 378, 424, .2) or s


def button(s, x, y, w, h, t):
    rect(s, x, y, x + w, y + h, '1c1838'); [rect(s, *q, 'b8a070') for q in ((x, y, x + w, y + 2), (x, y + h - 2, x + w, y + h), (x, y, x + 2, y + h), (x + w - 2, y, x + w, y + h))]; f32(s); s.text(t, x + w // 2 - 6 * len(t), y + h // 2 - 8, 'f4ecd8', 2)


def along():
    """The row goes on until one cannot see it any more, and none of them is anybody."""
    s = down(lambda x, k: k < .2, .76, (150, 250)); n = 9; pts = [(596 - 296 * (i / (n - 1)) ** 1.25 - 0, 214 + 112 * (i / (n - 1)) ** 1.5, 2 if i < 6 else 3, (.10, .16, .24, .34, .46, .60, .56, .74, .96)[i]) for i in range(n)]; row(s, pts)
    shade(s, 116, 392, 100); big(s, seated('sit', 0, nod=-4, eyes='open', handR=(12, 11, 11), handL=(10, 11, -7)), 116, 402, 6); f32(s); s.vignette(); dark(s, 392, 436, .2); return s


def empty_bowl():
    """She had 399 of them, and she has eaten this one as well."""
    s = soften(down(lambda x, k: k < .5, .74, (300, 230)), 3); f32(s); im, ox, oy = cobalt('idle', 0); big(s, (im, ox, oy), 520, 316, 3, tint=np.array([.62, .72, .92], np.float32)); f32(s); s.a = soften(s, 1.2).a; s.glow(250, 260, 420, 320, 'ffcc80', .22); f32(s)
    big(s, seated('bowl', 0, nod=16, bowl='empty', handR=(15, 18, 9), handL=(15, 18, -5)), 190, 416, 7); f32(s); s.vignette(); dark(s, 396, 440, .2); return s


def drop(c, o, S=1.): o = np.array(o, float); c.blob(o, (2.8 * S, 3 * S, 2.6 * S), 'gaze'); c.tube([o, o + (0, 6.4 * S, 0)], [2.4 * S, .4], 'gaze', new=False); c.dot(o + (-.8, 1, 3), 1, 1, hexc('ffffff'))


def blue():
    """Her steel arm and the old leg, side by side. Both leak a little, and both in the same blue."""
    s = soften(down(lambda x, k: k < .5, .66, (320, 200)), 4.6); f32(s); s.glow(320, 200, 560, 360, 'ffcc88', .26); f32(s)
    def arm(c):
        A, B, H = np.array([-104, 30, 4.]), np.array([-52, 20, 4.]), np.array([-22, 13, 4.]); c.tube([A, B], [15, 12.4], 'arm')
        for k in (.10, .40, .70): p = A + (B - A) * k; c.tube([p, p + (B - A) * .08], [17 - 3 * k], 'arm2')
        for k in (.27, .57): [c.dot(A + (B - A) * k + (0, 9 * v, 14), 1, 1, hexc('2c3050')) for v in (-.8, 0, .8)]
        c.tube([B - (13, -3.4, 0), B - (4, -1.2, 0)], [15], 'cuff'); c.tube([B - (15.4, -4, 0), B - (13.4, -3.4, 0)], [16], 'arm2'); c.blob(B, (11, 11, 10), 'arm2'); c.tube([B, H], [8, 7], 'arm2'); c.blob(H, (13, 10.6, 9), 'arm')
        for i in range(4): y = 21 - 5.4 * i; c.tube([H + (6, y - 13, 5), H + (18, y - 14 - i, 6)], [3.4], 'arm', new=True); c.tube([H + (18, y - 14 - i, 6), H + (27, y - 18 - i, 3)], [3], 'arm', new=True); c.blob(H + (18, y - 14 - i, 6.6), 3.1, 'arm2')
        c.tube([H + (-2, 9, 5), H + (10, 15, 6), H + (17, 13, 6)], [3.6, 3.2, 2.8], 'arm'); c.tube([B + (3, -8, 8), B + (3, -15, 8)], [1.6, 1.2], 'gaze'); drop(c, B + (3, -25, 8), 1.5); c.tube([B + (-9, 3, 9), B + (0, -5, 11), B + (4, -9, 8)], [1.3], 'gaze')
    def leg(c):
        P = [np.array(q, float) for q in ((108, 52, 0), (72, 44, 0), (46, 24, 4), (30, 2, 6))]
        for a, b, r0, r1 in zip(P, P[1:], (13, 11, 8.4), (11, 8.4, 5)): c.tube([a, b], [r0, r1], 'shin', new=True); [c.tube([a + (b - a) * k + (0, -r0 * .7, 6), a + (b - a) * k + (-3, -r0 * 1.15, 7)], [.9, .4], 'black') for k in (.3, .55, .8)]
        for q, r in zip(P[1:3], (10.4, 8)): c.blob(q, (r, r, r), 'shell')
        c.tube([(P[2] + (P[3] - P[2]) * .62), P[3]], [8.4, 7], 'yarn', new=True); [c.tube([(P[2] + (P[3] - P[2]) * v), (P[2] + (P[3] - P[2]) * (v + .10))], [9], 'cream' if j else 'quilt', new=True) for j, v in enumerate((.60, .80))]; c.tube([P[3], P[3] + (-9, -4, 3)], [6.6, 5], 'yarn', new=False); c.tube([P[1] + (2, -8, 9), P[1] + (2, -15, 9)], [1.6, 1.2], 'gaze'); drop(c, P[1] + (2, -25, 9), 1.5); c.tube([P[1] + (-7, 2, 10), P[1] + (0, -3, 11), P[1] + (4, -9, 9)], [1.3], 'gaze')
    big(s, made(230, 120, lambda c: (arm(c), leg(c)), 0, 4, 42), 322, 236, 3); f32(s); s.vignette(); dark(s, 356, 400, .16); return s


def hold_on():
    """She has put the pot away. Her chain has been round that stone all the time, so nothing would have carried her off."""
    s = down(lambda x, k: k < .4, .80, (470, 220)); beached(s, 548, 262, 2); chained(s, 566, 352, 3, (420, 352)); shade(s, 246, 352, 34, .2); big(s, made(40, 34, kettle, 0, 12, 4), 246, 356, 3); f32(s)
    shade(s, 352, 380, 88); big(s, seated('sit', 0, nod=-10, eyes='open', lean=2, handL=(26, 25, 2), handR=(-13, 15, 12), elbowR=(-1, .2, .5)), 352, 388, 5, True); f32(s); shade(s, 92, 384, 88); big(s, tau('rest', 1, look='sail', nod=8, lean=10, handR=(25, 25, 9), eyes='open'), 92, 392, 5, tint=COLD); f32(s); s.vignette(); dark(s, 392, 436, .2); return s


# ---------------------------------------------------------------- the way home

home = lambda pose='rest', i=1, **kw: riva(pose, i, wet=True, **kw)


def chain_(s, pts, k=4, x=320, y=400):
    """Her chain through points of the picture."""
    c = Canvas(170, 130, 85, 12, yaw=0, pitch=0); partner.links(c, bezier([((a - x) / k, (y - b) / k, 0) for a, b in pts], 60), 4.6); big(s, (c.finish(MATS, front=1)[0], 85, 118), x, y, k); f32(s)


def folded():
    """She has laid herself down and folded her own hem, edge to edge. Only one boot has rolled out, and nobody minds."""
    s = place('shelf_top', rays=.5, show=lambda x, k: k < .5); f32(s); shade(s, 432, 330, 170, .12); im = undertow.draw(undertow.frames()['down'][2]); big(s, (im[0], undertow.OX, undertow.H - undertow.OY), 440, 338, 3); f32(s)
    shade(s, 80, 344, 50); shade(s, 180, 352, 50); big(s, tau('rest', 1, look='sail', nod=2), 80, 348, 3); big(s, riva('rest', 1, nod=6), 182, 356, 3); f32(s); s.vignette(); dark(s, 378, 424, .2); return s


def wave():
    """She waves with the chain, and Tau holds the other end of it. That is how the two are going to come back, too."""
    s = place('shelf_top', rays=.7, show=lambda x, k: k < .5); f32(s); im = undertow.draw(undertow.frames()['down'][2]); shade(s, 540, 262, 76, .12); big(s, (im[0], undertow.OX, undertow.H - undertow.OY), 544, 266, 1, tint=COLD); f32(s)
    shade(s, 104, 372, 70); shade(s, 300, 376, 70); chain_(s, [(164, 268), (190, 330), (220, 60), (262, 30), (278, 196)]); big(s, tau('rest', 1, look='sail', nod=-6, handR=(18, 28, 9)), 104, 378, 4); big(s, riva('thumb', 1, thumb=False, nod=-6, handR=(-7, 47, 13), handL=(6, 20, -8), worn=True, elbowR=(-1, .2, .6)), 300, 384, 4); f32(s); s.vignette(); dark(s, 392, 436, .2); return s


def dawn(line=lambda xx: 300 - .16 * xx, warm=.4):
    """Early in the morning. The water is so flat that one could carry a cup across it."""
    s = low.sky(2, .4); s.a = np.minimum(s.a * np.array([1.05, .98, 1.02], np.float32) + .04, 1); sea(s, 232, False); yy, xx = grid(); f = noise(480, 640, 4, 2, 6); e0 = line(xx) + 7 * np.sin(xx / 44) + 3 * np.sin(xx / 13); m = yy > e0; s.a[m] = (hx('d8b894') * (.80 + .26 * f - .12 * clip((yy - 330) / 130))[..., None])[m]; wet = m & (yy < e0 + 16); s.a[wet] *= np.array([.74, .74, .82], np.float32); s.a[np.abs(yy - e0) < 3] = hx('fffcf4'); s.a[np.abs(yy - e0 + 11) < 2] = hx('dcecec'); f32(s); return s


def towel(c, o=(0, 0, 0), mats=('cream', 'quilt'), w=9, h=24):
    """A towel, held up by its two corners."""
    o = np.array(o, float)
    for i in range(7): y = -h * i / 6; c.tube([o + (w * u, y - 1.6 * (1 - u * u) + .5 * np.sin(u * 7 + i), 1.6 * np.sin(u * 6)) for u in np.linspace(-1, 1, 13)], [h / 10], mats[i % 3 == 1], new=i == 0)
    [c.tube([o + (w * u, -h - 1, 1), o + (w * u, -h - 4, 1)], [.7], mats[1]) for u in np.linspace(-.9, .9, 7)]


def crew(s, k=2, coat=True):
    """Half of the ship has got up, and nobody asks anything."""
    big(s, captain(coat), 424, 344, k); big(s, low.person('puddle', 'idle', 0), 584, 372, k); f32(s)
    big(s, mouse('stand', 0, nod=-4, handN=(12, 20, 5)), 494, 374, k + 1)
    big(s, made(40, 44, lambda c: towel(c, (0, 22, 0), ('cream', 'quilt'), 7, 18), 0, 6, 4), 460, 382, k + 1); big(s, made(44, 44, lambda c: towel(c, (0, 22, 0), ('cream', 'yarn'), 8, 18), 0, 6, 4), 536, 390, k); f32(s)


def captain(coat=True):
    """The Old Captain, with or without his coat. Below it he wears a sailor's shirt that nobody has ever seen."""
    import oldcaptain
    keep = oldcaptain.MATS['coat']
    if not coat: oldcaptain.MATS['coat'] = MATS['cream']
    try: im = oldcaptain.draw(oldcaptain.frames()['idle'][0] | (dict(handF=(20, 34, -16)) if not coat else {}))[0]
    finally: oldcaptain.MATS['coat'] = keep
    return im, oldcaptain.OX, oldcaptain.H - oldcaptain.OY


def ashore(step=0):
    """Early morning. Two come out of the flat water, and half of the ship stands on the beach with towels. step 1: they are nearly there."""
    s = dawn(lambda xx: np.maximum(500 - .62 * xx, 266 - .02 * xx)); im = ship.finish(ship.ship(ship.ORDER, turn=0, words=False)); big(s, (im[:, ::-1], im.shape[1] - 150, 162), 452, 292, 1, tint=np.array([1., .94, .92], np.float32)); f32(s); s.glow(120, 190, 520, 260, 'ffe0a8', .34); f32(s); keep = s.a.copy()
    X = ((60, 366), (142, 372)) if not step else ((176, 354), (270, 350)); deep = 38 if not step else 7; yy, xx = grid(); before = s.a.copy(); big(s, tau('rest', 1, look='sail', nod=-4, handR=(20, 28, 9)), *X[0], 3); big(s, home('rest', 1, nod=-2), *X[1], 3); f32(s)
    for x, y in X: m = (np.abs(xx - x) < 74) & (yy > y - deep + 2 * np.sin(xx / 9)); s.a[m] = before[m] * .82 + s.a[m] * .18; q = np.hypot((xx - x) / 40, (yy - y + deep) / 7); s.a[np.abs(q - 1) < .12] = hx('fffcf4'); q = np.hypot((xx - x) / 58, (yy - y + deep) / 11); s.a[np.abs(q - 1) < .06] = hx('dcecec')
    f32(s); crew(s); s.vignette(); dark(s, 412, 456, .25); return s


def coat(c):
    """A captain's coat on somebody who is half as large as he is."""
    n = 11
    for i in range(n): a = np.pi * (i / (n - 1)) * 1.24 - .12 * np.pi; c.tube([(5.4 * np.cos(a) - 1, 32.6, 6 * np.sin(a)), (11.6 * np.cos(a) - 1, 27, 11 * np.sin(a)), (13.4 * np.cos(a) - 1, 14, 12.6 * np.sin(a)), (15.4 * np.cos(a) - 2, 1.4 + .8 * np.sin(i * 2.4), 14.4 * np.sin(a))], [2.6, 3.6, 3.8, 3.6], 'navy', new=i % 3 == 0)
    c.tube([(6.4 * np.cos(a) - 1, 33, 7 * np.sin(a)) for a in np.linspace(-.3, 3.5, 13)], [2.2], 'navy', new=True); [c.blob((4.2 + .8 * j, 27 - 6.4 * j, 13.6 + .8 * j), 1.3, 'brass') for j in range(4)]; c.tube([(1, 31, 11), (3.2, 18, 14.6), (4, 2, 17)], [.7], 'shell')
    for x in (-10, 8.4): c.hull((x, 29.6, 8.6), drum(.9, 3.8, 12), 'brass'); [c.tube([(x + 1.5 * j, 29, 11), (x + 1.7 * j, 25.4, 12)], [.8], 'brass') for j in (-1.6, 0, 1.6)]


def wrapped(k=3, **kw):
    """Her in that coat, wet hair and all. Only her head looks out."""
    im, ox, oy = home('rest', 1, **kw); F = getattr(im, 'F', 1); h, w = im.shape[0] // F, im.shape[1] // F; c = Canvas(w, h, ox, h - oy, yaw=30, pitch=8); coat(c); over = c.finish(MATS, front=1)[0]; im = im.copy(); m = over[..., 3] > 0; im[m] = over[m]; return im, ox, oy


def his_coat():
    """He gives her his coat, and he finds something very interesting to look at on the other side."""
    s = dawn(lambda xx: 262 + .02 * xx); s.a = soften(s, 1.4).a; s.glow(130, 180, 520, 300, 'ffe0a8', .34); f32(s); shade(s, 236, 356, 60, .12); shade(s, 420, 356, 84, .12); big(s, captain(False), 440, 362, 3, True); big(s, wrapped(nod=2), 236, 364, 4); f32(s); big(s, tau('rest', 1, look='sail', eyes='shut'), 84, 356, 4); f32(s); s.vignette(); dark(s, 384, 430, .22); return s


def her_name(word=''):
    """Wet hair, his coat, and her bowl upside down before her. She writes on it what is true today."""
    s = soften(room_(lamp=.5), 3.2); s.a = np.minimum(s.a * np.array([1.0, .92, .84], np.float32), 1); f32(s); s.glow(252, 150, 260, 220, 'ffd8a0', .5); f32(s); rect(s, 0, 262, 640, 480, 'b47c50'); rect(s, 0, 262, 640, 270, 'e4b07c'); rect(s, 0, 270, 640, 274, '805040'); r = np.random.default_rng(3)
    for i in range(70): x, y, l = r.integers(0, 640), r.integers(282, 480), r.integers(20, 120); rect(s, x, y, x + l, y + 2, 'a06c48' if i % 2 else 'c89060')
    f32(s); big(s, wrapped(nod=12), 118, 424, 6); f32(s); size = dict(Mine=25, Riva=26).get(word, 17); foot_up(s, 396, 236, 146, word, size, 9)
    def pen(c): c.tube([(0, 0, 0), (26, 9, 0)], [1.8], 'paint'); c.tube([(0, 0, 0), (-4, -1.5, 0)], [1.5, .3], 'bake'); c.blob((27, 9.4, 0), 1.8, 'brass')
    big(s, made(70, 26, pen, 0, 0, 8), 520 if word else 484, 214 if not word else 330, 3); f32(s); s.vignette(); dark(s, 440, 470, .4); return s


def full(c, o=(0, 0, 0)):
    """Her bowl, filled a little further than to its brim."""
    o = np.array(o, float)
    for y0, r0, r1 in ((0, 7, 10), (3, 10.4, 13.4), (6, 13.6, 15.6), (9, 15.8, 17)): c.hull(o + (0, y0 + 2.5, 0), drum(1.7, r0, 32, r1), 'china', new=y0 == 0)
    c.hull(o + (0, .6, 0), drum(1, 7, 24), 'china'); c.tube([o + (17 * np.cos(a), 13.4, 17 * np.sin(a)) for a in np.linspace(0, 6.283, 37)], [.9], 'paint'); c.blob(o + (0, 13.4, 0), (16.4, 2.6, 16.4), 'soup'); r = np.random.default_rng(4)
    [c.blob(o + (11 * np.cos(a) * q, 15.6 - 1.4 * q, 11 * np.sin(a) * q), (2, .9, 1.8), ('quilt', 'yarn', 'cream')[i % 3]) for i, (a, q) in enumerate(zip(r.uniform(0, 6.3, 9), r.uniform(.2, 1.1, 9)))]; c.tube([o + (9, 14, 15), o + (9.6, 9, 14.6), o + (8.6, 4, 12)], [1.2, 1, 1.5], 'soup')


def brim():
    """Filled up to the brim, and one drop more. The soup is no good, as always, and there is enough of it."""
    s = room_(lamp=.55); s.a = np.minimum(s.a * np.array([1.04, .98, .92], np.float32), 1); f32(s); s.glow(252, 150, 240, 220, 'ffd8a0', .5); f32(s); big(s, tau('rest', 1, nod=8, handR=(25, 34, 9)), 96, 412, 4); big(s, wrapped(nod=6), 526, 416, 4, True); f32(s); big(s, table(17, at=200, knot=8, bowls=(), pot_=False), 312, 440, 3)
    def ladle(c): c.tube([(-23, 0, 0), (-8, 11, 0), (10, 8, 0)], [1.1], 'pail'); c.blob((12, 5, 0), (5.6, 4.4, 5.4), 'pail'); c.blob((13, 8, 0), (4.6, 1.4, 4.4), 'soup'); c.tube([(17, 6, 1), (19.4, 0, 1), (19.6, -22, 1)], [2, 1.6, 1.4], 'soup')
    big(s, made(44, 44, lambda c: full(c), 0, 16, 6), 322, 366, 4); big(s, made(60, 60, ladle, 0, 10, 26), 246, 262, 4); f32(s); steam(s, (300, 236), (340, 224), (364, 240)); f32(s); s.glow(322, 290, 260, 200, 'ffd890', .25); s.vignette(); dark(s, 420, 452, .2); return s


def same_laugh():
    """She laughs, and in the window behind her somebody laughs with her. It is the same laugh in both."""
    where = eye(wrapped(eyes='open', nod=-8)[0]); look = mouth(wrapped(eyes='shut', nod=-8), 2., where); s = window(True, look, look); rect(s, 216, 414, 640, 480, 'a06c48'); rect(s, 216, 414, 640, 422, 'e4b07c'); rect(s, 216, 422, 640, 426, '805040'); f32(s); big(s, made(44, 44, lambda c: full(c), 0, 16, 6), 312, 424, 3); f32(s); steam(s, (300, 330), (322, 318)); f32(s); s.vignette(); dark(s, 434, 470, .3); return s


# ---------------------------------------------------------------- what stays

def button_shell(c, o=(0, 0, 0), S=.3, cord=0):
    """The smallest one of all. Somebody has walked out of it at the front, and it was certainly in a hurry."""
    o = np.array(o, float); husk(c, o, S, 'husk', -24)
    if cord: c.tube([o + (1, 21 * S, 0), o + (.4, 21 * S + 3, 0), o + (0, 21 * S + cord, 0)], [.6], 'cream'); c.blob(o + (.6, 21 * S + 1, 0), 1.1, 'cream')


def above_bunk():
    """It hangs above her bunk now. The bunk is made, and her slippers stand where they belong."""
    s = Stage(); yy, xx = grid(); n, f = noise(480, 640, 70, 3, 5), noise(480, 640, 5, 2, 9); s.a[:] = hx('5c6084') * (.92 + .10 * (f - .5) + .24 * (n - .5) - .16 * yy / 480)[..., None]
    for x in (70, 466): rect(s, x, 0, x + 4, 480, '34344c'); rect(s, x + 4, 0, x + 6, 480, '8c8cac')
    for x in range(90, 640, 52): [rect(s, x, y, x + 4, y + 4, 'a0a4c0') for y in (24, 300)]
    rect(s, 0, 366, 640, 480, '5c4450'); [rect(s, 0, y, 640, y + 2, '483440') for y in (366, 384, 410, 446)]; f32(s)
    def bunk(c):
        c.hull((0, 12, 0), slab(46, 3, 13), 'bake'); [c.hull((x, 15, 0), slab(2, 15, 13), 'bake') for x in (-46, 46)]; [c.tube([(-46 + 92 * (k > 0), 31, z), (-46 + 92 * (k > 0), 33, z)], [2.4], 'brass') for k in (-1, 1) for z in (-11, 11)]; c.hull((0, 17, 0), slab(44, 3, 12, 1), 'cream')
        for i in range(12): x = -16 + 5 * i; c.tube([(x, 21, -11), (x + .6, 22 + .6 * (i % 2), 0), (x, 21, 12), (x - .6, 13 + (i % 3), 15)], [2.8], ('quilt', 'yarn', 'quilt', 'cream', 'paint')[i % 5], new=i % 2 == 0)
        c.blob((-34, 23, 0), (8, 3.6, 10), 'china'); slipper(c, (-6, 0, 22), rot('y', -20)); slipper(c, (8, 0, 23), rot('y', -26))
    big(s, made(130, 60, bunk, 10, 14, 12), 300, 408, 4); q = made(44, 60, lambda c: button_shell(c, (2, 6, 0), .34, 26), 0, 8, 4); big(s, q, 262, 224, 3); rect(s, 262, 98, 270, 106, 'e4b048'); rect(s, 262, 98, 270, 100, 'fff0b0'); f32(s)
    def lamp(c): c.hull((0, 1.4, 0), drum(1.4, 6, 14), 'tin'); c.tube([(0, 2, 0), (0, 14, 0)], [1], 'tin'); c.hull((0, 18, 0), drum(5, 8, 16, 4.6), 'yarn'); c.blob((0, 12.6, 0), 2.6, 'flame')
    rect(s, 500, 250, 620, 258, 'c89058'); rect(s, 500, 256, 620, 260, '5c3c34'); big(s, made(30, 40, lamp, 0, 8, 6), 560, 252, 4); s.glow(550, 200, 460, 380, 'ffc878', .5); s.glow(262, 196, 130, 110, 'ffe8b8', .26); s.vignette(); dark(s, 420, 456, .22); return s


def bucket_on(): return bucket(True)
def ashore_near(): return ashore(1)
def her_name_riva(): return her_name('Riva')
def her_name_mine(): return her_name('Mine')
def her_name_not_yet(): return her_name('Not yet')


def logbook():
    """The page of the log book with a bowl that has got its name, or will."""
    from story_rounds import page
    return page(soften(place('shelf_top', rays=.4), 5), 'No case', 'One bowl', lambda s: (big(s, made(44, 44, lambda c: full(c), 0, 16, 6), 262, 262, 4), f32(s)), 'All up')


ALL = ('spare_bowl', 'rinse', 'dark_window', 'note', 'snore', 'bucket', 'bucket_on', 'found', 'introduce', 'four', 'along', 'empty_bowl', 'blue', 'hold_on', 'folded', 'wave', 'ashore', 'ashore_near', 'his_coat', 'her_name', 'her_name_riva', 'her_name_mine', 'her_name_not_yet', 'brim', 'same_laugh', 'logbook')
NAMES = {'shelf_' + n: n for n in ALL}                                                                          # in the game they are called after the place they belong to
ALL = tuple(NAMES)
