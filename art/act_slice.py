"""The pictures of the act "slice". acts.py says what may stand here."""
import numpy as np


def FOES():
    import cakefork, doily
    return [cakefork, doily]


def BOSSES():
    import nibs
    return [nibs]


def ICONS():
    import skillicons_slice
    return [skillicons_slice]


def LIDS():
    from tin import R
    return {'cakebridge': ('4c2844 885078 c088a4 e8bcc8 f8dce0 fff8f4', R('2c5c58 4c8c7c 80b8a0 b4d8c0 e0f4e4 ffffff'))}


def STICKERS():
    from tin import rounded

    def last_slice(u, v):
        """One slice, and two eyes below it."""
        v = -v; el = lambda x, y, a, b: np.hypot((u - x) / a, (v - y) / b) < 1; ice = (np.abs(u) < 8) & (v > 7.4 + .8 * np.sin(u * 1.6)) & (v < 11)
        L = [(el(0, .4, 11.4, 1.8), '7c84b4'), (el(0, 1, 10.4, 1.3), 'fffcff'), (rounded(u, v, 0, 5.4, 7.6, 4.2, .4) > 0, 'f0c070'), ((np.abs(u) < 7.6) & (np.abs(v - 4.8) < .9), '9c4c98'), (ice, 'fffcff'), (el(4, 12.4, 2, 2), '8c3c90'), (el(0, -13, 13, 11), '3c3868')]
        for s in (-1, 1): L += [(el(4 * s, -7, 2.7, 3.2), 'fff4c8'), (el(4 * s + .6, -6.6, 1.2, 1.7), '1c1838')]
        return 'bcdcc8', L

    return dict(cakebridge=last_slice)


def GEMS():
    from gear import ramp
    return {'unakite': ramp('38502c', 'c47c7c', '7c9c4c', 'f0b0a8', 'a4c070')}


SHINE = {'unakite': .1}


def PLANETS():
    """Nobody has drawn a map of it, so its ball is almost white. What the story has found stands on it."""
    return dict(quietside=quiet, **{f'quietside_{i}': (lambda i=i: quiet(i)) for i in (1, 2, 3, 4)})


def quiet(step=0):
    """step: how many of its four acts are told."""
    import map_peak as peak, map_quietside as m
    from chart import Ball, rgb
    s = Ball(34, 197); s.free = True; s.paint(s.on, ('b0bce4', 'd0dcf4', 'ecf2fc', 'fcfeff')); s.light(.55); way = [(-.86, -.20), (-.44, -.34), (0., -.30), (.42, -.20), (.66, .14), (.40, .44), (.02, .50), (-.36, .56)]; n = (3, 3, 5, 5, 8)[step]
    P = [np.add(a, np.multiply(np.subtract(b, a), t)) for a, b in zip(way[:n], way[1:n]) for t in np.linspace(0, 1, 5)[:-1]]
    for i, (x, y) in enumerate(P): q = s.on & (np.hypot(s.x - x, s.y - y - (.035, -.035)[i % 2]) < .042); s.a[q, :3] = rgb('5c6cb0') / 255
    if step > 1: d = np.hypot((s.x - .62) / .34, (s.y - .02) / .24); s.a[s.on & (d < 1.12), :3] = 1.; s.a[s.on & (d < 1), :3] = rgb('78a4d0') / 255; s.a[s.on & (d < 1) & (np.sin(s.y * 40) > .7), :3] = rgb('b4d8f0') / 255
    step > 0 and s.put(m, m.bridge, .04, .93, .72)
    if step > 1: s.put(m, m.cabin, .72, .34, .62)
    if step > 2: s.put(m, m.door_, -.90, .22, .56)
    if step > 3: s.put(m, m.wall_, -.62, .72, .5)
    for i, (x, y) in enumerate(((-.62, -.62), (.54, -.62), (.0, -.84), (.90, .46))): s.put(peak, lambda i=i: peak.fir(i, .8), x, y, .5)
    return s.finish('eef4ff')
