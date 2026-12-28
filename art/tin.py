"""Paints the lunch tin in which the scouts bring rivets into assets/tin.png and writes tinart.go.
Run from anywhere: python3 art/tin.py && gofmt -w tinart.go

Everything is a relief seen from above: a height for every pixel, lit by the sun of the figures
and reduced to a ramp per material. A new area needs a line in LIDS and a sticker, or it gets a
plain lid.
"""
import os
import acts
import numpy as np
from PIL import Image
from raster import hexc
from scene import noise

HERE = os.path.dirname(os.path.abspath(__file__))
R = lambda s: np.array([hexc(c) for c in s.split()], float)
SUN = np.array([.48, -.56, .68]); SUN /= np.linalg.norm(SUN)
EDGE = (24, 14, 30)
TIN = R('2c2a40 4a4a66 70738f 9a9fb6 c4c9d6 eef0f2')
IRON = R('26243a 41415c 666a86 9298b0 c2c8d6 f4f6f8')
BRASS = R('4a2618 80461e b87828 e4ac40 fbd878 fff6cc')
LEATHER = R('2e1620 54282a 80422e a8623c cc8a54 ecb880')
CREAM = R('6e5a62 94807c b8a493 d4c2a6 e6d8ba f2e8cf')
ROSE = R('4a2438 6a3444 8c4a50 aa6660 c08274 d49c88')
WINE = R('34182c 501f34 6e2c3c 8a3e46 a25450 b86c60')
W, H = 300, 126                                 # the tin with its lid closed
WALL = 104                                      # below this row one looks at the front
SLOTS, SLOT, SLOT_W, SLOT_Y, SLOT_H = 10, 17, 13, 107, 10   # ten notches in the front


def grid(w, h): return np.meshgrid(np.arange(w) + .5, np.arange(h) + .5)
def step(x, a, b): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)


def rounded(x, y, cx, cy, hw, hh, r):
    """How far a point lies inside a rounded rectangle, less than 0 outside."""
    dx, dy = abs(x - cx) - hw + r, abs(y - cy) - hh + r
    return r - np.hypot(np.maximum(dx, 0), np.maximum(dy, 0)) - np.minimum(np.maximum(dx, dy), 0)


def light(h, gloss=.25, dim=0):
    """The brightness of a relief from 0 to 1."""
    gy, gx = np.gradient(h); n = np.stack([-gx, -gy, np.ones_like(h)], -1); n /= np.linalg.norm(n, axis=-1, keepdims=True)
    k = n @ SUN; v = .06 + .72 * k
    return np.clip(v + gloss * np.clip(k - .86, 0, 1) * 6 - dim, 0, .999)


class Sheet:
    def __init__(self, w, h): self.a = np.zeros((h, w, 4), np.uint8)
    def put(self, m, ramp, v):
        c = ramp[(np.clip(v, 0, .999) * len(ramp)).astype(int)]; self.a[m, :3] = c[m]; self.a[m, 3] = 255
    def flat(self, m, c): self.a[m] = (*hexc(c), 255)
    def outline(self, c=EDGE):
        on = self.a[..., 3] > 0; p = np.pad(on, 1); near = p[:-2, 1:-1] | p[2:, 1:-1] | p[1:-1, :-2] | p[1:-1, 2:]
        self.a[near & ~on] = (*c, 255); return self.a


def body(x, y, grow=0):
    """The outline of the tin from above, with a dent in one corner."""
    d = rounded(x, y, W / 2, 54, 143 + grow, 49 + grow, 20)
    return d - 5.5 * np.exp(-(((x - 27) / 13) ** 2 + ((y - 95) / 10) ** 2))


def front(x, y, top, bottom, grow=0):
    """What is seen of the side below the edge of the body."""
    best = np.full(x.shape, -9.)
    for s in range(0, bottom - top + 1): best = np.maximum(best, body(x, y - s, grow))
    return best


def base():
    """The open tin: its edge, the cloth inside and the front with ten notches."""
    s = Sheet(W, H); x, y = grid(W, H); d = body(x, y); f = front(x, y, 0, 19)
    grain = (noise(H, W, 40, 4, 3) - .5)
    side = (f > 0) & (d <= 0); round_ = 1 - ((x - W / 2) / 150) ** 4 * .5
    s.put(side, TIN, .46 * round_ + .12 * grain + .10 * (x / W) - .16 * step(y, 118, 124))
    lip = np.sqrt(np.clip(1 - ((d - 3) / 3.2) ** 2, 0, 1)) * 3
    s.put(d > 0, TIN, light(lip, .3) + .06 * grain)
    # the cloth lies in soft folds
    inside = d > 6; big = noise(H, W, 70, 3, 11) * 13; fine = noise(H, W, 26, 3, 5) * 3.2; fold = big + fine
    gy, gx = np.gradient(fold); u, v = x + gx * 9 + 3 * np.sin(y / 23), y + gy * 9 + 2 * np.sin(x / 31)
    v0 = light(fold, 0) + .05
    wall = np.clip(step(d, 6, 15), 0, 1); shade = .34 * (1 - step(np.minimum(y - 11, (294 - x) * 1.1), 0, 13)) + .16 * (1 - wall)
    checks = ((u // 9).astype(int) % 2) + ((v // 9).astype(int) % 2)
    for k, r in enumerate((CREAM, ROSE, WINE)): s.put(inside & (checks == k), r, v0 - shade - .2)
    s.a[(d > 5) & (d <= 6.4), :3] = hexc('30263c')
    # the notches
    for i in range(SLOTS):
        x0 = W // 2 - SLOTS * SLOT // 2 + i * SLOT + (SLOT - SLOT_W) // 2; X, Y = np.arange(W), np.arange(H)
        m = np.zeros((H, W), bool); m[SLOT_Y:SLOT_Y + SLOT_H, x0:x0 + SLOT_W] = True
        s.flat(m, '1c1830'); s.a[SLOT_Y:SLOT_Y + 2, x0:x0 + SLOT_W, :3] = hexc('0e0a1a'); s.a[SLOT_Y + SLOT_H, x0:x0 + SLOT_W, :3] = hexc('c4c9d6'); s.a[SLOT_Y + 1:SLOT_Y + SLOT_H, x0 + SLOT_W, :3] = hexc('9a9fb6')
        for a, b in ((0, 0), (SLOT_W - 1, 0), (0, SLOT_H - 1), (SLOT_W - 1, SLOT_H - 1)): s.a[SLOT_Y + b, x0 + a, :3] = hexc('70738f')
    return s.outline()


# The lacquer of the lids and what shows at their edge.
LIDS = {
    'pass': ('54402c 84643c b08c50 d4b46c f0d898 fff4cc', BRASS),
    'carpet': ('3c2430 6c4448 a07060 d0a07c ecc8a0 fff0d4', R('5c4478 8064a0 a88cc0 ccb4dc e8d8f0 ffffff')),
    'costumes': ('2c2044 4c3868 785c90 a88cb8 d0b8d8 f8ecfc', R('7c5820 b08838 dcb850 f4dc84 fcf0b8 ffffff')),
    'porch': ('1c2c44 34506c 58809c 8cb0c4 c0d8e0 f4fcff', R('6c4028 a06c48 cc9c6c ecc89c fce8c8 ffffff')),
    'tallorder': ('143028 1c5040 34805c 60ac7c a0d8a4 e8fce0', R('8c6c54 c0a484 e8d4b4 f8ecd4 fffaf0 ffffff')),
    'lamps': ('181c4c 30387c 5c5ca8 9484c8 ccb4e0 f8ecff', R('5c380c a87418 e4ac40 fcd880 fff0c0 ffffff')),
    'carfour': ('101c40 1c3468 34589c 6488c8 a8c4ec ecf4ff', R('5c380c a87418 dca83c f4d07c fcecb0 ffffff')),
    'carnine': ('0c2838 144c5c 2c7c8c 60b0b4 a4dcd8 f0fffc', R('3c2838 6c4450 a47470 d4a898 f0d4bc ffffff')),
    'bottleneck': ('0c3438 1c5c54 3c9080 74c4a4 b4ecc8 ecfff0', R('6c5438 9c7c50 c8a870 e4cc98 f8ecc8 ffffff')),
    'slope': ('1c3468 2c5490 4c80bc 80b0dc b4d8f4 ecf8ff', R('5c6c94 8494b8 b0c0d8 d8e4f0 f4f8fc ffffff')),
    'cable': ('0c3440 185c64 2c8480 58aca0 98d4c0 dcf8e8', BRASS),
    'huts': ('3c1c28 643038 90503c b87c50 dcac78 f8dcac', R('5c6c94 8494b8 b0c0d8 d8e4f0 f4f8fc ffffff')),
    'deck': ('24406c 3c68a0 6ca0d0 a4cce8 d8f0fc ffffff', BRASS),
    'lecture': ('1c3434 2c5048 44705c 6c987c a4c8a4 dcf0d4', R('5c3c2c 8c6040 bc8c5c e0b888 f8e0b8 fffcec')),
    'corridor': ('24284c 3c4474 5c689c 8c98c4 bcc8e8 f0f4ff', R('1c5458 2c8488 50b8b0 90e4d4 d4fcf0 ffffff')),
    'concord': ('34244c 543c74 7c60a0 a88cc8 d4bce8 f8ecff', BRASS),
    'table': ('8c7c90 b8a8b4 dcd0d4 f4ece4 fffcf4 ffffff', R('3c2458 5c3c80 8460a8 b494d0 dcc8ec ffffff')),
    'avenue': ('3c5c84 5c84ac 88b0cc b4d4e0 dcf0f0 fcffff', BRASS),
    'slag': ('341c24 54303c 784850 a0686a cc988c f0ccb4', R('7c2c14 b84c1c f08030 ffb048 ffd888 fff4c8')),
    'pattern': ('7c5430 a87848 cca068 e4c48c f4e0b4 fffadc', R('1c3870 3058a8 5488d8 88b8f0 c0e0ff f4fcff')),
    'cooling': ('18204c 28346c 40508c 6478ac 94a8cc d0dcec', BRASS),
    'gangway': ('74646c a8949c d4c4c0 f0e4d4 fff8ec ffffff', R('2c5c64 4c8c90 84c0b8 c0e8d8 ecfff4 ffffff')),
    'bakery': ('6c3c40 9c6458 cc9478 ecc09c fce4c4 fffcec', R('3c6468 649c98 a0d4c4 d4f4e4 fcffff ffffff')),
    'plot': ('1c4c48 2c7068 449484 6cb8a0 a4dcc0 e0fcec', BRASS),
    'hedge': ('3c3468 54488c 7468ac 9c90cc c4bce8 f0ecff', R('a8a0b4 c8c0cc e4dce0 f4f0ec fffcf8 ffffff')),
    'hall': ('34406c 4c5c8c 6c80ac 94a8c8 c0d0e4 f0f8ff', BRASS),
    'basic': ('1c3a24 2c5c2c 448434 66a63c 94c850 d4ec94', TIN),
    'fire': ('14101a 221a26 342a36 4a3c46 685460 9c8488', R('6a1c10 a83416 e05a1c ff8a30 ffb85c ffe8b0')),
    'wild': ('10261e 183c2a 245638 357044 548e54 90b87c', TIN),
    'ritual': ('2a2438 40384e 5a5068 766c84 968ca2 c4bccc', TIN),
    'clockwork': ('121638 1c2658 2c3c80 4258a4 6c86c8 a8c0ec', BRASS),
    'neon': ('120e26 1e183a 2e2452 40326c 5c4a8c 9080bc', R('84145c c01e78 ff2e93 ff62b0 ff9ad0 ffe0f4')),
    'shadow': ('141030 221a48 382a68 58408c 8464b0 b89cd4', R('4c2834 8c4c30 d09038 f8cc58 fff8c0 ffffff')),
    'illusion': ('123048 1c4c6c 2c7090 4ca0b8 84d0d8 d0f8f4', R('6c2460 b04488 f07cc0 ffb8e0 fff0fc ffffff')),
    'mesmer': ('24103c 3c1c60 5c2c8c 8444b8 b47cdc e4c4f8', R('4c1034 841c44 c0304c ec6460 ffb494 ffe8d8')),
    'forest': ('10281c 1c4430 2c6844 4c9058 84bc6c ccec9c', R('4c3018 7c5424 b48438 e0b860 f8e498 ffffff')),
    'earth': ('38241c 5c3c28 8c6040 b88c5c dcb888 f8e4c0', R('6c2020 a83830 e0583c ff9068 ffc8a0 fff0e0')),
    'frost': ('14285c 24488c 4478bc 7cb0e0 b4dcf4 ecfcff', TIN),
    'storm': ('14143c 28285c 444484 6c6cb0 a4a0d8 dcd8f8', R('6c4c0c a87c14 e8b828 ffe04c fff49c ffffff')),
    'square': ('3c3410 6c5c18 a88c24 dcb838 f4dc6c fff8c0', R('5c1820 94282c d43840 f8705c ffc0a8 fff0e8')),
    'alley': ('2c2830 48424c 6c6470 948c94 bcb4b4 e8e0d8', R('5c1018 a01c24 e03038 ff6858 ffb09c ffece0')),
    'office': ('0c2428 183c3c 2c6054 549074 9ccca0 dcf4d0', BRASS),
    'parcel': ('4c3020 74482c a87040 cc9858 e8c48c fcecc4', R('541020 94202c d43840 f8705c ffc0a8 fff0e8')),
    'mail': ('1c2048 303870 505c9c 7c8cc4 b4c4e8 e8f0ff', R('5c5878 9890b0 ccc8dc f0ecf4 ffffff ffffff')),
    'freight': ('082430 0c4450 187080 3ca0a4 80d0c8 d8f8ec', R('32161c 5e2c24 94502e cc8644 f4c87c fff0c8')),
    'doors': ('1c2c5c 345094 5c84c8 90b4e8 c4dcfc f4fcff', BRASS),
    'noses': ('4c2418 843c1c c86428 f09040 ffbc70 ffe8c4', R('28204c 4c4080 7c6cb4 a89cd8 d4ccf0 f8f4ff')),
    'july': ('0c3c4c 146478 2898a8 58c8cc 9ce8e0 e4fff8', R('7c5418 c08c28 f0c448 ffe488 fff8cc ffffff')),
    'kitchen': ('5c4438 947860 ccb48c ecdcb4 fcf4d8 ffffff', R('5c1c10 944018 d07028 f0a048 ffcc80 fff0cc')),
    'crystal': ('241848 402c78 6448ac 947cdc c4b4f8 ece4ff', R('0c4450 188088 40bcb8 8cecdc d8fff4 ffffff')),
    'picnic': ('7c4460 a86484 d08ca0 ecb0bc f8ccd0 fff0ec', R('5c3418 8c5c28 c08c40 e4bc68 f8e0a0 fffce0')),
    'shore': ('746878 a4989c d0c4b8 ece2d0 faf4e6 ffffff', R('30243a 4c3a50 6c586c 94828e bcb0b2 e4ecd8')),
    'paint': ('30243a 4c3a50 6a566c 8a7888 aea0aa d8dccc', BRASS),
    'lane': ('7c4824 b07038 dca054 f4c880 fce4b0 fff8e0', R('1c3c64 2c6494 58a0cc 98d0e8 d8f4fc ffffff')),
    'noon': ('0c4c60 187890 34a4b4 70ccd0 b0e8e4 ecfffc', R('8c6c40 bc9c60 e4cc90 f8ecc0 fffce4 ffffff')),
    'shelf': ('0c1c40 183868 28609c 4890c4 84c4e0 d4f4fc', R('5c3c1c 94682c cc9c44 f0cc78 fff0bc ffffff')),
    'supper': ('30204c 4c3470 6c4c94 947cb8 c0b0dc ece4fc', R('6c4418 a87428 dca840 f8d478 fff4c0 ffffff')),
    'post': ('343c20 5c6834 88943c b8c060 dce094 f8f8d4', R('5c5060 a09098 dcd0c4 f8f0dc fffcf4 ffffff')),
    'waiting': ('7c4c3c a87058 d09c78 ecc498 fce0bc fff8e4', R('1c4850 2c7470 58a898 98d4bc d4f4e0 ffffff')),
    'house': ('3c2854 5c4080 8468a8 b098cc d8c8e8 f8f0ff', R('6c5438 a88454 dcbc84 f4e0b0 fff4d8 ffffff')),
    'fair': ('5c4014 94681c cc9830 ecc458 fce494 fffcdc', R('184a50 34807c 6cc0a8 b4ecd0 f4fff0 ffffff')),
    'jokes': ('34305c 544c84 8078b0 aca4d0 d4cce8 f8f4ff', R('5c3a14 9c6a20 d8a02c f8cc58 fff4b8 ffffff')),
    '': ('2a2c34 444850 646a72 868e94 aab2b4 dce2e0', TIN),
}


def turned(x, y, cx, cy, a, k=1.):
    a = np.radians(a); dx, dy = x - cx, y - cy; return (dx * np.cos(a) + dy * np.sin(a)) / k, (-dx * np.sin(a) + dy * np.cos(a)) / k


def seg(u, v, a, b, r0, r1=None):
    """Inside a thick line from a to b."""
    r1 = r0 if r1 is None else r1; dx, dy = b[0] - a[0], b[1] - a[1]; t = np.clip(((u - a[0]) * dx + (v - a[1]) * dy) / (dx * dx + dy * dy), 0, 1)
    return np.hypot(u - a[0] - t * dx, v - a[1] - t * dy) < r0 + (r1 - r0) * t


oval = lambda u, v, x, y, a, b: ((u - x) / a) ** 2 + ((v - y) / b) ** 2 < 1


# The stickers: pictures within -14 to 14, each a list of shapes and colors on a ground.
def hopper(u, v):
    leg = seg(u, v, (-2, 4), (-9, -7), 2.4, 1.4) | seg(u, v, (-9, -7), (-12, 8), 1.4, 1) | seg(u, v, (-12, 8), (-8, 9), 1)
    small = seg(u, v, (3, 4), (5, 10), 1) | seg(u, v, (6, 3), (10, 9), 1)
    return 'f4d870', [(small, '2c5c2c'), (seg(u, v, (-10, 5), (6, 1), 2.6, 4), '448434'), (seg(u, v, (-10, 2), (3, -2), 1.6, 2), '94c850'), (oval(u, v, 8, -1, 5, 4.6), '66a63c'),
        (seg(u, v, (9, -5), (13, -12), .8), '2c5c2c'), (seg(u, v, (7, -5), (6, -13), .8), '2c5c2c'), (oval(u, v, 10, -2, 1.5, 1.7), '1c1420'), (leg, '2c5c2c')]


def flame(u, v):
    drop = lambda k, y: (abs(u + np.sin((v - y) / 5) * 2.2 * k) < k * 9 * np.sqrt(np.clip((v - y + 13 * k) / (20 * k), 0, 1)) * np.sqrt(np.clip(1 - ((v - y - 2 * k) / (9.5 * k)).clip(0, 1) ** 2, 0, 1))) & (v > y - 13 * k)
    side = seg(u, v, (-8, 5), (-9, -4), 3, .6) | seg(u, v, (8, 5), (10, -6), 3, .6)
    return '3a2432', [(side, 'e05a1c'), (drop(1.05, 1.5), 'f07020'), (drop(.7, 4), 'ffb040'), (drop(.38, 7), 'fff0b8')]


def paw(u, v):
    pad = oval(u, v, 0, 5, 7.6, 5.6) | oval(u, v, -5, 7, 3.6, 3.4) | oval(u, v, 5, 7, 3.6, 3.4)
    toes = oval(u, v, -9.5, -1, 2.9, 3.8) | oval(u, v, -3.6, -6, 3, 4.2) | oval(u, v, 3.6, -6, 3, 4.2) | oval(u, v, 9.5, -1, 2.9, 3.8)
    return 'e8a848', [(pad | toes, '3c2030'), (oval(u, v, 1.4, 3.4, 3.4, 1.6), '6c3c3c')]


def bell(u, v):
    wide = np.interp(v, [-10, -7, 2, 7, 8.5], [2.5, 5.5, 6.8, 10.5, 10.5]); m = (abs(u) < wide) & (v > -10) & (v < 8.5)
    return '50446a', [(oval(u, v, 0, -11, 3, 2.6), 'b0e8d0'), (oval(u, v, 0, 10, 3, 3), '3c8c84'), (m, '7fe0c3'), (m & (u < -wide * .35), '4cae9c'), (m & (u > wide * .3) & (u < wide * .62) & (v < 5), 'e0fff2'), (m & (v > 4) & (v < 5.6), '3c8c84')]


def cog(u, v):
    r = np.hypot(u, v); m = r < np.where(np.cos(np.arctan2(v, u) * 8) > .05, 12.4, 9.6)
    return 'f0e4c4', [(m & (r > 3.4), 'b87828'), (m & (r > 3.4) & (u - v > 2) & (r < 8.6), 'e4ac40'), ((r > 6.2) & (r < 7.2), '80461e'), ((r <= 3.4), '2c3c80')]


def bolt(u, v):
    m = ((v <= 1.4) & (v > -13) & (u > -5.5 - v * .42 - 1.5) & (u < 5.5 - v * .42 - 1)) | ((v > -1.6) & (v < 13) & (u < 7.5 - (v + 1.6) * .72) & (u > -2.4 - (v + 1.6) * .16))
    return '1a1436', [(seg(u, v, (0, 0), (0, .1), 12.4) & ~seg(u, v, (0, 0), (0, .1), 11.2), '19f0e0'), (m, 'ff2e93'), (m & (u > .5 - v * .42), 'ff9ad0')]


def nightcap(u, v):
    cap = (v < 4) & (v > -11 + .05 * (u + 1) ** 2) & (abs(u - v * .1) < 10.5); tail = seg(u, v, (6, -6), (12, 3), 4, 2)
    return '3c2a5c', [(cap | tail, '9450bc'), (cap & (u < -4), '64308c'), (tail & (v > -1), '64308c'), (oval(u, v, 12, 6, 2.8, 2.8), 'f4ecff'), (seg(u, v, (-9, 5), (9, 5), 2.8), 'ece8f0'), (seg(u, v, (-9, 7), (9, 7), .8), '9088b0')]


def mask(u, v):
    """Two faces out of one mirror, and one of them winks."""
    r = np.hypot(u * 1.12, v); m = r < 12.6; left = u < np.where(v < -4, 2.4, np.where(v < 3, -2, 1.6)); eyes = oval(u, v, -4.6, -3, 1.6, 2.4) | seg(u, v, (3.4, -3), (7, -3), .8)
    grin = (abs(np.hypot(u, v - 1.4) - 5.8) < 1) & (v > 3)
    return '3c1c50', [(m, '8fe8ff'), (m & left, 'ff8ad8'), (m & (r > 11.2), 'fff3b0'), (m & (abs(u - v * .4 - 6) < 1.2) & (v < 0) & (v > -8), 'e8ffff'), (eyes | grin, '2c1840')]


def bubble(u, v):
    """A speech bubble with nothing in it, crossed by nobody, because that would be loud."""
    round_ = lambda k: (abs(u) / (12.4 - k)) ** 3 + (abs(v + 2) / (9.4 - k)) ** 3 < 1; tail = lambda k: (v > 4) & (v < 12.6 - 1.6 * k) & (u > -8.4 + k + (v - 4) * .12) & (u < -1 - k - (v - 4) * .62)
    return '6c2c90', [(round_(0) | tail(0), '2c1040'), (round_(1.7) | tail(1.2), 'fff4e8'), (round_(1.7) & (v > 2.6), 'dcc4e0')]


def mushroom(u, v):
    """It wears a hat, like everybody on Low Tide."""
    cap = (((u / 12.4) ** 2 + ((v + 1) / 11) ** 2) < 1) & (v < 1); stem = (abs(u) < 5.2 + v * .1) & (v >= 0) & (v < 12); spots = oval(u, v, -5, -5, 2.6, 2.2) | oval(u, v, 3.6, -7, 2.4, 1.8) | oval(u, v, 7, -2, 1.8, 1.6)
    return 'd8ecb0', [(stem, 'fcf0d4'), (stem & (u < -2.6), 'd0b898'), (cap, 'd03c3c'), (cap & (u < -7), '8c2030'), (spots, 'fff4e0'), (oval(u, v, -2, 5, 1, 1.5) | oval(u, v, 2, 5, 1, 1.5), '2c1620'), (seg(u, v, (-1.6, 8.4), (1.6, 8.4), .7), '8c3444')]


def shovel(u, v):
    """A shovel in front of a hole with straight walls."""
    return 'f4dcb0', [((abs(u) < 11.6) & (v > 6) & (v < 11.6), '6c3c28'), ((abs(u) < 9.4) & (v > 7.4) & (v < 11.6), '3c2030'), (seg(u, v, (5.6, -10.4), (-1.6, 1.6), 1.5), 'a86c3c'), (seg(u, v, (2.6, -12), (8.6, -8.4), 1.4), '6c3c28'), (seg(u, v, (-2, 2.4), (-5.4, 8), 4.4, 2.6), '9098b0'), (seg(u, v, (-3, 2), (-6.4, 7), 1.2, .8), 'e8ecf4')]


def flake(u, v):
    r, a = np.hypot(u, v), np.arctan2(v, u); k = np.abs((a + np.pi / 6) % (np.pi / 3) - np.pi / 6); x, y = r * np.cos(k), r * np.sin(k)
    arm = (y < 1.3) & (x < 12.6) | (np.abs(y - (x - 6.4) * .8) < 1.2) & (x > 6.4) & (x < 10.4); return '34589c', [(arm, 'ffffff'), (arm & (u < 0) & (v > 0), 'b4dcf4'), (r < 2.4, '8cd0f4')]


def umbrella(u, v):
    """Open, because it always rains up there."""
    top = ((u / 12.6) ** 2 + ((v + 1) / 10) ** 2 < 1) & (v < -1 + 1.6 * np.abs(np.sin(u * .75))); hook = (np.abs(np.hypot(u + 2.6, v - 8.6) - 2.6) < .9) & (v > 8.6)
    return '3c3c78', [((np.abs(u) < .9) & (v > -12.6) & (v < 9), 'd0b080'), (hook, 'd0b080'), (top, 'ffd84c'), (top & (np.abs(u) > 4.2), 'e08c38'), (top & (np.abs(u) > 8.6), 'ffd84c'), *[(seg(u, v, (x, y), (x - 1, y + 2.6), .7), '9cc0f8') for x, y in ((-9, 5), (6, 4), (10, 8), (-7, 10), (5, 10))]]


def smile(u, v): return 'e6d8ba', [(oval(u, v, -4, -3, 1.8, 2.4) | oval(u, v, 4, -3, 1.8, 2.4), '3a2a44')]


def ruler(u, v):
    """A folding rule bent into a square."""
    fold = [((-9, 9), (-9, -8)), ((-9, -8), (8, -8)), ((8, -8), (8, 5))]; m = np.zeros(u.shape, bool); t = m.copy()
    for (a, b), (c, d) in fold: m |= seg(u, v, (a, b), (c, d), 2.6)
    for i in range(-7, 9, 4): t |= (abs(u + 9.6) < 1.6) & (abs(v - i) < .6) | (abs(v + 8.6) < 1.6) & (abs(u - i) < .6) | (abs(u - 7.4) < 1.6) & (abs(v - i) < .6) & (v < 5)
    return 'a8d878', [(m, 'ffd84c'), (t & m, '4c2c18'), (oval(u, v, -9, -8, 1.5, 1.5) | oval(u, v, 8, -8, 1.5, 1.5), 'c03030')]


def bucket(u, v):
    """The last red, and it drips."""
    pail = (abs(u) < 9 - (v + 3) * .16) & (v > -3) & (v < 11); hoop = (abs(np.hypot(u / 9, (v + 3) / 9) - 1) < .1) & (v < -3); run = pail & ((abs(u + 5) < 1.6) & (v < 5) | (abs(u - 1) < 1.8) & (v < 8) | (abs(u - 6) < 1.4) & (v < 2))
    return 'd8d4d0', [(hoop, '606070'), (pail, '888c9c'), (pail & (u < -5), '646878'), (oval(u, v, 0, -3, 9, 2.8), 'd8303c'), (run, 'd8303c'), (oval(u, v, -3, -3.4, 3, .9), 'ff8c78')]


def stamped(u, v):
    """A round stamp, a little crooked."""
    r = np.hypot(u, v); y = v + .25 * u; box = (abs(u) < 11.4) & (abs(y) < 4)
    return 'f4ecd0', [((r < 12) & (r > 10) | (r < 8.6) & (r > 7.6), 'c83040'), (box, 'f4ecd0'), (box & ((abs(y) > 2.8) | (abs(u) > 10.2)), 'c83040'), ((abs(y) < 1.2) & (abs(u) < 8.4) & ((u + 40) % 4 < 2.6), 'c83040')]


def carrier(u, v):
    """An ant below a basket that is larger than itself."""
    legs = np.zeros(u.shape, bool)
    for a, k, b in (((-3, 6), (-6, 4), (-9, 11)), ((-1, 6), (-1, 4), (-3, 11)), ((1, 6), (3, 4), (3, 11)), ((3, 6), (7, 4), (9, 11)), ((5, 5), (8, 2), (7, -2)), ((-4, 5), (-8, 2), (-7, -2))): legs |= seg(u, v, a, k, .8) | seg(u, v, k, b, .8)
    pot = (abs(u) < 10.4 - (v + 9) * .20) & (v > -9) & (v < -1.4); weave = pot & (((u + 40) // 2.6 + (v + 40) // 2) % 2 < 1); arch = (abs(np.hypot(u / 9.4, (v + 9) / 5) - 1) < .16) & (v < -8)
    return 'f4d870', [(arch, '80502c'), (pot, 'b87c3c'), (weave, '80502c'), ((abs(v + 9) < 1) & (abs(u) < 11), '80502c'), (legs, '30204c'), (oval(u, v, -6, 5.6, 4.4, 2.9), '30204c'), (oval(u, v, 0, 5.4, 2.6, 2.1), '30204c'), (oval(u, v, 5, 4.4, 3, 2.7), '30204c'), (oval(u, v, 6, 3.8, .9, 1), 'ffffff')]


def tentacle(u, v):
    """It holds a roll of tape."""
    r = np.hypot(u - 2, v + 3); arm = seg(u, v, (-10, 13), (-9, 4), 3.4, 3) | seg(u, v, (-9, 4), (-4, 0), 3, 2.6) | seg(u, v, (-4, 0), (1, -2), 2.6, 1.6)
    return 'c8e0e8', [((r < 9.4) & (r > 3.6), 'e0b870'), ((r < 9.4) & (r > 8), '9c6c3c'), ((r < 5) & (r > 3.6), '9c6c3c'), (seg(u, v, (9, -8), (13, -11), 1.4), 'e0b870'), (arm, 'c04870'), (oval(u, v, -10.4, 9, 1.3, 1.3) | oval(u, v, -9, 4.6, 1.2, 1.2) | oval(u, v, -5.4, .8, 1, 1), 'ffc0d0')]


def asleep(u, v):
    """A sheep that has counted too far."""
    wool = np.zeros(u.shape, bool)
    for x, y, r in ((-7, 1, 5), (-2, -4, 5.4), (4, -2, 5), (3, 4, 5.4), (-4, 5, 5)): wool |= oval(u, v, x, y, r, r)
    return '34406c', [((abs(u + 5) < 1.2) & (v > 7) & (v < 12) | (abs(u - 3) < 1.2) & (v > 7) & (v < 12), '3c304c'), (wool, 'f4f0f8'), (oval(u, v, 8, 1, 4, 5), '3c304c'), (seg(u, v, (6.6, 1), (10, 1), .7), 'ffffff'), *[(seg(u, v, (x, y), (x + s, y), .7) | seg(u, v, (x + s, y), (x, y + s), .7) | seg(u, v, (x, y + s), (x + s, y + s), .7), 'ffe08c') for x, y, s in ((5, -10, 3), (9.6, -13, 2.4))]]


def barrel(u, v):
    """It has a bung, and it leaks."""
    cask = (abs(u) < 9.4 - (v / 10.6) ** 2 * 2.4) & (abs(v) < 10.6); hoop = cask & ((abs(v - 5.4) < 1) | (abs(v + 5.4) < 1))
    return 'ccecdc', [(cask, 'b87844'), (cask & (abs(abs(u) - 4) < .5), '845030'), (hoop, '4c5468'), (seg(u, v, (1, 1), (3, 13), 1.3, 1.8), '3c98d8'), (oval(u, v, 0, 0, 2.6, 2.6), '4c2c20'), (oval(u, v, -.6, -.6, 1, 1), 'e8c080')]


def doorway(u, v):
    """A door in the snow, and somebody has swept the step."""
    door = (abs(u) < 6) & (v > -11) & (v < 9); snow = oval(u, v, 0, 11, 13, 4) | oval(u, v, 0, -11.6, 8.4, 2.6)
    return '6c94d4', [((abs(u) < 8) & (v > -12) & (v < 10), 'f0ece4'), (door, 'e8b040'), (door & (abs(abs(u) - 3) < 1.7) & (abs(abs(v + 1) - 5) < 3.4), 'b87c24'), (oval(u, v, 4, .4, 1.2, 1.2), '6c3c1c'), (snow, 'ffffff')]


def nose(u, v):
    """A snowman with a very good nose."""
    head = oval(u, v, 0, 1, 11, 10.4); tip = seg(u, v, (-1, 1), (11, 4), 2.8, .7)
    return '8474b8', [(head, 'f8fcff'), (head & (v > 6), 'c4d4f0'), (oval(u, v, -5, -3, 1.6, 1.9) | oval(u, v, 3, -3, 1.6, 1.9), '282040'), (tip, 'f08030'), (seg(u, v, (0, 0), (7, 2), .7), 'ffc080'), (oval(u, v, -5, 6.4, .9, .9) | oval(u, v, -2, 7.8, .9, .9) | oval(u, v, 1.6, 7.8, .9, .9), '282040')]


def shade(u, v):
    """A sunshade with a cap of snow."""
    roof = oval(u, v, 0, 1, 12, 11) & (v < 1); a = np.arctan2(u, 5 - v)
    return 'fcd860', [((abs(u) < .9) & (v > 0) & (v < 13), '7c5440'), (roof, 'f8f4e8'), (roof & (np.floor(a * 3.4 + .5) % 2 == 0), '34a8b4'), (oval(u, v, 0, -8.4, 7, 3), 'ffffff'), (oval(u, v, 0, 13, 9, 2.4), 'fff8d8')]


def two_loaves(u, v):
    """Two loaves that lean against each other, and nobody says which one is better."""
    side = lambda s: ((u * s - 5.6 - v * .12) / 6.4) ** 2 + ((v - 1) / 9.6) ** 2 < 1; a, b = side(-1), side(1); cut = lambda s: np.logical_or.reduce([seg(u, v, (s * 3.4, y + 1.6), (s * 8.4, y - 1), .9) for y in (-4, 0, 4)])
    return '3c8c88', [(seg(u, v, (-11, 11), (11, 11), 1.6), 'fff4e0'), (a, 'e8a850'), (a & (u < -9), 'b87030'), (cut(-1) & a, 'fff0c0'), (b, 'c88038'), (b & (u > 9), '945020'), (cut(1) & b, 'ffe4a8')]


def tuned(u, v):
    """A crystal that hums."""
    k = abs(u) + np.maximum(0, -v - 5) * .8 + np.maximum(0, v - 5) * .8; m = k < 5.6; r = np.hypot(u, v); hum = ((abs(r - 11.4) < .8) | (abs(r - 8.6) < .7)) & (abs(v) < abs(u) * .9)
    return '3c2c74', [(hum, '80e8dc'), (m, '58d0c8'), (m & (u > 0), 'c8fff4'), (m & (u < -2.8), '2494a0')]


def almost_there(u, v):
    """A line on a lighthouse: somebody has come this far."""
    w = 4.4 + v * .16; tower = (abs(u) < w) & (v > -8) & (v < 11); sea = v > 9 + .9 * np.sin(u / 1.8)
    return 'ddd0c0', [(tower, 'fffaf0'), (tower & (v > 1 + .8 * np.sin(u * 1.6)), '806a82'), ((abs(u) < 2.8) & (v > -12) & (v <= -8), 'f4c050'), (((u / 4.2) ** 2 + ((v + 11.6) / 2.4) ** 2 < 1) & (v < -11.4), '5c4864'), (sea, '9c8c98')]


def brushed(u, v):
    """One broad stroke, and it runs."""
    s = seg(u, v, (-9, 1), (9, -4), 5.2); run = [seg(u, v, (x, 2), (x, y), 1.1) for x, y in ((-7, 10), (-1, 7), (5, 11))]
    return 'f0e4d0', [*((r, '806a82') for r in run), (s, '806a82'), (seg(u, v, (-9, -1), (8, -5.6), 1), 'c8ccb8')]


def top_tent(u, v):
    """A tent like an office: a number stands above its door."""
    roof = (v > -11) & (v < 0) & (abs(u) < 1 + (v + 11) * .98); wall = (v >= 0) & (v < 10) & (abs(u) < 10); k = np.floor((u / np.where(roof, np.maximum(.09 * (v + 12), .1), 1) + 60) / (2.2)) if False else np.floor((u / np.where(roof, np.maximum((v + 11.6) / 11.6, .06), 1) + 11) / 3.1)
    return 'a8dcd0', [(roof | wall, 'fff4d8'), ((roof | wall) & (k % 2 == 0), 'd89c28'), ((abs(v) < .9) & (abs(u) < 12), '34807c'), ((v > 1) & (v < 10) & (abs(u) < 2.6 * np.sqrt(np.clip((v - 1) / 9, 0, 1)) + .4), '24264a'), (seg(u, v, (0, -11), (0, -14), .6), '24264a'), ((v < -11.6) & (v > -14) & (u > 0) & (u < 5 - 2 * abs(v + 12.8)), '34807c'), (v > 10, '78b464')]


def straight_face(u, v):
    """Glasses, a nose and a moustache. Who wears them, says the lid, is not to be laughed at."""
    r = lambda x: np.hypot(u - x, v + 4); rim = (abs(r(-6.4) - 4.6) < 1) | (abs(r(6.4) - 4.6) < 1) | ((abs(v + 5) < .9) & (abs(u) < 2.4)); m = lambda s: ((u * s - 4.6) / 6) ** 2 + ((v - 7.4 + abs(u) * .12) / 2.6) ** 2 < 1; brow = lambda s: seg(u, v, (3 * s, -11.4), (10 * s, -11), 1.2)
    return 'f8d060', [((r(-6.4) < 4.6) | (r(6.4) < 4.6), 'fffcf4'), (oval(u, v, -5.4, -3.6, 1.6, 2) | oval(u, v, 7.4, -3.6, 1.6, 2), '24264a'), (rim, '24264a'), (oval(u, v, 0, 1.6, 3, 5), 'f0b480'), (oval(u, v, -1, 1, .9, 2.4), 'fce0b4'), (m(-1) | m(1), '6c4024'), (brow(-1) | brow(1), '6c4024'), (seg(u, v, (-4, 11.6), (4, 11.6), .7), '24264a')]


def tiptoe(u, v):
    """A house that stands on its toes, so that one can look below it."""
    a = u + .16 * (v + 2); wall = (abs(a) < 5.4 - .5 * (v < -3)) & (v > -7) & (v < 8.4); roof = (v <= -7) & (v > -13) & (abs(a) < 7 - (-7 - v) * .95); win = lambda x, y: (abs(a - x) < 1.3) & (abs(v - y) < 1.5)
    return 'c4dcec', [(v > 13.4, '84b47c'), (np.hypot(u - 11, v + 9) < 2.6, 'fff0b0'), (wall, 'fcf0d4'), (roof, '705494'), ((abs(v + 7) < .8) & (abs(a) < 7.4), 'ffffff'), ((abs(v - 1.6) < .5) & (abs(a) < 6), 'd4b8a0'), (win(-2.6, -2) | win(2.6, -2), '30284c'), ((abs(a) < 1.7) & (v > 3.6) & (v < 8.4), 'a06cb4'),
        (seg(u, v, (-4.6, 8.6), (-5.4, 12.4), 1.1) | seg(u, v, (1.8, 8.6), (1.4, 12.4), 1.1), 'dcb878'), (oval(u, v, -6.6, 13, 2.4, 1.1) | oval(u, v, .2, 13, 2.4, 1.1), '2c7078'), (seg(u, v, (4.4, -11), (4.6, -14.6), 1.1), '8c7c90')]


def on_its_way(u, v):
    """A paper plane, and behind it the way it has taken."""
    P = [(-12, 9), (-8, 11), (-3.6, 9.4), (-3, 5), (-6.4, 4.4), (-6, 8), (-1, 7)]; trail = np.logical_or.reduce([seg(u, v, (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t), (a[0] + (b[0] - a[0]) * (t + .3), a[1] + (b[1] - a[1]) * (t + .3)), .6) for a, b in zip(P, P[1:]) for t in (.1, .6)])
    def inside(*q):
        m = np.ones(np.shape(u), bool)
        for (a, b), (c, d) in zip(q, q[1:] + q[:1]): m &= (c - a) * (v - b) - (d - b) * (u - a) >= 0
        return m
    wing, keel, near = inside((-9, -8), (12, -6), (-4, 1)), inside((-4, 1), (12, -6), (-2, 6)), inside((-4, 1), (12, -6), (2, 9))
    return '6ca4c8', [(trail, 'fff4d8'), (keel, '8ca4c8'), (near, 'd4e0f0'), (wing, 'ffffff'), (seg(u, v, (-4, 1), (12, -6), .5), '5c7ca8'), (oval(u, v, 2.4, -4.6, 1, 1.2), '24264a')]


def still_free(u, v):
    """A chair, and nobody sits on it, because somebody might be about to come back."""
    wood = ((abs(u + 5) < 1.2) & (v > -12) & (v < 12)) | ((abs(u - 6.4) < 1.2) & (v > 1) & (v < 12)); back_ = np.logical_or.reduce([(abs(v - y) < 1.1) & (abs(u + 5) < 2.6) for y in (-10, -6.4)]); seat = (abs(v - .8) < 1.6) & (u > -6.6) & (u < 8.4); rug = oval(u, v, .8, 12.2, 11.4, 2.2)
    return '8cc0ac', [(rug, 'f4e4b8'), (wood | back_, '6c4430'), (seat, 'e0a850'), (seat & (v < 0), 'fcdc94'), ((abs(u - 1.6) < 3.4) & (v > -6.4) & (v < -1), 'fffcf4'), ((abs(u - 1.6) < 2.2) & (abs(v + 4.6) < .5), '6c5c78'), ((abs(u - 1.2) < 1.8) & (abs(v + 2.8) < .5), '6c5c78')]


def on_the_wire(u, v):
    """A kite that has come as far as the wire over the street and says that it was meant to."""
    a, b = (u - v) / 1.4142 - 1, (u + v) / 1.4142 + 3; kite = (abs(a) + abs(b) * .74 < 8.4); tail = np.logical_or.reduce([seg(u, v, p, q, .6) for p, q in (((5, 6), (3, 9)), ((3, 9), (6, 11)), ((6, 11), (4, 13)))]); bow = oval(u, v, 3.4, 9, 2.2, 1.2) | oval(u, v, 6, 11.6, 2.2, 1.2); cloud = oval(u, v, -7, 8, 5, 2.4) | oval(u, v, -5, 6.4, 3, 2.4)
    return '6cb4d8', [(cloud, 'fffcf0'), (abs(v + 1.4 - .012 * u * u) < .7, '34486c'), (tail, 'fff4d8'), (bow, 'f0a040'), (kite, 'fcd46c'), (kite & (a * b > 0), 'f09c50'), (kite & ((abs(a) < .5) | (abs(b) < .5)), '8c5030')]


def high_noon(u, v):
    """The sun, right above, and a small castle that has about one minute left."""
    sun = oval(u, v, 0, -7, 4.6, 4.6); r, t = np.hypot(u, v + 7), np.arctan2(v + 7, u); rays = (r > 6) & (r < 8.6) & (np.cos(8 * t) > .4); sand = v > 9; tower = ((abs(u + 4) < 2.4) | (abs(u - 5) < 2.4)) & (v > 1.6) & (v < 10) | (abs(u) < 5) & (v > 5) & (v < 10); teeth = ((abs(u + 5.6) < .9) | (abs(u + 2.4) < .9) | (abs(u - 3.4) < .9) | (abs(u - 6.6) < .9)) & (v > -.2) & (v < 2); wave = (abs(v - 10.4 - 1.1 * np.sin(u * .9)) < 1.2)
    return '58bcd0', [(rays, 'fff0a0'), (sun, 'fcd048'), (oval(u, v, -1.4, -8.4, 1.6, 1.4), 'fff8d0'), (sand, 'f4d8a0'), (tower | teeth, 'dca860'), (tower & (((u + 4) > .6) & (u < 0) | (u > 5.6)), 'b88048'), (oval(u, v, .4, 9, 1.4, 2.4), '6c4838'), (wave, 'ecfcf8')]


def still_warm(u, v):
    """A bowl with a spoon in it. Whoever it is for may come at six or a little later."""
    bowl = oval(u, v, 0, 2, 10.4, 9) & (v > 2); rim = oval(u, v, 0, 2, 10.6, 2.6); soup = oval(u, v, 0, 2, 8.8, 1.7); steam = np.logical_or.reduce([(abs(u - x - 1.1 * np.sin(v * .8 + x)) < .7) & (v > a) & (v < -1) for x, a in ((-4, -9), (.4, -11.6), (4.6, -8))]); foot = (abs(u) < 4) & (v > 10) & (v < 12.4); spoon = seg(u, v, (4, 2), (10.6, -7), 1)
    return '4c3c78', [(steam, 'd8ccf0'), (foot, 'c89c70'), (bowl, 'f4e4c8'), (bowl & (u > 3), 'd8bc9c'), (bowl & (abs(v - 6) < .8), '58a0a4'), (rim, 'fffaf0'), (soup, 'f0b860'), (spoon, 'dce4f0')]


def moved_out(u, v):
    """A helmet with a tail and a small door in front. Whoever lived in it has left the light on."""
    dome = (((u - 1) / 10) ** 2 + ((v - 5) / 12.4) ** 2 < 1) & (v < 5); back = (((u + 6.6) / 5) ** 2 + ((v - 5) / 8) ** 2 < 1) & (v < 5); tail = seg(u, v, (-10, 4), (-14, -5), 1.1, .5); rim = (abs(v - 5.4) < 1.3) & (u > -10) & (u < 11.4); door = oval(u, v, 6.4, 2.6, 2.4, 3.4) & (v < 5); rings = dome & ((abs(np.hypot((u - 1) / 10, (v - 5) / 12.4) - .72) < .05) | (abs(np.hypot((u - 1) / 10, (v - 5) / 12.4) - .42) < .05)); sand = v > 7.4 + .5 * np.sin(u * .7)
    return '4ca4c4', [(sand, 'f4dca4'), (sand & (v > 11), 'd8b880'), (tail, '34508c'), (back, '34508c'), (dome, '5c84cc'), (dome & (u < -1) & (v > -2), '4468b0'), (rings, 'a4c8f0'), (rim, '28407c'), (door, 'fcd878'), (oval(u, v, 3.2, -9.4, 1.2, 1.2) | oval(u, v, 6, -12, .9, .9), 'e0f8fc'), (oval(u, v, -1.6, -3.4, 1.8, 1.3), 'c8e4ff')]


def two_labels(u, v):
    """One turnip and two labels, and both of them say the same."""
    root = oval(u, v, 0, 3, 7.6, 6.6) | (np.abs(u) < 1.9 * (1 - (v - 8) / 6)) & (v > 8) & (v < 13.6); leaf = np.logical_or.reduce([oval((u - x) * np.cos(a) + (v + 8) * np.sin(a), (v + 8) * np.cos(a) - (u - x) * np.sin(a), 0, 0, 1.9, 5.2) for x, a in ((-4.2, -.6), (4.2, .6), (0, 0))]); tag = lambda s: (np.abs(u - 9.6 * s) < 3.9) & (np.abs(v - 1.4) < 2.9); tags = tag(-1) | tag(1)
    return 'f4dc94', [(leaf, '4c9c64'), (leaf & (np.abs(u) < .5), '8cd08c'), (root, 'fff8f0'), (root & (v < 1.6), 'a884d0'), (root & (v < -.6) & (u < 1), 'c8acec'), (root & (np.abs(v - 6.4) < .4) & (np.abs(u - 1) < 3), 'd0bcd8'), ((np.abs(np.abs(u) - 9.6) < 4.7) & (np.abs(v - 1.4) < 3.7), '4c4470'), (tags, 'fffcf4'), (tags & (np.abs(v - .4) < .5) & (np.abs(np.abs(u) - 9.6) < 2.6), '6c649c'), (tags & (np.abs(v - 2.6) < .5) & (np.abs(np.abs(u) - 9.6) < 2.6), '6c649c')]


def two_necks(u, v):
    """A sweater with two necks, knitted from both sides at once until the needles met."""
    a = np.abs(u); body = (a < 8.6) & (v > -5.4) & (v < 10.4); arm = seg(a, v, (8, -2.6), (12, 7), 2.4); neck = (np.abs(a - 4.4) < 2.6) & (v > -10) & (v < -4); hole = oval(a, v, 4.4, -9.8, 2.6, 1.2); on = body | arm | neck; rib = (v > 8) & body | neck & (v < -6); zig = body & (np.abs(v - 1.4 - 1.3 * np.abs((a % 4) - 2)) < .9)
    return 'fce4b0', [(on & (u < 0), '50ac98'), (on & (u >= 0), '9478cc'), (zig, 'fff8ec'), (rib & (np.floor(u * 1.1) % 2 < 1) & (u < 0), '388074'), (rib & (np.floor(u * 1.1) % 2 < 1) & (u >= 0), '7058a8'), (hole, '34305c')]


def for_it(u, v):
    """A raised glove. It is for it, whatever it is."""
    palm = oval(u, v, .4, 2, 5.6, 5); fingers = np.logical_or.reduce([seg(u, v, (x * .8, 0), (x, y), 1.5) for x, y in ((-4.6, -7), (-1.4, -9.8), (2, -9.6), (5.2, -6.8))]); thumb = seg(u, v, (-3.6, 3.6), (-9, -.6), 1.6); cuff = (np.abs(u - .4) < 5.4) & (v > 6.4) & (v < 9.4); sleeve = (np.abs(u - .4) < 4.6) & (v >= 9.4); hand = palm | fingers | thumb; near = np.logical_or.reduce([seg(u, v, p, q, .55) for p, q in (((-11.6, -6), (-9.8, -4.6)), ((11, -4.6), (9.4, -3.6)), ((-7.8, -11.4), (-6.8, -9.6)), ((8.4, -11), (7.6, -9.4)))])
    return '6c5ca4', [(sleeve, '3c3468'), (hand, 'fffcf4'), (hand & (u > 4) & (v > -2), 'd4cce4'), (np.logical_or.reduce([seg(u, v, (x, -.6), (x, 2), .45) for x in (-1.6, 1, 3.4)]), 'b4a8cc'), (cuff, 'fcd468'), (cuff & (v > 8.4), 'd89c3c'), (near, 'fce89c')]


def after_you(u, v):
    """A hat that lifts itself. Nobody is below it, only politeness."""
    c, s_ = np.cos(.34), np.sin(.34); a, b = u * c - (v + 3) * s_, u * s_ + (v + 3) * c; crown = (np.abs(a) < 6.4) & (b > -8) & (b < 5); brim = (np.abs(a) < 10.4) & (b >= 4) & (b < 6.8); band = (np.abs(a) < 6.4) & (b > 1) & (b < 4.2); shoes = oval(u, v, -4, 12, 3.2, 1.9) | oval(u, v, 4, 12, 3.2, 1.9)
    return 'c4e4dc', [(shoes, '3c3468'), (crown | brim, '34607c'), (crown & (a > 3), '4c84a0'), (band, 'fcd468')]


def for_everybody(u, v):
    """A ribbon for everybody. It says one because there are only ones."""
    a = np.arctan2(v + 2.6, u); r = np.hypot(u, v + 2.6); rim = r < 8 + 1 * np.cos(10 * a); core = r < 5.2; tails = (v > 2) & (v < 13.4) & (np.minimum(np.abs(u - 1 - .42 * v), np.abs(u + 1 + .42 * v)) < 2.4) & (v < 12.6 - np.abs((np.abs(u) - 1 - .42 * v)) * .8 + .8); one = (np.abs(u - .3) < 1) & (np.abs(v + 2.6) < 3.2) | seg(u, v, (-2, -4), (0, -5.4), .8)
    return 'fce8bc', [(tails, '7c5cb8'), (rim, 'a884dc'), (rim & (np.cos(10 * a) < -.6), '7c5cb8'), (core, 'fffcf4'), (one, '4c3480')]


def with_soap(u, v):
    """A slice of cake. The bubbles belong to the recipe by now."""
    side = (v > -3) & (v < 9) & (u > -9) & (u < 9); top = (v > -8 + .28 * np.abs(u - 9)) & (v <= -2.4) & (u > -9 - .2 * v) & (u < 9.6); lay = side & (np.abs(v - 3) < 1.1); drip = side & (v < -1 + 1.8 * np.cos(u * 1.3)); berry = oval(u, v, 3, -8.6, 2.7, 2.6); bubbles = oval(u, v, -9, -8, 3, 3) | oval(u, v, 11.4, 2, 2.2, 2.2) | oval(u, v, -4.6, -12, 1.8, 1.8); shine = oval(u, v, -9.8, -9, .9, .9) | oval(u, v, 10.8, 1.2, .7, .7)
    return '5c9ca4', [(side, 'fcd888'), (lay, 'b494e4'), (drip, 'fffcf8'), (top, 'fffcf8'), (berry, '64285c'), (bubbles, 'd4f8f4'), (shine, 'ffffff')]


def two_bowls(u, v):
    """Two bowls and one line between them. One bowl is round, the other has corners."""
    a = oval(u, v, -6.4, 2, 5.4, 5.4) & (v > 2); b = (np.abs(u - 6.4) < 5 - .28 * (v - 2)) & (v > 2) & (v < 7.4); line = np.abs(v - (-5.4 + 3.2 * (1 - (u / 7) ** 2))) < .9; line &= np.abs(u) < 7; post = (np.abs(np.abs(u) - 6.8) < 1) & (v > -6.4) & (v < 2); return 'a4c8e0', [(a, 'fffcf4'), (a & (v < 3.4), '84c0b8'), (b, '5c6c90'), (b & (v < 3.4), 'f0a050'), (post, '4c3c44'), (line, '8c5c34')]


def a_bell(u, v):
    """A bell with two lumps in it."""
    v = -v
    w = np.interp(v, (-3.6, -2.4, 0, 3, 5, 6), (6.6, 5.6, 4.3, 3.6, 2.6, .6)); a = (np.abs(u) < w) & (v > -3.6) & (v < 6); rim = (np.abs(u) < 6.8) & (np.abs(v + 3.2) < 1); lump = oval(u, v, -3.6, 1.6, 2.2, 2) | oval(u, v, 4.2, -.4, 2, 2.4); return 'f0cc9c', [(oval(u, v, 0, -4.8, 1.8, 1.7), '5c3c44'), (a, 'f0a830'), (a & (u < -.6) & (u > -2.2) & (v > 0), 'ffe49c'), (rim, 'b86c24'), (lump, '6c4c50')]


def first_plan(u, v):
    """White lines on blue: a ship around a table."""
    v = -v
    d = np.abs(np.hypot(u / 7.4, v / 5.2) - 1) * 6 < .72; table = (np.abs(u) < 3) & (np.abs(v - .4) < .7) | (np.abs(np.abs(u) - 1.9) < .55) & (v < .4) & (v > -2.8); return '3c68c8', [(d, 'f4faff'), (table, 'f4faff'), ((np.abs(np.abs(u) - 4.6) < .55) & (v < .2) & (v > -2.8) | (np.abs(np.abs(u) - 4.2) < .9) & (np.abs(v + .5) < .5), 'b0d0f8')]


def left_on(u, v):
    """A lantern that is still on."""
    v = -v
    glow = np.hypot(u, v + .4) < 7.2; ring_ = np.abs(np.hypot(u, v - 5.8) - 1.7) < .6; body_ = (np.abs(u) < 3.6) & (np.abs(v + .6) < 3.8); return '2c3c74', [(glow, '8c84a4'), (np.hypot(u, v + .4) < 5.6, 'd8b088'), (ring_, 'd89838'), (body_, 'fff0a0'), (oval(u, v, 0, -1, 1.3, 2.2), 'ffffff'), (body_ & (np.abs(u) > 2.7), 'd89838'), ((np.abs(u) < 4.8) & (np.abs(v + 4.9) < .9), 'd89838'), ((np.abs(u) < 4.6 - (v - 3) * 1.3) & (v > 2.8) & (v < 5), 'd89838')]


def finger_up(u, v):
    """A finger that points straight up. It is right."""
    palm = (np.abs(u) < 5.4) & (v > -.6) & (v < 6.6); fing = [seg(u, v, (x, 1), (x, 3.4), 1.7) for x in (-1.4, 1.6, 4.4)]; index = seg(u, v, (-4, 1), (-4, -9.4), 1.7); thumb = seg(u, v, (-5, 4), (.4, 4.4), 1.5); cuff = (np.abs(u - .2) < 6) & (v > 6.4) & (v < 10.4)
    return 'fff0b8', [(cuff, '3c68a0'), (cuff & (v < 7.6), '6ca0d0'), (palm | index | np.logical_or.reduce(fing), 'fcfcff'), (np.logical_or.reduce([seg(u, v, (x, -.6), (x, 3), .45) for x in (-2.8, .1, 3)]), '94a8c8'), (thumb, 'e4ecf8')]


def corrected(u, v):
    """A word on a blackboard, and somebody has crossed it out in red."""
    board = (np.abs(u) < 11) & (np.abs(v) < 7.6); inner = (np.abs(u) < 9.8) & (np.abs(v) < 6.4); chalk = np.logical_or.reduce([np.abs(v - y - .9 * np.sin(u * 1.9)) < .7 for y in (-2.4, 2.4)]) & (np.abs(u) < 7.4) & inner & ((v < 0) | (u < 2)); red_ = seg(u, v, (-8.4, .4), (8.4, -5), .9)
    return 'f0d8a8', [(board, 'a87848'), (inner, '24483c'), (chalk, 'f8fcf4'), (red_, 'e84c70')]


def two_halves(u, v):
    """One pillow and a seam exactly in its middle."""
    q = (np.abs(u) / 10.4) ** 3.4 + (np.abs(v - .6) / 6.6) ** 3 < 1; ear = np.logical_or.reduce([oval(u, v, 9.4 * a, .6 + 5.4 * b, 2.2, 1.8) for a in (-1, 1) for b in (-1, 1)]); seam = (np.abs(u - .9 * np.sign(np.sin(v * 2.2))) < 1.0) & (np.abs(v - .6) < 5.6)
    return '3c4474', [(q | ear, 'fcfcff'), ((q | ear) & (v > 4), 'c4cce8'), (seam, '34b0a8')]


def very_folded(u, v):
    """A napkin like a swan. It took somebody an hour, and nobody has asked for it."""
    body = (v > -1) & (v < 8.6) & (np.abs(u + 1) < 9.6 - .5 * np.abs(v - 5)); wing = (v > -5.6 + .7 * np.abs(u + 5)) & (v < 4) & (u < 2.6) & (u > -11); neck = seg(u, v, (6, 4), (8, -3), 1.7) | seg(u, v, (8, -3), (5.6, -8), 1.6); head = seg(u, v, (5.6, -8), (8.4, -7.4), 1.5); beak = seg(u, v, (9.6, -7), (11.6, -6.2), .8)
    return '7c60a0', [(body, 'f4ece4'), (neck | head, 'fffcf4'), (wing, 'ffffff'), (wing & (np.abs((u - v) % 4 - 2) < .5), 'c4b4d4'), (beak, 'f0a83c')]


def pass_it(u, v):
    """The salt, and two hands that want it."""
    pot_ = (np.abs(u) < 3.6 + .1 * v) & (v > -4) & (v < 7.4); top = oval(u, v, 0, -4.6, 3.8, 2.6); hole = np.logical_or.reduce([oval(u, v, x, -5.4, .6, .6) for x in (-1.5, 0, 1.5)]); a = seg(u, v, (-12, 3), (-6, 1), 1.9); b = seg(u, v, (12, 3), (6, 1), 1.9)
    return 'fce0a8', [(a, '8a4e32'), (b, 'f8cfa8'), (a & (u < -9.4), '3478c8'), (b & (u > 9.4), 'd8564c'), (pot_, 'fcfcff'), (pot_ & (u > 1.6), 'c8d0e4'), (top, 'b0b8d0'), (hole, '3c3454')]


def in_a_sock(u, v):
    """A bell that wears a sock."""
    v = -v; w = np.interp(v, (-3, 0, 4, 6.4, 7.4), (7.4, 6, 4.8, 3, .8)); a = (np.abs(u) < w) & (v > -3) & (v < 7.4); cuff = rounded(u, v, 0, -3.8, 8.4, 2.2, 1.4) > 0
    return 'c8dcf4', [(oval(u, v, 0, -7.4, 2.2, 1.8), '503c4c'), (a, 'a870b0'), (a & (np.abs((v + .3 * np.abs(u)) % 4 - 2) < .8), 'f4d068'), (cuff, 'fcf8f0'), (cuff & (np.abs(u % 2.4 - 1.2) < .4), 'c0b4c8'), (oval(u, v, 0, 8.6, 1.8, 1.4), 'fcf8f0')]


def goes_up(u, v):
    """A cabin on its rope, and somebody's rucksack looks out of it."""
    rope = np.abs(v + 9 - .22 * u) < .7; arm = (np.abs(u) < .8) & (v < -2.4) & (v > -9.4); house_ = rounded(u, v, 0, 3, 9, 6.4, 2.6) > 0; roof_ = rounded(u, v, 0, -3.2, 10, 1.6, 1) > 0; pane = (np.abs(np.abs(u) - 4) < 3) & (v > -.4) & (v < 4); return 'fce8c8', [(rope, '3c3454'), (arm, '3c3454'), (house_, 'd89c38'), (house_ & (v > 6), 'a06c28'), (roof_, '6c4038'), (pane, '2c4c80'), (oval(u, v, 4, 3.2, 2.6, 2.6) & pane, 'c08050')]


def one_hook(u, v):
    """Three hooks. Only one of them is ever used."""
    v = -v; board_ = rounded(u, v, 0, 5, 12, 2.4, 1) > 0; hook = np.logical_or.reduce([np.abs(np.hypot(u - x, v - .6) - 1.7) < .7 for x in (-8, 0, 8)]) | np.logical_or.reduce([(np.abs(u - x) < .7) & (v > 2) & (v < 4) for x in (-8, 0, 8)]); hat = oval(u, v, 0, -3.6, 5, 4.2) & (v > -5); brim = rounded(u, v, 0, -5.6, 6, 1.6, 1.4) > 0
    return 'f0dcc0', [(board_, '8c5840'), (hook, 'd0a040'), (hat, '3c8c80'), (brim, 'fcf4e4'), (oval(u, v, 0, 1, 1.8, 1.6), 'fcf4e4')]


def still_busy(u, v):
    """A ship in a bottle, and both are smaller than the thumb of the one who builds it."""
    v = -v; belly = rounded(u, v, 2.4, 0, 9, 6, 4) > 0; neck = rounded(u, v, -8.4, 0, 4, 2, .8) > 0; lip = rounded(u, v, -12, 0, .9, 2.8, .6) > 0; hull_ = (v > -3.8) & (v < -.8) & (np.abs(u - 3) < 4.6 + .5 * (v + .8)); mast = (np.abs(u - 3) < .5) & (v > -1) & (v < 4.4); sail_ = (u > 3.4) & (v > .2) & (v < 4) & (u < 7.4 - .7 * (v - .2))
    return 'f8e8c0', [(neck, '58a890'), (belly, '88ccac'), (belly & (v > 3.4) & (np.abs(u) < 6), 'e8fcec'), (lip, '2c7868'), (hull_, '94583c'), (mast, '5c3828'), (sail_, 'fcf8ec'), ((v > -5) & (v < -3.8) & belly, 'e0c488')]


def shoes_off(u, v):
    """Two slippers in front of a door. Whoever wants to come in takes off their shoes."""
    v = -v; door = rounded(u, v, 0, 2.6, 5.2, 8.6, .8) > 0; pane = rounded(u, v, 0, 5.4, 2.6, 3.4, .6) > 0; shoe = lambda x: (rounded(u, v, x, -9.6, 3.6, 1.9, 1.8) > 0) | (np.hypot(u - x + 1.8, v + 8.6) < 2.2); hole = lambda x: np.hypot((u - x - 1.6) / 1.7, (v + 8.6) / .9) < 1
    return 'f8ecd0', [(door, 'a86c48'), (pane, 'ffdc90'), (np.hypot(u - 3.7, v - .4) < .8, 'f0c040'), (shoe(-4.6), 'a078b8'), (shoe(4.6), 'a078b8'), (hole(-4.6), '4c2c5c'), (hole(4.6), '4c2c5c'), (np.hypot(u + 7, v + 7.4) < 1.1, 'fcf4e0'), (np.hypot(u - 2.2, v + 7.4) < 1.1, 'fcf4e0')]


def kept_free(u, v):
    """A cushion with a hollow, and over it a small sign: somebody will want to sit here."""
    v = -v; seat = rounded(u, v, 0, -4.6, 9.4, 4.4, 2.4) > 0; hollow = np.hypot(u / 5.4, (v + 2.2) / 1.9) < 1; sign = rounded(u, v, 0, 6.2, 5.8, 3, .8) > 0
    return 'f4e4c4', [(seat, '2c7c8c'), (seat & (v > -2), '54a8b0'), (hollow, '185464'), (sign, 'fffcf0'), *[((np.abs(v - y) < .55) & (np.abs(u + d) < w), '4c5878') for y, w, d in ((7.4, 3.8, 0), (5.2, 2.4, 1.2))], ((np.abs(np.abs(u) - 4.8) < .4) & (v > -.2) & (v < 3.4), 'c49a50')]


def two_cups(u, v):
    """Two cups of tea on one saucer, and one of them is always fresh."""
    v = -v; cup = lambda x: (v > -6 + .16 * (u - x) ** 2 * (v < -2)) & (v < 2.4) & (np.abs(u - x) < 4); ear = lambda x, s: (np.hypot(u - x - 4.6 * s, v + 1) < 2.4) & (np.hypot(u - x - 4.6 * s, v + 1) > 1.2); steam = (np.abs(u - 4.8 - .9 * np.sin(v * 1.1)) < .6) & (v > 4) & (v < 10.4); s2 = (np.abs(u - 7 - .9 * np.sin(v * 1.1 + 1)) < .6) & (v > 4) & (v < 8.6)
    return 'e4e8fc', [(np.hypot(u / 12, (v + 7.4) / 1.8) < 1, '3c4c88'), (ear(-5, -1), '5c84c4'), (ear(5, 1), 'c88c40'), (cup(-5), '5c84c4'), (cup(5), 'e8b458'), ((np.hypot((u + 5) / 3.4, (v - 1.8) / .8) < 1) | (np.hypot((u - 5) / 3.4, (v - 1.8) / .8) < 1), '7c4424'), (steam | s2, '94a4d8')]


def eleven(u, v):
    """A very large hand waves, and on its forefinger sits a very small hat."""
    v = -v; bar = lambda x0, y0, x1, y1, r: np.hypot(u - x0 - np.clip(((u - x0) * (x1 - x0) + (v - y0) * (y1 - y0)) / ((x1 - x0) ** 2 + (y1 - y0) ** 2), 0, 1) * (x1 - x0), v - y0 - np.clip(((u - x0) * (x1 - x0) + (v - y0) * (y1 - y0)) / ((x1 - x0) ** 2 + (y1 - y0) ** 2), 0, 1) * (y1 - y0)) < r
    hand = (rounded(u, v, 0, -3, 4.8, 4.8, 2.4) > 0) | bar(-3.6, 1, -5.4, 6.4, 1.5) | bar(-1.2, 2, -1.2, 9, 1.5) | bar(1.6, 2, 2.4, 8.2, 1.5) | bar(4, 0, 6, 5.4, 1.4) | bar(-4, -4, -8.4, -.4, 1.5); cuff = rounded(u, v, 0, -10, 5.4, 2.6, .8) > 0; rim = rounded(u, v, 0, -7.8, 6, 1.1, .8) > 0
    return 'bce0f4', [(hand, 'f0b898'), (cuff, '4c8c5c'), (rim, 'fcf4dc'), (rounded(u, v, -1.2, 10.4, 3.4, .7, .5) > 0, 'e0a030'), (rounded(u, v, -1.2, 11.8, 1.8, 1.4, .6) > 0, 'e0a030'), (bar(-3, -2, 3, -1, .4), 'c88470')]


def one_nose(u, v):
    """Three blankets, one above the other, and out of them looks a nose."""
    v = -v; b = lambda y, w: rounded(u, v, 0, y, w, 3.2, 1.4) > 0; ch = lambda y: b(y, 9.4) & ((np.floor(u / 3) + np.floor(v / 3)) % 2 == 0)
    return 'f8dcb0', [(np.hypot(u, v - 6) < 6.4, 'c88c64'), (rounded(u, v, 0, 10.4, 6.6, 2.4, 2) > 0, '3c3050'), (np.hypot(u - 2.6, v - 7.4) < .9, '241c30'), (np.hypot(u + 2.6, v - 7.4) < .9, '241c30'), (b(1.6, 8), 'a888bc'), (b(-3.4, 9), 'e0b048'), (b(-8.4, 10), '4c988c'), (np.hypot(u, v - 5) < 1.5, 'a86c4c')]


def number_399(u, v):
    """A hanger, and below it a label with a number."""
    v = -v; seg = lambda x0, y0, x1, y1, r: np.hypot(u - x0 - np.clip(((u - x0) * (x1 - x0) + (v - y0) * (y1 - y0)) / ((x1 - x0) ** 2 + (y1 - y0) ** 2), 0, 1) * (x1 - x0), v - y0 - np.clip(((u - x0) * (x1 - x0) + (v - y0) * (y1 - y0)) / ((x1 - x0) ** 2 + (y1 - y0) ** 2), 0, 1) * (y1 - y0)) < r
    hook = (np.abs(np.hypot(u, v - 9.4) - 2.6) < .8) & ~((u < 0) & (v < 9.4)) | seg(0, 4.4, 0, 6.8, .8); wood = seg(0, 4.4, -10, -.6, 1.3) | seg(0, 4.4, 10, -.6, 1.3) | seg(-10, -.6, 10, -.6, 1); L = [(hook, '7c84a0'), (wood, 'a8703c'), (rounded(u, v, 0, -7, 7.4, 4, 1) > 0, 'fff4d8')]
    for x, d in ((-4.4, 3), (0, 9), (4.4, 9)): L += [(seg(x - 1.1, y, x + 1.1, y, .5), '4c3060') for y in (-4.6, -7, -9.4)] + [(seg(x + 1.2, -4.6, x + 1.2, -9.4, .5), '4c3060')] + ([(seg(x - 1.2, -4.6, x - 1.2, -7, .5), '4c3060')] if d == 9 else [])
    return 'c8a8cc', L


def both_ends(u, v):
    """A dog so long that he needs two stickers. This one has the front."""
    v = -v; el = lambda x, y, a, b: np.hypot((u - x) / a, (v - y) / b) < 1
    return 'b4d0e4', [(rounded(u, v, 5, -4, 12, 4, 3.4) > 0, 'd8a874'), ((np.abs(u - 5) < 1.6) & (np.abs(v + 4) < 4), 'e8c050'), ((np.abs(u - 10) < 1.4) & (np.abs(v + 4) < 4), '4c988c'), (el(-4, 2, 5, 4.6), 'd8a874'), (el(-9, .4, 4.6, 2.4), 'd8a874'), (el(-13, 1.2, 1.4, 1.3), '241c30'), (el(-1, .4, 2, 4.6), '8c5434'), (el(-6, 3.4, .8, 1.1), '241c30'), (rounded(u, v, -4, -8.6, 3.4, 1.4, 1) > 0, 'a86c44')]


STICKERS = {'carpet': one_nose, 'costumes': number_399, 'porch': both_ends, 'tallorder': eleven, 'lamps': two_cups, 'carfour': shoes_off, 'carnine': kept_free, 'bottleneck': still_busy, 'slope': in_a_sock, 'cable': goes_up, 'huts': one_hook, 'slag': a_bell, 'pattern': first_plan, 'cooling': left_on, 'deck': finger_up, 'lecture': corrected, 'corridor': two_halves, 'concord': very_folded, 'table': pass_it, 'gangway': two_bowls, 'avenue': for_everybody, 'bakery': with_soap, 'pass': after_you, 'plot': two_labels, 'hedge': two_necks, 'hall': for_it, 'shelf': moved_out, 'lane': on_the_wire, 'noon': high_noon, 'supper': still_warm, 'post': on_its_way, 'waiting': still_free, 'house': tiptoe, 'fair': top_tent, 'jokes': straight_face, 'picnic': carrier, 'shore': almost_there, 'paint': brushed, 'kitchen': two_loaves, 'crystal': tuned, 'doors': doorway, 'noses': nose, 'july': shade, 'parcel': tentacle, 'mail': asleep, 'freight': barrel, 'square': ruler, 'alley': bucket, 'office': stamped, 'basic': hopper, 'fire': flame, 'wild': paw, 'ritual': bell, 'clockwork': cog, 'neon': bolt, 'shadow': nightcap, 'illusion': mask, 'mesmer': bubble, 'forest': mushroom, 'earth': shovel, 'frost': flake, 'storm': umbrella, '': smile}
LIDS |= acts.merged('LIDS'); STICKERS |= acts.merged('STICKERS')


def lid(name):
    s = Sheet(W, H); x, y = grid(W, H); d = body(x, y, 2); f = front(x, y, 0, 14, 2); paint, rim = R(LIDS[name][0]), LIDS[name][1]
    grain = noise(H, W, 60, 4, 7) - .5; speck = np.random.default_rng(5).random((H, W))
    side = (f > 0) & (d <= 0)
    s.put(side, paint, .34 + .10 * grain - .10 * step(y, 112, 120)); low = side & (f < 2.6); s.put(low, rim, np.full(x.shape, .62) + .2 * grain)
    h = 7 * step(d, 0, 9) - 2.6 * step(d, 13, 16) + 2.6 * step(d, 19, 22) + 2 * grain        # a raised edge and a groove inside
    h = h - 5 * np.exp(-(((x - 40) / 13) ** 2 + ((y - 84) / 9) ** 2))                         # the dent goes into the lid
    v = light(h, .2) + .07 * grain + .10 * (step(x * .5 - y, -40, 110) - .5)
    on = d > 0; s.put(on, paint, v)
    sheen = on & (d > 22) & (abs(x - 1.1 * y - 178) < 7) | on & (d > 22) & (abs(x - 1.1 * y - 194) < 2.4); s.put(sheen, paint, v + .13)
    if name == 'picnic': q = (x // 15 % 2 + y // 15 % 2); s.put(on & (q == 0), R('8c6c80 bca0ac e4ccd0 f8e8e4 fff8f0 ffffff'), v + .06); s.put(on & (q == 2), paint, v - .13)          # it is a tablecloth, too
    s.put(on & (d < 2.4), rim, light(h, .3) + .05)
    chips = on & (d < 5.2) & (noise(H, W, 9, 2, 21) > .66); s.put(chips, TIN, light(h, .2) + .06)          # the lacquer has come off
    r = np.random.default_rng(9)
    for _ in range(9):                                                                         # small scratches of a long life
        a, b, n, q = r.uniform(30, 260), r.uniform(22, 88), int(r.integers(5, 15)), r.uniform(-.6, .6)
        for i in range(n):
            X, Y = int(a + i), int(b + i * q)
            if d[Y, X] > 6: s.a[Y, X, :3] = paint[4]
    if name == 'wild':
        for k in range(4):                                                                     # something with claws wanted it
            for i in range(34):
                X, Y = int(66 + k * 11 + i * .5), 28 + i + k * 2
                if d[Y, X] > 8: n = 3 if 5 < i < 28 else 1; s.a[Y, X:X + n, :3] = TIN[4]; s.a[Y, X - 1, :3] = paint[0]
    # the sticker, put on in a hurry
    cx, cy, k, a = 226, 52, 1.55, -9; u, w = turned(x, y, cx, cy, a, k); paper, pic = STICKERS[name](u, w); shape = rounded(u, w, 0, 0, 18, 17, 5)
    u2, w2 = turned(x + 2, y - 2, cx, cy, a, k); s.a[(rounded(u2, w2, 0, 0, 18, 17, 5) > 0), :3] = paint[0]
    s.flat(shape > 0, 'f6ecd4'); s.a[(shape > 0) & (shape < .8) & (w > 0), :3] = hexc('c8b69c'); inner = shape > 1.9; s.flat(inner, paper)
    for m, c in pic: s.flat(m & inner, c)
    peel = (shape > 0) & (u - w * 1. > 28); s.flat(peel, 'd8c8ac'); s.flat((shape > 0) & (abs(u - w - 28) < .9), '8c7870')
    return s.outline()


def inner():
    """The lid from inside, leaning back behind the tin."""
    s = Sheet(W, 14); x, y = grid(W, 14); d = rounded(x, y, W / 2, 16, 141, 15, 9); s.put(d > 0, TIN, .30 + .30 * (d < 2.4) + .10 * (noise(14, W, 30, 3, 4) - .5) + .12 * x / W); return s.outline()


def strap():
    """The leather strap with its buckle, all that keeps the tin shut."""
    w = 44; s = Sheet(w, H); x, y = grid(w, H); m = (abs(x - 22) < 11) & (y > 1) & (y < 122); grain = noise(H, w, 12, 3, 2) - .5
    v = .52 + .22 * grain - .12 * (abs(x - 22) > 9.4) + .12 * (x > 29) * (x < 31) - .22 * step(y, 103, 108) + .14 * np.exp(-((y - 8) / 4) ** 2)
    s.put(m, LEATHER, v)
    for Y in range(5, 118, 6): s.a[Y:Y + 3, 13:14, :3] = s.a[Y:Y + 3, 30:31, :3] = hexc('ecb880')
    for Y in (20, 32, 44): s.a[Y:Y + 3, 20:23, :3] = hexc('2e1620'); s.a[Y + 3, 20:23, :3] = hexc('cc8a54')
    d = rounded(x, y, 22, 78, 18, 15, 6); ring = (d > 0) & (d < 5.6); s.put(ring, BRASS, light(3 * np.sqrt(np.clip(1 - ((d - 2.8) / 2.9) ** 2, 0, 1)), .3))
    s.a[(d >= 5.6) & (d < 7) & m, :3] = hexc('2e1620'); t = (abs(x - 22) < 1.9) & (y > 62) & (y < 90); s.put(t, BRASS, .5 + .2 * (x > 22)); s.a[90, 20:24, :3] = hexc('4a2618')
    loop = (abs(x - 22) < 13) & (abs(y - 100) < 3.4); s.put(loop, LEATHER, .62 - .25 * (y > 101)); return s.outline()


RIVET, FACE = 68, 48                             # a rivet, and the picture of its skill in it


def rivet(rare=False, back=False):
    s = Sheet(RIVET, RIVET); x, y = grid(RIVET, RIVET); c = RIVET / 2; r = np.hypot(x - c, y - c); a = np.arctan2(y - c, x - c); metal = BRASS if rare else IRON
    edge = 32 - (1.9 * (np.cos(a * 22) > .1) if rare else 0); on = r < edge
    if back:
        h = 5 * np.sqrt(np.clip(1 - (r / 34) ** 2, 0, 1)) + 9 * step(-r, -10, -7); s.put(on, metal, light(h, .2) - .08); return s.outline()
    h = 9 * step(-r, -33, -27.5) - 7 * step(-r, -27, -23.5); s.put(on, metal, light(h, .35)); s.put(r < 24.2, IRON, np.full(x.shape, .1)); return s.outline()


def parts():
    """Seven crooked splinters of a rivet, each a little different."""
    out = []; r = np.random.default_rng(6)
    for i in range(7):
        s = Sheet(13, 11); x, y = grid(13, 11); n = 4 + i % 2; a = (np.arange(n) + r.uniform(-.28, .28, n)) * 2 * np.pi / n + i
        q = np.stack([6.5 + np.cos(a) * r.uniform(4.2, 5.8, n), 5.5 + np.sin(a) * r.uniform(3.6, 4.8, n)], 1); m = np.zeros(x.shape, bool)
        for k in range(n):                                                                     # a fan of triangles, so that it may be hollow
            u, v, w = np.array([6.5, 5.5]), q[k], q[(k + 1) % n]; side = lambda f, g: (g[0] - f[0]) * (y - f[1]) - (g[1] - f[1]) * (x - f[0]) >= -.01
            m |= side(u, v) & side(v, w) & side(w, u)
        b = r.uniform(-.5, .5); s.put(m, IRON, np.where((x - 6.5) * (b + .5) + (5.5 - y) > 0, .84, .46) - .14 * (y > 8)); out.append(s.outline())
    return out


def sandwich():
    """Half a cheese sandwich, with a bite missing."""
    s = Sheet(42, 36); x, y = grid(42, 36)
    slice_ = lambda dy: (x > 3) & (y - dy < 22) & (y - dy > 3 + (x - 3) * .56)                 # half of a square of bread
    for k in range(9, 6, -1): s.flat(slice_(k), '9a5a30')
    s.flat(slice_(6), 'e4bc84'); s.flat(slice_(5) | slice_(4) | (x > 7) & (x < 11) & (y > 24) & (y < 30), 'f4b830'); s.flat(slice_(3), 'ffe070'); s.flat(slice_(2), '9a5a30'); s.flat(slice_(0), 'c08044')
    crumb = slice_(0) & (x > 5) & (y < 20.2) & (y > 5.6 + (x - 3) * .56); s.flat(crumb, 'f4dcae'); s.flat(crumb & (noise(36, 42, 6, 2, 8) > .58), 'e0bc88')
    bite = (np.hypot(x - 33, y - 20) < 6) | (np.hypot(x - 27, y - 27) < 5.4) | (x > 30); s.a[bite] = 0; return s.outline()


def cube():
    """Scrap: ten parts pressed together, the splinters still show."""
    s = Sheet(24, 24); x, y = grid(24, 24); u = x - 12
    top = (abs(u) / 9 + abs(y - 8) / 4.6 < 1); left = (u < 0) & (u > -9) & (y - 8 > u * -.0 + (9 + u) * .51) & (y - 8 < (9 + u) * .51 + 9.4) & ~top; right = (u >= 0) & (u < 9) & (y - 8 > (9 - u) * .51) & (y - 8 < (9 - u) * .51 + 9.4) & ~top
    crack = noise(24, 24, 7, 2, 14); f = (np.floor(crack * 7) % 2) * .16; seam = abs(crack * 7 - np.round(crack * 7)) < .09
    for m, v in ((top, .84), (right, .62), (left, .36)): s.put(m, IRON, v + f - .08 - .22 * seam)
    return s.outline()


def main():
    names = acts.built(LIDS); lids = [lid(n) for n in names]; items = [('tinBase', base()), ('tinInner', inner()), ('tinStrap', strap()), ('rivetIron', rivet()), ('rivetBrass', rivet(True)), ('rivetBack', rivet(back=True)), ('rivetBrassBack', rivet(True, True)), ('tinSandwich', sandwich()), ('scrapCube', cube())]
    items += [(f'part{i}', p) for i, p in enumerate(parts())]; wide = 2 * W + 2; tall = (len(lids) + 2) // 2 * (H + 1); at = {}
    sheet = np.zeros((tall + 200, wide, 4), np.uint8)
    for i, im in enumerate(lids + [items[0][1]]): X, Y = i % 2 * (W + 1), i // 2 * (H + 1); sheet[Y:Y + H, X:X + W] = im; at[(names + ['base'])[i]] = (X, Y, W, H)
    X, Y, row = 0, tall, 0
    for n, im in items[1:]:
        h, w = im.shape[:2]
        if X + w > wide: X, Y, row = 0, Y + row + 1, 0
        sheet[Y:Y + h, X:X + w] = im; at[n] = (X, Y, w, h); X += w + 1; row = max(row, h)
    sheet = sheet[:Y + row]; Image.fromarray(sheet).quantize(255, method=Image.Quantize.FASTOCTREE, dither=Image.Dither.NONE).save(f'{HERE}/../assets/tin.png', optimize=True)
    rect = lambda q: '{X: %d, Y: %d, Width: %d, Height: %d}' % q
    go = ['// Code generated by art/tin.py. DO NOT EDIT.', '', 'package main', '', 'import rl "github.com/gen2brain/raylib-go/raylib"', '', '// The places in the sheet of the lunch tin.', 'var (', f'tinBase = rl.Rectangle{rect(at["base"])}']
    go += [f'{n} = rl.Rectangle{rect(at[n])}' for n, _ in items[1:] if not n.startswith('part')] + [')', '', '// tinLids are the lids by the set of their area. The one without a name fits everywhere.', 'var tinLids = map[string]rl.Rectangle{'] + [f'"{n}": {rect(at[n])},' for n in names] + ['}', '', '// scrapParts are the splinters of a rivet.', 'var scrapParts = [...]rl.Rectangle{'] + [rect(at[f'part{i}']) + ',' for i in range(7)] + ['}', '',
        '// The notches for the parts in the front of the tin.', 'const (', f'slotLeft = {W // 2 - SLOTS * SLOT // 2 + (SLOT - SLOT_W) // 2}', f'slotApart = {SLOT}', f'slotW = {SLOT_W}', f'slotTop = {SLOT_Y}', f'slotH = {SLOT_H}', ')', '']
    open(f'{HERE}/../tinart.go', 'w').write('\n'.join(go)); print(sheet.shape, os.path.getsize(f'{HERE}/../assets/tin.png') // 1024, 'KB')


if __name__ == '__main__': main()
