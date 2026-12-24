"""What stands upright on the ground of the Jungle: hibiscus for the life of its
foes, ferns, broad leaves and mushrooms."""
import numpy as np
from raster import hexc

HIBISCUS = [
 ["...oo.oo...", "..oWPoPWo..", ".oPPPpPPPo.", ".oPpddpPPo.", "..opdYdpo..", ".oWPdYYdPo.", ".oPPooYoPo.", "..oo..Yoo..", "......s....", "..ll..s.ll.", "...ll.sll..", "....lss....", ".....s....."],
 ["...........", "...........", "....oo.o...", "...oPPoPo..", "..oPPpPPo..", "..oPpdppo..", "...opdpo...", "....osoY...", "......s....", "..ll..s.l..", "...ll.sl...", "....lss....", ".....s....."],
 ["...........", "...........", "...........", "....sss....", "...s...s...", "..ooo..s...", ".oppo..s...", ".odpo..s...", "..oYo..s...", "..kk..s....", "....k.sk...", ".....ss....", ".....s....."],
 ["..........."] * 9 + ["...k.......", "....k..k...", ".....kk....", "......k...."],
]
INK = dict(W='ffc49c', P='ff7450', p='e03040', d='98143c', Y='ffe468', o='300a22', s='4c8838', l='86b844', k='4a4434')
GREEN = [hexc(c) for c in ('0c2628', '174034', '286438', '4c9040', '94bc48', 'e0e47c')]


def grid(rows, pal):
    img = np.zeros((len(rows), len(rows[0]), 4), np.uint8)
    for y, row in enumerate(rows):
        for x, ch in enumerate(row):
            if ch != '.': img[y, x] = (*hexc(pal[ch]), 255)
    return img


def dab(img, x, y, c, w=1):
    x, y = int(round(x)), int(round(y))
    if 0 <= y < img.shape[0]: img[y, max(x, 0):max(min(x + w, img.shape[1]), 0)] = (*c, 255)


def fern(w, h, fronds):
    """Fronds: (reach to the side, height, brightness), those at the back first."""
    img = np.zeros((h, w, 4), np.uint8); x0 = w / 2
    for reach, tall, k in fronds:
        n = int(abs(reach) + tall * 1.3)
        for i in range(n + 1):
            t = i / n; x = x0 + reach * t ** 1.25; y = h - 1 - tall * np.sin(np.pi * .62 * t) / np.sin(np.pi * .5) + 0
            size = 4.2 * np.sin(np.pi * min(t * .9 + .12, 1)) * (.55 + tall / 34)
            if i % 2 == 0 and t > .12:
                for j in range(1, int(size) + 1):      # leaflets above and below the stalk
                    s = np.sign(reach) or 1; dab(img, x + s * j * .55, y - j * .85, GREEN[min(k + 2 + (j < 2), 5)]); dab(img, x + s * j * .75, y + j * .7, GREEN[max(k + (j < 2), 0)])
            dab(img, x, y, GREEN[min(k + 1 + (t > .5), 5)])
    return img


def broad(w, h, leaves):
    """Leaves like paddles: (foot, lean, length, width, brightness)."""
    img = np.zeros((h, w, 4), np.uint8); yy, xx = np.mgrid[0:h, 0:w].astype(float)
    for x, lean, L, wd, k in leaves:
        t = (h - .5 - yy) / L; c = x + lean * np.clip(t, 0, 1) ** 1.6; pr = np.where(t > .22, wd * np.sin(np.pi * np.clip((t - .22) / .80, 0, 1) ** .75), .5); d = xx + .5 - c
        for grow, on in ((1.0, 0), (0, 1)):
            m = (abs(d) < pr + grow) & (t > 0) & (t < 1.02)
            if not on: img[m] = (*GREEN[0], 255); continue
            v = k + 1.0 + 1.1 * (d > 0) + 1.2 * t - .9 * ((yy + abs(d) * .8).astype(int) % 4 == 0) * (t > .22); q = np.clip(v, 1, 5).astype(int)
            for y, xq in zip(*np.nonzero(m)): img[y, xq] = (*GREEN[5 if abs(d[y, xq]) < .5 and t[y, xq] > .2 and k > 0 else q[y, xq]], 255)
    return img


SHROOM = ["..........ooo.....", ".........orRRoo...", "........orWrRRRo..", "...ooo..orrrRWRo..", "..orRRo.oddrrrddo.", ".orWrRRo.oocCCoo..", ".oddrrdo...cCo....", "..oocCo...ocCo....", "...ocCo...ocCo.oo.", "...ocCo.oocCCoorRo", "...ocCoorRcCCoddro", "...occCoddocCo.cC.", "....ocCo.cocCo.cC."]


def sets():
    return {
        'hibiscus': [grid(g, INK) for g in HIBISCUS],
        'fern': [fern(34, 20, ((-15, 11, 0), (15, 12, 1), (-9, 16, 1), (10, 17, 2), (-1, 18, 1), (-14, 5, 1), (13, 5, 2))),
                 broad(30, 25, ((15, -12, 20, 3.6, 0), (15, 12, 21, 3.8, 1), (14, -3, 24, 4.4, 1), (16, 13, 11, 3.0, 2), (14, -13, 10, 3.0, 1))),
                 grid(SHROOM, dict(o='0c1c34', r='2470a0', R='48b8cc', W='d8fff0', d='1c3c70', c='7c8c90', C='d0dcc4')),
                 fern(40, 27, ((-19, 14, 0), (18, 15, 1), (-13, 22, 0), (12, 23, 1), (-4, 25, 1), (4, 24, 2), (-18, 7, 1), (18, 6, 2)))],
    }
