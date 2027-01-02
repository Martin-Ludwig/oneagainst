"""What the debuffs look like on the ground, where the next foe stands in them as well. See ground.go.

One row for every effect in ROWS, W x H pixels, a pixel of the picture is one of the screen.
Writes assets/puddles.png. Run from anywhere: python3 art/puddles.py"""
import os
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter

W, H = 192, 52
CX, CY = W / 2, 30
ROWS = ['poison', 'burn', 'bleed', 'slow', 'weak', 'cracked', 'blind', 'hex']
Y, X = np.mgrid[:H, :W]


def rgb(s): return np.array([int(s[i:i + 2], 16) for i in (0, 2, 4)], float)


def noise(seed, size):
    n = gaussian_filter(np.random.default_rng(seed).normal(size=(H, W)), (size / 3, size)); return n / n.std()


def far(rx, ry, x=0., y=0., rough=None):
    """0 in the middle of an ellipse, 1 at its edge, which noise makes uneven."""
    d = np.hypot((X - CX - x) / rx, (Y - CY - y) / ry); return d if rough is None else d + rough


def put(a, mask, color, alpha=255): a[mask] = (*rgb(color), alpha)


def puddle(seed, rx, ry, ramp, drops=()):
    """Something wet: a dark edge, a light one on the far side, and a gleam."""
    a = np.zeros((H, W, 4)); d = far(rx, ry, rough=.09 * noise(seed, 7))
    for x, y, r in drops: d = np.minimum(d, far(r, r * .36, x, y))
    dark, body, lit, gleam = ramp; put(a, d < 1, dark, 235); inner = d < .9; put(a, inner, body, 225)
    put(a, inner & (np.roll(d, 2, 0) >= .9), lit, 235); put(a, (d < .72) & (noise(seed + 1, 9) > 1.15), lit, 225)
    put(a, (d < .66) & (noise(seed + 2, 6) > 1.9), gleam, 240); return a


def bubbles(a, seed, n, edge, lit):
    r = np.random.default_rng(seed)
    for _ in range(n):
        t, q, s = r.uniform(0, 6.28), r.uniform(.1, .75), r.choice([3, 4, 5]); x, y = round(CX + 72 * q * np.cos(t)), round(CY + 13 * q * np.sin(t)); d = np.hypot(X - x, (Y - y) * 1.15)
        put(a, d < s, edge, 245); put(a, d < s - 1.4, lit, 200); a[y - s // 2:y - s // 2 + 2, x - 2:x] = (*rgb('f4ffe0'), 255)
    return a


def poison(): return bubbles(puddle(3, 86, 17, ('1e5a20', '4cb038', '8ce45c', 'e0ffb0'), [(-90, 5, 5), (90, -5, 4)]), 5, 11, '2c7428', 'a8f070')


def burn():
    a = np.zeros((H, W, 4)); d = far(62, 12, rough=.1 * noise(11, 6)); put(a, d < 1, '2a1414', 120); glow = np.abs(noise(12, 5)); put(a, (d < .93) & (glow < .2), 'c83c14', 240); put(a, (d < .85) & (glow < .1), 'ffb040', 255)
    r = np.random.default_rng(4)
    for i in range(15):                                                                          # small flames, those behind first
        t = np.pi * (1 + i / 7.5) if i < 8 else np.pi * (i - 7) / 7.5; x, y, h = round(CX + 66 * np.cos(t)), round(CY + 13 * np.sin(t)), int(r.integers(9, 16))
        for color, w, tall in (('d8401c', 4.2, 1.), ('ff9430', 2.8, .72), ('ffe488', 1.5, .42)):
            k = h * tall; up = y - Y; sway = 1.6 * np.sin(up * .5 + i); put(a, (up >= 0) & (up < k) & (np.abs(X - x - sway) < w * np.sqrt(np.clip(1 - up / k, 0, 1)) + .3), color, 250)
    return a


def bleed(): return puddle(21, 60, 12, ('5c0c20', 'b41c38', 'e84c5c', 'ffc0c0'), [(-74, 4, 7), (-86, -2, 3.5), (74, 5, 8), (87, 1, 4), (48, 13, 5), (-44, -13, 5)])


def slow():
    a = puddle(31, 82, 16.5, ('3c6c98', '9cccec', 'd4f0ff', 'ffffff')); r = np.random.default_rng(6)
    for i in range(9):                                                                           # splinters of ice stand at its edge
        t = 2 * np.pi * i / 9 + .3; x, y, h = CX + 72 * np.cos(t), CY + 12.5 * np.sin(t), r.uniform(7, 13); up = y - Y; w = 3.2 * np.clip(1 - up / h, 0, 1); ok = (up >= 0) & (up < h); dx = X - x - .18 * up * np.cos(t)
        put(a, ok & (np.abs(dx) < w + .9), '3c6c98', 245); put(a, ok & (np.abs(dx) < w - .1), 'c8ecff', 245); put(a, ok & (dx < 0) & (-dx < w - .1), 'ffffff', 245)
    return a


def weak():
    a = np.zeros((H, W, 4)); d = far(82, 16); t = np.arctan2((Y - CY) * 5.1, X - CX)                # a whirl that drags at the feet
    for k in range(3): s = (d * 1.1 - t / 6.283 - k / 3) % 1; put(a, (d < 1) & (d > .2) & (s < .15), '5a4c7c', 235); put(a, (d < .97) & (d > .24) & (s > .03) & (s < .11), 'c4b4ec', 245)
    return a


def cracked():
    a = np.zeros((H, W, 4)); r = np.random.default_rng(9); lines = np.zeros((H, W), bool)
    def crack(x, y, t, n, w):
        for i in range(n):
            x += np.cos(t) * 1.; y += np.sin(t) * .36; t += r.normal() * .16; k = 1 + int(w * (1 - i / n)); iy, ix = int(round(y)), int(round(x))
            if 1 <= iy < H - 2 and 1 <= ix < W - 2: lines[iy:iy + k, ix:ix + 2] = True
            if i > 12 and r.random() < .035: crack(x, y, t + r.choice([-.8, .8]), (n - i) // 2, w / 2)
    for i in range(9): crack(CX, CY, 2 * np.pi * i / 9 + r.normal() * .15, int(r.integers(52, 78)), 2.6)
    put(a, np.roll(lines, 1, 0), 'e8d8b0', 210); put(a, lines, '20181c', 250); return a


def blind():
    a = np.zeros((H, W, 4)); d = np.maximum(far(80, 15, rough=.16 * noise(41, 8)), far(92, 20)); put(a, d < 1, '1c1828', 200); put(a, (d < .9) & (noise(42, 7) > .5), '443c60', 210); put(a, (d < .85) & (noise(42, 7) > 1.3), '7468a0', 220); return a


def hex_():
    a = np.zeros((H, W, 4)); d = far(88, 18); t = np.arctan2((Y - CY) * 4.9, X - CX); ring = (np.abs(d - .96) < .045) | (np.abs(d - .7) < .04)
    runes = (d > .74) & (d < .92) & (np.abs(((t / 6.283 * 14) % 1) - .5) < .13); px, py = (X - CX) / 88, (Y - CY) / 18; star = np.zeros((H, W), bool)
    for i in range(5):                                                                           # a star of five strokes
        p, q = (np.array([np.cos(v), np.sin(v)]) * .68 for v in (1.57 + 6.283 * i / 5, 1.57 + 6.283 * (i + 2) / 5)); u = q - p; s = np.clip(((px - p[0]) * u[0] + (py - p[1]) * u[1]) / (u @ u), 0, 1); star |= np.hypot((px - p[0] - s * u[0]) * 88, (py - p[1] - s * u[1]) * 18) < .9
    m = ring | runes | star; put(a, np.roll(m, 1, 0) | np.roll(m, 1, 1) | m, '3c1458', 215); put(a, m, 'd07cff', 250); return a


if __name__ == '__main__':
    paint = dict(poison=poison, burn=burn, bleed=bleed, slow=slow, weak=weak, cracked=cracked, blind=blind, hex=hex_)
    sheet = np.concatenate([paint[n]() for n in ROWS]); Image.fromarray(np.clip(sheet, 0, 255).astype(np.uint8)).save(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'puddles.png'), optimize=True)
