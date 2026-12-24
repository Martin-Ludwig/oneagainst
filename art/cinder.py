"""What the figures of the Cinder Works have in common: hot iron, slag and living fire."""
import copy
import numpy as np
from raster import bezier, hexc, lerp

R = lambda *c: [hexc(x) for x in c]
EMBER = hexc('ff6a1c')  # the light that lava and flames throw on everything

FIRE = {  # from the edge of a flame to its heart
    'fire0': (R('dc3a18'), 'glow'), 'fire1': (R('ff7a1e'), 'glow'),
    'fire2': (R('ffba3a'), 'glow'), 'fire3': (R('fff4b8'), 'glow'),
    'lava':  (R('c02a14', 'f0561a', 'ff9a2c', 'ffd860', 'fff6c0'), 'glow'),
    'coal':  (R('6c1814', 'a82a18', 'e04c1c', 'ff8a2c', 'ffc45c'), 'glow'),
}
IRON = {
    'iron':  (R('1c1a2a', '34324a', '565674', '8488a4', 'c8d0dc'), .5),
    'black': (R('14101c', '241e30', '3a3248', '5a5068', '9a90a4'), .5),
    'brass': (R('4a2420', '8a4c24', 'c8862c', 'f0c04c', 'fff0a8'), .6),
    'rust':  (R('3a1a20', '66302a', '96502e', 'c88044', 'f0b878'), .3),
}


def pose(base, **kw):
    p = copy.deepcopy(base); p.update(kw); return p


def flame(c, foot, height, width, lean=(0, 0), phase=0., heart=3, near=1.):
    """A flame out of flat layers, each a little nearer to the viewer. lean bends
    its tip (forward, sideways), phase 0..1 lets it flicker without a seam."""
    foot = np.array(foot, float); a = 2 * np.pi * phase
    up = np.linalg.inv(c.world) @ np.array([0, 1, 0.])   # fire knows no other way
    side = np.linalg.inv(c.V @ c.world) @ np.array([1, 0, 0.])
    tip = up * height + np.array([lean[0], 0, lean[1]])
    def tongue(at, k, w, bend, col, z):
        pts = [at + tip * k * t + side * (np.sin(a - t * 4.4) * .16 * height * k * t * 1.1 + bend * t * t) + c.toward(z) for t in np.linspace(0, 1, 9)]
        c.tube(pts, [w * .62, w * .98, w, w * .82, w * .56, w * .32, .35], col)
    f1, f2 = .5 + .5 * np.sin(a), .5 + .5 * np.sin(a + 2.2)
    w = width
    tongue(foot, 1, w, 0, 'fire0', 0)
    tongue(foot + side * w * .42, .62 + .14 * f1, w * .55, w * .75, 'fire0', 0)
    tongue(foot - side * w * .42, .50 + .20 * f2, w * .55, -w * .75, 'fire0', 0)
    tongue(foot, .76, w * .72, 0, 'fire1', w * .8 * near)
    tongue(foot + side * w * .30, .44 + .12 * f1, w * .40, w * .5, 'fire1', w * .8 * near)
    if heart > 1: tongue(foot + up * height * .02, .54, w * .50, 0, 'fire2', w * 1.6 * near)
    if heart > 2: tongue(foot + up * height * .03, .32, w * .30, 0, 'fire3', w * 2.4 * near)


def jet(c, foot, way, length, width, phase=0., near=6):
    """Fire that is blown out: a cone of flames along way, with sparks around it."""
    foot, way = np.array(foot, float), np.array(way, float); way /= np.linalg.norm(way)
    up = np.array([0, 1, 0.]); a = 2 * np.pi * phase
    for col, k, w, z in (('fire0', 1, 1, 0), ('fire1', .80, .74, .5), ('fire2', .58, .50, 1), ('fire3', .36, .30, 1.5)):
        for bend, l, r in ((0, 1, 1), (.42, .72, .55), (-.38, .66, .55)):
            pts = [foot + way * length * k * l * t + up * width * (bend * 1.7 * t + .30 * np.sin(a + bend * 5 - t * 7) * t) + c.toward(near + z * width) for t in np.linspace(0, 1, 8)]
            c.tube(pts, [width * w * r * v for v in (.42, .72, .95, 1, .80, .50, .12)], col)
    for i, (u, v, r) in enumerate(((1.08, .5, .16), (1.2, -.4, .12), (1.0, -1.1, .13), (.86, 1.35, .12), (1.34, .15, .09), (1.16, 1.2, .08), (.7, -1.4, .08))):
        f = .92 + .12 * np.sin(a + i * 2.1)
        c.blob(foot + way * length * u * f + up * width * v * f + c.toward(near), max(width * r, .75), ('fire1', 'fire2', 'fire0')[i % 3])
