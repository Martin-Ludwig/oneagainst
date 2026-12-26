"""Concept pictures of the act after the fifth (spoilers: nothing of it may reach the owner): python3 art/concept/august.py <folder> [picture ...]"""
import os, sys
sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), os.path.dirname(os.path.dirname(os.path.abspath(__file__)))]
from concurrent.futures import ProcessPoolExecutor
from importlib import import_module
import numpy as np
from stage import Stage, hx

OUT = sys.argv[1] if __name__ == '__main__' and len(sys.argv) > 1 else '.'
SMALL = [('Letterbox', 'letterbox'), ('Sunshade', 'sunshade'), ('Pepper Mill', 'peppermill'), ('Beach Ball', 'beachball')]
BIG = [('Sir Shovel', 'sirshovel'), ('The Nose Dealer', 'nosedealer'), ('The Lifeguard', 'lifeguard'), ('Nana Flake', 'nanaflake')]


def of(name, an='idle', i=1, **kw): m = import_module(name); return m.draw(m.frames()[an][i] | kw)[0], m.OX, m.H - m.OY


def line_up(path, rows, k=2, back='c4d4ec', width=1280, black=False, pad=26, ink='302848'):
    """Rows of figures on one line each, with their names."""
    tall = [k * max(im.shape[0] - 6 for _, (im, _, oy) in r) + pad for r in rows]; s = Stage(width, sum(tall)); s.a[:] = hx(back); y = 0
    for r, h in zip(rows, tall):
        y += h; step = width / len(r)
        for i, (name, (im, ox, oy)) in enumerate(r):
            if black: im = im.copy(); im[..., :3] = 24
            v = np.where(im[..., 3].any(0))[0]; mid = (v[0] + v[-1]) / 2; x = int(step * (i + .5) - (mid - ox) * k) // 2 * 2; s.sprite(im, ox, oy, x, y - pad - 8, k, shadow=0 if black else .3)
            s.text(name, int(step * (i + .5)), y - pad + 4, ink, 2, None, True)
    s.save(path, 1)


def everybody(): return [[(t, of(n)) for t, n in q] for q in (SMALL, BIG)]
def figures(): line_up(f'{OUT}/figuren.png', everybody())
def shapes(): line_up(f'{OUT}/silhouetten.png', everybody(), black=True)


def bosses():
    line_up(f'{OUT}/bosse-zustaende.png', [[('no heap', of('sirshovel', 'scoop', 0, pile=0)), ('one layer', of('sirshovel', 'scoop', 1, pile=.34)), ('three layers', of('sirshovel', 'scoop', 4)), ('it is about to fall', of('sirshovel', 'shaky', 1)), ('buried', of('sirshovel', 'buried', 0))],
        [('five carrots', of('nosedealer')), ('three', of('nosedealer', left=3)), ('takes a bite', of('nosedealer', 'eat', 2, left=2)), ('none', of('nosedealer', left=0))],
        [('watches', of('lifeguard')), ('lifts the flipper', of('lifeguard', 'flip', 2)), ('whistle', of('lifeguard', 'whistle', 2)), ('blow', of('lifeguard', 'slash', 0))],
        [('one stitch', of('nanaflake')), ('three', of('nanaflake', 'knit', 4)), ('a scarf', of('nanaflake', 'wrapped', 0)), ('pushes the lid', of('nanaflake', 'push', 1))]], width=1500)


def hero_(an='idle', i=1):
    import hero; return hero.draw_spade(hero.frames()[an][i])[0], hero.OX, hero.H - hero.OY


def her(an='idle', i=1):
    import partner; return partner.draw_vest(partner.frames()[an][i])[0], partner.OX, partner.H - partner.OY


FIGHT = dict(doors=('sirshovel', 'scoop', 4, 'letterbox'), market=('nosedealer', 'idle', 1, 'peppermill'), july=('lifeguard', 'flip', 2, 'beachball'), thaw=('nanaflake', 'knit', 4, 'sunshade'))


def show(name, foe, an='idle', i=1):
    from story import place
    s = place(name, rays=.7); s.sprite(*her(), 118, 282, 2, shadow=.32); s.sprite(*hero_(), 200, 290, 2, shadow=.32); (lambda t: s.sprite(*t.towel(), 452 if an == 'flip' else 176, 302, 2, shadow=0))(import_module('lifeguard')) if name == 'july' else None; s.sprite(*of(foe, an, i), 452, 290, 2, shadow=.32); s.layer(name + '_near', 330, 200, x=-40); s.vignette(); return s


def area(name):
    boss, an, i, small = FIGHT[name]; a, b = show(name, boss, an, i).a, show(name, small).a; g = lambda q: np.repeat((q @ np.array([.3, .59, .11], np.float32))[..., None], 3, -1)
    s = Stage(1280, 960); s.a = np.concatenate([np.concatenate([a, b], 1), np.concatenate([g(a), g(b)], 1)], 0); s.save(f'{OUT}/ort-{name}.png', 1)


def clothes():
    import hero, partner; sit = partner.draw_vest(partner.stills()['sit'])[0], partner.OX, partner.H - partner.OY; F = hero.frames(); knit = lambda an, i: (hero.draw_knit(F[an][i])[0], hero.OX, hero.H - hero.OY)
    line_up(f'{OUT}/kleidung.png', [[('Tau', hero_()), ('scoops', hero_('slash', 1)), ('aims', hero_('aim', 3)), ('after the finale', knit('idle', 1)), ('the knitted patch', knit('fist', 1))], [('Riva', her()), ('waits', her('rest', 0)), ('hits', her('slash', 1)), ('kicks', her('kick', 1)), ('sits', sit)]], k=4, width=1600)


def world():
    """The map with three, two, one and no stamp, then the way it stays, and the planet beside those that are known."""
    import chart, map_august
    from stage import Stage, hx
    s = Stage(1280, 1176); ways = [dict(stamps=3), dict(open_way=True, stamps=2), dict(open_way=True, stamps=1), dict(open_way=True, stamps=0), dict(open_way=True, glass=True)]
    for i, w in enumerate(ways): m = np.kron(map_august.paint(**w), np.ones((2, 2, 1))); s.a[392 * (i // 2):392 * (i // 2) + 392, 640 * (i % 2):640 * (i % 2) + 640] = m[:392, :640]
    b = s.a[784:1176, 640:]; b[:] = hx('100e2c'); q = Stage(640, 392); q.a[:] = hx('100e2c'); p = chart.PLANETS['august'](); q.sprite(p, 0, p.shape[0], 320 - 3 * p.shape[1] // 2, 392, 3); b[:] = q.a; s.save(f'{OUT}/karte-planet.png', 1)


def scenes(*names):
    import story_august
    for n in names or story_august.ALL: getattr(story_august, n)().save(f'{OUT}/szene-{n}.png', 1)


JOBS = dict(scenes=scenes, world=world, clothes=clothes, figures=figures, shapes=shapes, bosses=bosses)


def run(n): JOBS[n]() if n in JOBS else scenes(n[6:]) if n.startswith('scene-') else area(n)


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    with ProcessPoolExecutor(4) as ex: list(ex.map(run, sys.argv[2:] or [*JOBS, *FIGHT]))
