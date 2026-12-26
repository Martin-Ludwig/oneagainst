"""Concept pictures of the seventh and eighth act (spoilers: nothing of it may reach the owner): python3 art/concept/rounds.py <folder> [picture ...]"""
import os, sys
sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), os.path.dirname(os.path.dirname(os.path.abspath(__file__)))]
from concurrent.futures import ProcessPoolExecutor
from importlib import import_module
import numpy as np
import august
from august import line_up, of
from stage import ASSETS, Stage, hx, picture

OUT = august.OUT = sys.argv[1] if __name__ == '__main__' and len(sys.argv) > 1 else '.'
CAVE, RAIN = '34305c', 'a8b4c8'


def sign(i):
    """One picture of a skill, half as large and in a round frame, the way it lies in the mouth of the Echo."""
    a = picture('skills')[48 * (i // 12):48 * (i // 12) + 48, 48 * (i % 12):48 * (i % 12) + 48]; a = a.reshape(24, 2, 24, 2, 4).mean((1, 3)); y, x = np.mgrid[-11.5:12, -11.5:12]; r = np.hypot(x, y); a = a.copy(); a[r > 11.6, 3] = 0; e = (r <= 11.6) & (r > 10); a[e] = (*hx('c0fcec'), 1); return (a * 255).astype(np.uint8)


def echo_(an='idle', i=0, signs=(), **kw):
    """The Echo with the signs of what it has heard."""
    import echo; p = echo.frames()[an][i] | kw; im, _, spots = echo.draw(p); im = im.copy(); x, y = spots['sign']; x, y = int(x + echo.OX), int(y + echo.H - echo.OY)
    for k, n in enumerate(signs): t = sign(n); a = x - 12 + int((k - (len(signs) - 1) / 2) * 25); b = y - 12; m = t[..., 3] > 100; im[b:b + 24, a:a + 24][m] = t[m]
    return im, echo.OX, echo.H - echo.OY


HEARD = (4, 30)


def echo(): line_up(f'{OUT}/echo.png', [[('rests', echo_()), ('listens', echo_('listen', 4)), ('holds a sign', echo_('hold', 0, HEARD[:1])), ('holds two', echo_('two', 0, HEARD))], [('charges', echo_('wind', 3)), ('answers', echo_('slash', 0)), ('is hit', echo_('hurt', 0)), ('has been first', echo_('down', 2))]], back=CAVE, width=1500, ink='e4dcf8')


def oven_(an='idle', i=0, heat=0., **kw):
    import oven; return oven.draw(oven.frames(heat)[an][i] | kw)[0], oven.OX, oven.H - oven.OY


def oven(): line_up(f'{OUT}/ofen.png', [[('cold', oven_()), ('a third', oven_(heat=.34, eyes='fierce')), ('two thirds', oven_(heat=.67, eyes='fierce')), ('hot', oven_(heat=1., eyes='fierce'))], [('lets off steam', oven_('steam', 3, .9)), ('the door is open', oven_('open', 2, .9)), ('hot loaf', oven_('loaf', 1, .5)), ('feels better', oven_('down', 3, 0.))]], back=RAIN, width=1500)


JOBS = dict(echo=echo, oven=oven)


def run(n): JOBS[n]()


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    with ProcessPoolExecutor(4) as ex: list(ex.map(run, sys.argv[2:] or [*JOBS]))
