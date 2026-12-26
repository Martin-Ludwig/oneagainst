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


def sign(i, d=36):
    """One picture of a skill, smaller and in a round frame, the way it lies in the mouth of the Echo."""
    from PIL import Image
    a = (picture('skills')[48 * (i // 12):48 * (i // 12) + 48, 48 * (i % 12):48 * (i % 12) + 48] * 255).astype(np.uint8); a = np.array(Image.fromarray(a).resize((d, d), Image.LANCZOS)).astype(np.float32) / 255; h = (d - 1) / 2; y, x = np.mgrid[-h:h + 1, -h:h + 1]; r = np.hypot(x, y); a[r > d / 2 - .4, 3] = 0; e = (r <= d / 2 - .4) & (r > d / 2 - 2); a[e] = (*hx('c0fcec'), 1); return (a * 255).astype(np.uint8)


def echo_(an='idle', i=0, signs=(), **kw):
    """The Echo with the signs of what it has heard."""
    import echo; p = echo.frames()[an][i] | kw; im, _, spots = echo.draw(p); im = im.copy(); x, y = spots['sign']; x, y = int(x + echo.OX), int(y + echo.H - echo.OY)
    for k, n in enumerate(signs): d = 36 if len(signs) == 1 else 32; t = sign(n, d); a = x - d // 2 + int((k - (len(signs) - 1) / 2) * (d + 1)); b = y - d // 2; m = t[..., 3] > 100; im[b:b + d, a:a + d][m] = t[m]
    return im, echo.OX, echo.H - echo.OY


HEARD = (4, 30)


def echo(): line_up(f'{OUT}/echo.png', [[('rests', echo_()), ('listens', echo_('listen', 4)), ('holds a sign', echo_('hold', 0, HEARD[:1])), ('holds two', echo_('two', 0, HEARD))], [('charges', echo_('wind', 3)), ('answers', echo_('slash', 0)), ('is hit', echo_('hurt', 0)), ('has been first', echo_('down', 2))]], back=CAVE, width=1500, ink='e4dcf8')


def oven_(an='idle', i=0, heat=0., **kw):
    import oven; return oven.draw(oven.frames(heat)[an][i] | kw)[0], oven.OX, oven.H - oven.OY


def oven(): line_up(f'{OUT}/ofen.png', [[('cold', oven_()), ('a third', oven_(heat=.34, eyes='fierce')), ('two thirds', oven_(heat=.67, eyes='fierce')), ('hot', oven_(heat=1., eyes='fierce'))], [('lets off steam', oven_('steam', 3, .9)), ('the door is open', oven_('open', 2, .9)), ('hot loaf', oven_('loaf', 1, .5)), ('feels better', oven_('down', 3, 0.))]], back=RAIN, width=1500)


FOES = [('Dumpling', 'dumpling'), ('Whisk', 'whisk'), ('Glimmer', 'glimmer'), ('Tuner Bat', 'tunerbat')]


def everybody(): return [[(t, of(n)) for t, n in FOES], [('The Old Oven', oven_()), ('The Echo', echo_()), ('it listens', echo_('listen', 4))]]
def figures(): line_up(f'{OUT}/figuren.png', everybody(), back='8c94b4')
def shapes(): line_up(f'{OUT}/silhouetten.png', everybody(), back='c4d4ec', black=True)


def moves(): line_up(f'{OUT}/bewegungen.png', [[(f'{t} {a}', of(n, a, i)) for a, i in (('idle', 3), ('wind', 3), ('slash', 0), ('raise', 3), ('hurt', 0), ('down', 3))] for t, n in FOES], back='8c94b4', width=1900)


def rim(im, tone='c8f0f0', dim=1.):
    """A light edge from above, for whoever stands in the dark. In the game the light twin of the sheet does this."""
    im = im.copy(); full = im[..., 3] > 0; up = np.zeros_like(full); inner = full.copy()
    for d in (1, 2): up |= full & ~np.roll(full, d, 0); inner &= np.roll(full, d, 0)
    im[..., :3] = np.clip(im[..., :3] * dim, 0, 255).astype(np.uint8); m = full & ~(np.roll(full, 2, 0) & (np.roll(full, 2, 1) & np.roll(full, -2, 1) if dim > 1 else full)); im[m, :3] = (np.array(hx(tone)) * 255).astype(np.uint8) if hx(tone).max() <= 1 else hx(tone); return im


def muddy(im, seed=4):
    """Splashes of mud on the lower half of a figure."""
    im = im.copy(); r = np.random.default_rng(seed); ys, xs = np.where(im[..., 3] > 0); lo, hi = ys.max(), ys.min(); Y, X = np.mgrid[:im.shape[0], :im.shape[1]]; full = im[..., 3] > 0
    for _ in range(26): x = r.choice(xs); y = lo - (lo - hi) * r.random() ** 1.7 * .62; q = r.uniform(1, 3.4); m = full & (((X - x) / q) ** 2 + ((Y - y) / (q * .8)) ** 2 < 1); im[m, :3] = im[m, :3] * .25 + np.array([116, 78, 66]) * .75; k = m & ~np.roll(m, 1, 0); im[k, :3] = (176, 134, 108)
    return im


def fight(place_, foe, hard=False):
    """A fight on one of the two roads: dry or muddy, lit or dark."""
    import story
    from august import her, hero_
    dark = place_ == 'caves' and hard; land = (.50, .48, .66) if dark else (1, 1, 1); lay = story.picture
    if place_ == 'corner' and hard: story.Stage.layer, keep = (lambda s, name, *a, _l=story.Stage.layer, **k: _l(s, 'corner_mud_ground' if name == 'corner_ground' else name, *a, **k)), story.Stage.layer
    s = story.place(place_, sky=land, land=land, rays=.2 if dark else .8)
    if place_ == 'corner' and hard: story.Stage.layer = keep
    im, ox, oy = foe; im = muddy(im) if place_ == 'corner' and hard else im
    t = np.array((.72, .70, .84), np.float32) if dark else None; f = (lambda q: (rim(q[0], *(('f0ffff', 1.25) if dark else ())), *q[1:])) if place_ == 'caves' else (lambda q: q); s.sprite(*f(her()), 118, 282, 2, shadow=.32, tint=t); s.sprite(*f(hero_()), 200, 290, 2, shadow=.32, tint=t); s.sprite(*f((im, ox, oy)), 452, 290, 2, shadow=.32, tint=t if foe[0].shape[1] < 200 else None); s.layer(place_ + '_near', 330, 200, x=-40, tint=np.array(land, np.float32)); s.vignette(); return s


def area(name, rows):
    a = [fight(name, *q).a for q in rows]; g = lambda q: np.repeat((q @ np.array([.3, .59, .11], np.float32))[..., None], 3, -1); s = Stage(1920, 960); s.a = np.concatenate([np.concatenate(a, 1), np.concatenate([g(q) for q in a], 1)], 0); s.save(f'{OUT}/ort-{name}.png', 1)


def corner(): area('corner', [(oven_('idle', 1, 0.),), (oven_('open', 2, .9), False), (of('dumpling'), True)])
def caves(): area('caves', [(echo_('listen', 4),), (echo_('two', 0, HEARD),), (of('tunerbat'), True)])


def clothes():
    """What the two bring home: a pot holder on Tau's coat, a cloth on Riva's hip that rustles a moment too late."""
    import hero, partner; H, P = hero.frames(), partner.frames(); t = lambda f, an, i, **k: (f(H[an][i] | k)[0], hero.OX, hero.H - hero.OY); r = lambda f, an, i, **k: (f(P[an][i] | k)[0], partner.OX, partner.H - partner.OY)
    line_up(f'{OUT}/kleidung.png', [[('before', t(hero.draw_knit, 'idle', 1)), ('Pot holder', t(hero.draw_holder, 'idle', 1)), ('in a run', t(hero.draw_holder, 'slash', 1)), ('at rest', t(hero.draw_holder, 'fist', 1, sheathed=True, bare=True))], [('before', r(partner.draw_vest, 'idle', 1)), ('Rustling cloth', r(partner.draw_cave, 'idle', 1)), ('a moment later', r(partner.draw_cave, 'idle', 1, rustle=True)), ('in a blow', r(partner.draw_cave, 'slash', 1, rustle=True))]], k=4, back='a8b8d0', width=1500)


def world():
    """The map in its four states, and the planet."""
    import chart, map_rounds
    s = Stage(1280, 1176)
    for i, w in enumerate((dict(), dict(oven=True), dict(echo=True), dict(oven=True, echo=True))): m = np.kron(map_rounds.paint(**w), np.ones((2, 2, 1))); s.a[392 * (i // 2):392 * (i // 2) + 392, 640 * (i % 2):640 * (i % 2) + 640] = m[:392, :640]
    s.a[784:] = hx('100e2c'); p = chart.PLANETS['rounds'](); s.sprite(p, p.shape[1] // 2, p.shape[0], 640, 1170, 3); s.save(f'{OUT}/karte-planet.png', 1)


def scene(n):
    import story_rounds; getattr(story_rounds, n)().save(f'{OUT}/szene-{n}.png', 2)


SCENES = ('bakers', 'courtyard', 'whitecap', 'bridge', 'hills', 'ask', 'table')
JOBS = dict(clothes=clothes, world=world, corner=corner, caves=caves, echo=echo, oven=oven, figures=figures, shapes=shapes, moves=moves)


def run(n): scene(n) if n in SCENES else JOBS[n]()


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    with ProcessPoolExecutor(4) as ex: list(ex.map(run, sys.argv[2:] or [*JOBS, *SCENES]))
