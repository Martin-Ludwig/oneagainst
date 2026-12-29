"""The pictures of the act "slice". acts.py says what may stand here."""
import numpy as np


def FOES():
    import cakefork, doily
    return [cakefork, doily]


def BOSSES():
    import nibs
    return [nibs]


def STILLS():
    import story_slice
    return [story_slice]


def TOWNS():
    """The last sign: after it there is only snow, and one row of footprints."""
    def last_sign():
        import story_slice as S                                                                  # village needs town.py, so only when it is painted
        s = S.winter(S.Stage(), 216); S.deck(s, 252)
        for i, t in enumerate(range(9)):                                                        # one left, one right, and always at the same distance
            y = 452 - 22 * t; x = 330 + 9 * t + (-1) ** i * (15 - t); r = 1 - t * .08; yy, xx = S.grid(); m = ((xx // 2 * 2 - x) / (11 * r)) ** 2 + ((yy // 2 * 2 - y) / (6 * r)) ** 2 < 1; s.a[m] = S.hx('6c78b4')
        S.rect(s, 191, 232, 209, 362, '4c3458'); S.rect(s, 195, 236, 205, 358, '8c6450'); S.rect(s, 130, 196, 282, 266, '4c3458'); S.rect(s, 135, 201, 277, 261, 'b88c68'); S.rect(s, 130, 188, 282, 200, 'fcfaff'); S.rect(s, 184, 354, 216, 366, 'fcfaff')
        for y, x in ((214, 250), (228, 232), (242, 258)): S.rect(s, 150, y, x, y + 5, '6c4c50')
        S.f32(s); S.big(s, S.keeper(), 520, 372, 3, True); return S.f32(s)
    return dict(last_sign=last_sign)


def MAPS():
    import map_quietside
    return dict(quietside=map_quietside)


def PARTS():
    """The note that somebody has folded twice, as in concept/quiet.py."""
    import story_slice as S

    def note(s):
        S.rect(s, 20, 20, 120, 84, '4c3c5c'); S.rect(s, 23, 23, 117, 81, 'fff4d8'); S.rect(s, 69, 23, 71, 81, 'd4bc98'); S.rect(s, 23, 51, 117, 53, 'd4bc98')
        for y, x in ((32, 104), (41, 96), (62, 108), (71, 74)): S.rect(s, 32, y, x, y + 3, '6c6880')
    a = S.Stage(); note(S.f32(a)); part = np.uint8(np.clip(a.a[20:84:2, 20:120:2], 0, 1) * 255)
    return dict(folded_note=np.dstack([part, np.full(part.shape[:2], 255, np.uint8)]))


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
    return dict(quietside=quiet)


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
