"""The scale in the room at the top, as large as Mr. Tare himself. On one pan stands a ship, on the other a grandson.

tip: how far the pan with the ship goes down (-1 to 1)."""
import raster
import os, sys
from nest import *
import mrtare

W, H, OX, OY = SIZE = (196, 150, 98, 10)
MATS = NEST
REST = BASE | dict(tip=0., big=1.)
_KEPT = {}


def loads(big):
    """Both of them, small enough for a pan."""
    F = raster.FINE
    if (big, F) not in _KEPT:
        sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'concept'))
        import magpie
        from PIL import Image
        from story_bill import tie_small
        crop = lambda a: a[np.nonzero(a[..., 3].any(1))[0][0]:np.nonzero(a[..., 3].any(1))[0][-1] + 1, np.nonzero(a[..., 3].any(0))[0][0]:np.nonzero(a[..., 3].any(0))[0][-1] + 1]
        b = np.asarray(magpie.draw(magpie.stills()['idle'] | dict(held='none', handN=(4, 28, 22), tags=2))[0]); b = crop(b); q = Image.fromarray(b); b = np.array(q.resize((int(q.width * .60 * big), int(q.height * .60 * big)), Image.LANCZOS)); b[..., 3] = np.where(b[..., 3] > 110, 255, 0); ship = crop(np.asarray(tie_small(.29 * big, 3)[0])); _KEPT[big, F] = dict(ship=ship, baron=b)
    return _KEPT[big, F]


def draw(p):
    f, c, T, g = stand(p, SIZE, p['big'], tip=0); T = facing(c); a = np.radians(13 * p['tip']); o = g(0, 118); q = lambda x, y, z=0.: o + T @ np.array([x, y, z], float)
    c.hull(g(0, 5), drum(5, 24, 28, 18), 'goldn'); c.hull(g(0, 12), drum(2, 14, 24), 'golds'); c.tube([g(0, 12), g(0, 60), g(0, 116)], [5, 3.6, 3], 'goldn'); c.blob(g(0, 60), 6, 'golds'); c.blob(o, 6, 'golds'); c.tube([q(0, 4), q(0, 14)], [2.4, 1.4], 'goldn'); c.blob(q(0, 16), 4, 'goldn')
    L = [q(-62 * np.cos(a), -62 * np.sin(a)), q(62 * np.cos(a), 62 * np.sin(a))]; c.tube([L[0], q(-24, 4 - 24 * np.sin(a)), q(0, 1), q(24, 4 + 24 * np.sin(a)), L[1]], [2.6, 3.4, 4, 3.4, 2.6], 'goldn'); P = []
    for e in L:
        w = e + T @ np.array([0, -66, 0.]); [c.tube([e, w + T @ np.array([28 * np.cos(v), 3, 16 * np.sin(v)])], [.9], 'golds') for v in (.4, 2.74, 4.71)]; c.hull(w, drum(1.8, 31, 32), 'goldn'); c.blob(w - T @ np.array([0, 3, 0]), (20, 5, 18), 'goldn', new=False); P.append(c.project(w + T @ np.array([0, 2, 3])))
    out = f.finish(MATS, o, o, o); im = np.array(out[0])
    for (x, y), k in zip(P, ('ship', 'baron')):
        s = loads(p['big'])[k]; h, w = s.shape[:2]; F = raster.FINE; y0, x0 = int((y + 1) * F) - h, int(x * F) - w // 2 + (4 * F if k == 'baron' else 0); cx = slice(max(0, -x0), min(w, W * F - x0)); cy = slice(max(0, -y0), h); part = im[y0 + cy.start:y0 + h, x0 + cx.start:x0 + cx.stop]; sub = s[cy, cx]; m = sub[..., 3] > 128; part[m] = sub[m]
    return (im, *out[1:])


def frames():
    """idle: it cannot decide. ship and baron: which of them is heavier for a moment. level: exactly the same."""
    s = lambda t: np.sin(6.283 * t); F = dict(idle=[REST | dict(tip=.35 * s(i / 6)) for i in range(6)], ship=[REST | dict(tip=v) for v in (.4, .8, 1.)], baron=[REST | dict(tip=-v) for v in (.4, .8, 1.)], level=[REST]); return F
