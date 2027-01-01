"""What the fourth course needs on the way and on the screen: the broad golden part of the ring, a small bowl for the little Hopper, a door with a handle on the inside, and spoons."""
import raster
from coursebits import *
from coursebits import B_, CR, E_, K, L_, P_


def ring(p):
    """The clock with its calm spot, 72x72. The golden part is as broad as a third of the ring, with a bright edge on both sides. cold: pressed far too early."""
    import numpy as np
    F = raster.FINE; n = 72 * F; Y, X = np.mgrid[0:n * 4, 0:n * 4] / 4. / F - 35.9; r = np.hypot(X, Y); a = np.degrees(np.arctan2(X, -Y)) % 360; f = np.zeros((n * 4, n * 4, 4), np.uint8); c = lambda h: (*bytes.fromhex(h), 255); w = lambda lo, hi: (a >= lo) & (a <= hi)
    f[(r < 34.6) & (r > 21)] = c(K); f[(r < 32.6) & (r > 23)] = c('7ca4cc' if p['cold'] else '4c5878'); g = w(220, 352); f[(r < 35.6) & (r > 19.6) & w(215, 357)] = c(K); f[(r < 33.8) & (r > 21.6) & g] = c('e8b030'); f[(r < 32.6) & (r > 27) & g] = c('fce078'); f[(r < 33.8) & (r > 21.6) & (w(220, 225) | w(347, 352))] = c('fffbe0')
    for q in range(0, 220, 40): f[(np.abs((a - q + 180) % 360 - 180) < 2) & (r < 32.6) & (r > 29)] = c('b8c8e0')
    if p['cold']: f[(r < 32.6) & (r > 23) & w(0, 214) & (np.abs(((a / 18) % 1) - .5) * 2 > (r - 22) / 11)] = c('ecf8ff')
    return f.reshape(n, 4, n, 4, 4)[:, 1, :, 1], None, None


def cup_(x, y, k=1., full=True): return [E_(x, y + 13 * k, 8 * k, 3 * k, K), E_(x, y + 12.4 * k, 6.4 * k, 1.8 * k, 'c4e4f4'), L_(x, y + 4 * k, x, y + 12 * k, 1.8 * k, K), ('clip', (x - 16 * k, y - 2 * k, x + 16 * k, y + 9 * k), [E_(x, y - 2 * k, 13 * k, 10 * k, K), E_(x, y - 2 * k, 11 * k, 8 * k, '98c8ec'), E_(x - 4 * k, y - 1 * k, 3 * k, 5 * k, 'd8f0fc')]), *([E_(x, y - 4 * k, 11 * k, 8 * k, K), E_(x, y - 4 * k, 9.2 * k, 6.4 * k, 'fcdc50'), E_(x - 3 * k, y - 6 * k, 3.6 * k, 2.4 * k, 'fff8b8')] if full else []), B_(x - 14 * k, y - 3 * k, x + 14 * k, y - 0 * k, K), B_(x - 12 * k, y - 2.4 * k, x + 12 * k, y - .8 * k, 'e8f8ff')]


def cup(p): return art(40, 40, _flat(cup_(20, 20, 1.2, p["full"]), 40, 40)), None, None


def _flat(o, w, h):
    """art() knows no clipping, so the half bowl is a polygon."""
    out = []
    for q in o:
        if q[0] != 'clip': out.append(q); continue
        x0, y0, x1, y1 = q[1]; x = (x0 + x1) / 2; r = (x1 - x0) / 32
        out += [P_(K, x - 14 * r, y0 + 0 * r, x + 14 * r, y0, x + 11 * r, y0 + 7 * r, x + 5 * r, y0 + 11 * r, x - 5 * r, y0 + 11 * r, x - 11 * r, y0 + 7 * r), P_('98c8ec', x - 12 * r, y0, x + 12 * r, y0, x + 9 * r, y0 + 6 * r, x + 4 * r, y0 + 9 * r, x - 4 * r, y0 + 9 * r, x - 9 * r, y0 + 6 * r), P_('d8f0fc', x - 10 * r, y0 + 1 * r, x - 6 * r, y0 + 1 * r, x - 3 * r, y0 + 8 * r, x - 7 * r, y0 + 6 * r)]
    return out


def hopper(p):
    """The little Hopper beside the way with a bowl of his own, and he eats more slowly than anybody."""
    i = p['i']; f = hopper_at(150, 130, 62, 124, i % 2); o = art(150, 130, _flat(cup_(100, 92, 1.3), 150, 130) + [L_(103, 82 - 3 * i, 118, 72 - 3 * i, 2.6, K), L_(103, 82 - 3 * i, 118, 72 - 3 * i, 1.2, 'd4dcec')]); m = o[..., 3] > 0; f[m] = o[m]; return f, None, None


def door(p):
    """A small frosty door seen from the inside, 84x112. Its handle is on this side. open: without a sound."""
    s = p['open']; o = [B_(4, 2, 80, 110, K), B_(7, 5, 77, 110, 'a4c4e4'), B_(13, 11, 71, 110, K)]
    o += [B_(15, 13, 69, 110, 'fff0c0'), P_('ffffff', 15, 96, 40, 90, 69, 97, 69, 110, 15, 110), P_(K, 13, 11, 34, 18, 34, 112, 13, 110), P_('e4f2fc', 15, 14, 31.6, 20, 31.6, 109, 15, 107), E_(27, 64, 3.4, 3.4, K), E_(27, 64, 2, 2, 'f4c84c')] if s else [B_(15, 13, 69, 110, 'e4f2fc'), B_(15, 13, 22, 110, 'ffffff'), B_(26, 22, 60, 50, 'b8d4ec'), B_(28, 24, 58, 48, 'd0e6f8'), B_(26, 76, 60, 100, 'b8d4ec'), B_(28, 78, 58, 98, 'd0e6f8'), B_(44, 57, 66, 67, K), B_(46, 59, 64, 65, 'f4c84c'), B_(46, 59, 64, 61, 'fff4b8')]
    o += [P_('ffffff', x, 5, x + 9, 5, x + 4.5, 5 + h) for x, h in ((8, 14), (18, 9), (30, 16), (43, 8), (54, 13), (66, 10))]; return art(84, 112, o), None, None


def spoon(p): return art(44, 28, [L_(4, 24, 27, 11, 3, K), E_(33, 8, 8.6, 6.4, K), L_(4, 24, 27, 11, 1.4, 'c4d0e4'), E_(33, 8, 6.8, 4.8, 'c4d0e4'), E_(33, 6, 6.6, 5, K), E_(33, 6, 5, 3.6, 'fcdc50'), E_(31.6, 5, 2, 1.2, 'fff8b8')]), None, None


def found(k='card'): return art(64, 64, [P_(K, 8, 48, 14, 18, 54, 14, 58, 46), P_('a8b8cc', 10.6, 46, 16, 20, 52, 16.6, 55.4, 44), P_('fffcf0', 10.6, 46, 15, 26, 53.6, 22, 55.4, 44), L_(18, 41, 49, 37.6, .9, 'c89c3c'), L_(19.4, 30, 50, 27, .9, 'c89c3c'), E_(34.6, 34, 2.4, 2.4, 'e4dcc4')])


ALL = [('calmring', ring, dict(idle=[dict(cold=0)], cold=[dict(cold=1)]), 72, 72, 36, 36), ('lemoncup', cup, dict(idle=[dict(full=True)], empty=[dict(full=False)]), 40, 40, 20, 2), ('lemonhopper', hopper, dict(idle=[dict(i=i) for i in (0, 0, 0, 1, 2, 2, 1, 0)]), 150, 130, 75, 6), ('insidedoor', door, dict(idle=[dict(open=0)], open=[dict(open=1)]), 84, 112, 42, 2), ('lemonspoon', spoon, dict(idle=[dict()]), 44, 28, 22, 14)]
