"""The stills of the forty-first act: an auction at which nobody can pay, and that is why it goes well.

Who has sewn the button on is not said anywhere, neither by her nor in a comment here. She smiles in no picture."""
from story_cabinet import *
from story_bill import _I, _curve, tie_small
from story_chair import part, paste
from story_inside import table_edge
from galley import kitchen
import abacus, exactchange, gift, keepsake, latefee, penny, scene_sale as SS, unclecarat, wim

story_evenfield.MATS |= {k: v for k, v in SS.low.SEA.items() if k not in story_evenfield.MATS}
GM, CARAT = grandma.boss(), unclecarat.real()
def gm(an='idle', i=0, **kw): p = GM[an][i] | kw; return grandma.draw(p)[0], grandma.OX, grandma.H - grandma.OY
def pen(an='idle', i=0, **kw): return foe(penny, an, i, **kw)
def bar_(what='watch', **kw): im = magpie.draw(BST[what] | dict(held='none') | kw)[0]; return im, magpie.OX, magpie.H - magpie.OY
def dim(s, k=.6, c=(1., 1., 1.12)): s.a = s.a * k * np.array(c, np.float32); return f32(s)
def soft(s, b=4): s.a = blurred(s.a, b); return f32(s)
def ell_(s, x, y, a, b, c): X, Y = XY(); s.a[np.hypot((X - x) / a, (Y - y) / b) < 1] = hx(c)


def sign_(s, x, y, text='', k=1.4, a=0.):
    """The sign round his neck, on its cord."""
    X, Y = XY(); [s.a.__setitem__(seg(X, Y, (x + d * k, y - 12 * k), (x + d * 1.9 * k, y - 46 * k)) < 1.6, hx('5c3c28')) for d in (-10, 10)]; f32(s)
    if text: return price(s, x, y, text, k, a)
    return tag(s, x, y, k * .9, lines=1, a=a)


def plate(s, x, y, k=1.): ell_(s, x, y + 2 * k, 27 * k, 9 * k, '5c3c48'); ell_(s, x, y, 25 * k, 8 * k, 'fcf4e4'); ell_(s, x, y, 17 * k, 5 * k, 'd8d4e0'); ell_(s, x, y + .8 * k, 15 * k, 4 * k, 'f8f4f8'); return f32(s)


def crew(s, y=250, skip=(), k=1):
    """Behind the table, as they always sit."""
    G = gang(True)
    for i, x, fl in ((0, 44, True), (3, 104, True), (7, 160, True), (2, 222, True), (1, 290, True), (6, 356, False), (8, 414, False), (5, 476, False), (4, 548, False)):
        if i not in skip: pic(s, G[i][0], x, y + (i % 2) * 4, k, fl)
    pic(s, foe(puddle), 602, y + 6, 1); return s


def galley_(lamp=.4, b=0): s = f32(kitchen(None, lamp)); return soft(s, b) if b else s


# ---------------------------------------------------------------- without him

def sale_fifteen_plates():
    """Fifteen plates, and nobody eats."""
    s = galley_(.24, 3); dim(s, .8); crew(s, 262); pic(s, emil_('stand', 1), 330, 276, 2); table_edge(s, 266); [plate(s, 52 + 76 * i, 284, 1.) for i in range(8)]; [plate(s, 90 + 76 * i, 312, 1.1) for i in range(7)]; dim(s, .94); return done(f32(s))


def sale_paid_for_now():
    """Fourteen parcels below the table, and a slip of paper below a plate."""
    s = Stage(); X, Y = XY(); n = noise(480, 640, 60, 3, 5) - .5; s.a[:] = ramp(clip(.5 + .3 * n - np.abs(X - 320) / 900), [(0, '241c34'), (1, '5c4460')]); f32(s); rect(s, 0, 336, 640, 480, '2c1c30'); r = np.random.default_rng(4); C_ = ('teal', 'plum', 'cream', 'navy', 'leaf'); s.glow(320, 250, 320, 160, 'ffd898', .28); f32(s)
    for i, (x, w, h) in enumerate(((52, 62, 50), (128, 54, 70), (204, 66, 44), (286, 58, 62), (366, 64, 50), (444, 52, 72), (518, 62, 46), (590, 50, 58))): parcel(s, x, 342, w, h, C_[i % 5], i, tag_=False)
    for i, (x, y, w, h) in enumerate(((92, 278, 50, 38), (170, 270, 48, 40), (246, 284, 46, 34), (330, 282, 52, 38), (406, 280, 44, 36), (560, 286, 52, 36))): parcel(s, x, y, w, h, C_[(i + 2) % 5], i, tag_=False)
    rect(s, 0, 118, 640, 150, '5c3430'); rect(s, 0, 118, 640, 142, 'b0744c'); rect(s, 0, 118, 640, 123, 'f4cc94'); [rect(s, x, 150, x + 22, 346, '4c2c30') for x in (6, 612)]; plate(s, 320, 104, 3.); m = (np.abs(X - 392 - (Y - 110) * .5) < 56) & (np.abs(Y - 122) < 17); s.a[m] = hx('fffaec'); [s.a.__setitem__(m & (np.abs(Y - y) < 1.2) & (np.abs(X - 390 - (Y - 110) * .5) < q), hx('5c6ca0')) for y, q in ((114, 40), (122, 44), (130, 26))]; return done(f32(s))


def small_bell(s, x, y, k=1.):
    X, Y = XY()
    for g, c in ((2.4, '4c2810'), (0, 'dca038')): s.a[(np.abs(X - x) < (9 + np.maximum(Y - y + 14 * k, 0) * .32) * 1. * k ** .6 + g) & (Y > y - 16 * k - g) & (Y < y + 10 * k + g)] = hx(c); s.a[np.hypot(X - x, Y - y - 13 * k) < 4 * k + g] = hx(c); s.a[np.hypot(X - x, Y - y + 21 * k) < 4 * k + g] = hx(c)
    s.a[(np.abs(X - x + 4 * k) < 2 * k) & (np.abs(Y - y + 2 * k) < 10 * k)] = hx('fff0b0'); return f32(s)


def sale_tiny_bell():
    """She lost hers years ago and mentioned it once."""
    s = galley_(.34, 5); dim(s, .84); pic(s, foe(fenna, 'glad' if 'glad' in fenna.frames() else 'idle', 0), 262, 372, 4); s.glow(438, 190, 120, 120, 'fff0b8', .4); f32(s); small_bell(s, 438, 196, 1.9); [s.a.__setitem__((np.abs(np.hypot(XY()[0] - 438, XY()[1] - 196) - r) < 1.6) & (np.abs(XY()[1] - 190) < 26), hx('fff0b0')) for r in (56, 74)]; parcel(s, 520, 344, 92, 58, 'teal', 1, tag_=False); return done(f32(s))


def sale_no_number():
    """His present: a price tag, and nothing on it."""
    s = galley_(.34, 5); dim(s, .84); pic(s, tau('rest', 1, nod=8), 176, 374, 5); pic(s, riva('rest', 1), 540, 374, 4, True); s.glow(350, 214, 130, 110, 'fff4c8', .36); f32(s); X, Y = XY(); a = np.radians(-8); U, V = (X - 356) * np.cos(a) + (Y - 214) * np.sin(a), -(X - 356) * np.sin(a) + (Y - 214) * np.cos(a); m = lambda g: (np.abs(U) < 62 + g) & (np.abs(V) < 34 + g) & (np.abs(V) < (U + 88 + g) * .9); s.a[m(3)] = hx('4c3040'); s.a[m(0)] = hx('fff8e4'); s.a[m(0) & (V > 28)] = hx('dcc49c'); s.a[np.hypot(U + 44, V) < 7] = hx('4c3040'); s.a[(np.abs(np.hypot(U + 60, V + 14) - 16) < 1.8) & (U < -46)] = hx('c08c44'); return done(f32(s))


def big_hook(s, x, y, k=2.):
    X, Y = XY()
    for g, c in ((2.4, '4c2810'), (0, 'dca038')): s.a[(np.abs(X - x) < 25 * k + g) & (np.abs(Y - y + 6 * k) < 7 * k + g)] = hx(c); [s.a.__setitem__(seg(X, Y, (x + a * k, y + b * k), (x + c_ * k, y + d * k)) < 4 * k + g, hx(c)) for a, b, c_, d in ((0, 0, 0, 24), (0, 24, 13, 28), (13, 28, 17, 18))]; s.a[np.hypot(X - x - 17 * k, Y - y - 16 * k) < 5.4 * k + g] = hx(c)
    [s.a.__setitem__(np.hypot(X - x - d * k, Y - y + 6 * k) < 2.4 * k, hx('7c4c14')) for d in (-17, 17)]; s.a[seg(X, Y, (x - 1.6 * k, y + 2 * k), (x - 1.6 * k, y + 22 * k)) < .9 * k] = hx('fff0b0'); s.a[(np.abs(X - x) < 23 * k) & (np.abs(Y - y + 11.4 * k) < .9 * k)] = hx('fff0b0'); return f32(s)


def sale_a_hook():
    """Hers is a hook. She has always kept the cape on."""
    s = galley_(.34, 5); dim(s, .84); pic(s, riva('rest', 1, nod=8), 190, 374, 5); pic(s, tau('rest', 1), 560, 374, 4, True); s.glow(372, 210, 120, 110, 'fff4c8', .36); f32(s); big_hook(s, 368, 204, 1.7); return done(f32(s))


def sale_poster():
    """A poster on the hatch. It has been put up very straight."""
    s = Stage(); X, Y = XY(); n = noise(480, 640, 90, 3, 5) - .5; s.a[:] = ramp(clip(.6 + .3 * n - Y / 900), [(0, '3c4c6c'), (1, '7c90ac')]); [s.a.__setitem__(np.abs(X - x) < 1.6, hx('34445c')) for x in (70, 570)]; [s.a.__setitem__(np.hypot(X - x, Y - y) < 4, hx('b0c0d4')) for x in (50, 90, 550, 590) for y in range(24, 340, 44)]; rect(s, 124, 18, 516, 330, '2c2438'); rect(s, 128, 22, 512, 326, 'f8ecd0'); rect(s, 138, 32, 502, 316, 'c08c44'); rect(s, 142, 36, 498, 312, 'fff8e4'); f32(s)
    write(s, 'Everything', 184, 96, 20, '4c3060', 411, k=3.4); write(s, 'must go', 218, 146, 20, '4c3060', 412, k=3.4); pic(s, bar_('watch', beak=0., nod=6, tags=2), 326, 306, 1, tint=np.array([1., 1., 1.], np.float32)); im, ox, oy = bar_('watch', beak=0., nod=6, tags=2); sign_(s, 320, 270, '', .5); return done(f32(s))


# ---------------------------------------------------------------- up the receipt

def street(kind='', b=0): s = there('longreceipt', kind); return soft(s, b) if b else s
def count_(b=0): s = there('counting'); return soft(s, b) if b else s
def roof(kind='', b=0): s = there('notforsale', kind); return soft(s, b) if b else s


def sale_one_nightmare():
    """The street is a bill. She has written down every single night."""
    s = street(); X, Y = XY(); q = (Y > 330); s.a[q] = ramp(clip((Y - 330) / 110), [(0, 'fcf0d0'), (1, 'a88c68')])[q]; [s.a.__setitem__((np.abs(Y - y) < 2) & (np.abs(X - 330) < w) & (np.sin(X * .4 + y) > -.7), hx('8488a8')) for y, w in ((344, 230), (358, 260), (374, 290))]; f32(s); pic(s, tau('rest', 1, nod=12), 236, 350, 3); pic(s, riva('rest', 1, nod=12), 396, 350, 3, True); return done(f32(s))


def sale_empty_line():
    """One line is empty. She has never left a line empty."""
    s = paper_(Stage()); X, Y = XY(); s.a = s.a * np.array([1., .97, .90], np.float32); r = np.random.default_rng(5)
    for y in (58, 104, 150, 242, 288): u = r.uniform(300, 390); s.a[(np.abs(Y - y - 2.4 * np.sin(X * .55)) < 2.2) & (X > 96) & (X < u) & (np.sin(X * .11 + y) > -.86)] = hx('4c5c94'); [s.a.__setitem__(np.abs(np.hypot((X - 500 - 22 * i) / 1., Y - y) - 7) < 1.8, hx('b0783c')) for i in range(2)]
    s.a[(np.abs(Y - 206) < 1) & (X > 96) & (X < 540)] = hx('d8c49c'); f32(s); s.glow(320, 196, 300, 60, 'fff8d8', .34); f32(s)
    for g, c in ((2.4, '2c1c30'), (0, 'fcd8b8')): s.a[seg(X, Y, (560, 352), (470, 250)) < 17 + g] = hx(c); s.a[seg(X, Y, (470, 250), (446, 214)) < 9 + g] = hx(c)
    s.a[seg(X, Y, (640, 400), (548, 336)) < 26] = hx('6c7ca0'); s.a[seg(X, Y, (640, 392), (548, 328)) < 12] = hx('acbcd4'); return end_page(f32(s))


def ladder_small(s, x, y1, y0=80): return ladder2(s, x - 14, y1, x + 14, y0, 44)


def sale_paid_by_the_letter():
    """Somebody very small paints a very long word, and she is cold."""
    s = count_(3); X, Y = XY(); rect(s, 306, 28, 632, 116, '3c2030'); rect(s, 310, 32, 628, 112, 'fff4d8'); rect(s, 310, 104, 628, 112, 'dcc49c'); f32(s); write(s, 'Everyth', 424, 86, 17, '3c6ca0', 421, k=3.4); ladder2(s, 438, 350, 404, 130, 56); pic(s, pen('paints', 0), 420, 200, 2); pic(s, riva('rest', 1, nod=-14), 226, 350, 4); pic(s, tau('rest', 1, nod=-14), 82, 350, 4); return done(f32(s))


def book_(s, x, y, w=120, h=84, open_=False, a=0.):
    """The great book. open_: at the page with the empty line."""
    X, Y = XY(); a = np.radians(a); U, V = (X - x) * np.cos(a) + (Y - y) * np.sin(a), -(X - x) * np.sin(a) + (Y - y) * np.cos(a); m = lambda g, p=0.: (np.abs(U) < w + g) & (np.abs(V) < h + g); s.a[m(6)] = hx('2c1c30'); s.a[m(3)] = hx('2c7078'); s.a[m(-1)] = hx('5ca4a0')
    if not open_: s.a[m(-7)] = hx('2c7078'); [s.a.__setitem__(m(0) & (np.abs(np.abs(U) - w + 8) < 6) & (np.abs(np.abs(V) - h + 8) < 6), hx('dca038'))]; s.a[(U > w - 5) & m(0)] = hx('fcf0d0'); return f32(s)
    q = (np.abs(U) < w - 5) & (np.abs(V) < h - 6); s.a[q] = hx('fcf4dc'); s.a[q & (np.abs(U) < 9)] = hx('d8c49c'); s.a[q & (np.abs(U) < 1.6)] = hx('8c7458'); n = int((h - 18) // 7)
    for i in range(-n // 2, n // 2 + 1):
        for sx in (-1, 1):
            if sx > 0 and i == 0: continue
            s.a[q & (np.abs(V - i * 14 - 1.4 * np.sin(U * .7)) < 1.7) & (sx * U > 16) & (sx * U < w * (.62 + .2 * np.sin(i * 2.2 + sx)))] = hx('5c6ca0')
    s.a[q & (np.abs(U - w * .5 - .1 * V) < 1.) & (np.abs(V) < 1)] = hx('f0c040'); return f32(s)


def sale_under_her_arm():
    """She takes the book along. Both of them know it now."""
    s = count_(5); dim(s, .84); pic(s, tau('rest', 1), 186, 360, 5); pic(s, riva('rest', 1), 452, 360, 5, True); book_(s, 474, 268, 44, 56, a=8); X, Y = XY()
    for g, c in ((2.4, '241c34'), (0, 'b4c0d0')): s.a[seg(X, Y, (436, 238), (448, 276)) < 13 + g] = hx(c); s.a[seg(X, Y, (448, 276), (494, 286)) < 11 + g] = hx(c)
    s.a[seg(X, Y, (440, 238), (450, 268)) < 4] = hx('ecf4fc'); s.a[seg(X, Y, (456, 274), (488, 281)) < 3] = hx('ecf4fc'); s.a[np.hypot(X - 500, Y - 287) < 11] = hx('2c9c94'); return done(f32(s))


# ---------------------------------------------------------------- the auction

def desk_(s, x, y=346, w=92, h=96):
    rect(s, x - w // 2 - 2, y - h - 2, x + w // 2 + 2, y + 2, '3c2030'); rect(s, x - w // 2, y - h, x + w // 2, y, '805048'); rect(s, x - w // 2, y - h, x - w // 2 + 5, y, 'b87c5c'); rect(s, x - w // 2 + 14, y - h + 26, x + w // 2 - 14, y - 12, '643c3c'); rect(s, x - w // 2 - 12, y - h - 12, x + w // 2 + 12, y - h + 2, '3c2030'); rect(s, x - w // 2 - 10, y - h - 10, x + w // 2 + 10, y - h, 'c08860'); rect(s, x - w // 2 - 10, y - h - 10, x + w // 2 + 10, y - h - 7, 'f4cc9c'); ell_(s, x, y - h // 2 + 6, 15, 15, 'dca038'); ell_(s, x, y - h // 2 + 6, 10, 10, 'fce494'); return f32(s)


def table_(s, x, y=346, w=150, h=50): rect(s, x - w // 2 - 2, y - h - 2, x + w // 2 + 2, y - h + 12, '3c2030'); rect(s, x - w // 2, y - h, x + w // 2, y - h + 10, 'c08860'); rect(s, x - w // 2, y - h, x + w // 2, y - h + 3, 'f4cc9c'); [rect(s, x + d, y - h + 12, x + d + 10, y, '6c4438') for d in (-w // 2 + 8, w // 2 - 18)]; return f32(s)


def gavel_(s, x, y, a=0., k=1.):
    X, Y = XY(); t = np.radians(a); U, V = ((X - x) * np.cos(t) + (Y - y) * np.sin(t)) / k, (-(X - x) * np.sin(t) + (Y - y) * np.cos(t)) / k
    for g, c, d in ((2.4 / k, '2c1820', 'x'), (0, 'a06c40', 'c89464')): s.a[(np.abs(V) < 3.4 + g) & (U > 0) & (U < 62 + g)] = hx(c); s.a[(np.abs(U) < 13 + g) & (np.abs(V) < 25 + g)] = hx(c)
    s.a[(np.abs(U + 5) < 4) & (np.abs(V) < 25)] = hx('dca878'); [s.a.__setitem__((np.abs(U) < 14) & (np.abs(np.abs(V) - 19) < 2.6), hx('ecb848'))]; return f32(s)


def sale_lot_one():
    """Lot one. He has hardly been used."""
    s = roof('empty', 2); table_(s, 240); pic(s, bar_('watch', beak=0., nod=8, look=(0, 1)), 252, 298, 2); sign_(s, 236, 246, '', 1.); desk_(s, 488); pic(s, gm('idle', 0), 502, 262, 2); rect(s, 430, 240, 546, 250, 'c08860'); rect(s, 430, 240, 546, 243, 'f4cc9c'); desk_(s, 488); return done(f32(s))


def sale_brought_your_plate():
    """He sees them among the others."""
    s = roof('', 3); table_(s, 496); pic(s, bar_('watch', eyes='wide'), 506, 298, 3); sign_(s, 480, 220, '', 1.3); pic(s, emil_('stand', 1), 296, 348, 3); ell_(s, 330, 286, 27, 27, '4c3c58'); ell_(s, 330, 286, 24, 24, 'fcf4e4'); ell_(s, 330, 286, 15, 15, 'd4d4e4'); ell_(s, 331, 287, 13, 13, 'f8f4f8'); f32(s); pic(s, tau('rest', 1), 184, 346, 3); pic(s, riva('rest', 1), 76, 344, 3); return done(f32(s))


def sale_id_like_to_bid():
    """The hammer lies ready. He would like to bid."""
    s = roof('', 5); dim(s, .88); pic(s, tau('fist', 1), 158, 372, 5)
    f32(s); rect(s, 356, 284, 640, 300, '3c2030'); rect(s, 358, 286, 640, 340, '805048'); rect(s, 350, 274, 640, 288, 'c08860'); rect(s, 350, 274, 640, 279, 'f4cc9c'); ell_(s, 496, 272, 52, 9, '3c2030'); ell_(s, 496, 269, 50, 8, 'a06c40'); f32(s); gavel_(s, 482, 228, 8, 1.5); return done(f32(s))


def miller_(s): import ambush; pic(s, (ambush.folk('flour', 'wall', 'flour', None, 'flour', t=0), 38, 78), 476, 348, 2)
def wim_(an='idle', i=0): return foe(wim, an, i)


def sale_everybody_bids():
    """All of them have stood up, and each has something."""
    s = roof('empty', 2); G = gang(True); [pic(s, G[i][0], x, 268 + (j % 2) * 6, 1, True) for j, (i, x) in enumerate(((0, 60), (1, 134), (3, 210), (2, 286), (4, 362), (5, 440), (6, 510), (8, 584)))]; pic(s, foe(puddle), 610, 344, 1); pic(s, wim_(), 200, 348, 2); X, Y = XY(); f32(s); miller_(s); ch = emil_('stand', 1); pic(s, ch, 336, 348, 2)
    x, y = 336, 226; [rect(s, x + a, y + b, x + c, y + d, col) for a, b, c, d, col in ((-23, -35, 23, 3, '3c2030'), (-20, -32, 20, 0, 'a06c4c'), (-20, -32, 20, -28, 'e4b484'), (-11, -22, 11, -8, '6c4038'), (-23, 1, 23, 12, '3c2030'), (-20, 3, 20, 10, 'c08860'), (-19, 12, -13, 32, '6c4038'), (13, 12, 19, 32, '6c4038'))]; f32(s); s.a = s.a.astype(np.float32); return done(f32(s))


def sale_lunch_and_furniture():
    """She looks at the bench. To her that is lunch and some furniture."""
    s = roof('', 2); desk_(s, 200, 350, 130, 110); pic(s, gm('idle', 0, tool=''), 226, 292, 3, True); desk_(s, 200, 350, 130, 110); gavel_(s, 172, 214, 10, .9); pic(s, tare('idle', 0, big=.78, scale=0), 480, 350, 2); return done(f32(s))


def gold_pile(s, x, y, n=26, w=44, seed=3):
    r = np.random.default_rng(seed)
    for i in range(n): t = i / n; a = x + r.normal(0, 1) * w * .42 * (1 - t * .7); b = y - 34 * t; ell_(s, a, b, 13, 7, '5c3414'); ell_(s, a, b - 1.4, 11, 5.6, 'c8903c'); ell_(s, a - 1, b - 2.4, 9, 3.6, 'fcd870')
    return f32(s)


def tips(kind):
    """On one side half a sandwich and something from a heap, on the other side the gold."""
    s = roof('', 5); dim(s, .88); s.glow(320, 170, 330, 190, 'fff0c8', .3); f32(s); X, Y = XY(); A, B = (152, 116), (488, 58); L = lambda p, q, w, c='dca038', d='fce494': [s.a.__setitem__(seg(X, Y, p, q) < g, hx(e)) for g, e in ((w + 2.4, '4c2810'), (w, c))] + [s.a.__setitem__(seg(X, Y, (p[0] - w * .4, p[1] - w * .4), (q[0] - w * .4, q[1] - w * .4)) < w * .3, hx(d))]
    L((320, 90), (320, 330), 8); ell_(s, 320, 336, 74, 13, '4c2810'); ell_(s, 320, 333, 71, 11, 'dca038'); L(A, B, 6); ell_(s, 320, 87, 15, 15, '4c2810'); ell_(s, 320, 87, 12, 12, 'fcd870')
    for (x, y), d in ((A, 176), (B, 116)): [L((x, y), (x + o, y + d), 1.6) for o in (-74, 74)]; ell_(s, x, y + d + 6, 90, 17, '4c2810'); ell_(s, x, y + d + 4, 87, 14, 'dca038'); ell_(s, x, y + d, 82, 10, 'fce494')
    f32(s); gold_pile(s, B[0], B[1] + 114, 34, 60); paste(s, part('tinSandwich'), A[0] - 80, A[1] + 176 - part('tinSandwich').shape[0] * 3 + 4, 3); f32(s); fn, h = dict(mitten=(keepsake.mitten, 58), spoon=(keepsake.spoon, 70), bell=(keepsake.bell, 44))[kind]; pic(s, made(56, h, fn, 0, 10), A[0] + 42, A[1] + 178, 2); return done(f32(s))
def sale_the_scale_tips(): return tips('mitten')
def sale_the_scale_tips_2(): return tips('spoon')
def sale_the_scale_tips_3(): return tips('bell')


def sale_thats_my_zero():
    """He has carried it in his breast pocket since the ball."""
    s = roof('', 5); dim(s, .9); pic(s, tare('idle', 0, big=.55, scale=0, la=(-44, 104)), 440, 350, 3); price(s, 312, 176, '0', 2.4, -6); pic(s, tau('rest', 1, nod=-12), 122, 372, 4); return done(f32(s))


def sale_another_zero():
    """He turns the sign round. The same number stands on it."""
    s = roof('', 5); dim(s, .9); pic(s, bar_('watch', beak=0., eyes='wide', nod=10, look=(0, 2)), 352, 380, 5); sign_(s, 306, 252, '0', 3., -4); X, Y = XY()
    for g, c in ((2.4, '1c2444'), (0, '7494b4')): s.a[seg(X, Y, (-10, 330), (150, 276)) < 24 + g] = hx(c)
    for d in (-13, 0, 13): [s.a.__setitem__(seg(X, Y, (146, 277 + d * .4), (222, 256 + d)) < w, hx(c)) for w, c in ((8.4, '1c2444'), (6, '303c64'))]
    return done(f32(s))


def sale_only_ninety_thousand():
    """So hers only says ninety thousand."""
    s = roof('', 4); dim(s, .92); pic(s, tau('rest', 1), 190, 366, 5); pic(s, riva('rest', 1, nod=6), 460, 366, 5, True); price(s, 352, 272, '90,000', 1.5, 6); return done(f32(s))


def sale_the_gavel_falls():
    """The hammer lies on the ground, and it has fallen without her."""
    s = roof('', 6); dim(s, .8); X, Y = XY(); q = Y > 210; s.a[q] = ramp(clip((Y - 210) / 200), [(0, 'c89cac'), (.5, '8c6484'), (1, '3c2c50')])[q]; [s.a.__setitem__(q & (np.abs(Y - 210 - 24 * i * (1 + .3 * i)) < 1.6), hx('6c4c74')) for i in range(1, 5)]; [s.a.__setitem__(q & (np.abs(X - 320 - v * (Y - 90) * .9) < 1.4), hx('6c4c74')) for v in np.arange(-3, 3.1, .5)]; ell_(s, 338, 312, 130, 12, '5c3c5c'); f32(s); gavel_(s, 280, 270, 12, 2.5); [s.a.__setitem__(seg(X, Y, a, b) < 3, hx('fff4d8')) for a, b in (((196, 246), (170, 232)), ((214, 214), (196, 192)), ((190, 288), (160, 292)))]; desk = rect(s, 520, 0, 640, 236, '643c3c'); rect(s, 520, 0, 528, 236, 'b87c5c'); return done(f32(s))


# ---------------------------------------------------------------- afterwards

def junk(s, k=2):
    for fn, x, y, q in ((SS.treasure, 70, 336, k), (SS.coins, 560, 338, k), (SS.treasure, 610, 346, k)): pic(s, prop(fn), x, y, q)
    return s


def sale_ten():
    """She sits between everything that she has paid for, and she counts."""
    s = roof('slid', 4); junk(s); s.glow(320, 200, 260, 200, 'ffd0a0', .2); f32(s); pic(s, gm('counts', 0), 330, 352, 4); return done(f32(s))


def sale_error_in_the_books():
    """The book lies open, and both of them look at the same line."""
    s = roof('slid', 5); dim(s, .9); pic(s, gm('sits', 2, nod=10), 510, 346, 4); pic(s, bar_('watch', beak=0., nod=10, look=(0, 2)), 144, 346, 3, True); book_(s, 330, 290, 92, 46, True); return done(f32(s))


def sale_golden_thread():
    """The button on his vest, quite large. Behind it she plucks something golden from her sleeve."""
    s = Stage(); X, Y = XY(); n = noise(480, 640, 70, 3, 5) - .5; s.a[:] = ramp(clip(.55 + .3 * n + (X - 320) / 1500), [(0, '3c1c58'), (.5, '6c3c94'), (1, '9c64c4')]); m = X < 116 - (Y - 170) ** 2 / 2600; s.a[m] = hx('e8e4f0'); s.a[(np.abs(X - 116 + (Y - 170) ** 2 / 2600) < 6)] = hx('dca038'); f32(s); button_(s, 232, 178, 92)
    q = X > 430 + 26 * np.sin(Y / 90); s.a[q] = ramp(clip(.4 + .4 * n + Y / 700), [(0, '4c2c68'), (1, 'a87cc0')])[q]; q2 = q & (Y > 226 + 8 * np.sin(X / 20)) & (Y < 262 + 8 * np.sin(X / 20)); s.a[q2] = hx('fcf8f0'); P = [(566, 236), (540, 206), (512, 186), (478, 170)]
    for g, c in ((2.2, '6c4410'), (0, 'fcd048')): [s.a.__setitem__(seg(X, Y, a, b) < 2 + g, hx(c)) for a, b in zip(_curve(P), _curve(P)[1:])]
    for d in (0, 1):
        for g, c in ((2.4, '2c2434'), (0, 'a4908c')): s.a[seg(X, Y, (640, 120 + 34 * d), (546, 150 + 20 * d)) < 11 + g] = hx(c); s.a[seg(X, Y, (546, 150 + 20 * d), (484, 162 + 12 * d)) < 7 + g] = hx(c)
        s.a[np.hypot((X - 576) / 8, (Y - 141 - 27 * d) / 15) < 1] = hx(('70b8e0', 'ac80d0')[d]); s.a[np.hypot((X - 573) / 3, (Y - 136 - 27 * d) / 5) < 1] = hx('ffffff')
    return done(f32(s))


def sale_he_buttons_up():
    """He does up his vest."""
    s = roof('slid', 6); dim(s, .86); pic(s, bar_('sit', beak=0., eyes='shut', nod=12, handN=(24, 28, 12), handF=(26, 34, -8)), 340, 420, 6); return done(f32(s))


def sale_quite_short():
    """Somebody sits behind the desk and is still cold."""
    s = roof('slid', 4); pic(s, pen('bill', 1), 448, 300, 4); desk_(s, 448, 350, 190, 66); pic(s, riva('sit', 0), 196, 350, 4); return done(f32(s))


def sale_forgot_to_write():
    """He has sewn it on himself, and he has forgotten to write it down."""
    s = roof('slid', 4); s.glow(300, 220, 260, 190, 'ffd8a8', .24); f32(s); pic(s, pen('warm_talk', 0), 230, 350, 4, True); pic(s, bar_('sit', beak=.3, eyes='open', nod=14, look=(0, 2)), 464, 356, 4); pic(s, riva('rest', 1), 70, 346, 3); return done(f32(s))


def sale_pennys_button():
    """A wooden button on a thin dress, sewn on crookedly."""
    s = Stage(); X, Y = XY(); n = noise(480, 640, 70, 3, 5) - .5; s.a[:] = ramp(clip(.66 + .24 * n - np.abs(X - 320) / 900), [(0, '6c7ca4'), (.5, 'a4b4d0'), (1, 'e4f0f8')]); [s.a.__setitem__(np.abs(X - x - 14 * np.sin(Y / 110 + x)) < 3, hx('8c9cbc')) for x in (70, 180, 470, 590)]; q = Y < 46 + 16 * np.sin(X / 26) * .4 + (X - 320) ** 2 / 5200; s.a[q] = ramp(clip(.6 + .6 * n), [(0, 'd0983c'), (1, 'fcecA4'.lower())])[q]; f32(s); button_(s, 322, 200, 100, a=19); return done(f32(s))


def sale_too_dark():
    """She shuts the book. It is almost night."""
    s = roof('slid', 4); dim(s, .5, (.84, .9, 1.3)); X, Y = XY(); r = np.random.default_rng(4); [s.a.__setitem__(np.hypot(X - x, Y - y) < 1.4, hx('e8ecfc')) for x, y in zip(r.integers(10, 630, 26), r.integers(6, 150, 26))]; T = np.array([.74, .76, 1.], np.float32); pic(s, gm('sits', 0), 380, 350, 4, tint=T); book_(s, 268, 300, 62, 30, a=-4); return done(f32(s))


# ---------------------------------------------------------------- on board again

def sale_not_ready():
    """Breakfast. Somebody sits on two cushions and eats for three."""
    s = galley_(.46, 2); pic(s, bar_('sit', eyes='open'), 156, 312, 3, True); pic(s, emil_('stand', 0), 290, 300, 2); pic(s, pen('eats', 0), 430, 268, 3); pic(s, foe(fenna, 'glad' if 'glad' in fenna.frames() else 'idle', 0), 566, 312, 2); X, Y = XY(); s.a = s.a.astype(np.float64); minihopper.small(s.a, X, Y, hx, 354, 276, 4.2); f32(s); [ell_(s, 341 + d, 259, 6, 5, '9c6cb8') for d in (-6, 6)]; ell_(s, 341, 259, 3, 3, 'dcbcf0'); f32(s); table_edge(s, 266); [plate(s, x, 292, 1.3) for x in (150, 290, 430, 566)]; [ell_(s, x, y, 14, 9, c) for x, y, c in ((418, 286, '8c5420'), (418, 284, 'e8b050'), (444, 288, '8c5420'), (444, 286, 'e8b050'), (430, 276, '8c5420'), (430, 274, 'fcd080'))]; return done(f32(s))


def sale_one_broken_door():
    """The last bill, and he pays it with pleasure."""
    s = galley_(.40, 5); dim(s, .9); slip_ = None; pic(s, bar_('watch', beak=.4, eyes='open'), 456, 372, 5); X, Y = XY(); a = np.radians(-6); U, V = (X - 160) * np.cos(a) + (Y - 190) * np.sin(a), -(X - 160) * np.sin(a) + (Y - 190) * np.cos(a); m = lambda g: (np.abs(U) < 88 + g) & (np.abs(V) < 116 + g); s.a[m(3)] = hx('4c3040'); s.a[m(0)] = hx('fff8e4'); [s.a.__setitem__(m(0) & (np.abs(np.maximum(np.abs(U) / 1., np.abs(V + 26) / 1.5) - r) < 1.8), hx(c)) for r, c in ((34, '5c6ca0'), (27, '8c9cc8'))]; [s.a.__setitem__(m(0) & (seg(U, V, p, q) < 1.8), hx('5c6ca0')) for p, q in (((-22, -58), (-4, -34)), ((-4, -34), (-14, -16)), ((-4, -34), (18, -28)))]; [s.a.__setitem__(m(0) & (np.abs(V - v) < 2) & (np.abs(U + 14) < w), hx('5c6ca0')) for v, w in ((52, 50), (66, 40))]; s.a[m(0) & (np.abs(np.hypot(U - 58, V - 90) - 8) < 2)] = hx('b0783c'); return done(f32(s))


def cape_(s, x, y, k=1.):
    """The red cloth, on a hook at last."""
    X, Y = XY(); t = clip((Y - y) / (190 * k)); fold = np.sin((X - x) / (9 * k) * (1 - .35 * t)); w = (16 + 62 * t ** .7) * k; m = lambda g: (np.abs(X - x + 6 * k * np.sin(t * 5)) < w + g) & (Y > y - g) & (Y < y + (190 + 7 * fold) * k + g); s.a[m(3)] = hx('4c1428'); s.a[m(0)] = ramp(clip(.52 + .34 * fold + .1 * t), [(0, '7c1c30'), (.5, 'c03440'), (1, 'ec6458')])[m(0)]; q = m(0) & (Y > y + (178 + 7 * fold) * k); s.a[q] = hx('5cc4b4'); return f32(s)


def sale_cape_on_its_hook():
    """The cape hangs on its hook, and somebody has hung a tag without a number beside it."""
    s = galley_(.46, 0); crew(s, 262); table_edge(s, 262); soft(s, 7); X, Y = XY(); q = X < 372; n = noise(480, 640, 60, 3, 5) - .5; s.a[q] = ramp(clip(.62 + .2 * n - Y / 900 + .06 * (np.floor(X / 62) % 2)), [(0, '4c3040'), (1, 'a87c68')])[q]; [s.a.__setitem__(np.abs(X - x) < 1.6, hx('5c3c48')) for x in (62, 124, 186, 248, 310)]; rect(s, 366, 0, 378, 480, '4c2c34'); rect(s, 366, 0, 370, 480, 'c89470'); rect(s, 0, 40, 366, 62, '5c3834'); rect(s, 0, 40, 366, 45, 'c08c64'); f32(s); cape_(s, 150, 88, 1.25); big_hook(s, 150, 60, 1.3); big_hook(s, 292, 60, 1.); [s.a.__setitem__(seg(X, Y, (309, 80), (x, 126)) < 1.4, hx('c08c44')) for x in (294, 298)]; im = None; tag(s, 304, 150, 1.5, lines=1, a=84); a = np.radians(84); U, V = (X - 304) * np.cos(a) + (Y - 150) * np.sin(a), -(X - 304) * np.sin(a) + (Y - 150) * np.cos(a); s.a[(np.abs(U - 4) < 22) & (np.abs(V) < 13)] = hx('fff4d8'); return done(f32(s))


def ring_im(s, x, y, k=1., gem='70b8e0'):
    X, Y = XY(); d = np.hypot(X - x, (Y - y) / .92); s.a[np.abs(d - 15 * k) < 5.4 * k] = hx('4c2810'); s.a[np.abs(d - 15 * k) < 3.6 * k] = hx('ecb848'); s.a[(np.abs(d - 16 * k) < 1.2 * k) & (X < x)] = hx('fff4c0'); ell_(s, x, y - 18 * k, 10 * k, 9 * k, '1c3058'); ell_(s, x, y - 18 * k, 8 * k, 7 * k, gem); ell_(s, x - 2 * k, y - 20 * k, 3 * k, 2.4 * k, 'ffffff'); return f32(s)


def sale_another_error():
    """A parcel that he has not packed."""
    s = galley_(.36, 5); dim(s, .9); pic(s, bar_('sit', beak=0., eyes='wide', nod=10, look=(0, 2)), 470, 330, 4); table_edge(s, 266); plate(s, 250, 286, 2.6); parcel(s, 250, 280, 74, 52, 'plum', 1, tag_=False); X, Y = XY(); m = (np.abs(X - 110 - (Y - 290) * .3) < 56) & (np.abs(Y - 294) < 21); s.a[np.roll(m, 3, 0)] = hx('5c3c48'); s.a[m] = hx('fffaec'); [s.a.__setitem__(m & (np.abs(Y - y) < 1.4) & (np.abs(X - 108) < w), hx('4c3c6c')) for y, w in ((286, 38), (294, 42), (302, 22))]; return done(f32(s))


def sale_he_keeps_the_ring():
    """He has read it twice. He puts the ring away and says nothing."""
    s = galley_(.36, 6); dim(s, .8); s.glow(196, 230, 130, 120, 'fff0c0', .36); f32(s); pic(s, bar_('watch', beak=0., eyes='shut', nod=10, handN=(30, 40, 16)), 372, 400, 5); ring_im(s, 176, 232, 1.5); return done(f32(s))


def sale_logbook():
    """She writes this line, and not he."""
    s = paper_(Stage()); s.a = s.a * .95; X, Y = XY(); [s.a.__setitem__(np.abs(Y - y) < .8, hx('c4c0c8')) for y in range(84, 330, 44)]; s.a[np.abs(X - 70) < 1] = hx('e0b48c'); f32(s); write(s, 'One friend.', 96, 124, 13, '7c3c5c', 431, k=2.4); write(s, 'Tau says that there is no', 96, 212, 13, '7c3c5c', 432, k=2.4); write(s, 'number for that.', 96, 256, 13, '7c3c5c', 433, k=2.4); return end_page(f32(s))


def sale_one_spoon_short():
    """She counts the silver, and it does not add up again."""
    s = galley_(.40, 3); pic(s, riva('rest', 1, nod=8), 190, 330, 4); pic(s, tau('rest', 1), 514, 330, 4, True); table_edge(s, 266); [spoon_(s, 250 + 28 * i, 322, -90, 1.1) for i in range(4)]; [spoon_(s, 396 + 28 * i, 322, -90, 1.1) for i in range(2)];  return done(f32(s))


def sale_teabag_sail():
    """Night. On the dishwater a spoon goes past, and it carries a sail."""
    s = galley_(.05, 7); dim(s, .34, (.8, .9, 1.35)); X, Y = XY(); n = noise(480, 640, 80, 3, 5) - .5; q = Y > 214; s.a[q] = ramp(clip((Y - 214) / 200 + .2 * n), [(0, '6c94b8'), (.4, '3c6490'), (1, '1c2c54')])[q]; s.a[q & (np.sin(X / (9 + (Y - 214) * .1) + 5 * np.sin(Y * .2) + Y) > .93)] = hx('b4d4e8'); rect(s, 0, 206, 640, 216, '94a4bc'); rect(s, 0, 206, 640, 209, 'e0ecf8'); f32(s); s.glow(330, 180, 220, 170, 'c4dcfc', .34); f32(s)
    r = np.random.default_rng(6); [(ell_(s, x, y, a, a * .8, 'e4f0fc'), ell_(s, x + 1, y + 1, a * .8, a * .62, '94b8d4'), ell_(s, x - a * .3, y - a * .3, a * .24, a * .2, 'ffffff')) for x, y, a in ((66, 318, 24), (104, 330, 17), (40, 336, 15), (566, 322, 22), (600, 334, 17), (530, 334, 13))]
    for g, c in ((3, '1c2440'), (0, 'c4d0e0')): s.a[seg(X, Y, (356, 296), (500, 262)) < 5 + g] = hx(c); s.a[(np.hypot((X - 306) / (62 + g), (Y - 284) / (30 + g)) < 1) & (Y > 280 - g)] = hx(c)
    ell_(s, 306, 281, 58, 8, '6c80a0'); ell_(s, 300, 279, 44, 4, 'f4fcff'); [s.a.__setitem__(seg(X, Y, (306, 282), (306, 96)) < g, hx(c)) for g, c in ((4.4, '1c2440'), (2.4, 'b88c5c'))]; m = lambda g: (X > 314 - g) & (Y > 106 - g) & (Y < 246 + g) & (X < 424 + g - np.abs(Y - 176) * .10 + 12 * np.sin((Y - 106) / 140 * np.pi)); s.a[m(3)] = hx('1c2440'); s.a[m(0)] = ramp(clip(.6 + .5 * n + (X - 314) / 400), [(0, 'c8b08c'), (1, 'fcf0d0')])[m(0)]; e = m(-9) & (Y > 170 + 4 * np.sin(X / 14)); s.a[e] = hx('b07c48'); s.a[e & (Y < 178)] = hx('d0a068'); s.a[m(0) & (Y < 116)] = hx('fffaec'); [s.a.__setitem__(seg(X, Y, a, b) < 1.2, hx('f4ecdc')) for a, b in (((420, 112), (446, 86)), ((446, 86), (470, 96)))]; k = (np.abs(X - 482) < 13) & (np.abs(Y - 100) < 11); s.a[k] = hx('5cb8b0'); s.a[k & (Y < 93)] = hx('b4ecd8'); return done(f32(s))


SCENES = dict(sale_fifteen_plates='fuenfzehn-teller', sale_paid_for_now='vorerst-bezahlt', sale_tiny_bell='winzige-klingel', sale_no_number='keine-zahl', sale_a_hook='ein-haken', sale_poster='das-plakat', sale_one_nightmare='ein-albtraum', sale_empty_line='leere-zeile', sale_paid_by_the_letter='nach-buchstaben', sale_under_her_arm='unter-dem-arm', sale_lot_one='los-eins', sale_brought_your_plate='dein-teller', sale_id_like_to_bid='ich-moechte-bieten', sale_everybody_bids='alle-bieten', sale_lunch_and_furniture='mittagessen-und-moebel', sale_the_scale_tips='die-waage-kippt-1', sale_the_scale_tips_2='die-waage-kippt-2', sale_the_scale_tips_3='die-waage-kippt-3', sale_thats_my_zero='meine-null', sale_another_zero='noch-eine-null', sale_only_ninety_thousand='nur-neunzigtausend', sale_the_gavel_falls='der-hammer-faellt', sale_ten='zehn', sale_error_in_the_books='fehler-im-buch', sale_golden_thread='goldener-faden', sale_he_buttons_up='er-knoepft-zu', sale_quite_short='noch-ganz-kurz', sale_forgot_to_write='vergessen', sale_pennys_button='pennys-knopf', sale_too_dark='zu-dunkel', sale_not_ready='noch-nicht-so-weit', sale_one_broken_door='eine-kaputte-tuer', sale_cape_on_its_hook='am-haken', sale_another_error='noch-ein-fehler', sale_he_keeps_the_ring='der-ring', sale_logbook='das-logbuch', sale_one_spoon_short='ein-loeffel-fehlt', sale_teabag_sail='teebeutel')
NAMES = {n: n for n in SCENES}
