"""Concept pictures for the fifth act: python3 concept/arc5.py <folder> [picture ...]. SPOILERS.

figures, shapes, bosses, giant   everybody side by side in the size of the game, black, and in every state the rules need
moonaisle, dreamaisle, ...       each place with a pair of fighters in front of it, before and after, and in greyscale
"""
import importlib, sys
from concurrent.futures import ProcessPoolExecutor
from stage import *
import hero
from story import place, dark, ring, big

OUT = sys.argv[1] if __name__ == '__main__' and len(sys.argv) > 1 else '.'


def of(name, an='idle', i=1, fk={}, **kw):
    """A picture of a figure and where its feet are, seen the way the game shows foes."""
    m = importlib.import_module(name); return m.draw(m.frames(**fk)[an][i], **kw)[0], m.W - m.OX if name in ('hero', 'partner') else m.OX, m.H - m.OY


def tau(an='idle', i=1, draw=hero.draw_patch): return draw(hero.frames()[an][i])[0], hero.OX, hero.H - hero.OY


def line_up(path, rows, k=2, back='6c7690', width=1280, black=False, pad=26):
    """Rows of (caption, picture). Everybody stands on the same line."""
    rows = [[(t, p) for t, p in r] for r in rows]; high = [max(p[2] for _, p in r) * k + pad for r in rows]; s = Stage(width, sum(high) + 20); s.a[:] = hx(back); y = 0
    for r, h in zip(rows, high):
        y += h; b = [np.nonzero(p[0][..., 3].any(0))[0][[0, -1]] for _, p in r]; w = [(v - u) * k for u, v in b]; gap = (width - sum(w)) / (len(r) + 1); x = gap
        for (t, (img, ox, oy)), (u, v), q in zip(r, b, w):
            img = img.copy()
            if black: img[..., :3] = 14
            s.sprite(img, ox, oy, x + (ox - u) * k, y - 14, k, shadow=0 if black else .22); s.text(t, x + q / 2, y - 6, 'e8ecf4', 1 if q < 150 else 2, None, True); x += q + gap
    s.save(path, 1)


SMALL = [('Crate', ('crate',)), ('Label', ('label',)), ('Rolling Ladder', ('rolling_ladder',))]
BIG = [('The Packer', ('packer',)), ('The Stocktaker', ('stocktaker',)), ('The Stopper', ('stopper',))]


def everybody(): return [[('Tau', tau())] + [(t, of(*a)) for t, a in SMALL] + [('Emil', of('emil'))], [(t, of(*a)) for t, a in BIG], [('The Claimant', of('claimant'))]]


def figures(): line_up(f'{OUT}/figuren.png', everybody())
def shapes(): line_up(f'{OUT}/silhouetten.png', everybody(), black=True, back='c8ccd4')


def bosses():
    P = lambda n: of('packer', wrap=n); line_up(f'{OUT}/bosse-zustaende.png', [[(f'{n} layers', P(n)) for n in (4, 3, 2)], [('1 layer', P(1)), ('0 layers', P(0)), ('tapes', of('packer', 'stab', 0))],
        [('counts', of('stocktaker')), ('nods off', of('stocktaker', 'down', 2)), ('the herd', of('stocktaker', 'gather', 3))], [('sits', of('stopper')), ('in the air: twice the damage', of('stopper', 'air', 0)), ('two holes', of('stopper', fk=dict(leak=2.)))]], width=1320)


def giant():
    G = lambda n, an='idle', i=1, gone=(): of('claimant', an, i, dict(size=n), size=n, gone=gone)
    line_up(f'{OUT}/claimant-groessen.png', [[('5', G(5)), ('4', G(4, gone=(0,))), ('3', G(3, gone=(0, 1))), ('2', G(2, gone=(0, 1, 2))), ('1', G(1))], [('August', G(5, 'pull_a', 3)), ('Echo', G(5, 'pull_e', 3)), ('Laughter', G(5, 'pull_l', 3))]], width=1400)
    line_up(f'{OUT}/emil.png', [[(t, of('emil', t)) for t in ('idle', 'afraid', 'card', 'stand')]], k=4, width=1200)


def coat(): line_up(f'{OUT}/tau.png', [[('Patch Coat, short cloth', tau()), ('mended dagger', tau('slash', 1)), ('alone', tau('cloth', 1))], [('sewn, crookedly', tau(draw=hero.draw_sewn)), ('at the table', tau('sit', 0, hero.draw_sewn)), ('fist', tau('fist', 1, hero.draw_sewn))]], k=4, width=1400)


FIGHT = dict(moonaisle=('packer', dict(wrap=4), 'crate'), dreamaisle=('stocktaker', {}, 'label'), cellar=('stopper', {}, 'rolling_ladder'), drawer=('claimant', {}, None))


def show(name, foe, kw, home=False):
    if home:
        import shutil; a, b = f'{ASSETS}/{name}_far.png', f'{ASSETS}/{name}_home_far.png'; import story; was = open(a, 'rb').read(); shutil.copy(b, a)
        try: s = place(name, land=(1.04, 1.0, .98), rays=1.)
        finally: open(a, 'wb').write(was)
    else: s = place(name, rays=.8)
    if name == 'drawer': ring(s, .8)
    s.sprite(*tau(), 200, 290, 2, shadow=.4); s.sprite(*of(foe, **kw), 446, 290, 2, shadow=.4); s.layer(name + '_near', 330, 200, x=-40); s.vignette(); return s


def area(name):
    boss, kw, small = FIGHT[name]; a = show(name, boss, kw).a; b = show(name, small or 'claimant', {} if small else dict(size=1, fk=dict(size=1)), True).a
    g = lambda q: np.repeat((q @ np.array([.3, .59, .11], np.float32))[..., None], 3, -1); s = Stage(1280, 960); s.a = np.concatenate([np.concatenate([a, b], 1), np.concatenate([g(a), g(b)], 1)], 0); s.save(f'{OUT}/ort-{name}.png', 1)


def world():
    """The map before and after each of the three returns and at the end, and the planet beside those that are known."""
    import chart, map_depot
    s = Stage(1280, 784); ways = [np.kron(map_depot.paint(True, k), np.ones((2, 2, 1))) for k in (0, 1, 2, 4)]
    for i, m in enumerate(ways): s.a[392 * (i // 2):392 * (i // 2) + 392, 640 * (i % 2):640 * (i % 2) + 640] = m[:392, :640]
    s.save(f'{OUT}/karte.png', 1); s = Stage(1280, 420); s.a[:] = hx('100e2c'); x = 20
    for k in ('green', 'low', 'depot'): q = chart.PLANETS[k](); s.sprite(q, 0, q.shape[0], x, 400, 3); x += 3 * q.shape[1] - 20
    s.save(f'{OUT}/planet.png', 1)


def scenes():
    import story_depot
    for n in story_depot.ALL: getattr(story_depot, n)().save(f'{OUT}/szene-{n}.png', 1)


JOBS = dict(figures=figures, shapes=shapes, bosses=bosses, giant=giant, coat=coat, world=world, scenes=scenes)


def run(n): JOBS[n]() if n in JOBS else area(n)


if __name__ == '__main__':
    with ProcessPoolExecutor(4) as ex: list(ex.map(run, sys.argv[2:] or [*JOBS, *FIGHT]))
