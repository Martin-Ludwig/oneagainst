"""What the figures of the Neon Alley have in common: scrap, black rubber and tubes full of light."""
import copy
import numpy as np
from raster import bezier, hexc, rot, slab

R = lambda *c: [hexc(x) for x in c]
CYAN, PINK = hexc('2cc8d8'), hexc('e0408c')     # what the signs throw on everything

STREET = {
    'steel':  (R('141430', '2c3058', '545e8c', '90a0c4', 'e0f0fc'), .6),
    'chrome': (R('1c1c40', '444a7c', '8490bc', 'c8d8ec', 'ffffff'), .7),
    'black':  (R('0c0a1c', '1a1834', '2c2c50', '484c78', '8488b8'), .6),
    'rubber': (R('100c20', '201a38', '352c54', '54487a'), .3),
    'rust':   (R('381428', '743040', 'b45440', 'e48c4c', 'ffcc88'), .3),
    'cy0': (R('0c98a8'), 'glow'), 'cy1': (R('19f0e0'), 'glow'), 'cy2': (R('d0fff8'), 'glow'),
    'mg0': (R('a81468'), 'glow'), 'mg1': (R('ff2e93'), 'glow'), 'mg2': (R('ffc8e4'), 'glow'),
    'ye0': (R('c87818'), 'glow'), 'ye1': (R('ffe14a'), 'glow'), 'ye2': (R('fffbd8'), 'glow'),
}


def pose(base, **kw):
    p = copy.deepcopy(base); p.update(kw); return p


def disc(half, r, n=14):
    """Planes of a flat cylinder along x."""
    return [((s, 0, 0), half) for s in (-1, 1)] + [((0, np.cos(a), np.sin(a)), r) for a in np.arange(n) * 2 * np.pi / n]


def drum(half, r, n=14):
    """Planes of an upright cylinder."""
    return [((0, s, 0), half) for s in (-1, 1)] + [((np.cos(a), 0, np.sin(a)), r) for a in np.arange(n) * 2 * np.pi / n]


def orb(c, at, r, hue):
    """A light in three steps, seen from any side."""
    at = np.array(at, float)
    c.blob(at, r, hue + '0'); c.blob(at + c.toward(r), r * .70, hue + '1'); c.blob(at + c.toward(r * 2), r * .36, hue + '2')


def bolt(c, a, b, r, hue):
    """A straight tube of light."""
    a, b = np.array(a, float), np.array(b, float)
    c.tube([a, b], [r], hue + '0'); c.tube([a + c.toward(r), b + c.toward(r)], [r * .66], hue + '1'); c.tube([a + c.toward(2 * r), b + c.toward(2 * r)], [r * .3], hue + '2')


def drone(c, at, spin, hue='cy', size=1.):
    """One of the small helpers: an eye between two rotors."""
    at = np.array(at, float); f = lambda v: at + np.array(v, float) * size
    for s in (-1, 1):
        c.tube([f((0, 1, 2 * s)), f((-.5, 2.6, 8 * s))], [1.2 * size], 'steel')
        d = np.array([np.cos(spin), 0, np.sin(spin)]) * 5.6
        c.tube([f(np.array([-.5, 4.2, 8 * s]) - d), f(np.array([-.5, 4.2, 8 * s]) + d)], [.6 * size], 'chrome')
    c.blob(at, np.array((5.0, 3.8, 4.8)) * size, 'black')
    orb(c, f((4.0, -.2, .6)), 2.1 * size, hue)


def axes(c, H, OX, OY):
    """Turns a point into offsets from the point between the feet."""
    def ax(v):
        x, y = c.project(v); return [round(float(x - OX), 1), round(float(y - (H - OY)), 1)]
    return ax


def sheet(idle, mix):
    """Shorthands to go from the idle pose into another and back."""
    go = lambda b, **kw: [mix(idle, b, t) | dict(phase=i / 4) | kw for i, t in enumerate((.35, .7, .9, 1))]
    back = lambda b, **kw: [mix(b, idle, .4) | kw, mix(b, idle, .75) | kw]
    return go, back
