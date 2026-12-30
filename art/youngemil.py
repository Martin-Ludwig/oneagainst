"""Young Emil: half as large as Emil, with ears that are much too large. He sits on a chair, and it is his.

alone: on the grass, without the chair."""
import emil
from emil import *

W, H, OX, OY = SIZE = (72, 78, 36, 10)


def draw(p):
    f = Figure(p, SIZE, 1., yaw=40, pitch=10); c = f.c; seat = p.get('seat', 1); o = np.array([2., 13. if seat else 3.6, 0])
    if seat: [c.tube([(x, 0, z), (x * .9, 11, z * .9)], [1.2], 'edge') for x in (-7, 7) for z in (-6, 6)]; c.hull((0, 11.4, 0), slab(8.4, 1.2, 7.4, .4), 'crate'); [c.tube([(-7.6, 12, z), (-9.4, 29, z)], [1.2], 'edge') for z in (-6, 6)]; c.hull((-9, 26, 0), slab(1., 3.4, 7, .4), 'crate', R=rot('z', 6))
    body(c, o, f.T, p, .56)
    if p.get('cake'): e = o + np.array([9, 5.4, 2]); c.hull(e, drum(.7, 5, 16), 'white'); c.hull(e + np.array([0, 3, 0]), slab(3.4, 2.2, 2.4, .4), 'cream'); c.blob(e + np.array([0, 6, 0]), 1.6, 'rose')
    e = o + np.array([5, 6, 0]); return f.finish(MATS, e, e, e, ember=GLOW)


def frames():
    at = lambda i=0, **kw: REST | dict(phase=i / 6, ears=1.62) | kw; up = dict(handN=(8, 25, 9), handF=(8, 25, -9), eyes='shut', nod=8, lean=-3)
    return dict(idle=[at(i) for i in range(6)], holds=[at(i, handN=(-5, 2, 11), handF=(-5, 2, -11), eyes='shut' if i % 2 else 'open') for i in range(2)], alone=[at(i, seat=0, nod=9) for i in range(6)], looks=[at(i, seat=0, nod=-9, mouth=.5 * (i % 2)) for i in range(2)], cake=[at(i, seat=0, cake=1, handN=(11, 8, 5), handF=(11, 8, -5), eyes=('open', 'shut')[i % 2]) for i in range(2)], afraid=[at(i, **up) for i in range(2)])
