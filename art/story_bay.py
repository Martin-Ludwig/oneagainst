"""Key scenes of Marrow Bay, painted by art/concept/marrow.py and meant as drafts for its stills.

Until the crate is open the only blue is the light in its cracks. After that the blue belongs to the morning and Almost to the evening."""
import numpy as np
import bayfolk, hero, lightpainter, oldblue, partner, postsnail
from bay import BAY
from raster import Canvas, rot, slab
from scene import noise, ramp
from stage import *
from story import big, dark, place
from story_august import rect
from story_low import grid, soften

HF, PF = hero.frames() | hero.stills(), partner.frames() | partner.stills()
MATS = BAY | {'crackle': ([np.array(x) for x in ((64, 148, 252), (128, 200, 255), (224, 248, 255))], 0, .5)}


def pick(F, k, i): return F[k] if isinstance(F[k], dict) else F[k][i]
def tau(pose='rest', i=1, draw=hero.draw_holder, **kw): return draw(pick(HF, pose, i) | dict(sheathed=True, bare=True) | kw)[0], hero.OX, hero.H - hero.OY
def riva(pose='rest', i=1, draw=partner.draw_cave, **kw): return draw(pick(PF, pose, i) | dict(tool=False) | kw)[0], partner.OX, partner.H - partner.OY
def bird(an='idle', i=1, **kw): return lightpainter.draw(lightpainter.frames()[an][i] | kw)[0], lightpainter.OX, lightpainter.H - lightpainter.OY
def whale(an='idle', i=1, **kw): return oldblue.draw(oldblue.frames()[an][i] | kw)[0], oldblue.OX, oldblue.H - oldblue.OY
def done(c, mats=MATS): return c.finish(mats, front=1)[0], c.ox, c.h - c.oy


def crate(open_=False, yaw=-16):
    """Boards, two straps and a label. The light comes through between the boards."""
    c = Canvas(120, 100, 50, 10, yaw=yaw, pitch=12); w, d = 25, 17
    if not open_: c.hull((0, 21, 0), slab(w - 2, 20, d - 1.4), 'crackle')
    r = np.random.default_rng(2)
    for i in range(6): y = 3.4 + 7 * i; c.hull((0, y, d * (-1 if open_ and i > 5 else 1)), slab(w, 2.7 + r.uniform(-.2, .3), 1.2), 'timber'); c.hull((w, y, 0), slab(1.2, 2.7, d), 'timber'); c.hull((-w, y, 0), slab(1.2, 2.7, d), 'timber')
    for x in (-w + 3, w - 3): c.hull((x, 21, d + 1.4), slab(2.6, 21.4, .8), 'rope'); [c.blob((x, y, d + 2.6), .8, 'ink') for y in (4, 14, 28, 38)]
    c.hull((3, 24, d + 1.6), slab(9, 6, .5), 'paper', R=rot('z', 4)); [c.hull((3, 27 - 3 * i, d + 2.3), slab(6.6 - 2 * (i == 2), .5, .3), 'ink', R=rot('z', 4)) for i in range(3)]
    if open_: c.hull((w + 16, 13, 6), slab(1.4, 17, d), 'timber', R=rot('z', -38)); c.hull((0, 40, 0), slab(w - 1.5, 1.4, d - 1.5), 'crackle')
    else: c.hull((0, 43.4, 0), slab(w + 1.6, 1.7, d + 2), 'timber'); [c.hull((x, 45.6, 0), slab(2, .8, d + 2), 'rope') for x in (-15, 15)]
    return done(c)


def bluish(s, x, y, w, h, k=.7):
    """Blue light laid over what is there. Adding it would only make paper whiter."""
    yy, xx = grid(); d = np.clip(1 - np.hypot((xx - x) / w, (yy - y) / h), 0, 1); q = (np.round(d * 12) / 12 * k)[..., None]; s.a = (s.a * (1 - q) + (s.a * .35 + hx('50a0fc') * .65) * q).astype(np.float32)


def morning(show=lambda x, k: True):
    """After the fight: sky and sea are blue, the houses have been painted again in the color that the town chose."""
    return place('skies', show=show, far='skies_blue_far')


def blue(show=lambda x, k: True):
    """While the blue runs, it washes the paint off the houses too."""
    import marrow
    t = place('skies', show=show, far='skies_blue_far'); w = place('skies', show=lambda x, k: False, far='skies_blue_far'); same = (np.abs(t.a - w.a).max(-1) < .01) & (np.arange(480)[:, None] < 226); t.a = np.where(same[..., None], t.a, marrow.bluer(t.a)).astype(np.float32); return t


# ---------------------------------------------------------------- the scenes

def lid():
    """He has learned to ask first. His hand is off the lid, and the light in the cracks waits."""
    s = soften(place('town', rays=.3, show=lambda x, k: k < .7), 1.2); s.a *= .92; bluish(s, 322, 330, 300, 190, .75)
    big(s, riva('rest', 1, nod=-2), 88, 392, 4); big(s, crate(), 352, 398, 3); big(s, tau('rest', 1, handR=(20, 36, 9), elbowR=(-.2, -1, .5), handL=(5, 20, -8), nod=5, lean=-2), 212, 396, 4); big(s, bayfolk.draw('open'), 548, 394, 4, True)
    bluish(s, 322, 400, 260, 44, .5); s.vignette(); dark(s, 392, 420, .16); return s


def no():
    """A friendly no. He sits down beside the crate, and nobody opens anything."""
    s = soften(place('skies', rays=.35, show=lambda x, k: k < .6), 1.); bluish(s, 230, 350, 260, 150, .65); big(s, crate(yaw=14), 246, 396, 3)
    big(s, bayfolk.draw('no'), 552, 394, 4, True); big(s, riva('rest', 1, nod=-3), 416, 392, 4, True); big(s, tau('sit', nod=6), 112, 398, 4); bluish(s, 230, 400, 230, 40, .5); s.vignette(); dark(s, 392, 420, .16); return s


def runs():
    """The snail has delivered. Hold on to your houses."""
    import marrow
    a = soften(place('skies', rays=.3, show=lambda x, k: k < .7), .8); b = soften(blue(lambda x, k: k < .7), .8); yy, xx = grid(); n, f = noise(480, 640, 60, 3, 5), noise(480, 640, 14, 2, 6); s = Stage()
    d = xx - (300 - 190 * np.sin(np.clip((330 - yy) / 330, 0, 1) * 1.5) ** 2) - 60 * (n - .5) - 24 * (f - .5); m = (d > 0) | ((d > -60) & (noise(480, 640, 9, 2, 7) > .62 - d * .002)); s.a = np.where(m[..., None], b.a, a.a).astype(np.float32)
    for lo, hi, c in ((0, 34, '1c50c0'), (4, 24, '2c80ec'), (8, 15, '8cd0ff')): q = (d > lo + 8 * (f - .5)) & (d < hi + 26 * (n - .5)) & (f > .30) & (yy < 330); s.a[q] = hx(c)
    w = lambda x: 330 - 46 * np.exp(-((x - 330) / 60) ** 2) + 5 * np.sin(x / 21)                                                 # and down here it is a wave already
    top = w(xx) + 60 * np.clip((250 - xx) / 110, 0, 1) ** 1.5; q = (yy > top) & (yy < 398); s.a[q] = ramp(np.clip((yy - top) / 90, 0, 1), [(0, '9cdcff'), (.2, '50a8fc'), (.6, '2c80ec'), (1, '1c50c0')])[q]; q = (np.abs(yy - top) < 3 + 5 * (f > .5)); s.a[q] = hx('f4fcff'); q = (yy > top + 8) & (yy < 398) & (np.sin((yy - top) / 5 + xx / 46 + 4 * n) > .9) & (f > .4); s.a[q] = hx('c0ecff'); s.a = s.a.astype(np.float32)
    big(s, crate(True, 8), 340, 384, 3); s.glow(336, 256, 180, 200, '80d0ff', .6); r = np.random.default_rng(4)
    for i in range(90): t = r.uniform(-1.1, 1.1); u = r.uniform(20, 190); x, y = 336 + u * np.sin(t) * 1.3, 268 - u * np.cos(t) * .9 + (u / 90) ** 2 * 14; z = 2 * int(r.integers(1, 5)); rect(s, x, y, x + z, y + z, ('f4fcff', '9cdcff', '50a8fc', '2c80ec')[i % 4])
    p = postsnail; big(s, (p.draw(p.frames()['idle'][0])[0], p.OX, p.H - p.OY), 548, 392, 2)
    c = Canvas(40, 120, 20, 6, yaw=0, pitch=8); c.tube([(0, 0, 0), (0, 92, 0)], [2], 'ink'); c.hull((0, 98, 0), slab(5, 6, 5), 'lit'); c.hull((0, 105, 0), slab(7, 1.6, 7), 'ink'); big(s, done(c), 170, 396, 3); big(s, bayfolk.draw('hold'), 104, 394, 4); s.vignette(); dark(s, 394, 424, .16); return s


def face():
    """The Painter has painted this for years without knowing it. Now he looks, and the brush hangs down."""
    s = soften(morning(lambda x, k: k < .5), 1.); s.glow(420, 120, 420, 260, 'fff4d0', .16); big(s, whale('idle', 1, size=.9, eyes='open', mouth=0.), 490, 390, 3)
    big(s, bird('idle', 1, wet=0., nod=-10), 104, 394, 3, True); dark(s, 394, 424, .16); return s


def stroke():
    """One stroke right across the sky, from the back of a whale. Mornings blue, evenings Almost."""
    s = morning(lambda x, k: k < .5); yy, xx = grid(); n, f = noise(480, 640, 80, 3, 12), noise(480, 640, 5, 2, 13); ev = place('skies', rays=0., show=lambda x, k: False).a
    mid = 116 - 84 * np.clip((xx - 60) / 560, 0, None) ** 1.2 + 10 * np.sin(xx / 90); hair = np.sin((yy - mid) * .62 + 5 * noise(480, 640, 120, 2, 14)); half = 46 + 5 * hair - 14 * np.clip((xx - 420) / 220, 0, 1); inside = (np.abs(yy - mid) < half) & (xx > 128 + 16 * hair)
    ragged = inside & ((xx < 560) | (hair > (xx - 560) / 60 - 1)); t = np.clip((yy - mid) / half * .5 + .5 + .16 * hair + .2 * (n - .5), 0, 1); col = ramp(t, [(0, 'b2bfa8'), (.25, 'a79fa0'), (.55, '92808e'), (1, '6a546c')]); s.a[ragged] = col[ragged]; e = ragged & ~(np.roll(ragged, 2, 0) & np.roll(ragged, -2, 0)); s.a[e] = hx('5c485e')
    for x, l in ((210, 26), (300, 40), (352, 18), (440, 34)): y = int((mid + half)[200, x]) // 2 * 2; rect(s, x, y - 6, x + 6, y + l, '7c667c'); rect(s, x - 2, y + l - 6, x + 8, y + l + 4, '92808e')                                       # it is always a little wet
    s.a = s.a.astype(np.float32); big(s, whale('idle', 1, size=.8, eyes='open', calm=.5), 330, 396, 2); big(s, bird('idle', 1, handN=(34, 88, 10)), 268, 268, 2, True)
    dark(s, 396, 424, .16); return s


def deck(sky):
    """The rail of the ship above the bay, in the evening."""
    s = Stage(); yy, xx = grid(); n, f = noise(480, 640, 60, 3, 32), noise(480, 640, 160, 3, 33)
    ink = [(0, '1c2c74'), (.45, '3c64b0'), (.8, '88a8d8'), (1, 'f0c8a8')] if sky == 'blue' else [(0, '58425a'), (.4, '806a82'), (.75, 'a79fa0'), (1, 'd0d4bc')]
    s.a[:] = ramp(np.clip(yy / 262 + (f - .5) * .24 + .04 * np.sin(yy / 7 + 6 * n), 0, 1), ink)
    if sky != 'blue': q = (np.sin((yy + 40 * f + xx * .06) / 17) > .80) & (yy < 250); s.a[q] = s.a[q] * .5 + hx('b8c8ac') * .5
    q = yy > 262; sea = ramp(np.clip((yy - 262) / 150, 0, 1), [(0, 'b8c0d0'), (.2, '4c74b8'), (1, '1c2c6c')] if sky == 'blue' else [(0, 'c4c4b4'), (.2, '92808e'), (1, '4c3850')]); s.a[q] = sea[q]; q = q & (np.sin(yy / 2.6 + 9 * n + xx / 50) > .92); s.a[q] = s.a[q] * .5 + hx('f4f0dc') * .5
    r = np.random.default_rng(5)
    for j, (y0, x0, x1, k) in enumerate(((256, 370, 640, 1.), (272, 420, 640, 1.3))):                                              # the town below, its lamps are on
        x = x0
        while x < x1: w, h = int(r.uniform(12, 20) * k), int(r.uniform(16, 30) * k + (x - x0) * .10); rect(s, x, y0 - h, x + w, y0 + 14, ('4c3c5c', '5c4a64', '6a566c')[int(r.integers(3))]); rect(s, x + 2, y0 - h - 2, x + w - 2, y0 - h, '3c2c48'); r.random() < .5 and rect(s, x + w - 8, y0 - h - 8, x + w - 4, y0 - h, '3c2c48'); rect(s, x + w // 2 - 2, y0 - h + 6, x + w // 2 + 2, y0 - h + 12, 'ffd080') if r.random() < .8 else None; x += w + 2
    rect(s, 330, 250, 372, 270, '4c3c5c'); [rect(s, 342 + i, 186, 356 - i, 262, c) for i, c in ((0, '4c3850'), (2, '7c687c'))]; rect(s, 340, 180, 358, 188, '3c2c48'); rect(s, 344, 172, 354, 182, 'ffe090'); s.a = s.a.astype(np.float32); s.glow(349, 176, 170, 90, 'ffe0a0', .35)
    q = yy > 372; s.a[q] = (hx('6c5468') * (.8 + .2 * n)[..., None])[q]; s.a[q & ((xx + (yy - 372) * (xx - 320) / 200) % 58 < 3)] *= .6; s.a = s.a.astype(np.float32); return s


def rail(sky='almost'):
    """They stand there until the light has changed. She knows this color, she has been in one herself."""
    s = deck(sky); c = Canvas(340, 90, 170, 6, yaw=0, pitch=6)
    c.tube([(-168, 47, 0), (168, 47, 0)], [2.6], 'timber'); c.tube([(-168, 25, 0), (168, 25, 0)], [1.5], 'rope'); [(c.hull((x, 24, 0), slab(2, 24, 2), 'timber'), c.blob((x, 51, 0), 3, 'lit' if x % 2 else 'timber')) for x in (-150, -90, -30, 30, 90, 150)]
    big(s, done(c), 320, 392, 2)
    big(s, tau('rest', 1, draw=hero.draw_skies, handR=(3, 19, 11), handL=(13, 25, -9), nod=-5), 226, 402, 4); big(s, riva('rest', 1, nod=-3), 418, 402, 4, True)
    s.a = s.a * (np.array([.80, .84, 1.06]) if sky == 'blue' else np.array([.96, .90, .96])); s.a = np.clip(s.a, 0, 1).astype(np.float32); s.glow(320, 430, 640, 120, 'ffc070', .10); s.vignette(); dark(s, 400, 430, .2); return s


def bench():
    """The parcel lies between them. He asks, and she may say that she does not know yet."""
    import story_home, story_rounds
    s = deck('almost'); c = Canvas(340, 90, 170, 6, yaw=0, pitch=6); c.tube([(-168, 47, 0), (168, 47, 0)], [2.6], 'timber'); c.tube([(-168, 25, 0), (168, 25, 0)], [1.5], 'rope'); [(c.hull((x, 24, 0), slab(2, 24, 2), 'timber'), c.blob((x, 51, 0), 3, 'timber')) for x in (-150, -90, -30, 30, 90, 150)]; big(s, done(c), 320, 392, 2)
    M = story_home.MATS | {k: story_rounds.MATS[k] for k in ('cream', 'flour', 'trousers')} | {'paper': ([np.array(x) for x in ((76, 48, 40), (116, 72, 44), (152, 104, 60), (180, 132, 80), (204, 156, 100))], .1)}
    c = Canvas(160, 70, 80, 6, yaw=0, pitch=12); [c.hull((0, 11.4, z), slab(66, 1.3, 2.7), 'plank') for z in (-6, 0, 6)]; [c.hull((0, y, -10), slab(66, 2, 1), 'plank') for y in (21, 27)]; [(c.hull((x, 5.4, z), slab(1.8, 5.4, 1.8), 'bark'), z < 0 and c.hull((x, 18, -9), slab(1.8, 12, 1), 'bark')) for x in (-58, 58) for z in (-7, 7)]
    big(s, done(c, M), 320, 400, 4); c = Canvas(80, 50, 40, 6, yaw=0, pitch=8); story_rounds.parcel(c, 0, 12, 40); big(s, done(c, M), 322, 366, 3)
    big(s, tau('sit', draw=hero.draw_skies, nod=-8), 146, 402, 4); big(s, riva('sit', nod=-12), 498, 402, 4, True)
    s.a = np.clip(s.a * np.array([.96, .90, .96]), 0, 1).astype(np.float32); s.glow(320, 400, 640, 160, 'ffc070', .12); s.vignette(); dark(s, 400, 430, .2); return s


def rail_before(): return rail('blue')


ALL = ('lid', 'no', 'runs', 'face', 'stroke', 'rail', 'rail_before', 'bench')
