"""Concept drawings of the twenty-fourth act (SPOILER for Martin): python3 art/concept/peak.py <folder> [picture ...]"""
import functools, os, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stage import *
import gear, passage, sugar
from august import line_up
from passage import INK, finish, grey, of, riva as riva_, tau as tau_
from sugar import glyph
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/peak'
BACK = 'a8b4cc'
tau, riva = functools.partial(tau_, look='snow'), functools.partial(riva_, look='snow')
black = lambda q: (np.where(np.array(q[0])[..., 3:] > 0, np.array([24, 28, 52, 255], np.uint8), 0).astype(np.uint8), *q[1:])


def sheet_of(a, name): passage.OUT = OUT; passage.sheet_of(a, name)


# ---------------------------------------------------------------- the figures

FOES = (('Snow Globe', 'snowglobe', 'Fullest Globe'), ('Icicle', 'icicle', None), ('Hole Punch', 'holepunch', 'Hungriest Punch'), ('Boot Rack', 'bootrack', 'Tidiest Rack'))


def foes():
    P = (('at rest', 'idle', 0), ('strike, start', 'wind', 2), ('strike', 'slash', 0), ('big, start', 'raise', 3), ('big', 'final', 1), ('hit', 'hurt', 0), ('beaten', 'down', 3)); own = dict(icicle=[('shield', 'guard', 0)], bootrack=[('shield', 'guard', 0)])
    line_up(f'{OUT}/gegner.png', [[(n if t == 'at rest' else t, of(m, a, i)) for t, a, i in P] + [(t, of(m, a, i)) for t, a, i in own.get(m, ())] + ([(lead, of(m, big=1.))] if lead else []) for n, m, lead in FOES], k=2, back=BACK, width=2500)


def shapes(): line_up(f'{OUT}/silhouetten.png', [[(n, black(of(m))) for n, m, _ in FOES], [(n, black(of(m))) for n, m in BOSSES]], k=2, back=BACK, width=1900)


USUAL = [('strike, start', 'wind', 2), ('strike', 'slash', 0), ('big, start', 'raise', 3), ('big', 'final', 1), ('hit', 'hurt', 0), ('beaten', 'down', 3)]
def boss(name, m, own, width=2300): line_up(f'{OUT}/boss-{m}.png', [[(name, of(m))] + [(t, of(m, a, i)) for t, a, i in own], [(t, of(m, a, i)) for t, a, i in USUAL]], k=2, back=BACK, width=width)
def rescuer(): boss('The Rescuer', 'rescuer', [('somebody was loud', 'listen', 1), ('it jumps', 'cover', 0), ('it lies on top', 'cover', 3), ('it digs', 'dig', 1)], 2700)
def sentry(): boss('The Sentry', 'sentry', [('it whistles', 'whistle', 1), ('it dives', 'dive', 1), ('in the snow', 'hidden', 1), ('it comes up', 'pop', 2)], 2100)
def aunt(): boss('Aunt Winter', 'auntwinter', [('under the snow', 'snowed', 1), ('she shakes it off', 'shake', 2), ('friendly', 'kind', 1), ('she leans on it', 'lean', 0)], 2900)
def box(): boss('Letterbox', 'doorbox', [('it waits', 'idle', 3)], 2300)
def latch(): boss('Colonel Latch', 'latch', [('he runs', 'run', 0), ('he locks', 'lock', 1), ('in the snow', 'stuck', 1), ('done', 'salute', 0)], 1500)


def at(place, foe, **kw): import story; return sugar.two(story.place(place, rays=.35), him=tau(), her=riva(), foe=foe)
def places(): sheet_of([at('slope', of('rescuer')), at('cable', of('sentry')), at('huts', of('doorbox'))], 'orte')
def finale(): sheet_of([at('ridge', of('auntwinter')), at('ridge', of('auntwinter', 'raise', 3))], 'ort-finale')
def more(): sheet_of([at('slope', of('snowglobe')), at('cable', of('holepunch')), at('huts', of('bootrack'))], 'orte-mit-gegnern')


# ---------------------------------------------------------------- the signs of the fight

def flake(s, x, y, k=2, col='ffffff'):
    for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)): s.a[int(y + dy * k):int(y + dy * k) + k, int(x + dx * k):int(x + dx * k) + k] = hx(col)


def white(s, m, base='f0f6fc', shade='94aed8'):
    """Snow with an outline: light on top, blue below."""
    m = np.kron(m[::2, ::2], np.ones((2, 2))) > 0; o = m.copy()
    for d in (2, 4): o |= np.roll(m, d, 0) | np.roll(m, -d, 0) | np.roll(m, d, 1) | np.roll(m, -d, 1)
    s.a[o] = hx(INK); s.a[m] = hx(base); low = m & ~np.roll(m, -6, 0); s.a[low] = hx(shade)


def edge(s, n, x=455, y=200, r=112):
    """The snow on the upper edge of the ring: five steps, each wider and thicker than the last, with a notch between them that one can count. At the fifth it hangs over."""
    if not n: return
    yy, xx = np.mgrid[0:s.h, 0:s.w]; d = np.hypot(xx - x, yy - y); a = np.degrees(np.arctan2(xx - x, y - yy)); w = 15 * n; thick = 6 + 3.4 * n; q = clamp(1 - np.abs(a) / w); lump = np.abs(np.sin(np.radians(a) * 180 / 30 * np.pi / 2 + np.pi / 2 * (n % 2 == 0)))
    top = r + 3 + thick * q ** .45 * (.62 + .38 * lump); low = r - 3 - (9 * (lump > .7) * q ** .5 if n == 5 else 0); white(s, (d < top) & (d > low) & (np.abs(a) < w))
    if n == 5: [flake(s, x + dx, y + dy, 2, 'f0f6fc') for dx, dy in ((-60, -78), (-22, -92), (18, -84), (52, -76), (34, -62))]
clamp = lambda v: np.clip(v, 0, 1)


def trickle(s, who):
    """Fine snow over whoever was loud last. Over us it comes from a small cloud, over the foe from the edge of the ring itself."""
    r = np.random.default_rng(3); yy, xx = np.mgrid[0:s.h, 0:s.w]; x, y, w, n = (150, 118, 52, 22) if who == 'us' else (455, 104, 62, 26)
    if who == 'us': white(s, (((xx - x) / 34) ** 2 + ((yy - y + 6) / 7) ** 2 < 1) | (((xx - x + 12) / 15) ** 2 + ((yy - y + 13) / 10) ** 2 < 1) | (((xx - x - 10) / 18) ** 2 + ((yy - y + 15) / 13) ** 2 < 1))
    for i in range(n): X, Y = int(x + r.uniform(-1, 1) * w), int(y + 6 + 84 * r.uniform(0, 1)); k = 4 if i % 3 == 0 else 3; s.a[Y + 1:Y + k + 2, X - 1:X + k + 1] = hx('5c78b4'); s.a[Y:Y + k, X:X + k] = hx('ffffff')


def fallen(s, who):
    """It has come down: a heap up to the shoulders, and it is still flying."""
    x, w, h = (150, 96, 74) if who == 'us' else (455, 108, 92); yy, xx = np.mgrid[0:s.h, 0:s.w]; n = 6 * np.sin(xx / 13) + 4 * np.sin(xx / 7 + 1); q = 1 - ((xx - x) / w) ** 2; white(s, (q > 0) & (yy > 296 - h * np.sqrt(clamp(q)) - n * clamp(q * 2)) & (yy < 300 + 4 * np.sin(xx / 17))); r = np.random.default_rng(5)
    for _ in range(26): a = r.uniform(.1, 3.04); d = r.uniform(1.02, 1.45); X, Y, k = x + d * w * np.cos(a), 284 - d * (h + 24) * np.sin(a), int(r.integers(3, 8)); m = np.hypot(xx - X, yy - Y) < k; white(s, m)


def knot(s, n, x=320, y=459):
    """The end of the scarf and the end of the cape, below the clock. Three changes tie three loops, and then it is pulled tight."""
    yy, xx = np.mgrid[0:s.h, 0:s.w] // 2 * 2.; d = np.full(xx.shape, 1e9)
    def way(P):
        nonlocal d
        for (a, b), (e, f) in zip(P, P[1:]): t = clamp(((xx - a) * (e - a) + (yy - b) * (f - b)) / ((e - a) ** 2 + (f - b) ** 2 + 1e-6)); d = np.minimum(d, np.hypot(xx - a - t * (e - a), yy - b - t * (f - b)))
    if n < 3:
        way([(x - 58, y + 5 + 2 * np.sin(k / 3)) if False else (x - 58 + 116 * k / 24, y + 6 + 2 * np.sin(k * .8)) for k in range(25)])
        for i in range(n): c = x + 34 * (i - 1); way([(c + 9 * np.sin(t), y - 5 - 11 * np.cos(t)) for t in np.linspace(0, 6.283, 21)])
    else: way([(x - 60, y - 3), (x - 20, y + 2)]); way([(x + 60, y - 3), (x + 20, y + 2)])
    s.a[d < 7] = hx(INK); s.a[d < 4.4] = hx('d83c40'); s.a[d < 1.2] = hx('ff8c60')
    if n < 3: [s.a.__setitem__(np.abs(np.hypot(xx - x - 34 * (i - 1), yy - y - 6) - 0) < 3, hx('7c1c34')) for i in range(n, 3)]                    # here the next loop will be
    else:
        for r_, c in ((21, INK), (18, 'c62c38')): s.a[(((xx - x) / r_) ** 2 + ((yy - y) / (r_ * .8)) ** 2) < 1] = hx(c)
        for k in (-1, 0, 1): m = (np.abs((yy - y) - .55 * (xx - x - 11 * k)) < 1.6) & (((xx - x) / 17) ** 2 + ((yy - y) / 13.6) ** 2 < 1); s.a[m] = hx('7c1c34')
        m = (((xx - x + 5) / 6) ** 2 + ((yy - y + 7) / 2.6) ** 2) < 1; s.a[m] = hx('ff9660')
        for q in range(8): a = q * np.pi / 4 + .39; X, Y = xx - x, yy - y; m = (np.abs(X * np.sin(a) - Y * np.cos(a)) < 1.6) & (X * np.cos(a) + Y * np.sin(a) > 25) & (X * np.cos(a) + Y * np.sin(a) < 33) & (np.abs(Y) < 22); s.a[m] = hx('ffe08c')


def bond(s, him=(168, 212), her=(118, 214), loops=3):
    """His scarf and her cape are one piece now. The knot hangs between them, whatever the two are doing."""
    yy, xx = np.mgrid[0:s.h, 0:s.w] // 2 * 2.; d = np.full(xx.shape, 1e9); a, b = np.array(him, float), np.array(her, float); m = (a + b) / 2 + (0, 22); T = np.linspace(0, 1, 15); P = [(1 - t) ** 2 * a + 2 * t * (1 - t) * (2 * m - (a + b) / 2) + t * t * b for t in T]
    W_ = [P] + [[m + (11 * (i - 1) + 5.4 * np.sin(q), 5 - 6.4 * np.cos(q)) for q in np.linspace(0, 6.283, 13)] for i in range(loops)]
    for w in W_:
        for u, v in zip(w, w[1:]): e = v - u; t = clamp(((xx - u[0]) * e[0] + (yy - u[1]) * e[1]) / (e @ e + 1e-6)); d = np.minimum(d, np.hypot(xx - u[0] - t * e[0], yy - u[1] - t * e[1]))
    s.a[d < 5.4] = hx(INK); s.a[d < 3.2] = hx('c62c38'); s.a[d < 1.] = hx('ff7a58'); s.a = s.a.astype(np.float32)


def fight(place, foe, hp, ring, extra=None, him=None):
    knotted = place in ('cable', 'ridge'); him = him or tau(look='tied' if knotted else 'snow')
    def more(s): knotted and bond(s); extra and extra(s)
    return sugar.fight(place, foe, '', hp, ring, him=him, her=riva(), extra=more)
def both(*fs):
    def go(s):
        for f in fs: f(s); s.a = s.a.astype(np.float32)
    return go
E_ = lambda n: lambda s: edge(s, n)
T_ = lambda w: lambda s: trickle(s, w)
K_ = lambda n: lambda s: knot(s, n)
def covered(s, slip=0): s.sprite(*of('tucked', 'slip' if slip else 'idle', 1), 180, 292, 2)
def small(m, an, i, x, y, k=1, flip=False): return lambda s: s.sprite(*of(m, an, i), x, y, k, flip)


def fights1(): sheet_of([fight('slope', of('snowglobe'), (90, .8, 240), .3, both(E_(1), T_('us')), tau('slash', 1)), fight('slope', of('icicle', 'wind', 2), (86, .7, 210), .6, both(E_(3), T_('foe'))), fight('slope', of('snowglobe', 'raise', 3), (80, .6, 180), .8, both(E_(5), T_('foe')))], 'anzeigen-1-schneekante')
def fights2(): sheet_of([fight('slope', of('snowglobe', 'hurt'), (86, .5, 150), None, lambda s: fallen(s, 'foe')), fight('huts', of('bootrack'), (60, .7, 210), .3, lambda s: fallen(s, 'us'), tau('hurt', 0)), fight('slope', of('rescuer', 'listen', 1), (80, .7, 240), .5, both(E_(4), T_('us')))], 'anzeigen-2-schnee-faellt')
def fights3(): sheet_of([fight('cable', of('sentry'), (90, .8, 240), .3, both(E_(2), T_('us'), K_(1))), fight('cable', of('sentry', 'hidden', 1), (80, .7, 210), None, both(E_(4), T_('us'), K_(2))), fight('cable', of('sentry', 'pop', 2), (80, .6, 180), .2, both(K_(3)), tau('slash', 1, look='tied'))], 'anzeigen-3-knoten')
def fights4(): sheet_of([fight('ridge', of('auntwinter', 'slash', 0), (90, .66, 230), .2, both(E_(2), T_('foe'), K_(1))), fight('ridge', of('auntwinter'), (80, .6, 210), .5, both(covered, E_(3), T_('us'), K_(2))), fight('ridge', of('auntwinter', 'wind', 2), (70, .3, 105), .6, both(small('latch', 'run', 0, 318, 238), E_(4), T_('us'), K_(3)))], 'anzeigen-4-finale')
def clothes():
    P = (('at rest', 'idle', 0), ('strike, start', 'wind', 2), ('strike', 'slash', 1), ('big', 'final', 1), ('hit', 'hurt', 0), ('beaten', 'down', 3)); still = dict(sheathed=True, bare=True)
    line_up(f'{OUT}/kleidung.png', [[('before', tau(look='towel'))] + [('Ice Pick' if a == 'idle' else t, tau(a, i)) for t, a, i in P] + [('out of a fight', tau('rest', **still)), ('tied', tau(look='tied'))], [('before', riva(look='feather'))] + [('Mittens' if a == 'idle' else t, riva(a, i)) for t, a, i in P] + [('out of a fight', riva('rest')), ('the blanket', of('tucked'))]], k=2, back=BACK, width=1900)


def lies():
    import story; s = sugar.two(story.place('slope', rays=.35), him=tau(), her=riva()); s.sprite(*of('rescuer', 'cover', 3), 236, 300, 2, shadow=.3); s.a = s.a.astype(np.float32); t = sugar.two(story.place('ridge', rays=.35), him=tau(), her=riva(), foe=of('auntwinter', 'shake', 2)); t.sprite(*of('latch', 'stuck', 1), 318, 240, 1); t.a = t.a.astype(np.float32); sheet_of([s, t], 'retter-und-latch')


SKILLS = (('slope_axe', 0, 'Ice Axe'), ('slope_axe', 1, 'Goes In'), ('slope_barrel', 0, 'Little Barrel'), ('slope_shake', 0, 'Shake It Up'), ('slope_breath', 0, 'Held Breath'), ('cable_mitten', 0, 'Big Mitten'), ('cable_card', 0, 'Punched Card'), ('cable_cabin', 0, 'Cabin Drop'), ('cable_line', 0, 'Safety Line'), ('huts_stool', 0, 'Warm Stool'), ('huts_boots', 0, 'Boots Off'), ('huts_slide', 0, 'Small Slide'), ('huts_light', 0, 'Light on Top'))
STONES = {'chalcedony': gear.ramp('142448', '24407c', '3c68b0', '6c9cd8', 'a8ccf0'), 'angelite': gear.ramp('34607c', '5c94b4', '80b8d4', 'a4d4e8', 'c8ecf8'), 'iolite': gear.ramp('18143c', '2c2468', '4c409c', '7c70cc', 'b8b0f0')}
def blank(w, h): s = Stage(w, h); s.a = np.zeros_like(s.a, dtype=np.float32) + hx('3c3454'); return s
def lay(s, im, x, y, k): s.paint(np.kron(np.asarray(im).astype(np.float32) / 255, np.ones((k, k, 1), np.float32)), x, y); s.a = s.a.astype(np.float32)
def label(s, t, x, y): s.text(t, x, y, 'f0dcc8', 2, None, True)


def world():
    """The map before the finale and after it, and the planet on the star chart."""
    import map_peak as m, chart; s = blank(1280, 830); [lay(s, np.dstack([np.clip(a, 0, 1) * 255, np.full(a.shape[:2], 255.)]), 640 * i, 0, 2) for i, a in enumerate((m.paint(True, 1), m.paint(True, 3, True)))]
    for i, (n, t) in enumerate((('hushmount', 'before'), ('hushmount_1', 'afterwards'))): im = chart.PLANETS[n](); lay(s, im, 250 + 420 * i, 410, 3); label(s, t, 250 + 420 * i + im.shape[1] * 3 // 2, 800)
    s.save(f'{OUT}/karte-und-planet.png', 2)


def small():
    """The lids, the stones, and what one finds."""
    import tin; gear.MATS |= {k: (v, .1 if k == 'chalcedony' else .3) for k, v in STONES.items()}; s = blank(1900, 580); yy, xx = np.mgrid[0:24, 0:24]
    for i, (n, t) in enumerate((('slope', 'Quiet Slope'), ('cable', 'The Last Gondola'), ('huts', 'Three Huts'))): im = Image.fromarray(tin.lid(n)); lay(s, im.resize((im.width * 2, im.height * 2), 0), 10 + 630 * i, 10, 1); label(s, t, 320 + 630 * i, 290)
    for i, (n, t) in enumerate((('chalcedony', 'Chalcedony'), ('angelite', 'Angelite'), ('iolite', 'Iolite'))):
        for q, x, y, k in ((gear.cut(n).copy(), 0, 0, 8), (gear.raw(n).copy(), 210, 90, 4)):
            m = (q[..., 3] > 0) & (q[..., :3].astype(int).sum(-1) > 130)
            if n == 'chalcedony': v = m & (np.abs(np.sin((yy + 1.6 * np.sin(xx / 3)) * .9)) > .94); q[v, :3] = (q[v, :3] * .84 + 24).astype(np.uint8)                       # bands, and no glint
            if n == 'iolite': v = m & (np.abs(xx + yy - 26) < 2.6); q[v, :3] = (q[v, :3] * .3 + np.array([250, 206, 90]) * .7).astype(np.uint8)                              # turned round it is yellow
            lay(s, q, 60 + 630 * i + x, 340 + y, k)
        label(s, t, 210 + 630 * i, 560)
    s.save(f'{OUT}/dosen-und-steine.png', 1)


def ringer():
    import bellringer as b; line_up(f'{OUT}/bell-ringer.png', [[(t, of('bellringer', a, i)) for t, a, i in (('at rest', 'idle', 0), ('greets', 'idle', 1), ('whispers', 'hush', 0), ('hush', 'hush', 1), ('asks', 'ask', 0), ('too loud', 'ears', 0))]], k=2, back=BACK, width=1700)


def drydock():
    """The map with Drydock after this act: over the town lies a cap of snow with a door, and before it a knitted dachshund."""
    import map_low as d, map_peak as m; a = np.clip(d.paint(), 0, 1)[:196]; M = m.Map(); M.a = a.copy(); x, y = d.PLACES['drydock']; M.put(m.snowed_in(), x, y + 10); s = blank(1280, 400)
    lay(s, np.dstack([M.a * 255, np.full(a.shape[:2], 255.)]), 0, 0, 2); q = M.a[max(y - 34, 0):y + 32, max(x - 44, 0):x + 52]; lay(s, np.dstack([q * 255, np.full(q.shape[:2], 255.)]), 670, 0, 6); s.save(f'{OUT}/karte-schneehaube.png', 2)


def found():
    """What stands by the wayside and what one finds, each with the line that belongs to it."""
    import story_peak as S, scene_peak as P; s = blank(1900, 760); wall = S.hut_room(window=None).a
    for i, (f, t, k) in enumerate(((S.green_hat, 'Green hat', 3), (S.post_hat, 'Post hat', 3), (S.wool_hat, 'Woolly hat', 3), (S.tin_, 'Tin of the day', 3), (S.lantern_, 'Lantern', 4), (S.scout, 'The scout, only from behind', 3))): im = f()[0]; lay(s, im, 60 + 300 * i, 300 - im.shape[0] * k, k); label(s, t, 60 + 300 * i + im.shape[1] * k // 2, 320)
    for i, (f, t) in enumerate(((S.sock_bell, 'A bell wears a sock'), (S.striped_bell, 'from run 2 on'), (S.two_dents, 'A seat with two dents'))): im = f()[0]; lay(s, im, 60 + 300 * i, 690 - im.shape[0] * 3, 3); label(s, t, 60 + 300 * i + im.shape[1] * 3 // 2, 710)
    for i, q in enumerate((False, True)): w = S.three_hooks(q).a[40:330, 150:490]; s.a[400:690, 1010 + 430 * i:1350 + 430 * i] = w; label(s, ('A wall with three hooks', 'after the finale')[i], 1180 + 430 * i, 710)
    s.save(f'{OUT}/funde-und-wegrand.png', 1)


def still(name, title): import story_peak; getattr(story_peak, name)().save(f'{OUT}/szene-{title}.png', 2)
def scenes(): import story_peak; return {f'scene_{n}': functools.partial(still, n, f'{i + 1:02d}-{t}') for i, (n, t) in enumerate(story_peak.SCENES.items())}


def icons(): [sugar.round_icons(__import__('skillicons_peak').PAINT, S, f'{OUT}/skills-{i + 1}.png') for i, S in enumerate((SKILLS[:7], SKILLS[7:]))]


BOSSES = (('The Rescuer', 'rescuer'), ('The Sentry', 'sentry'), ('Letterbox', 'doorbox'), ('Aunt Winter', 'auntwinter'), ('Colonel Latch', 'latch'))
JOBS = {f.__name__: f for f in (foes, shapes, rescuer, sentry, aunt, box, latch, places, finale, more, fights1, fights2, fights3, fights4, clothes, lies, icons, world, small, ringer, found, drydock)} | scenes()


def run(n): JOBS[n](); return n


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    with ProcessPoolExecutor(4) as ex:
        for n in ex.map(run, sys.argv[2:] or list(JOBS)): print(n)
