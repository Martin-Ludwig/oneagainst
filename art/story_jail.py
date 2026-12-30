"""The stills of the thirty-seventh act: a jail from which nobody can break out, and somebody in it who would rather not say that the door is open.

Outside everything is green and wide, inside everything is locks. The one who has been waiting longest is not the one in the cell."""
from story_ball import *
from story_bill import _I, _curve
from PIL import Image as _P
import ballchain, doorknob, jailcell, masterkey, scene_jail as SJ, tumbler, wardenwicket

story_evenfield.MATS |= {k: v for k, v in SJ.low.SEA.items() if k not in story_evenfield.MATS}
def lawn(night=False, show=NONE): return f32(place('outerdoors', rays=0 if night else .4, far='outerdoors_empty_far' if night else 'outerdoors_far', show=show))
def cell(open_=False, show=NONE): return f32(place('innercell', rays=.3, far='innercell_open_far' if open_ else 'innercell_far', show=show))
def tum(an='home', i=0, **kw): return foe(tumbler, an, i, **kw)
def smoke(s, L, seed=4, col=('8c8ca8', 'c8c8d8', 'ffffff')):
    X, Y = XY(); f = noise(480, 640, 14, 3, seed) - .5
    for x, y, r in L: d = np.hypot(X - x, Y - y) / r + .5 * f; [s.a.__setitem__((d < q) & (Y + k < y + r), hx(c)) for q, c, k in ((1, col[0], 0), (.92, col[1], 3), (.62, col[2], 8))]; f32(s)
    return s


def jail_signs_in():
    """The visitor's book. The same name stands on every line."""
    s = Stage(); s = planks(s); s.a = s.a * .66; f32(s); X, Y = XY(); n = noise(480, 640, 50, 3, 6) - .5
    for x0, x1, sh in ((92, 318, -1), (322, 548, 1)): m = (X > x0) & (X < x1) & (Y > 52 - 6 * np.sin((X - x0) / 226 * np.pi)) & (Y < 316 - 6 * np.sin((X - x0) / 226 * np.pi)); s.a[(X > x0 - 5) & (X < x1 + 5) & (Y > 48) & (Y < 322)] = hx('3c5c44'); s.a[m] = ramp(clip(.72 + .3 * n - .3 * np.exp(-np.abs(X - 320) / 26)), [(0, 'a88c74'), (.5, 'ecdcb8'), (1, 'fffdf4')])[m]; f32(s)
    for i in range(5): [write(s, 'Tumbler', x, 92 + 44 * i, 12.4, '3c4c80', 60 + i + 7 * j, k=2.2) for j, x in enumerate((124, 356))]; [rect(s, x, 100 + 44 * i, x + 176, 102 + 44 * i, 'c4b49c') for x in (116, 348)]
    f32(s); return end_page(s)




def jail_blankets():
    """A cube of doors on a meadow, and people around it who have been waiting since lunch."""
    s = lawn(); pic(s, prop(SJ.picnic), 470, 338, 3); pic(s, tau('rest', 1, nod=-4), 214, 346, 3); pic(s, riva('rest', 1), 92, 344, 3); return done(f32(s))


def jail_bets():
    """A board with bets. Most of them have been crossed out by the weather, one is from today."""
    s = lawn(); s.a = blurred(s.a, 3); f32(s); X, Y = XY(); [rect(s, x, 60, x + 12, 336, c) for x, c in ((214, '5c3c38'), (470, '5c3c38'))]; rect(s, 188, 34, 508, 262, '3c2434'); rect(s, 194, 40, 502, 256, '94643c'); rect(s, 194, 40, 502, 48, 'dca868'); rect(s, 208, 58, 488, 244, '24443c'); r = np.random.default_rng(3); pen = lambda pts, w=1.7, c='c4dcc8': [s.a.__setitem__(seg(X, Y, p, q) < w, hx(c)) for p, q in zip(pts, pts[1:])]
    for i in range(5):
        y = 82 + 34 * i; last = i == 4; c = 'fce08c' if last else '9cbcac'; pen([(226 + 9 * j, y + (4 if j % 2 else -4)) for j in range(8 + int(r.integers(4)))], 1.7, c); [pen([(400 + 9 * j, y - 8), (400 + 9 * j, y + 8)], 2, c) for j in range(1 + int(r.integers(5)) if not last else 6)]
        if not last: pen([(218, y + 2), (470, y - 3)], 1.6, '6c9484')
    f32(s); pic(s, baron('watch'), 566, 346, 3); pic(s, riva('rest', 1, nod=-6), 120, 346, 3); return done(f32(s))


def hatch(s, open_=True):
    """A door from nearby with a hatch in it."""
    X, Y = XY(); n = noise(480, 640, 60, 3, 5) - .5; s.a[:] = ramp(clip(.5 + .24 * n - Y / 1500), [(0, '3c4460'), (1, '8c98b4')])
    for x, a, b, d in ((40, '7c5498', '4c2c64', 'b08cc8'), (600, 'c88040', '8c4c20', 'f0b870')): rect(s, x - 104, -4, x + 104, 480, '2c2440'); rect(s, x - 98, -4, x + 98, 480, a); rect(s, x - 98, -4, x - 92, 480, d); rect(s, x - 70, 40, x + 70, 180, b); rect(s, x - 64, 46, x + 64, 174, a)
    rect(s, 152, -4, 488, 480, '2c2440'); rect(s, 160, -4, 480, 480, '3c8088'); rect(s, 160, -4, 170, 480, '8cc8bc'); [rect(s, x, y, x + 8, y + 8, 'e0b04c') for x in (184, 448) for y in (18, 250)]; rect(s, 212, 76, 428, 222, '1c4c58'); rect(s, 218, 82, 422, 216, '141830'); rect(s, 206, 214, 434, 232, '5c3414'); rect(s, 208, 216, 432, 228, 'e0ac40'); rect(s, 208, 216, 432, 220, 'fce498'); return f32(s)


def jail_two_feelers():
    """A hatch opens, and two feelers look out."""
    s = hatch(Stage()); X, Y = XY(); s.glow(320, 160, 100, 70, '5c74a4', .5); f32(s); keep = s.a.copy()
    for x, d in ((292, -1), (346, 1)):
        P = _curve([(x, 218), (x + 6 * d, 170), (x + 26 * d, 124), (x + 62 * d, 98)])
        for w, c in ((8, '14142c'), (5.4, '3c4474'), (2, '6470a0')): [s.a.__setitem__(seg(X, Y, p, q) < w, hx(c)) for p, q in zip(P, P[1:])]
        e = P[-1]; [[s.a.__setitem__(seg(X, Y, e, (e[0] + 26 * d, e[1] + q)) < w, hx(c)) for q in (-14, 0, 14)] for w, c in ((5.4, '6c4010'), (3.4, 'f0c040'))]
    m = (Y > 215); s.a[m] = keep[m]; [s.a.__setitem__(np.hypot((X - x), (Y - 196) / 1.3) < 9, hx('fcf8f0')) for x in (300, 340)]; [s.a.__setitem__(np.hypot((X - x), (Y - 196) / 1.3) < 5, hx('14142c')) for x in (298, 338)]; return done(f32(s))


def jail_that_doors_open():
    """Behind her a door stands open, and one sees the meadow."""
    s = cell(True); s.glow(330, 190, 120, 160, 'f0fce0', .3); f32(s); pic(s, tum('home_talk', 1), 474, 344, 2); pic(s, tau('rest', 1), 216, 344, 3); pic(s, riva('rest', 1), 92, 342, 3); return done(f32(s))


def jail_with_a_bang():
    """Through the door one sees all those who have brought blankets."""
    s = Stage(); X, Y = XY(); L = np.asarray(lawn().a)[:, :, :3]; s.a[:] = hx('283450'); n = noise(480, 640, 50, 3, 7) - .5; s.a[:] = ramp(clip(.4 + .3 * n), [(0, '1c2844'), (1, '54688c')]); m = (X > 176) & (X < 640) & (Y > 26) & (Y < 480); s.a[(X > 160) & (Y > 10)] = hx('b07c28'); s.a[(X > 160) & (X < 166) & (Y > 10)] = hx('fce498'); s.a[m] = (np.roll(L, 240, 1) * 1.04)[m]; f32(s); pic(s, prop(SJ.picnic), 520, 330, 3); pic(s, prop(SJ.picnic), 398, 268, 2, True); s.glow(420, 120, 300, 180, 'fcfce0', .24); f32(s); pic(s, riva('rest', 1), 316, 350, 5, True); pic(s, tum('home', 0), 80, 350, 3, True); return done(f32(s))


def top_hat(s, x, y, a, col, k=1.):
    X, Y = XY(); a = np.radians(a); U, V = ((X - x) * np.cos(a) + (Y - y) * np.sin(a)) / k, (-(X - x) * np.sin(a) + (Y - y) * np.cos(a)) / k; A = (np.abs(U) < 11) & (V > -20) & (V < 0) | (np.abs(U) < 19) & (V >= -1) & (V < 5); B = (np.abs(U) < 13.4) & (V > -22.4) & (V < 0) | (np.abs(U) < 21.4) & (V >= -3.4) & (V < 7.4); s.a[B] = hx('241c38'); s.a[A] = hx(col[1]); s.a[A & (U < -5)] = hx(col[2]); s.a[(np.abs(U) < 11) & (V > -6) & (V < -2)] = hx(col[0]); return f32(s)


HATS = (('24304c', '4c7ca4', '94c4e0'), ('4c2c64', '8c60a8', 'c8a4dc'), ('5c3414', 'c88040', 'f4c080'), ('24543c', '5c9c5c', 'b0d890'), ('3c3450', '7c6c94', 'c4b4d4'))
def jail_hats_in_the_air():
    """The door has flown open, she stands in the smoke, and over all the blankets hats go up."""
    s = lawn(); X, Y = XY(); s.glow(456, 210, 200, 190, 'fff4c0', .6); f32(s)
    for q in np.arange(0, 6.2, .42): s.a[seg(X, Y, (456 + 118 * np.cos(q), 190 + 100 * np.sin(q)), (456 + 168 * np.cos(q), 190 + 142 * np.sin(q))) < 3] = hx('fffce0')
    smoke(s, ((370, 322, 44), (540, 320, 48), (600, 338, 36), (330, 340, 30))); pic(s, tum('bang', 0), 462, 336, 2); smoke(s, ((420, 350, 28), (498, 352, 32)), 6)
    for i, (x, y, a, k) in enumerate(((50, 92, -24, 1.5), (128, 54, 16, 1.7), (206, 116, -10, 1.5), (268, 44, 28, 1.3), (92, 168, 32, 1.3), (186, 190, -30, 1.2), (28, 210, 12, 1.1))): top_hat(s, x, y, a, HATS[i % 5], k)
    pic(s, riva('rest', 1, nod=-6), 268, 346, 2); pic(s, tau('rest', 1, nod=-8), 204, 346, 2); return done(f32(s))


def jail_your_fee():
    """He counts coins out for her, and she pushes them back."""
    s = lawn(); s.a = blurred(s.a, 2); f32(s); pic(s, baron('reach'), 214, 346, 4, True); pic(s, tum('home_talk', 0), 520, 346, 3); X, Y = XY()
    for i, (x, y) in enumerate(((362, 330), (382, 334), (372, 322), (400, 330), (386, 320))): [s.a.__setitem__(np.hypot((X - x) / r, (Y - y + d) / (r * .6)) < 1, hx(c)) for r, d, c in ((13, 0, '5c3414'), (11, 1, 'c88c2c'), (10, 3, 'f0c050'), (5, 3, 'fce498'))]
    return done(f32(s))


def jail_until_lunch():
    """She packs her tools. On every one of them stands a small T."""
    s = lawn(); s.a = blurred(s.a, 5); f32(s); X, Y = XY(); m = Y > 262; n = noise(480, 640, 50, 2, 5) - .5; s.a[m] = ramp(clip(.74 + .3 * n), [(0, 'dcc4a4'), (1, 'fffaf0')])[m]; [s.a.__setitem__(m & (np.abs((X - 320) / (.4 + (Y - 262) / 200) - q) < 24), hx('e4a050')) for q in (-420, -140, 140, 420)]; f32(s); pic(s, tum('home', 0), 130, 334, 3, True)
    def key(c): c.tube([(-26, 0, 0), (16, 0, 0)], [2.6], 'goldn'); c.tube([(26 + 11 * np.cos(a), 11 * np.sin(a), 0) for a in np.linspace(0, 6.283, 20)], [2.8], 'goldn'); [c.hull((x, -5, 0), slab(2, h, 1.4, .3), 'goldn') for x, h in ((-23, 6), (-16, 4.4), (-10, 6))]; c.tube([(21, 4, 2), (31, 4, 2)], [1.3], 'inkn'); c.tube([(26, 4, 2), (26, -6, 2)], [1.3], 'inkn')
    def wrench(c): c.tube([(-22, 0, 0), (18, 0, 0)], [3], 'silvern'); [c.tube([(18, 0, 0), (25, d, 0), (31, d * .5, 0)], [3, 2], 'silvern') for d in (-7, 7)]; c.tube([(-18, 1.6, 3), (-10, 1.6, 3)], [.9], 'inkn'); c.tube([(-14, 1.6, 3), (-14, -2.4, 3)], [.9], 'inkn')
    pic(s, tau('rest', 1, nod=-6), 566, 340, 3, True); pic(s, made(88, 44, key, 0, 0, 22), 376, 208 + 60, 4); pic(s, made(80, 34, wrench, 0, 0, 17), 330, 326, 2); pic(s, made(80, 34, wrench, 0, 0, 17), 520, 330, 2, True); return done(f32(s))


def jail_receipt():
    """On the back of the receipt."""
    s = Stage(); s = planks(s); s.a = s.a * .62; f32(s); slip(s, 3, True); X, Y = XY()
    for i, (l, x, y) in enumerate((('One locksmith.', 148, 126), ('Broke out', 146, 166), ('by herself,', 150, 204), ('we all saw it.', 148, 244))): write(s, l, x, y, 11.6, '3c4c80', 71 + i, k=2.2)
    pen = lambda pts, w=1.6, c='3c4c80': [s.a.__setitem__(seg(X, Y, p, r) < w, hx(c)) for p, r in zip(pts, pts[1:])]; pen([(414, 226), (414, 150), (452, 150), (452, 226), (414, 226)]); pen([(452, 150), (482, 140), (482, 234), (452, 226)]); pen(ring_(476, 188, 2.6, 2.6)); [pen([p, q]) for p, q in (((404, 142), (396, 134)), ((432, 140), (432, 128)), ((462, 136), (470, 124)))]; f32(s); return end_page(s)


# ---------------------------------------------------------------- after the end

def jail_new_job():
    """Night, and the meadow is empty. A claw with eleven rings lays a slip before the old gate."""
    s = lawn(True); X, Y = XY(); pic(s, foe(wardenwicket, 'stands', 0), 372, 342, 2, tint=np.array([.86, .88, 1.05], np.float32)); im, ox, oy = claw_im(); im = np.rot90(im, 1); h, w = im.shape[:2]; pic(s, (im, w, h // 2), 178, 246, 3, tint=np.array([.9, .9, 1.05], np.float32)); a = np.radians(-10); x, y = 206, 322; U, V = (X - x) * np.cos(a) + (Y - y) * np.sin(a), -(X - x) * np.sin(a) + (Y - y) * np.cos(a); m = (np.abs(U) < 34) & (np.abs(V) < 13); s.a[(np.abs(U) < 36) & (np.abs(V) < 15)] = hx('241c38'); s.a[m] = hx('ece8f4'); [s.a.__setitem__(m & (np.abs(V - q) < 1.2) & (np.abs(U + 3) < 24 - abs(q)), hx('5c5488')) for q in (-6, 0, 6)]; return done(f32(s))


SCENES = dict(jail_blankets='auf-den-decken', jail_bets='die-wetten', jail_two_feelers='zwei-fuehler', jail_signs_in='sie-traegt-sich-ein', jail_that_doors_open='die-tuer-ist-offen', jail_with_a_bang='mit-einem-knall', jail_hats_in_the_air='huete-in-der-luft', jail_your_fee='dein-lohn', jail_until_lunch='bis-zum-mittagessen', jail_receipt='die-quittung', jail_new_job='eine-neue-stelle')
NAMES = {n: n for n in SCENES}
