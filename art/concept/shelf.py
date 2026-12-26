"""Concept drawings of the fifteenth act (SPOILER for Martin): python3 art/concept/shelf.py <folder> [picture ...]"""
import os, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stage import *
from august import line_up
import hero, partner, undertow
from yesterday import INK, ringed, tiny
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/shelf'
BACK = '6c94b8'
GREY = np.array([.3, .59, .11], np.float32)


def grey(a): return np.repeat((a @ GREY)[..., None], 3, -1)


def tau(an='idle', i=1, look='stamp', **kw):
    p = dict(hero.stills(), **{k: v[min(i, len(v) - 1)] for k, v in hero.frames().items()})[an]; return getattr(hero, 'draw_' + look)(p | kw)[0], hero.OX, hero.H - hero.OY


def riva(an='idle', i=1, look='parcel', **kw):
    p = dict(partner.stills(), **{k: v[min(i, len(v) - 1)] for k, v in partner.frames().items()})[an]; return getattr(partner, 'draw_' + look)(p | kw)[0], partner.OX, partner.H - partner.OY


def she(an='idle', i=0, **kw): return undertow.draw(undertow.frames()[an][i] | kw)[0], undertow.OX, undertow.H - undertow.OY


def place(state, pull=False, rays=.35):
    """One of the three states. pull: the second before the current comes."""
    import story
    if not pull: return story.place(state, rays=rays)
    kept = story.Stage.layer; story.Stage.layer = lambda s, n, *a, **k: kept(s, n.replace('_low_ground', '_pull_ground').replace('_low_rays', '_rays'), *a, **k)
    try: return story.place(state + '_low', rays=rays, far=state + '_far')
    finally: story.Stage.layer = kept


def boss():
    L = lambda *a: [(t, she(n, i, **k)) for t, n, i, k in a]
    line_up(f'{OUT}/the-undertow.png', [L(('at rest', 'idle', 0, {}), ('Fold, start', 'wind', 2, {}), ('Fold', 'slash', 0, {})), L(('Tuck In, start', 'raise', 3, {}), ('Tuck In', 'final', 1, {}), ('hit', 'hurt', 0, {})), L(('drifts', 'drift', 1, {}), ('empty hem', 'empty', 0, {}), ('pulls', 'pull', 1, {})),
        L(('the helmet', 'idle', 1, dict(wear='helm')), ('the beard', 'idle', 1, dict(wear='beard')), ('the feathers', 'idle', 1, dict(wear='plumes'))), L(('beaten', 'down', 1, {}), ('folds herself', 'down', 2, {}), ('asleep', 'down', 3, {}))], k=3, back=BACK, width=2100)


def places():
    """Every state as it is and as it looks when the current is about to pull, and the same in grey."""
    import story
    for state, foe, two in (('shelf', None, False), ('shelf_lit', None, True), ('shelf_top', she('idle', 0), True)):
        a = []
        for pull in (False, True):
            s = place(state, pull); s.a = s.a.astype(np.float32)
            if two: s.sprite(*riva(), 112, 282, 2, shadow=.3)
            s.sprite(*tau(), 184, 290, 2, shadow=.3); foe and s.sprite(*foe, 456, 290, 2, shadow=.3); s.a = s.a.astype(np.float32); a.append(np.concatenate([s.a, grey(s.a)], 0))
        a = np.concatenate(a, 1); s = Stage(*a.shape[1::-1]); s.a = a.astype(np.float32); s.save(f'{OUT}/ort-{state}.png', 1)


def of(name, an='idle', i=1, **kw):
    m = __import__(name); p = m.frames()[an]; return m.draw(p[min(i, len(p) - 1)] | kw)[0], m.OX, m.H - m.OY


def cobalt():
    L = lambda *a: [(t, of('oldcobalt', n, i)) for t, n, i in a]
    line_up(f'{OUT}/old-cobalt.png', [L(('stands', 'idle', 0), ('walks', 'walk', 1), ('walks', 'walk', 5)), L(('points at her row', 'point', 1), ('holds out her leg', 'leg', 2), ('laughs', 'laugh', 0))], k=4, back=BACK, width=2100)


def foes():
    P = (('at rest', 'idle', 0, {}), ('strike, start', 'wind', 2, {}), ('strike', 'slash', 0, {}), ('big, start', 'raise', 3, {}), ('big', 'final', 1, {}), ('beaten', 'down', 2, {}))
    line_up(f'{OUT}/gegner.png', [[(t, of(m, n, i, **k)) for t, n, i, k in P] + [(lead, of(m, 'idle', 0, big=1.))] for m, lead in (('tangle', 'its leader'), ('emptyshell', 'Emptiest Shell'), ('drifter', 'Longest Visit'))], k=3, back=BACK, width=3700)


def shapes():
    """Only the outlines, beside the guest."""
    L = []
    for t, n in (('Tangle', 'tangle'), ('Empty Shell', 'emptyshell'), ('Drifter', 'drifter'), ('Frozen Sailor', 'frozensailor'), ('Undertow', 'undertow')): im, ox, oy = of(n); im = np.array(im); im[..., :3] = (24, 28, 52); L.append((t, (im, ox, oy)))
    line_up(f'{OUT}/silhouetten.png', [L], k=3, back='a8c4d8', width=2500)


def clothes():
    """What the two wear at the end of the act, and her slippers, which only the scenes show."""
    M = lambda an='idle', i=1, **kw: riva(an, i, 'molted', **kw); T = lambda an='idle', i=1, **kw: tau(an, i, 'sail', **kw)
    line_up(f'{OUT}/kleidung.png', [[('before', riva()), ('Molted Plate', M()), ('open hand', M('cast', 1)), ('guard', M('guard')), ('chain', M('slash')), ('sits', M('sit'))],
        [('seen large', M('rest')), ('wet hair', M('rest', wet=True)), ('in slippers', riva('rest', look='house')), ('soup', riva('bowl', look='house')), ('sailcloth', T()), ('shoots', T('shoot', 2))]], k=4, back=BACK, width=2700)


# ---------------------------------------------------------------- the signs of the fight

SHUT = [' wwwwwww     ', 'ww     ww    ', 'ww   wwwwwww ', 'ww  ww ww  ww', 'ww  ww ww  ww', ' wwwwwww   ww', '    ww     ww', '     wwwwwww ']
LOOSE = [' wwwww         ', 'ww   ww   w    ', 'ww       w     ', 'ww         www ', 'ww   ww      ww', ' wwwww       ww', '        ww   ww', '         wwwww ']


def link(s, x, y, share=0.):
    """Left of the number of HP. share: what is left of the four seconds. Closed it has a full core and a rim that runs out, open it gapes and has neither."""
    if share <= 0: return tiny(s, LOOSE, x - 15, y - 8, '8c98b8')
    yy, xx = np.mgrid[0:240, 0:320] * 2 + 1; d = np.hypot(xx - x, yy - y); an = (np.degrees(np.arctan2(xx - x, y - yy)) + 360) % 360 / 360; up = lambda q: np.kron(q, np.ones((2, 2))) > 0
    s.a[up(d < 24)] = hx(INK); s.a[up((np.abs(d - 20.5) < 2) & (an >= share))] = hx('3c5078'); s.a[up((np.abs(d - 20.5) < 2) & (an < share))] = hx('8ce4ff'); tiny(s, SHUT, x - 13, y - 8, 'f4fcff', ink='14306c')


def dull(s, x, y, share, r=96, t=0.):
    """The ring of somebody who drifts: pale, wavy, and it does not go on."""
    yy, xx = np.mgrid[0:240, 0:320] * 2.; an = (np.degrees(np.arctan2(xx - x, y - yy)) + 360) % 360 / 360; d = np.abs(np.hypot(xx - x, yy - y) - r - 5 * np.sin(an * 6.283 * 9 + t)); up = lambda q: np.kron(q, np.ones((2, 2))) > 0
    s.a[up(d < 5.6)] = hx(INK); m = up((d < 3) & (an < share)); s.a[m] = hx('8c9cb4'); s.a[up((d < 1.4) & (an >= share))] = hx('566480')


def cloth(s, x, y, w, share, col):
    """The bar of a costume lies above her HP: shorter, of cloth with a seam, and its end is torn."""
    x, y, w = int(x - w / 2) // 2 * 2, int(y), int(w); s.a[y - 2:y + 14, x - 2:x + w + 2] = hx(INK); s.a[y:y + 12, x:x + w] = hx('34405c'); e = int(w * share) // 2 * 2
    for i in range(0, e, 2):
        h = 12 if i < e - 6 else 12 - 2 * ((i // 2) % 3); s.a[y:y + h, x + i:x + i + 2] = hx(col) * (1 if (i // 6) % 2 else .86)
        if i % 8 < 4 and i < e - 6: s.a[y + 2:y + 4, x + i:x + i + 2] = hx('fffcf0')


def number(s, x, n, col='fff4dc'): s.text(str(n), x, 301, col, 3, middle=True)


def lit(s, x, y, w, h, k=.5): s.glow(x, y, w, h, '58b0ff', k); s.a = s.a.astype(np.float32)


def ghosts(s, who, x, y, off):
    """A hand's breadth to the side and back: where it stood is still to be seen for a moment."""
    for i, a in ((0, .22), (.5, .4)): im, ox, oy = who; im = np.array(im); im[..., :3] = (150, 200, 232); s.sprite(im, ox, oy, x + off * i, y, 2, alpha=a); s.a = s.a.astype(np.float32)


def scene(state, foe, title, pull=False, both=True, him=None, her=None, reach=None, kind='hand', ring=.4, hold=0., hp=(88, 105), drift='', costume=None, across=False, light=0.):
    import somebody; s = place(state, pull); s.a = s.a.astype(np.float32); x, y = 455, 200; foe_x, hero_x = 456 + 26 * ('f' in drift), 184 + 26 * ('h' in drift)
    if light: s.glow(330, 0, 760, 520, 'fff8d8', light); s.a = s.a.astype(np.float32)
    (dull if 'h' in drift else ringed)(s, x, y, ring)
    if 'f' in drift: ghosts(s, foe, 456, 290, 26)
    if 'h' in drift: ghosts(s, him or tau(), 184, 290, 26)
    if across: a = somebody.held(344, 10, turn=16); lit(s, 330, 150, 800, 200, .22); s.sprite(*a, -20, 236, 2); s.a = s.a.astype(np.float32)          # behind everybody, from her hand up into the light
    if reach is not None and kind == 'hand': im, ox, oy = somebody.draw(reach, kind, .2); lit(s, 150 * reach + 60, 216, 420 * reach + 140, 110); s.sprite(im, ox, oy, 0, 222, 2)
    if both: s.sprite(*(her or riva()), 112 + 26 * ('h' in drift), 282, 2, shadow=.3)
    s.sprite(*(him or tau()), hero_x, 290, 2, shadow=.3); s.sprite(*foe, foe_x, 290, 2, shadow=.3); s.a = s.a.astype(np.float32)
    if reach is not None and kind == 'shield': im, ox, oy = somebody.draw(reach, kind, .1, .5); lit(s, 120, 226, 330, 130); s.sprite(im, ox, oy, 0, 226, 2)
    s.a = s.a.astype(np.float32); s.text(title, 455, 32, 'ffd08a', 3, middle=True); s.a[330:] *= .3; number(s, 185, hp[0]); number(s, 455, hp[1]); link(s, 134, 311, hold); costume and cloth(s, 455, 280, 84, *costume)
    for i, bx in enumerate((20, 156, 384, 526)): s.a[384:470, bx:bx + 94] = hx('2c2440')
    if not both: [s.text(t, bx + 47, 366, 'a4d8ff', 1, middle=True) for t, bx in (("Somebody's Hand", 384), ("Somebody's Shield", 526))]
    return s


def fight():
    """Eight moments. Below each one the same in grey."""
    U = lambda an='idle', i=0, **kw: she(an, i, **kw)
    a = [scene('shelf', of('drifter'), 'Jab', both=False, ring=.3, hp=(92, 105)), scene('shelf', of('tangle'), 'Hug', True, False, reach=.76, ring=.55, hold=1., hp=(92, 81)),
        scene('shelf', of('emptyshell', 'hurt', 0), 'Jab', True, False, reach=.42, kind='shield', ring=.2, hold=.96, hp=(90, 120), drift='f'), scene('shelf_lit', of('drifter', 'hurt', 0), 'Kick', True, ring=.62, hp=(74, 60), drift='hf', him=tau('hurt', 0), her=riva('hurt', 0)),
        scene('shelf_lit', of('tangle', 'hurt', 0), 'Hug', True, ring=.62, hold=.45, hp=(74, 66), drift='f', her=riva('guard')), scene('shelf_top', U(wear='helm'), 'Fold', ring=.35, hold=.7, hp=(80, 171), costume=(.8, 'd89c30')),
        scene('shelf_top', U(wear='plumes'), 'Fold', ring=.5, hp=(66, 114), costume=(.35, 'a884d8')), scene('shelf_top', U('pull', 1), 'Fold', True, ring=.7, hold=.6, hp=(61, 40), drift='f', across=True, light=.3)]
    q = np.concatenate([np.concatenate([np.concatenate([x.a for x in a[j:j + 4]], 1), grey(np.concatenate([x.a for x in a[j:j + 4]], 1))], 0) for j in (0, 4)], 0); s = Stage(*q.shape[1::-1]); s.a = q.astype(np.float32); s.save(f'{OUT}/anzeigen-kampf.png', 1)


def dials():
    """The link of the chain at its real size and four times larger, and the bars."""
    s = Stage(640, 480); s.a[:] = hx('2c5c84'); s.a = s.a.astype(np.float32)
    for i, v in enumerate((0, 1, .75, .5, .25, .05)): link(s, 60 + 70 * i, 60, v); s.text(('open', '4 s', '3 s', '2 s', '1 s', 'almost')[i], 60 + 70 * i, 92, 'fff4dc', 1, middle=True)
    for i, (t, c) in enumerate((('helmet', 'd89c30'), ('beard', 'f0ecf4'), ('feathers', 'a884d8'))):
        for j, v in enumerate((1., .6, .2)): cloth(s, 80 + 110 * j, 126 + 28 * i, 84, v, c)
        s.text(t, 420, 130 + 28 * i, 'fff4dc', 1)
    a = np.kron(s.a[:220], np.ones((3, 3, 1), np.float32)); a = np.concatenate([a, grey(a)], 0); q = Stage(*a.shape[1::-1]); q.a = a.astype(np.float32); q.save(f'{OUT}/anzeigen.png', 1)


JOBS = dict(boss=boss, places=places, cobalt=cobalt, foes=foes, shapes=shapes, clothes=clothes, fight=fight, dials=dials)


def one(n): JOBS[n]()


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True); L = sys.argv[2:] or list(JOBS)
    with ProcessPoolExecutor(4) as ex: list(ex.map(one, L))
