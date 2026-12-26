"""Paints the layers of the places of the fifth act with the tools of Low Tide: python3 art/scene_depot.py [place] [layer]

moonaisle    shelves without an end, and between two of them a moon in brown paper that shines through every tear
dreamaisle   dreams in jars, and the shelves breathe
cellar       thousands of crates, all with the same label, under old vaults
drawer       the letter A: the shelves have turned round and are a coat, seen from inside

Everything is grey, clean and quiet. The end of the red cloth on the floor is the only colour and shows the way. Each
place has a second sky, <place>_home_far, for the time after somebody has brought back what belongs somewhere else.
"""
import sys
import numpy as np
import scene_low as low
from clock import disc, drum
from depot import STORE, label
from paper import feather
from raster import bezier, crag, rot, slab
from scene import C, W, clamp, noise, over, ramp, save
from scene_low import H, XX, YY, finish, glow, sky, soft

low.SEA = STORE
low.SCRIPT = 'scene_depot.py'
VX, VY = 360., 178.
CLOTH = ('6c1428', 'a82434', 'dc3c3c', 'f87858')


def walls(cols, rows, lean, seed, bend=None):
    """Two walls of shelves that meet far away. Returns for every pixel whether it is wall, how far away it is, which
    cell of the shelf it shows and where in that cell it lies. lean: how fast the gap between them opens upwards."""
    u, v = XX - VX, YY - VY; edge = np.where(v < 0, 14 - v * lean, 14 + v * 1.75)                     # where the wall begins, seen from the middle
    wall = np.abs(u) > edge; e = np.maximum(np.abs(u) / 1.62, 2.5); dep = 420 / e; y = v / e * 1.2
    if bend is not None: y = y + bend(dep, y, np.sign(u))
    a, b = dep * cols, (y + .55) * rows; side = (u > 0) * 1; r = np.random.default_rng(seed).random((2, 240, 60, 6))
    ci, ri = np.floor(a).astype(int) % 240, np.floor(b).astype(int) % 60; return dict(wall=wall, dep=dep, y=y, f=a % 1, g=b % 1, r=r[side, ci, ri], col=np.floor(a), row=np.floor(b), side=side)


def boxed(s, tones, wide=.80, tall=(.45, .85), empty=.07):
    """A crate in every cell: its front, a lit edge, a label, and the dark above it."""
    f, g, r = s['f'], s['g'], s['r']; w = wide * (.80 + .20 * r[..., 1]); hgt = tall[0] + (tall[1] - tall[0]) * r[..., 2]; x = np.abs(f - .5) * 2; full = r[..., 0] > empty
    t = np.array([[C(c) for c in q] for q in tones])[(r[..., 3] * len(tones)).astype(int).clip(0, len(tones) - 1)]                  # dark, middle, light
    c = np.broadcast_to(C('161c2c'), t.shape[:2] + (3,)).copy(); c = np.where((g < .5)[..., None], c, c * 1.25)
    m = full & (x < w) & (g > .93 - hgt) & (g < .93); top = m & (g < .93 - hgt + .07); c[m] = t[m][:, 1]; c[top] = t[top][:, 2]; edge = m & ((x > w - .10) | (g > .87)); c[edge] = t[edge][:, 0]
    seam = m & ~top & ~edge & (np.abs((g - .93 + hgt) / hgt % .34 - .17) < .022) & (r[..., 4] > .4); c[seam] = t[seam][:, 0]
    lab = m & (x < w * .42) & (np.abs(g - .93 + hgt * .52) < .10); c[lab] = C('f4f0e0'); ink = lab & (np.abs(g - .93 + hgt * .52) < .024) & (x < w * .3); c[ink] = C('5c6480')
    post = (f < .07) | (f > .95); board = g > .93; c[board] = C('8c98ac'); c[board & (g < .955)] = C('c8d2dc'); c[post] = C('5c6880'); c[post & (f < .03)] = C('a4b0c0'); return c


def join(s, c, mist, reach=34., power=.6):
    """Shelves fade into the haze with their distance."""
    k = clamp(1 - s['dep'] / reach)[..., None] ** power; return c * k + mist * (1 - k)


def cloth(img, x0, wave=0.):
    """The end of the red cloth: it comes from far away and lies on the floor."""
    v = YY - VY; d = 60 / np.maximum(v, 1); c = VX + (x0 + 5 * np.sin(d * 1.7) + wave) * v / 60; w = 3.4 * v / 60 + .5; q = np.abs(XX - c) / w; m = (q < 1) & (v > 7); s = clamp(.5 + .5 * np.sin(XX / 2.2 + d * 5)); img[m] = ramp(s, [(i / 3, k) for i, k in enumerate(CLOTH)])[m]


def floor(img, mist, col):
    v = YY - VY; m = (v > 0); z = 420 / np.maximum(v / 1.9 * 1.0 + 3, 3); k = clamp(1 - z / 40)[..., None]; u = (XX - VX) * z / 90; t = ((np.floor(u) + np.floor(z * .8)) % 2) * .06
    c = C(col) * (1 + t[..., None]); img[m] = (c * k + mist * (1 - k))[m]


# ---------------------------------------------------------------- what is far away

GREYS = [('4c586c', '7c8a9e', 'b4c0cc'), ('58606c', '8c929c', 'c4c8cc'), ('3c4a60', '66788e', '9cb0c0'), ('686460', '9a948c', 'ccc4b8'), ('50606c', '84969e', 'bcccd0')]


def parcel(img, x, y, r, light=1.):
    """The second moon in brown paper: folds, tears that shine, string and a bow."""
    d = np.hypot(XX - x, YY - y); glow(img, x, y, r * 2.6, 'fff4c8', .42 * light); glow(img, x, y, r * 1.4, 'fff8d8', .30 * light); rag = r * (1 + .025 * np.sin(np.arctan2(YY - y, XX - x) * 9)); m = d < rag
    rnd = np.random.default_rng(4); px, py = rnd.uniform(-1.1, 1.1, (2, 46)) * r; dd = np.hypot((XX - x)[..., None] - px, (YY - y)[..., None] - py); near2 = np.partition(dd, 1, -1); i = dd.argmin(-1); crease = near2[..., 1] - near2[..., 0]
    tone = rnd.random(46)[i]; lit = clamp(.44 + .30 * tone + .34 * ((XX - x) * .5 - (YY - y) * .8) / r - .30 * (d / r) ** 3); c = ramp(lit, [(0, '6c3c28'), (.35, 'a86c3c'), (.7, 'dca45c'), (1, 'fcdc94')]); img[m] = c[m]; img[m & (crease < 1.3)] = (c * 1.18 + .05)[m & (crease < 1.3)]
    tear = (noise(H, W, 26, 3, 9) - .5) * 9; s = m & (crease < 2.3 + tear.clip(0, 3)) & (noise(H, W, 30, 2, 12) > .57); img[s] = C('fffbe0'); halo = np.exp(-(crease / 5) ** 2) * m * (noise(H, W, 30, 2, 12) > .52); img += .30 * halo[..., None] * C('fff0b0')
    for ang in (.12, 1.69):                                                                                        # string, a little too tight
        q = np.abs((XX - x) * np.sin(ang) - (YY - y) * np.cos(ang) + 5 * np.cos(np.pi * d / r / 2) * (1 if ang < 1 else -1)); img[(q < 2.2) & (d < r + 1)] = C('2ca49c'); img[(q < .8) & (d < r + 1)] = C('a0f0dc')
    bx, by = x + 2, y - r + 3
    for s in (-1, 1):
        for a, b, w, h in ((s * 15, -8, 14, 8.6), (s * 11, 11, 5, 12)): q = np.hypot((XX - bx - a - (YY - by - b) * .3 * s) / w, (YY - by - b) / h); img[q < 1] = C('2ca49c'); img[(q < .62)] = C('18747c') if h < 10 else C('54c8b8'); img[(np.abs(q - .9) < .09) & (YY < by + b)] = C('a0f0dc')
    q = np.hypot(XX - bx, (YY - by) * 1.1); img[q < 6] = C('54c8b8'); img[q < 3] = C('a0f0dc')


def far_moonaisle(home=False):
    mist = C('d0d8e4') if not home else C('dce4f4'); img = sky((0, 'a8b4c8'), (.5, 'd0d8e4'), (.6, 'e4e8ec'), (1, 'a0a8b8')) if not home else sky((0, '34509c'), (.34, '7c98d4'), (.6, 'e0e4f4'), (1, 'a0b0d0'))
    if home: low.stars(img, 60, 120); glow(img, 360, 84, 120, 'e8f0ff', .35)
    s = walls(1.35, 5.2, .44, 3); c = boxed(s, GREYS); moonlight = np.exp(-(np.hypot(XX - 360, YY - 98) / 150) ** 2)[..., None]; c = c * (.74 + .46 * moonlight) + moonlight * C('fff0c0' if not home else 'c8dcff') * .10; c = join(s, c, mist, 30, .8)
    floor(img, mist, '8c98ac'); img = np.where(s['wall'][..., None], c, img)
    for x, y, a in ((250, 150, 1), (470, 150, -1)):                                                               # ladders that run along the shelves
        for q in (-3.4, 3.4): img[(np.abs(XX - x - q - (YY - y) * .10 * a) < 1.1) & (YY > y - 74) & (YY < y + 58)] = C('d8b078') * .9
        img[(np.abs(XX - x - (YY - y) * .10 * a) < 3.6) & (YY > y - 74) & (YY < y + 56) & (YY % 8 < 1.6)] = C('b08858')
    if not home: parcel(img, 360, 98, 48)
    else:                                                                                                          # it is gone, and a bit of its light has stayed in every shelf
        q = np.abs(YY - 26 - 7 * np.sin((XX - 300) / 13) - (XX - 360) * .10); img[(q < 1.5) & (np.abs(XX - 360) < 46)] = C('2ca49c')
    cloth(img, -9); finish(img, 'moonaisle' + '_home' * home, 1.1, .14)


def far_dreamaisle(home=False):
    bend = lambda dep, y, s: .16 * np.sin(dep * .9 + y * 1.3) * clamp(dep / 4)                                    # one breath, held
    mist = C('b8b0cc') if not home else C('f0c8b8'); img = sky((0, '6c688c'), (.5, 'a8a0c0'), (.62, 'd0c4d4'), (1, '7c7898')) if not home else sky((0, '5c4c94'), (.4, 'c088b0'), (.62, 'fcd0b0'), (1, 'a87c98'))
    s = walls(2.7, 5.2, .40, 8, bend); f, g, r = s['f'], s['g'], s['r']; c = boxed(s, [('484460', '6c6884', '9c98b0'), ('545068', '7c7890', 'aca8bc')], empty=.62)
    x, y = (f - .5) * 2, (g - .60) / .33; jar = (r[..., 0] <= .62) & (r[..., 5] > .12); q = np.maximum(np.abs(x) / (.50 + .12 * r[..., 1]), np.abs(y)); body = jar & (np.abs(x) < .56 * np.sqrt(np.clip(1.06 - np.clip(-y, 0, 2) ** 4, 0, 1))) & (np.abs(y) < 1); lid = jar & (np.abs(x) < .36) & (y < -.94) & (y > -1.26)
    hue = np.array([C(k) for k in ('ffb850', 'ff9c74', 'f8a0c0', 'b8a4ff', '8cd8e8', 'ffe08c')])[(r[..., 3] * 6).astype(int).clip(0, 5)]; lit = (.60 + .40 * r[..., 4] if not home else 1.) * (r[..., 5] > .22)
    inner = np.exp(-((x / .42) ** 2 + ((y - .2) / .62) ** 2) * 1.5); jarc = hue * (.40 + .30 * (y + 1) / 2)[..., None] + inner[..., None] * (hue * .5 + .45) * (lit[..., None] if np.ndim(lit) else lit); c[body] = jarc[body]; rim = body & (np.abs(x) > .47); c[rim] = (hue * .5 + C('d8d8f0') * .4)[rim]
    shine = body & (np.abs(x + .30) < .06) & (np.abs(y + .1) < .5); c[shine] = C('ffffff'); c[lid] = C('a07858'); lab = body & (np.abs(x) < .28) & (np.abs(y - .55) < .15); c[lab] = C('f8f0e0')
    small = body & (((x * 2.6) ** 2 + ((y - .02) * 1.8 + .2 * np.sin(x * 9 + r[..., 1] * 9)) ** 2) < .10); c[small] = C('fffdf0')                       # something tiny floats in each
    warm = (jar * np.exp(-((x / 1.1) ** 2 + (y / 1.3) ** 2)) * .22)[..., None] * hue; c = np.where((jar & ~body & ~lid)[..., None], c + warm, c); c = join(s, c, mist, 26, .8)
    floor(img, mist, '6c6888' if not home else '9c7c98'); img = np.where(s['wall'][..., None], c, img); glow(img, 360, 170, 90, 'ffe0c0' if home else 'e8e0f0', .30)
    r2 = np.random.default_rng(3)
    for i in range(9 if not home else 16):                                                                        # what has got out drifts under the ceiling
        a, b, R = r2.uniform(306, 414), r2.uniform(10, 110), r2.uniform(2, 5) * (1.4 if home else 1); h = C(('ffd890', 'ffb8c8', 'c8b8ff', 'a8e8f0')[i % 4]); d = np.hypot(XX - a, YY - b); img += (np.exp(-(d / (R * 3)) ** 2) * .30)[..., None] * h; img[np.abs(d - R) < .8] = h; img[np.hypot(XX - a + R * .4, YY - b + R * .4) < 1] = 1.
    # the oldest crate, right at the back: hardly larger than a stool, and nothing around it
    img[(np.abs(XX - 372) < 7) & (np.abs(YY - 184) < 5)] = C('a87c54'); img[(np.abs(XX - 372) < 7) & (np.abs(YY - 179.4) < 1)] = C('e4bc88'); img[(np.abs(XX - 370) < 2.4) & (np.abs(YY - 184) < 1.4)] = C('fcf4e0')
    cloth(img, -12); finish(img, 'dreamaisle' + '_home' * home, .9, .18)


def far_cellar(home=False):
    mist = C('5c7c94') if not home else C('8cd4d8'); img = sky((0, '141c30'), (.5, '34485c'), (.62, '6c8ca0'), (1, '2c3c50')) if not home else sky((0, '103450'), (.5, '2c84a0'), (.62, 'b0f0e8'), (1, '2878a0')); v = YY - VY
    s = walls(1.9, 6.4, 1.0, 12); s['r'] = s['r'].copy(); s['r'][..., 1:3] = .8; s['r'][..., 0] = np.where(s['r'][..., 0] < .02, 0, 1); c = boxed(s, [('2c4460', '4c6c8c', '88acc4')], .92, (.70, .90))
    blue = (np.abs(s['f'] - .5) < .13) & (np.abs(s['g'] - .36) < .05); c[blue] = C('3c98c8'); c = join(s, c, mist, 30, .7); img = np.where((s['wall'] & (v > -10 - np.abs(XX - VX) * .40))[..., None], c, img)
    for k, (R, y0) in enumerate(((330, 120), (220, 128), (142, 138), (92, 148), (58, 158), (36, 166))[::-1]):     # one vault behind the other
        col = C('4c5868') * (.55 + .13 * k) if not home else C('3c7088') * (.62 + .12 * k); hz = clamp(1 - k / 5.5) * .75; col = col * (1 - hz) + mist * hz; th = 7 + 7 * k; d = np.hypot((XX - VX) / 1.12, (YY - y0) * 1.0); arch = (d > R) & (d < R + th) & (YY < y0); pier = (np.abs(np.abs(XX - VX) / 1.12 - R - th / 2) < th / 2) & (YY >= y0) & (YY < 214 + 6 * k)
        a = np.arctan2(YY - y0, XX - VX); stone = (np.abs((a * R / (9 + 3 * k)) % 1 - .5) > .45) & arch | (np.abs(((YY - y0) / (7 + 2 * k)) % 1 - .5) > .43) & pier; m = arch | pier; t = 1 + .16 * (noise(H, W, 9, 2, k) - .5) + .20 * np.clip((XX - VX) / 200, -1, 1) * np.where(YY < y0, 0, -1) + .12 * (d < R + 2.4)
        img[m] = (col * t[..., None])[m]; img[stone] = col * .66
    floor(img, mist, '4c6478' if not home else '2c8ca8')
    for x, y, r0 in ((360, 188, 20), (322, 192, 10), (400, 192, 11)):                                             # barrels at the end, and the middle one is as large as a house
        m = (np.abs(XX - x) < r0 * (1 - .18 * ((YY - y + r0 * .8) / r0) ** 2)) & (YY < y + 5) & (YY > y - r0 * 1.7); q = (XX - x) / r0; img[m] = (ramp(clamp(.4 + .4 * q), [(0, '4c3440'), (.6, '90644c'), (1, 'd09c6c')]) * .66 + mist * .34)[m]; hoop = m & ((np.abs(YY - y + r0 * .3) < 1.2) | (np.abs(YY - y + r0 * 1.2) < 1.2)); img[hoop] = C('a8bccc')
    lightw = (np.abs(np.sin(XX / 13 + 2.4 * np.sin(YY / 9)) * np.sin(YY / 7 + 1.7 * np.sin(XX / 17))) < .10) * np.interp(YY, [0, 60, 150], [1, .7, 0]); img += (lightw * (.10 if not home else .30))[..., None] * C('a0f0f0')      # water that nobody sees moves on the vault
    if home:                                                                                                       # it comes: first a trickle, then a wave, then everything
        t = YY - 196 - 3 * np.sin(XX / 21) - 5 * np.exp(-((XX - 360) / 60) ** 2); m = t > 0; w = ramp(clamp(.25 + .5 * noise(H * 3, W, 40, 3, 3)[::3] + .2 * np.sin(XX / 9 + YY / 2)), [(0, '106c9c'), (.5, '2cb0c8'), (1, 'b0f8f0')]); img[m] = w[m]; img[(np.abs(t) < 2.2)] = C('f0ffff')
    else: cloth(img, -10)
    glow(img, 360, 176, 80, 'c0f0f4', .22); finish(img, 'cellar' + '_home' * home, .7, .10)


def far_drawer(home=False):
    """Seen from inside a coat: shelves hang down like folds, rows of brass knobs, and at the top the collar lets in some light."""
    u, v = (XX - VX), YY - 30.; fold = 20 * np.sin(XX / 27 + YY / 90) + 9 * np.sin(XX / 11.5 - YY / 60); depth_ = .5 + .5 * np.cos(XX / 27 + YY / 90) * .8 + .1 * np.cos(XX / 11.5 - YY / 60)
    spread = 1 + v.clip(0) / 260; X = (u + fold * (v.clip(0) / 200)) / spread; Y = YY + 7 * np.cos(X / 40) - .0007 * X ** 2 * 1.0 + .1 * fold; cw, rh = 27, 21; a, b = X / cw + 40, Y / rh + 10; f, g = a % 1, b % 1; r = np.random.default_rng(9).random((90, 40, 4))[np.floor(a).astype(int) % 90, np.floor(b).astype(int) % 40]
    light = clamp(.20 + .62 * depth_ + .12 * (r[..., 0] - .5) - .20 * np.abs(u) / 360 * 0); c = ramp(light, [(0, '10142c'), (.35, '28345c'), (.7, '50648c'), (1, '94acc8')]); gap = (np.minimum(f, 1 - f) < .05) | (g > .93) | (g < .03); c[gap] = (c * .42)[gap]; lip = ~gap & (g < .12); c[lip] = (c * 1.3 + .02)[lip]
    lab = (np.abs(f - .5) < .24) & (np.abs(g - .36) < .11); c[lab] = (C('f4ecd8') * (.45 + .55 * light[..., None]))[lab]; ink = lab & (np.abs(g - .36) < .025) & (np.abs(f - .5) < .17); c[ink] = C('5c6080'); knob = np.hypot((f - .5) * cw, (g - .70) * rh) < 2.5; c[knob] = (C('e8b050') * (.45 + .6 * light[..., None]))[knob]
    ajar = r[..., 1] > (.86 if not home else .5); hue = np.array([C(k) for k in ('fff0b0', 'ffb0a0', '90e8e8', 'c8b0ff')])[(r[..., 2] * 4).astype(int).clip(0, 3)]; slit = ajar & (g > .90) & ~(np.minimum(f, 1 - f) < .04); c[slit] = hue[slit]; c += (ajar * np.exp(-((g - .95) / .22) ** 2) * (.26 if not home else .42))[..., None] * hue                              # in some of them there is still light
    img = c; top = YY - 26 + .0012 * u ** 2 * 1.0; col = top < 0; img[col] = ramp(clamp(-top / 30), [(0, 'fff4d0'), (1, 'a8b4d0')])[col]; img[np.abs(top) < 3] = C('d8a850'); glow(img, 360, 10, 150, 'fff0d0', .30)
    seam = np.abs(XX - VX - 6 * np.sin(YY / 40)) < 5.4 + YY / 60; m = seam & (YY > 30); img[m] = (img * .34)[m]                                       # where the coat is buttoned
    for y in (62, 104, 150): x = VX + 6 * np.sin(y / 40) - 9; d = np.hypot(XX - x, YY - y); img[d < 9] = C('6c3c28'); img[d < 7.6] = C('d89c48'); img[(d < 7.6) & (XX - x + y - YY > 5)] = C('fce08c'); img[(d < 3.4)] = C('b07434'); [img.__setitem__((np.hypot(XX - x - q, YY - y) < 1), C('4c2828')) for q in (-1.8, 1.8)]
    m = YY > 192 + 3 * np.sin(XX / 27); img[m] = ramp(clamp((YY - 192) / 60), [(0, '1c2440'), (1, '4c5c7c')])[m]
    ax, ay = 210, 112                                                                                             # A, and next to it an empty shelf where somebody sat
    for dx in (-15, 15): img[(np.abs(XX - ax - dx) < 1) & (YY > ay - 34) & (YY < ay - 18)] = C('c8d2dc')                # a plate as on every other shelf, on two short chains
    w_, h_ = np.abs(XX - ax), np.abs(YY - ay); img[(w_ < 24) & (h_ < 19)] = C('5c6880'); img[(w_ < 22) & (h_ < 17)] = C('a4b0c0'); img[(w_ < 19) & (h_ < 14.6)] = C('f8f0dc');  q = np.abs(XX - ax) - (YY - ay + 13) * .40; img[(np.abs(q) < 2.3) & (np.abs(YY - ay) < 11)] = C('3c3454'); img[(np.abs(YY - ay - 4) < 1.7) & (np.abs(XX - ax) < 6)] = C('3c3454')
    finish(img, 'drawer' + '_home' * home, 1.2, .26)


# ---------------------------------------------------------------- what stands around

def rack(seed, tall, dream=0):
    """The end of a shelf: what is in it is never lined up quite as well as the staff believes."""
    def paint(c):
        r = np.random.default_rng(seed); n = int(tall // 24); mats = ('shelf', 'crate', 'dim', 'core', 'brown')
        for x in (-22, 22):
            for z in (-9, 9): c.hull((x, tall / 2, z), slab(1.6, tall / 2, 1.6, .4), 'hoop')
        for j in range(n + 1):
            y = 5 + j * (tall - 7) / n; c.hull((0, y, 0), slab(23, 1.2, 10.4, .3), 'hoop'); label(c, (15, y, 11), rot('y', -90), 4, 1.6, 1)
            if j == n: break
            x = -19.
            while x < 15:
                w = r.uniform(4, 7.4); h = r.uniform(5, 9.4); k = r.random()
                if dream and k < .72: jar(c, (x + w, y + 1.2, 1), .72 + .1 * r.random(), int(r.integers(0, 4)))
                elif k < .86: c.hull((x + w, y + 1.4 + h, 0), slab(w - .5, h, 8, .5), mats[int(r.integers(0, 5))], R=rot('y', r.uniform(-7, 7))); label(c, (x + w, y + 1.4 + h, 8.6), rot('y', -90), min(w * .6, 3.4), 2)
                x += 2 * w + r.uniform(.4, 2)
    return 64, tall + 12, 26, 8, paint, (120, 96, 90) if dream else None


HUES = ('heat', 'mirth', 'tone', 'spark')


def jar(c, at, k=1., hue=0):
    f = lambda *v: np.array(at, float) + np.array(v, float) * k; r = 6 * k; c.hull(f(0, 7.4, 0), drum(7.4 * k, r, 14), 'ice'); c.blob(f(0, 8, 2.6), (3.9 * k, 5.4 * k, 3.9 * k), HUES[hue]); c.hull(f(0, 15.6, 0), drum(1.4 * k, r * .8, 14), 'cork'); c.hull(f(0, 14, 0), drum(.5 * k, r * .94, 14), 'white')


def jars(seed):
    """Dreams that nobody has put away yet, on a blanket, so that they do not wake."""
    def paint(c):
        r = np.random.default_rng(seed); c.blob((0, 1, 0), (26, 2, 14), 'plum'); [c.tube([(-22 + 9 * i, 2.6, 13), (-21 + 9 * i, .8, 16)], [1, .6], 'cream') for i in range(6)]
        for i, (x, z, k) in enumerate(((-14, -3, 1), (3, -5, 1.25), (17, -1, .85), (-5, 7, .8), (9, 8, .7))): jar(c, (x, 2, z), k, (i + seed) % 4)
    return 62, 34, 24, 13, paint, (150, 110, 70)


def heap(seed, blue=0):
    """Crates; blue ones are all the same."""
    def paint(c):
        for i, (x, y, z, w) in enumerate(((-15, 0, 0, 10), (8, 0, 2, 9.4), (-4, 20, 0, 9), (25, 0, -3, 6.4))[:4 - seed % 2]):
            K = rot('y', 9 * i - seed * 7); h = w if not blue else 9.4; w = w if not blue else 10; f = lambda *v, K=K, x=x, y=y, z=z: np.array([x, y, z]) + K @ np.array(v, float); m = 'navy' if blue else ('shelf', 'crate', 'dim', 'core')[(i + seed) % 4]; e = 'hoop' if blue else 'edge' if m == 'crate' else 'hoop'
            c.hull(f(0, h, 0), slab(w, h, w * .9, .8), m, R=K)
            for a in (-1, 1): c.hull(f(a * w * .92, h, w * .86), slab(1.4, h + .2, 1.4, .3), e, R=K); c.hull(f(0, h + a * h * .86, w * .92), slab(w - 2, 1.4, .8, .2), e, R=K)
            label(c, f(0, h, w * .92), K @ rot('y', -90), 4.6, 2.8)
    return 76, 46, 24, 10, paint, None


def trolley():
    def paint(c):
        for x in (-16, 16): c.hull((x, 4, 8), disc(1.4, 4, 12), 'soot', R=rot('y', 90)); c.hull((x, 4, -8), disc(1.4, 4, 12), 'soot', R=rot('y', 90))
        c.hull((0, 9, 0), slab(22, 1.4, 10, .5), 'edge'); c.tube([(-21, 9, -8), (-25, 34, -7), (-25, 34, 7), (-21, 9, 8)], [1.4], 'hoop')
        for x, y, w, h, m in ((-9, 10, 9, 7, 'brown'), (10, 10, 8, 5, 'brown'), (-6, 24, 6, 4.4, 'brown')): c.hull((x, y + h, 0), slab(w, h, 7.4, .7), m, R=rot('y', x)); c.hull((x, y + h, 0), slab(w + .3, h + .3, 1, .2), 'teal', R=rot('y', x)); label(c, (x + 3, y + h, 8), rot('y', -90 + x), 2.8, 1.8, 1)
    return 62, 40, 26, 9, paint, None


def signpost(letter):
    """Which letters are kept here. At the bottom hangs a note in a handwriting that one knows."""
    def paint(c):
        c.hull((0, 1.6, 0), drum(1.6, 6, 14, 4), 'hoop'); c.tube([(0, 2, 0), (0, 52, 0)], [1.7], 'hoop'); c.hull((0, 55, 0), slab(15, 9, 1.8, 1.4), 'dim'); c.hull((0, 55, 2), slab(13, 7, .5, .8), 'paper'); glyph = {'M': ('10001', '11011', '10101', '10001', '10001'), 'D': ('1110', '1001', '1001', '1001', '1110'), 'S': ('0111', '1000', '0110', '0001', '1110'), 'A': ('0110', '1001', '1111', '1001', '1001')}[letter]
        for j, l in enumerate(glyph):
            for i, o in enumerate(l):
                if o == '1': c.hull(((i - len(l) / 2 + .5) * 2.3, 59.4 - 2.2 * j, 3), slab(1.15, 1.1, .4, .1), 'ink')
        feather(c, (0, 40, 2.4), (.8, 27, 3), 5, 'old', side=(1, 0, 0)); [c.tube([(-3, 36 - 3 * i, 3.4), (3 - 2 * (i == 2), 36 - 3 * i, 3.4)], [.45], 'ink') for i in range(3)]; c.blob((0, 39.6, 3.4), 1.1, 'brass')
    return 40, 70, 18, 7, paint, None


def scales():
    def paint(c):
        c.hull((0, 3, 0), slab(12, 3, 9, 1.4), 'dim'); c.tube([(0, 6, 0), (0, 34, 0)], [2, 1.5], 'brass'); c.tube([(-17, 35, 0), (0, 33, 0), (17, 29, 0)], [1.3], 'brass'); c.blob((0, 36, 0), 2.4, 'brass')
        for x, y in ((-17, 35), (17, 29)):
            for a in (0, 2.1, 4.2): c.tube([(x, y, 0), (x + 7 * np.cos(a), y - 16, 7 * np.sin(a))], [.4], 'soot')
            c.hull((x, y - 17, 0), drum(1, 5, 14, 7.6), 'brass')
        c.hull((17, 15.4, 0), slab(4, 2.6, 3.4, .4), 'crate'); feather(c, (-17, 20, -3), (-17, 19, 4), 3, 'paper', side=(1, 0, 0))
    return 58, 44, 22, 9, paint, None


def sleeplamp():
    """A lamp with a cap on. It is not off, it dreams."""
    def paint(c):
        c.hull((0, 1.4, 0), drum(1.4, 7, 14, 5), 'plum'); c.tube([(0, 2, 0), (0, 34, 0), (4, 42, 0), (9, 42, 0)], [1.4], 'plum'); c.hull((11, 35, 0), drum(5, 10, 14, 5), 'cream', R=rot('z', -12)); c.blob((12, 30, 0), (6.4, 3, 6.4), 'heat'); c.tube(bezier([(9, 41, 0), (6, 50, 0), (-6, 50, 0), (-9, 40, 0)], 9), [5, 3.4, 1.6], 'cap'); c.blob((-9, 38, 0), 2.6, 'fluff'); [c.tube([(16.4, 36.6, z - 1.6), (17, 35.8, z), (16.4, 36.6, z + 1.6)], [.6], 'soot') for z in (-3, 3)]
    return 44, 56, 26, 8, paint, (150, 90, 60)


def abacus():
    """For somebody who never gets past a hundred."""
    def paint(c):
        for x in (-20, 20): c.hull((x, 18, 0), slab(1.8, 18, 2.4, .5), 'edge'); c.hull((x, 1.4, 0), slab(2.4, 1.4, 8, .5), 'edge')
        for i, n in enumerate((8, 6, 3, 1)):
            y = 31 - 8 * i; c.tube([(-19, y, 0), (19, y, 0)], [.6], 'steel')
            for k in range(8): x = -16 + 3.8 * k if k < n else 16 - 3.8 * (7 - k); c.blob((x, y, 0), (1.8, 3, 3), ('teal', 'yellow', 'plum', 'rose')[i])
        c.hull((0, 36, 0), slab(22, 1.4, 2.4, .5), 'edge'); wo = [(-6, 39, 0), (0, 40, 1), (6, 39, 0)]; [c.blob(v, 3.4, 'wool', new=i == 0) for i, v in enumerate(wo)]
    return 50, 48, 20, 9, paint, None


def casks(seed):
    def paint(c):
        for i, (x, z, k) in enumerate(((-12, 0, 1), (9, 3, .86), (24, -3, .6))[:3 - seed % 2]):
            for y, a, b in ((8, 9.4, 11), (24, 11, 9.4)): c.hull((x, y * k, z), drum(8 * k, a * k, 14, b * k), 'stave', new=y == 8)
            for y, r in ((4, 10.4), (13, 11.6), (20, 11.6), (29, 10.4)): c.hull((x, y * k, z), drum(1 * k, r * k, 14), 'hoop')
            c.tube([(x + 3, 6 * k, z + 11 * k), (x + 3, 6 * k, z + 15 * k), (x + 3, 3.4 * k, z + 16 * k)], [1.5 * k], 'brass'); c.hull((x, 32.6 * k, z), drum(.6 * k, 8.6 * k, 14), 'edge')
        c.blob((-8, .5, 17), (7, .7, 3.6), 'wave'); c.blob((-9, 3, 16), 1.1, 'wave')
    return 70, 38, 24, 9, paint, None


def pump():
    def paint(c):
        c.hull((0, 2, 0), slab(10, 2, 9, 1), 'dark'); c.hull((0, 18, 0), drum(15, 5, 14, 4.4), 'teal'); c.hull((0, 34, 0), drum(1.6, 6, 14), 'brass'); c.blob((0, 37, 0), (4.4, 3, 4.4), 'teal'); c.tube([(4, 25, 0), (12, 25, 0), (15, 20, 0)], [2.6, 2.4], 'teal'); c.tube([(-2, 34, 3), (-13, 38, 6), (-20, 24, 8)], [1.3], 'hoop'); c.blob((-20.4, 23, 8), 2.2, 'stave'); c.hull((14, 5, 1), drum(5, 4.6, 12, 6), 'hoop'); c.hull((14, 10, 1), drum(.5, 5.4, 12), 'wave')
    return 52, 46, 24, 9, paint, None


def chest_of(seed, tall):
    """A chest of drawers, one of them pulled out: here a sleeve, there a bit of a summer."""
    def paint(c):
        n = int(tall // 15); c.hull((0, tall / 2 + 3, 0), slab(17, tall / 2, 11, 1), 'dim'); c.hull((0, tall + 4, 0), slab(19, 1.4, 13, .5), 'shelf'); [c.blob((x, 2, 8), 2.8, 'brass') for x in (-14, 14)]
        for j in range(n):
            y = 5 + (j + .5) * (tall - 3) / n; o = 9 if (j * 2 + seed) % 5 == 0 else 0
            if o: c.hull((0, y - 1, 11 + o / 2), slab(14.4, 4, o / 2, .3), 'dim'); [c.blob((x, y + 4, 14 + abs(x) * .2), (3.4, 3.4, 3), ('heat', 'teal', 'mirth', 'tone')[(seed + i) % 4]) for i, x in enumerate((-8, 0, 8))]
            c.hull((0, y, 12 + o), slab(15, (tall - 3) / n / 2 - .8, 1, .5), 'shelf'); label(c, (0, y + 1.8, 13 + o), rot('y', -90), 4, 1.7, 1); [c.blob((x, y - 1.6, 13.8 + o), 1.4, 'brass') for x in (-8, 8)]
    return 46, tall + 12, 24, 9, paint, (120, 90, 60)


def button():
    """One of the buttons of a very large coat has come off."""
    def paint(c):
        K = rot('x', -62) @ rot('z', 8); c.hull((0, 14, 0), drum(2.6, 17, 26), 'brass', R=rot('x', 74)); c.hull((0, 14.4, 1.6), drum(2, 13, 24), 'edge', R=rot('x', 74)); [c.blob((x, 14 + y, 4.4), (2, 2, 1), 'void') for x in (-4, 4) for y in (-4, 4)]; c.tube([(-4, 18, 4.6), (4, 10, 4.6), (12, 3, 7), (18, .8, 11)], [.8], 'teal')
    return 46, 36, 20, 8, paint, None


low.PLACES |= {   # near and far air, darkest tone, tone in the shade, then what stands where
    'moonaisle': ('7c8aa0', 'd0d8e0', '1c2438', 'b0b8c8', [(rack, 26, .92, 1, 122), (rack, 700, .90, 2, 122), (rack, 128, .50, 3, 104), (rack, 590, .48, 4, 104), (heap, 104, .74, 1), (trolley, 628, .66), (heap, 196, .42, 2), (signpost, 534, .52, 'M'), (scales, 172, .56), (heap, 486, .36, 3), (trolley, 246, .33), (heap, 440, .28, 1)]),
    'dreamaisle': ('6c6488', 'c8bccc', '1c1834', 'b8a8c0', [(rack, 26, .92, 5, 120, 1), (rack, 700, .90, 6, 120, 1), (rack, 130, .50, 7, 104, 1), (rack, 588, .48, 8, 104, 1), (jars, 110, .74, 0), (jars, 622, .68, 1), (sleeplamp, 188, .52), (signpost, 530, .52, 'D'), (abacus, 566, .60), (jars, 236, .38, 2), (sleeplamp, 474, .36), (jars, 420, .30, 3)]),
    'cellar': ('3c5870', '88b0b8', '101c30', '94b0c0', [(heap, 28, .92, 2, 1), (heap, 700, .90, 1, 1), (casks, 112, .70, 2), (casks, 622, .66, 1), (heap, 170, .48, 2, 1), (heap, 560, .46, 3, 1), (pump, 196, .56), (signpost, 528, .54, 'S'), (heap, 236, .36, 1, 1), (heap, 488, .34, 2, 1), (casks, 430, .30, 2), (heap, 300, .27, 2, 1)]),
    'drawer': ('34405c', '7488a4', '10142c', 'a0a4b8', [(chest_of, 28, .92, 1, 78), (chest_of, 698, .90, 2, 84), (chest_of, 122, .60, 3, 66), (chest_of, 600, .58, 4, 60), (button, 172, .50), (signpost, 200, .44, 'A'), (chest_of, 536, .42, 0, 62), (jars, 650, .66, 0), (chest_of, 236, .34, 2, 54), (chest_of, 486, .33, 1, 50), (trolley, 86, .74)]),
}


# ---------------------------------------------------------------- the ground: g holds what low.ground has measured

def ribbon(g, img, x0):
    """The cloth on the floor. It stays behind the fighters and leads away from them."""
    pick, u, v = g['pick'], g['u'], g['v']; c = x0 + 5 * np.sin(v / 40) + 2 * np.sin(v / 13); q = (u - c) / 3.4; end = v > 118 + 3 * np.sin(u * 2); m = (np.abs(q) < 1) & end; img[(np.abs(u - c + 1) < 4.6) & end & ~m] *= .66; img[m] = pick(clamp(.5 + .32 * np.sin(v / 7 + q * 2) + .2 * (q + .2)), *CLOTH)[m]


def floor_moonaisle(g):
    pick, u, v = g['pick'], g['u'], g['v']; t, a, b, *_ = g['tiles'](30, 40, .5); img = pick(.24 + .24 * t + .22 * (g['fine'] - .5) + .2 * (g['big'] - .5) + .36 * g['pool'], '4c586c', '68768a', '8c9aac', 'b0bcc8', 'd8dfe4'); img[np.minimum(a, b) < .7] = C('3c4860'); e = (np.minimum(a, b) >= .7) & (np.minimum(a, b) < 1.5); img[e] = img[e] * 1.08 + .02
    for x in (-104, 104): m = np.abs(u - x) < 2.4; img[m & ((v // 16) % 2 == 0)] = C('e8dca8')                         # a line one is asked to stay behind
    for k in range(-2, 3): band = np.abs(u - 34 * k - v * .10 * k) < 5 + 2 * np.sin(k); img[band] = img[band] * 1.06 + C('fff4c8') * .09     # moonlight through the gaps of the shelves
    ribbon(g, img, -14); return img


def floor_dreamaisle(g):
    pick, u, v = g['pick'], g['u'], g['v']; row = np.floor(v / 26); s = u + 5 * np.sin(v / 60); a = s / 16 + .5 * (row % 2); t = np.random.default_rng(8).random((300, 200))[row.astype(int) % 300, np.floor(a).astype(int) % 200]; img = pick(.22 + .26 * t + .26 * (noise(g['h'], g['w'], 4, 2, 5) - .5) + .36 * g['pool'], '342c4c', '4c4468', '6c6488', '908aa8', 'b8b0c4'); e = np.minimum(a % 1, 1 - a % 1) < .03; img[e] = C('28203c')
    q = np.hypot(u / 96, (v - 78) / 62); m = q < 1; rug = pick(clamp(.30 + .24 * (g['fine'] - .5) + .34 * g['pool'] + .10 * ((np.floor(u / 3) + np.floor(v / 5)) % 2)), '3c3460', '54487c', '6c6098', '8c80b4'); img[m] = rug[m]
    for z, w, k in ((.965, .035, 'd8c8a0'), (.86, .012, 'b0a0d0'), (.80, .03, '9080bc')): img[np.abs(q - z) < w] = C(k)
    a = np.arctan2(v - 78, u); img[(np.abs(q - 1.03) < .035) & (np.sin(a * 60) > 0)] = C('b8a888'); ribbon(g, img, -14); return img                                                     # a carpet, so that nobody wakes


def floor_cellar(g):
    pick, u, v = g['pick'], g['u'], g['v']; t, a, b, *_ = g['tiles'](22, 26, .5); img = pick(.20 + .32 * t + .3 * (g['fine'] - .5) + .2 * (g['big'] - .5) + .34 * g['pool'], '1c2c40', '30445c', '4c667c', '70909c', 'a0bcc0'); img[np.minimum(a, b) < 1.1] = C('142034')
    wet = noise(g['h'] * 3, g['w'], 54, 4, 71)[::3] + .05 * g['pool']; m = wet > .56; img[m] = img[m] * .45 + pick(clamp((g['yy'] - g['yh']) / 60), 'a0e0e4', '64b0c0', '3c84a0', '2c6488')[m] * .55; img[(wet > .553) & (wet <= .562)] = C('b8f0f0'); ribbon(g, img, -14); return img


def floor_drawer(g):
    """Dark boards, and the ring lies on them: it does not go out this time."""
    pick, u, v = g['pick'], g['u'], g['v']; t, a, b, *_ = g['tiles'](18, 130, .5); img = pick(.18 + .30 * t + .3 * (noise(g['h'], g['w'], 4, 2, 5) - .5) + .40 * g['pool'], '181c34', '2c3450', '465470', '6c7c94', '9cacbc'); img[a < .8] = C('10142a'); n = (np.abs((v % 130) - 6) < 2.6) & (np.abs(a - 3.4) < 1) & (g['d'] < 5); img[n] = C('d0a050'); ribbon(g, img, -40); return img


low.FLOORS |= {'moonaisle': floor_moonaisle, 'dreamaisle': floor_dreamaisle, 'cellar': floor_cellar, 'drawer': floor_drawer}


# ---------------------------------------------------------------- in front of the lens, and the light

def front(s, r, a, b):
    for x in (4, 716): s.post(x, 26, 0, 204, [(0, a), (.6, b), (1, 'a8b4c4')])
    for x0, x1, y in ((30, 150, 150), (570, 690, 150)):
        s.block(x0 - 40, y, x1, y + 8, [(0, a), (.6, b), (1, 'a8b4c4')])
        for i in range(3): x = x0 + i * 40; h = 24 + 14 * r.random(); s.block(x - 17, 204 - h, x + 17, 204, [(0, a), (.7, b), (1, '94a0b4')])


low.FRONTS |= dict.fromkeys(low.PLACES.keys() & {'moonaisle', 'dreamaisle', 'cellar', 'drawer'}, front)
low.NEAR |= {'moonaisle': ('1c2438', '4c586c'), 'dreamaisle': ('1c1834', '504870'), 'cellar': ('101c30', '30485c'), 'drawer': ('10142c', '34405c')}
low.RAYS |= {'moonaisle': ('fff4c8', 90, 6, 34, 16), 'dreamaisle': ('ffd8b0', 90, 10, 40, 14), 'cellar': ('a0f0f0', 90, -10, 40, 14), 'drawer': ('ffe8b0', 90, -16, 46, 12)}
FAR = dict(moonaisle=far_moonaisle, dreamaisle=far_dreamaisle, cellar=far_cellar, drawer=far_drawer)

if __name__ == '__main__':
    for p in [a for a in sys.argv[1:] if a in FAR] or FAR:
        for t in [a for a in sys.argv[1:] if a not in FAR] or ['far', 'home', 'mid', 'ground', 'near', 'rays']: FAR[p](t == 'home') if t in ('far', 'home') else getattr(low, t)(p)
