"""What Tau and Riva wear while they cook for others, acts 58 to 64: his kitchen apron with a cloth napkin and a wooden spoon, her tea towel and the red cape tied up so that it does not hang in the pot."""
import numpy as np
from raster import hexc, lerp, rot, slab
from rig import R, V

COOK = {'apron_': (R('8c8ca4', 'c4c8d0', 'f0ece0', 'fffaf0', 'ffffff'), .02, .08), 'hem_': (R('1c3c6c', '3064a0', '6498cc', 'a8d0ec'), .1, .04), 'napk': (R('9c5c28', 'd89038', 'f8c060', 'ffe8a8'), .02, .06), 'beech': (R('6c3c24', 'a86c40', 'dca468', 'fcd49c', 'fff0c8'), .2, .06)}
TOWEL = {'tea2': (R('a4b4bc', 'e8ecdc', 'fffcec', 'ffffff'), .0, .04), 'tea1': (R('143c4c', '1c6c78', '30a098', '7cd4bc'), .0, .05)}


def cook(s):
    """The apron over his vest: a bib, a string round the hips, a wide pocket. In the belt behind it a wooden spoon."""
    c, p = s.c, s.p; w, d = s.b['chest']; fl = p['flare']; q = lambda a, y, k=1.: s.at(((w + 1.9) * k * np.cos(a), y, (d + 2.3) * k * np.sin(a)))
    k = s.pel + V(-9.5, 1.6, 9); u = rot('z', 128) @ V(1, 0, 0); c.tube([k - u * 9, k + u * 7], [1.5], 'beech'); c.blob(k + u * 11, (6., 4.2, 2.2), 'beech', R=rot('z', 128)); c.blob(k + u * 11 + V(0, 0, 1.6), (4., 2.6, .8), 'beech', R=rot('z', 128))
    for i, a in enumerate(np.linspace(-.55, 1.0, 8)): c.tube([q(a, 9.8, .98), q(a, 5, 1.04), q(a, .6, 1.02)], [1.8], 'apron_', new=i == 0)
    low = lambda a, t: s.pel + V((w + 2.4 + (3.6 + 2 * fl) * t) * np.cos(a) - .8 * t, 1.4 - 12.6 * t + 1.8 * t * fl, (d + 3.2 + (2.8 + 1.6 * fl) * t) * np.sin(a))
    for i, a in enumerate(np.linspace(-.6, 1.6, 11)): c.tube([low(a, t) for t in (0, .5, 1)], [1.9], 'apron_', new=i == 0)
    for t in (.80, .97): c.tube([low(a, t) + V(.8 * np.cos(a), 0, .8 * np.sin(a)) for a in np.linspace(-.6, 1.6, 13)], [1.0], 'hem_')
    c.tube([s.pel + V((w + 2.9) * np.cos(a), 1.6, (d + 3.8) * np.sin(a)) for a in np.linspace(0, 6.283, 25)], [1.0], 'hem_')
    o = low(.95, .36) + V(1.0, 0, 1.6); K = rot('y', -54); c.hull(o, slab(1., 2.6, 3.8, .5), 'apron_', R=K); c.hull(o + V(.4, 2.4, .5), slab(1.1, .6, 4., .3), 'hem_', R=K)


def bib(s):
    """The cloth napkin in his collar, below the red scarf."""
    c = s.c; near, far, tip, mid = s.at((2.4, 13.4, 8.6)), s.at((8.6, 13, -4.2)), s.at((8., 3.4, 8.4)), s.at((10.6, 9.4, 6.8))
    c.poly([near, far, mid], 'napk', normal=(.4, .6, .6)); c.poly([near, mid, tip], 'napk', normal=(.1, .2, 1), new=False); c.poly([far, mid, tip], 'napk', normal=(.9, .1, .3), new=False); c.tube([near, tip, far], [.9], 'napk', new=False)


def upcape(s):
    """Her cape, gathered on her back in one big loop and knotted, and only two short ends are free."""
    c, p = s.c, s.p; w = p['wind'] * 2 * np.pi; top = s.at((-3.6, 12.6, 0)); c.new(); k = top + V(-7.6, -6.6 + .5 * np.sin(w), 4)
    for z in np.linspace(-6, 5, 6): c.tube([top + V(0, 0, z), top + V(-6 - .4 * abs(z), -1.4, z * 1.1), top + V(-10.5, -6 + .6 * np.sin(w), z * .8 + 1), top + V(-8.4, -10.8, z * .5 + 2), k], [2.5, 2.9, 2.9, 2.3], 'scarf', new=False)
    for ln, dr, ph in ((9.5, 1, 0), (7.5, -7, 1.7)): c.tube([k, k + V(-ln * .5, dr * .5 + 1.2 * np.sin(w + ph), 1.6), k + V(-ln, dr + 1.6 * np.sin(w + ph + .8), 2)], [1.6, 2.9, 2.5], 'scarf'); s.line(k + V(-ln + .4, dr + 2, 5), k + V(-ln + .6, dr - 2, 5), hexc('90ecd4'))
    c.blob(k + V(0, 0, 1.6), (2.8, 3., 2.6), 'scarf')


def teatowel(s):
    """A checked tea towel over the shoulder that one sees least of the machine on."""
    c, p = s.c, s.p; w = .5 * np.sin(p['wind'] * 2 * np.pi); a = s.at((.6, 13.6, 6.6)); B = s.Tw
    pts = lambda z: [a + B @ V(6.6, -11 + w, z), a + B @ V(6.4, -5, z), a + B @ V(3.4, .4, z), a + B @ V(-2.6, 1.2, z), a + B @ V(-6.6, -3, z), a + B @ V(-7.4 - w, -8, z)]
    for i in range(5): c.tube(pts(-5 + i * 2.1), [1.6], 'tea1', new=i == 0)
    for z in (-3.8, 1.2): c.tube([v + V(.5 if v[0] > a[0] else -.5, .5, .5) for v in pts(z)], [.8], 'tea2', new=False)
    for j, e in ((0, .4), (0, .95), (1, .6), (3, .5), (4, .6)): P = lambda z: lerp(pts(z)[j], pts(z)[j + 1], e) + V(1.2 if j < 2 else -1.2, .8, 0); c.tube([P(-5.4), P(3.8)], [.8], 'tea2', new=False)
