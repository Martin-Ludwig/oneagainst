"""Uncle Carat as the Baron tells him: tiny, and the ring is much too large for him. trips: he stumbles over it."""
import numpy as np
from PIL import Image
import pencil, unclecarat as U
from nest import NEST, stand, facing, rot
from evenfield import BASE

W, H, OX, OY = SIZE = (110, 92, 56, 10)
K = .46


def ring(p):
    """The ring: a hoop round his belly that drags on the ground."""
    f, c, T, g = stand(dict(BASE | dict(lean=0, pos=p['pos'])), SIZE, 1., tip=0); a = p.get('hoop', 0.); o = g(0, 21 - 14 * a, 0); D = facing(c) @ rot('z', 14 + 30 * a); c.tube([o + D @ np.array([34 * np.cos(t), 11 * np.sin(t), 22 * np.sin(t)]) for t in np.linspace(0, 6.284, 45)], [4.4], 'goldn'); c.blob(o + D @ np.array([-35, 3, 0]), (8, 9, 7), 'gem'); return f.finish(NEST, o, o, o)


def raw(p):
    out = U.draw(p | dict(pos=(0, 0, 0))); im = np.asarray(out[0]); s = Image.fromarray(im).resize((int(U.W * K), int(U.H * K)), Image.BOX); a = np.array(s); a[..., 3] = np.where(a[..., 3] > 110, 255, 0); h = ring(p); r = np.array(h[0]); full = np.zeros((H, W, 4), np.uint8); x0, y0 = OX - int(U.OX * K) + int(p['pos'][0] * .5), H - OY - (a.shape[0] - int(U.OY * K))
    for y in range(a.shape[0]):
        for x in range(a.shape[1]):
            if a[y, x, 3] and 0 <= y + y0 < H and 0 <= x + x0 < W: full[y + y0, x + x0] = a[y, x]
    yy = np.mgrid[0:H, 0:W][0]; mid = H - OY - 21 + int(14 * p.get('hoop', 0.)); on = (r[..., 3] > 0) & ((yy > mid - 1) | (full[..., 3] == 0)); full[on] = r[on]; return (full, *h[1:])


draw = pencil.drawn(raw, 5)


def frames():
    F = {k: [q | dict(hoop=0.) for q in v] for k, v in U.frames().items() if k not in ('dull', 'polish')}; R = U.REST; F['trips'] = [R | dict(hoop=h, tilt=t, eyes=e, mouth=m, la=l, lb=l) for h, t, e, m, l in ((.3, 6, 'wide', .6, .7), (.7, 14, 'wide', .8, 1.), (1., 22, 'shut', .3, .3), (1., 24, 'shut', 0., .1))]; return F
