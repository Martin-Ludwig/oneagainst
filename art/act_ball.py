"""The pictures of the act "ball". acts.py says what may stand here."""
import numpy as np


def FOES():
    import canape, chandelierarm, dancecard
    return [canape, dancecard, chandelierarm]


def BOSSES():
    import bidder, rabbit, wallflower
    from acts import big
    return [wallflower, bidder, (rabbit, '_big', big(rabbit.frames()), {})]      # a champion of the gallery


def FIGURES():
    """The hat in its six states, and an old lady."""
    import grandma as g, hat as h
    return [(n, m.frames(), m.draw, m.OX, m.OY, m.H) for n, m in (('hat', h), ('oldlady', g))]


def ICONS():
    import skillicons_ball
    return [skillicons_ball]


def LIDS():
    from tin import R
    return {'cheapfloor': ('1c3c4c 2c5c68 44848c 74b0a8 b0dccc ecfce8', R('4c2c14 9c6420 dca038 fcd870 fffad0 ffffff')), 'gallery': ('2c1848 4c2c70 7448a0 a478c8 d4b4e8 fcf0ff', R('4c2c14 9c6420 dca038 fcd870 fffad0 ffffff'))}


def STICKERS():
    el = lambda u, v, x, y, a, b: np.hypot((u - x) / a, (v - y) / b) < 1; bx = lambda u, v, x0, y0, x1, y1: (u > x0) & (u < x1) & (v > y0) & (v < y1)

    def hat(u, v):
        """A hat on its back, and one coin above it."""
        return 'ecfce8', [(bx(u, v, -7.6, -2, 7.6, 10), '28204c'), (bx(u, v, -6.4, -1, 6.4, 9), '5c5490'), (bx(u, v, -6.4, .4, 6.4, 3), '5cb8b0'), (bx(u, v, -11.6, -4, 11.6, -1), '28204c'), (bx(u, v, -10.6, -3.2, 10.6, -2), '8078b4'), (el(u, v, 1, -8, 3.6, 3.6), '9c6420'), (el(u, v, 1, -8, 2.4, 2.4), 'fcd870')]

    def card(u, v):
        """A card that goes up."""
        return 'fcf0ff', [(bx(u, v, -1.3, 2, 1.3, 12), 'b07820'), (bx(u, v, -8, -11, 8, 4), '4c2c70'), (bx(u, v, -6.6, -9.6, 6.6, 2.6), 'fffaf0'), ((np.abs(u) < 5 - (-(v + 2.6)) * .9) & (v < -2.6) & (v > -8.4), '7448a0'), (bx(u, v, -1.8, -3, 1.8, 1.4), '7448a0')]

    return dict(cheapfloor=hat, gallery=card)


def GEMS():
    from gear import ramp
    return {'kunzite': ramp('8c3c74', 'cc74a8', 'f0a8cc', 'fcd8ec', 'fffaff'), 'benitoite': ramp('101c6c', '2c44b8', '5c80ec', 'a4c8fc', 'f4fcff')}


SHINE = {'kunzite': .5, 'benitoite': .9}


def PLANETS():
    """Water, a meadow, one branch across: the look before anything is told."""
    return dict(favours=ball_)


def ball_(step=0):
    """step: as in map_favours.paint."""
    import map_favours as m
    from chart import Ball, rgb
    s = Ball(42, 361); s.free = True; s.paint(s.on, ('2c6c8c', '3c84a0', '54a0b0', '7cbcc0')); g = s.on & (s.x + .25 * np.sin(s.y * 5) > .02); s.a[g, :3] = rgb('6cac60') / 255; b = s.on & (np.abs(s.y - .22 - .12 * np.sin(s.x * 3)) < .085); s.a[b, :3] = rgb('946450') / 255; s.light(.55)
    s.put(m, m.hall_, 0., .34, .30)
    if step > 1: s.put(m, m.cube_, .52, -.40, .26)
    if step > 2: s.put(m, lambda: m.pier_(step > 3), -.55, -.30, .34)
    return s.finish('a4dcd8')


def STILLS():
    """The stills of the act, under the keys of the game. The plan on the wall has two more for later."""
    from types import SimpleNamespace
    import story_ball as S
    paint = {n: getattr(S, f) for n, f in S.NAMES.items()}
    return [SimpleNamespace(ALL=tuple(paint), NAMES={n: n for n in paint}, **paint)]


def TOWNS():
    """The wall with the plan."""
    def wall():
        import story_ball
        return story_ball.plan(1)
    return dict(noticewall=wall)


def MAPS():
    import map_favours
    return dict(favours=map_favours)
