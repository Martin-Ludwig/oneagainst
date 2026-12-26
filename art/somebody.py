"""Somebody's Hand and Somebody's Shield: a chain that comes out of the dark at the left edge. Whose it is, Tau knows long before Tau sees who holds it."""
import numpy as np
from clock import R, drum
from partner import MATS as HER, links
from raster import Canvas, hexc, rot, slab
from rig import MATS as COMMON

# the same steel as hers, only that the sea has laid its light on it
MATS = COMMON | HER | {'fist': (R('1c4c94', '3c84d0', '80c4f4', 'c8f0ff', 'ffffff'), .5, .12), 'iron': (R('14306c', '2458a4', '4c90dc', '98d0fc', 'ecfcff'), .6, .08), 'plate': (R('183878', '3068b4', '68a8e8', 'b0dcfc', 'f4ffff'), .4, .06)}
SIZE = W, H, OX, OY = 300, 92, 4, 46


def hold(c, o, B):
    """The steel hand, closed."""
    q = lambda x, y=0., z=0.: o + B @ np.array([x, y, z], float)
    c.hull(q(0), drum(4.5, 2.4), 'plate', R=B); c.hull(q(2.8), drum(4.9, .7), 'lamp', R=B); c.hull(q(5), drum(5.7, 1.5), 'teal', R=B); c.hull(q(9), slab(3, 4.8, 4.6, 1.6), 'iron', R=B); c.hull(q(13.2), slab(2.4, 5.2, 4.6, 1.4), 'fist', R=B)
    c.tube([q(7.6, 4.6, 3.6), q(11.4, 5.4, 5)], [1.9, 1.6], 'plate'); look = c.toward(1); look = look / np.linalg.norm(look); [c.dot(q(x, y) + look * 5.6, 1, 1, hexc('1c3470')) for y in (2.4, -.2, -2.8) for x in (12, 13.4, 14.8)]


def round_shield(c, o, turn):
    """The hatch that she calls a shield."""
    B = rot('y', turn); f = B @ np.array([1., 0, 0]); c.blob(o, (2.8, 17, 17), 'trim', R=B); c.blob(o + f, (3, 13.4, 13.4), 'iron', R=B); c.blob(o + f * 2.9, (2, 7, 7), 'trim', R=B); c.blob(o + f * 3.6, (2, 5.2, 5.2), 'lamp', R=B)
    for a in np.arange(8) * np.pi / 4: p = o + f * 2.4 + B @ np.array([0, 14.8 * np.cos(a), 14.8 * np.sin(a)]); c.dot(p, 1, 1, hexc('6c3c1c'))


def draw(reach=1., kind='hand', phase=0., sag=1.):
    """reach: how far it has come out. The picture begins at the edge of the screen."""
    c = Canvas(W, H, OX, OY, yaw=0, pitch=6); L = 40 + 200 * reach; t = np.linspace(0, 1, 44); pts = [np.array([-8 + (L + 8) * v, 9 * np.sin(v * 7.4 + phase * 6.283) * (1 - v) * sag - 9 * sag * np.sin(v * np.pi), 0]) for v in t]; links(c, pts, 5.4)
    if kind == 'hand': hold(c, pts[-1] + (2, 0, 0), np.eye(3))
    else: hold(c, pts[-1] + (2, 0, 0), np.eye(3)); round_shield(c, pts[-1] + np.array([20, 0, 4]), -42)
    return c.finish(MATS, front=1)[0], 0, H - OY


def held(w=300, sag=10., phase=0., turn=0.):
    """The chain from hand to hand, right across the picture and up by some degrees. It hangs a little, and it carries."""
    k = np.tan(np.radians(turn)); up = int(w * k); c = Canvas(w + 12, up + 60, 6, 40, yaw=0, pitch=6); links(c, [np.array([w * v, w * v * k - sag * 4 * v * (1 - v) + 1.4 * np.sin(9 * v + phase * 6.283), 0]) for v in np.linspace(0, 1, 60)], 5.4); return c.finish(MATS, front=1)[0], 6, up + 20


# ---------------------------------------------------------------- for the game

FW, FH, FOX, FOY = 372, 176, 6, 54


def frames():
    """hand and shield: how far it comes out, held: how the chain hangs in the end."""
    reach = [dict(what='draw', reach=r, phase=.2 * i, sag=1 - .5 * r) for i, r in enumerate((.12, .34, .56, .76))]
    return dict(hand=[q | dict(kind='hand') for q in reach], shield=[dict(what='draw', kind='shield', reach=r, phase=.1 * i, sag=.5) for i, r in enumerate((.10, .28, .42, .44))],
                held=[dict(what='held', w=344, sag=s, phase=p, turn=16) for s, p in ((10, 0), (8, .33), (9, .66))])


def framed(p):
    """The same on a canvas that both kinds of picture fit on."""
    p = dict(p); im, ox, oy = globals()[p.pop('what')](**p); out = np.zeros((FH, FW, 4), np.uint8); y, x = FH - FOY - oy, FOX - ox; h, w = min(im.shape[0], FH - y), min(im.shape[1], FW - x); out[y:y + h, x:x + w] = im[:h, :w]
    return out, out, dict(hilt=(0, 0), tip=(0, 0), off=(0, 0))
