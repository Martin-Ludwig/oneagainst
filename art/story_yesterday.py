"""Key scenes of Yesterday, painted by art/concept/yesterday.py and meant as drafts for its stills."""
import numpy as np
from PIL import Image
import board as plank, emil, hero, hopperegg, map_yesterday, nanaflake, nightboy, partner, postsnail, quarryprince, scene_yesterday as sy, ship, thestring
from clock import drum
from guffaw import ring
from raster import Canvas, bezier, hexc, rot, slab
from scene import noise, ramp
from stage import *
from story import big, dark, place
from story_august import motes, rect, ship_wall
from story_home import MATS as HOME, bowl_, done as homedone, seat, steam
from story_low import grid, soften
from story_post import desk as counter, f32

HF, PF, EF, SF = hero.frames() | hero.stills(), partner.frames() | partner.stills(), emil.frames(), postsnail.fight()
MATS = sy.low.SEA | thestring.MATS | plank.MATS
pick = lambda F, k, i: F[k] if isinstance(F[k], dict) else F[k][min(i, len(F[k]) - 1)]
tau = lambda pose='rest', i=1, look='tent', **kw: (getattr(hero, 'draw_' + look)(pick(HF, pose, i) | dict(sheathed=True, bare=True) | kw)[0], hero.OX, hero.H - hero.OY)
riva = lambda pose='rest', i=1, look='parcel', **kw: (getattr(partner, 'draw_' + look)(pick(PF, pose, i) | dict(tool=False) | kw)[0], partner.OX, partner.H - partner.OY)
boy, girl = (lambda *a, **kw: tau(*a, look='child', **kw)), (lambda *a, **kw: riva(*a, look='child', **kw))
snail = lambda pose='idle', i=0, **kw: (postsnail.draw(SF[pose][i] | dict(boom=None) | kw)[0], postsnail.OX, postsnail.H - postsnail.OY)
YOUNG = {'gown': tuple([(R_ := [hexc(q) for q in ('2c5c64', '4c948c', '88ccb4', 'c8f0d8', 'f4fff0')]), *emil.MATS['gown'][1:]])}                       # his waistcoat of those days, instead of a nightgown


def mouse(an='stand', i=0, young=False, **kw):
    """Emil. young: with a green waistcoat, whiskers in order and nothing that has made him duck yet."""
    p = EF[an][i] | (dict(phase=.75, lean=0) if young else {}) | kw; keep = emil.MATS
    if young: emil.MATS = keep | YOUNG
    try: return emil.draw(p)[0], emil.OX, emil.H - emil.OY
    finally: emil.MATS = keep


def made(w, h, paint, yaw=0, pitch=10, oy=8): c = Canvas(w, h, w // 2, oy, yaw=yaw, pitch=pitch); paint(c); return c.finish(MATS, front=1)[0], c.ox, c.h - c.oy


def silver(s, pts, w0, w1, k=.8):
    """The trail he leaves. Points of light wander on it."""
    yy, xx = grid(); P = np.array(bezier([(*p, 0) for p in pts], 150)); t = np.linspace(0, 1, len(P)); best = np.full((480, 640), 9.)
    for (x, y), q in zip(P[:, :2], t): w = w0 + (w1 - w0) * q; best = np.minimum(best, np.hypot((xx - x) / w, (yy - y) / max(w * .30, 2)))
    m = best < 1; f = noise(480, 640, 7, 2, 4); s.a[m] = s.a[m] * (1 - k) + (ramp(clip(1.1 - best * .8 + .5 * (f - .5)), [(0, '8ca0d0'), (.5, 'd0dcf4'), (1, 'ffffff')]) * k)[m]; e = (best >= .86) & (best < 1); s.a[e] = hx('f4faff'); r = np.random.default_rng(3); f32(s)
    for i in range(16): j = int(r.integers(4, 146)); w = w0 + (w1 - w0) * t[j]; x, y = P[j, 0] + r.uniform(-.6, .6) * w, P[j, 1] + r.uniform(-.2, .2) * w * .6; l = 2 + 2 * int(w > 24); rect(s, x - l, y, x + l + 2, y + 2, 'ffffff'); rect(s, x, y - l, x + 2, y + l + 2, 'ffffff')
    return f32(s)


clip = lambda v: np.clip(v, 0, 1)


# ---------------------------------------------------------------- a hand of his own: Emil prints his letters one by one, round and upright, and they hop a little

def arc(cx, cy, rx, ry, a, b, n=9): return [(cx + rx * np.cos(t), cy + ry * np.sin(t)) for t in np.linspace(np.radians(a), np.radians(b), n)]


O = arc(.45, .5, .45, .5, 60, 420, 17); STEM = [(.0, 1.0), (.02, 0)]
GLYPHS = dict(a=(1.0, [O, [(.92, 1.), (.9, .2), (1.02, 0)]]), b=(1., [[(0, 1.8), (.02, .5)], O]), c=(.86, [arc(.45, .5, .45, .5, 50, 310, 13)]), d=(1., [O, [(.92, 1.8), (.9, .2), (1.02, 0)]]), e=(.95, [[(.04, .5), (.88, .56)] + arc(.45, .5, .45, .5, 10, 315, 13)]), f=(.7, [arc(.52, 1.45, .28, .34, 40, 180, 7) + [(.24, 0)], [(0, .95), (.6, 1.)]]),
    g=(1., [O, [(.92, 1.)] + arc(.5, -.32, .42, .36, 0, -170, 9)]), h=(.95, [[(0, 1.8), (.02, 0)], arc(.42, .52, .40, .48, 165, 0, 8) + [(.84, 0)]]), i=(.3, [[(.05, 1.), (.07, 0)], [(.05, 1.42), (.08, 1.46)]]), j=(.4, [[(.2, 1.), (.2, -.3), (-.1, -.6)], [(.2, 1.42), (.23, 1.46)]]), k=(.86, [[(0, 1.8), (.02, 0)], [(.7, .98), (.06, .42), (.76, 0)]]),
    l=(.4, [[(.04, 1.8), (.04, .24), (.26, .0)]]), m=(1.5, [STEM, arc(.36, .55, .34, .44, 165, 0, 7) + [(.71, 0)], arc(1.05, .55, .34, .44, 165, 0, 7) + [(1.4, 0)]]), n=(.95, [STEM, arc(.42, .52, .40, .48, 165, 0, 8) + [(.84, 0)]]), o=(.98, [O]), p=(1., [[(0, 1.), (.02, -.7)], O]), r=(.66, [STEM, arc(.36, .5, .34, .48, 160, 55, 6)]), s=(.72, [arc(.34, .74, .30, .26, 40, 250, 9) + arc(.32, .26, .32, .26, 80, -140, 9)]),
    t=(.7, [[(.28, 1.5), (.28, .22), (.52, .0)], [(0, 1.), (.6, 1.03)]]), u=(.95, [[(0, 1.)] + arc(.4, .42, .40, .42, 180, 340, 8) + [(.82, 1.)], [(.82, 1.), (.84, 0)]]), v=(.86, [[(0, 1.), (.38, 0), (.78, 1.)]]), w=(1.3, [[(0, 1.), (.3, 0), (.6, .8), (.9, 0), (1.2, 1.)]]), x=(.8, [[(0, 1.), (.7, 0)], [(.7, 1.), (0, 0)]]), y=(.86, [[(0, 1.), (.4, .1)], [(.8, 1.), (.3, -.5), (.02, -.6)]]),
    T=(1.2, [[(0, 1.75), (1.15, 1.8)], [(.56, 1.78), (.58, 0)]]), S=(1., [arc(.46, 1.34, .42, .42, 30, 255, 10) + arc(.44, .46, .44, .46, 80, -150, 10)]), P=(1., [[(0, 1.75), (.02, 0)], [(0, 1.72)] + arc(.35, 1.28, .5, .45, 80, -90, 9) + [(.02, .84)]]))
GLYPHS |= {' ': (.62, []), '.': (.34, [[(.08, .04), (.12, .0)]]), ',': (.36, [[(.12, .08), (.02, -.28)]])}


def write(s, line, x, y, size, ink='2c4c8c', seed=1, k=None, tilt=0.):
    """One line in Emil's hand. size: how high a small letter is."""
    r = np.random.default_rng(seed); k = k or max(size * .16, 2.2); T = []
    for ch in line:
        w, S = GLYPHS[ch]; dy, a, q = r.uniform(-.09, .09), np.radians(r.uniform(-4, 4)), r.uniform(.95, 1.06)
        for st in S: T.append([(x + size * q * (u * np.cos(a) + v * .02), y - size * (q * v + dy) + size * u * np.sin(a) + tilt * (x + size * u - 320)) for u, v in st])
        x += size * (w + .34)
    yy, xx = np.mgrid[0:480, 0:640].astype(float); yy, xx = yy // 2 * 2 + 1, xx // 2 * 2 + 1; m = np.zeros((480, 640), bool)
    for st in T:
        for (x0, y0), (x1, y1) in zip(st, st[1:]):
            a, b, c, d = int(max(min(x0, x1) - 8, 0)), int(min(max(x0, x1) + 8, 640)), int(max(min(y0, y1) - 8, 0)), int(min(max(y0, y1) + 8, 480)); X, Y = xx[c:d, a:b], yy[c:d, a:b]; L = max((x1 - x0) ** 2 + (y1 - y0) ** 2, 1e-6); t = clip(((X - x0) * (x1 - x0) + (Y - y0) * (y1 - y0)) / L); m[c:d, a:b] |= np.hypot(X - x0 - t * (x1 - x0), Y - y0 - t * (y1 - y0)) < k / 2 + .4
    s.a[m] = hx(ink); f32(s); return x


def wide(line, size): return size * sum(GLYPHS[c][0] + .34 for c in line)


def paper(s, x0, y0, x1, y1, col='fbf0d4', folds=(.5,), seed=2):
    """A sheet that lay in an envelope for a very long time and was never opened: its folds are sharp and its middle is fresh."""
    yy, xx = grid(); n, f = noise(480, 640, 70, 4, 20 + seed), noise(480, 640, 5, 2, 4); e = 3 * (noise(480, 640, 9, 2, 6) - .5); m = (xx > x0 + e) & (xx < x1 + e) & (yy > y0 + e) & (yy < y1 + e); s.a[np.roll(m, (8, 8), (0, 1)) & ~m] *= .55; d = np.minimum(np.minimum(xx - x0, x1 - xx), np.minimum(yy - y0, y1 - yy)); s.a[m] = (hx(col) * (.97 + .06 * (f - .5) + .08 * (n - .5) - .12 * np.exp(-np.clip(d, 0, 99) / 12))[..., None])[m]
    for q in folds: y = y0 + (y1 - y0) * q; g = m & (np.abs(yy - y) < 1.5); s.a[g] *= .82; g = m & (np.abs(yy - y - 3) < 1.5); s.a[g] = clip(s.a[g] * 1.06); g = m & (yy > y) & (yy < y + 40); s.a[g] *= (1 - .05 * (1 - (yy - y) / 40))[..., None][g]
    return f32(s)


# ---------------------------------------------------------------- arrival

def dome(c):
    """The glasshouse without its August: bare ribs, a wet patch, one hat that somebody has left on a nail."""
    n = 12
    for a in np.linspace(0, np.pi, 7): c.tube([(50 * np.cos(a) * np.sin(t), 34 + 40 * np.cos(t), 32 * np.sin(a) * np.sin(t)) for t in np.linspace(0, np.pi / 2, 12)] + [(50 * np.cos(a), 0, 32 * np.sin(a))], [1.2], 'white')
    for y, q in ((34, 1.), (54, .866), (66, .6)): c.tube([(50 * q * np.cos(a), y, 32 * q * np.sin(a)) for a in np.linspace(0, np.pi, 25)], [1.1], 'white')
    c.tube([(50 * np.cos(a), 1, 32 * np.sin(a)) for a in np.linspace(0, np.pi, 25)], [2], 'stone'); c.blob((0, 76, 0), 2.6, 'gold'); c.tube([(0, 77, 0), (0, 84, 0)], [.8], 'white')


def whitecap(blur=0):
    """The promenade without the green spot in the distance, for that was the August."""
    s = place('july', rays=.5, show=lambda x, k: k < .5); yy, xx = grid(); m = clip((1.25 - np.maximum(np.abs(xx - 330) / 56, np.abs(yy - 166) / 40)) * 4)[..., None]; s.a = s.a * (1 - m) + np.roll(s.a, -112, 1) * m; f32(s); ship_wall(s); return soften(s, blur) if blur else s


def glasshouse():
    """Whitecap once more. The glass is still there, and behind it is only Whitecap."""
    s = whitecap(); yy, xx = grid(); s.glow(400, 250, 360, 280, 'd0e8ff', .20); cx, y1, w, h = 400, 372, 101, 148; q = np.where(yy > y1 - 68, np.abs(xx - cx) / w, np.hypot((xx - cx) / w, (yy - y1 + 68) / (h - 68))); m = (q < 1) & (yy < y1); s.a[m] = s.a[m] * .66 + hx('d8f0fc') * .26; sheen = m & (np.abs((xx + yy * .7) % 150 - 40) < 9); s.a[sheen] = s.a[sheen] * .7 + .28
    m = ((xx - cx) / 92) ** 2 + ((yy - y1 + 6) / 18) ** 2 < 1; s.a[m] = s.a[m] * .5 + hx('6c8c84') * .42; m = ((xx - cx + 14) / 50) ** 2 + ((yy - y1 + 6) / 9) ** 2 < 1; s.a[m] = hx('9cc4dc'); f32(s)
    big(s, made(116, 100, dome, 0, 8, 6), cx, y1, 2)
    def left(c):                                                                                    # a straw hat, a dry leaf, and the hole where the crate stood
        c.hull((0, 1, 0), drum(.6, 9, 18), 'wicker'); c.hull((0, 4, 0), drum(3, 4.4, 16, 3.8), 'wicker'); c.hull((0, 2.6, 0), drum(.9, 4.7, 16), 'mustard'); [c.tube([(16 + 6 * i, 1, 4 - 3 * i), (21 + 6 * i, 2, 5 - 3 * i)], [1.8, .4], 'crust') for i in range(3)]
    big(s, made(60, 24, left, 10, 14), cx - 24, y1 - 6, 2)
    im = nanaflake.draw(nanaflake.frames()['idle'][0] | dict(needles=0, knit=0, look=-10))[0]; big(s, (im, nanaflake.OX, nanaflake.H - nanaflake.OY), 572, 390, 2)
    silver(s, [(420, 384), (380, 410), (500, 432), (690, 424)], 12, 26); big(s, tau('rest', 1, nod=-2), 102, 396, 3); big(s, riva('rest', 1, nod=4), 196, 400, 3); s.vignette(); dark(s, 412, 446, .2); return s


def arch(c, lit=True):
    """The gate: two pillars of pearl with a turn of a shell on top. In it hangs another day."""
    for x in (-26, 26): c.hull((x, 3, 0), slab(8.4, 3, 8, .8), 'stone'); c.hull((x, 34, 0), slab(6, 29, 6, 1.2), 'plaster'); [c.hull((x, y, 0), slab(6.6, .9, 6.6, .3), 'stone') for y in (12, 34, 56)]; c.hull((x, 65, 0), slab(8, 2, 8, .6), 'stone'); [c.mark((x + a, y, 6.4), -1, 3) for y in (22, 45) for a in np.arange(-5, 5, .7)]
    for i in range(3): c.tube([((26 - 7 * i) * np.cos(a), 67 + (22 - 6.6 * i) * np.sin(a), 1 + i) for a in np.linspace(0, np.pi, 25)], [4.6 - .6 * i], ('white', 'shawl', 'white')[i])
    c.blob((0, 92, 2), 3.4, 'gold'); c.hull((0, 97, 1), slab(5, 3.4, .6, .3), 'cream'); c.poly([(-5, 100, 2), (5, 100, 2), (0, 96.4, 2.4)], 'white', normal=(0, .3, 1))
    for x in (-26, 26): c.tube([(x, 58, 6), (x, 58, 11), (x, 55, 11)], [.7], 'iron'); c.hull((x, 51, 11), drum(3, 2.6, 10, 3.2), 'lamp'); c.hull((x, 55, 11), drum(.8, 3.6, 10, 1.4), 'iron')


def through(s, x, y, k, look='lane'):
    """What one sees between the pillars: a piece of the street, at four in the afternoon."""
    yy, xx = grid(); view = place(look, rays=.5).a; w, h = 20 * k, 62 * k; m = ((np.abs(xx - x) < w) & (yy > y - h) & (yy < y - 2)) | ((np.hypot((xx - x) / w, (yy - y + h) / (15 * k)) < 1) & (yy <= y - h + 2)); u, v = np.clip(320 + (xx - x) * 1.7, 0, 639).astype(int), np.clip(300 + (yy - y) * 1.3, 0, 479).astype(int); s.a[m] = clip(view[v, u] * 1.04 + .05)[m]; f32(s); s.glow(x, y - h * .6, 6 * w, 2.2 * h, 'ffe8a8', .24); return f32(s)


def gate():
    """Everything that is missing has gone this way."""
    s = whitecap(2); s.a *= np.array([.90, .92, 1.], np.float32); x, y = 440, 376; through(s, x, y, 3); yy, xx = grid(); m = (np.abs(xx - x) < 60 + (yy - y) * .5) & (yy >= y - 2) & (yy < 440); s.a[m] = clip(s.a[m] + hx('fff0b0') * (.42 * clip(1 - (yy - y) / 64))[..., None][m]); f32(s)
    silver(s, [(-30, 436), (150, 440), (330, 420), (440, 368)], 30, 13); big(s, made(90, 120, arch, 0, 6, 8), x, y + 4, 3)
    big(s, mouse('stand', 0, nod=2), 60, 398, 3, True); big(s, tau('rest', 1), 176, 402, 3); big(s, riva('rest', 1, nod=-6), 270, 404, 3); motes(s, x, y - 20, 22, 4, 120); f32(s); s.vignette(); dark(s, 414, 446, .2); return s


def keeper():
    """He is not angry. He has got a very long day behind him, and in front of him, too."""
    s = whitecap(2); s.a *= np.array([.88, .90, 1.], np.float32); x, y = 516, 372; through(s, x, y, 3); silver(s, [(516, 376), (470, 400), (380, 410), (300, 408)], 26, 34); big(s, made(90, 120, arch, 0, 6, 8), x, y, 3); big(s, snail('idle', 1, trail=None), 386, 402, 2); big(s, tau('rest', 1, nod=2, handR=(20, 24, 9)), 72, 404, 3); big(s, riva('rest', 1), 160, 408, 3); f32(s); s.vignette(); dark(s, 414, 446, .2); return s


def smaller():
    """Behind the gate stands a sign with a ruler on it, as at a fair. The arrow for \"you are here\" is a good deal lower than before."""
    s = place('lane', rays=.6, show=lambda x, k: x < 560); f32(s); s.glow(320, 200, 640, 420, 'fff0c0', .16)
    def sign(c):
        for x in (-15, 15): c.tube([(x, 0, 0), (x, 94, 0)], [1.8], 'bake')
        c.hull((0, 72, 1), slab(25, 23, 1.2, .8), 'bake'); c.hull((0, 72, 2.4), slab(23, 21, .5, .5), 'cream'); c.hull((0, 97, 0), slab(27, 1.6, 3, .6), 'teal')
        for j, w in enumerate((17, 14, 16, 9)): [c.mark((x, 85 - 5.2 * j, 3.4), hexc('5c4470'), 4) for x in np.arange(-w, w, .5) if int((x + 40) * (1.1 + .1 * j)) % 6]
        for cx, h, m in ((-9, 7, 'walnut'), (0, 10, 'walnut'), (9, 14, 'walnut')): c.blob((cx, 53 + h, 3), (2.2, 2.2, .7), m); c.hull((cx, 53 + h * .4, 3), slab(1.8, h * .4, .5, .4), m)                  # three outlines: small, larger, grown
        ring(c, (-9, 58, 3.4), (1, 0, 0), (0, 1, 0), 6.4, .6, 'teal')
        c.hull((33, 46, 0), slab(5, 46, 1.2, .4), 'trim'); [c.hull((33 - (0 if i % 4 else 1), 4 + 5 * i, 1.6), slab(2 if i % 4 else 4, .5, .4), 'navy') for i in range(18)]; c.poly([(39, 34, 2), (48, 38, 2), (48, 30, 2)], 'mustard', normal=(0, 0, 1)); c.poly([(39, 57, 2), (45, 60, 2), (45, 54, 2)], 'boards', normal=(0, 0, 1))
    big(s, made(120, 110, sign, 0, 5, 8), 440, 392, 3); big(s, boy('rest', 1, nod=-12), 280, 400, 3); big(s, girl('rest', 1, nod=-10, mask='up'), 196, 402, 3); f32(s); s.vignette(); dark(s, 414, 446, .2); return s


# ---------------------------------------------------------------- the wall

def twodoors():
    """The ship stands at the edge of the square, and it is quite new. Beside the first door there is a second one, and they are the same."""
    s = place('supper', rays=.4, show=lambda x, k: k < .5); f32(s); c = ship.ship(ship.ORDER, turn=0, words=False); tint = np.array([1.04, .98, .98]); x, y = 330, 398; big(s, (ship.finish(c), 150, 162), x, y, 2, tint=tint)
    def door(c):
        c.hull((0, 21, 0), slab(11.4, 21.6, 1, 1.6), 'mustard'); c.hull((0, 21, 1), slab(9.6, 19.8, .8, 1.2), 'glass'); c.hull((0, 30, 2), slab(5, 6, .5, 1), 'navy'); c.hull((0, 30, 2.4), slab(4, 5, .4, .8), 'lamp'); c.hull((0, 12, 2), slab(6.6, 6.4, .4, .6), 'mint'); c.blob((7, 20, 2.6), 1.2, 'gold'); c.hull((0, -1, 5), slab(10, 1, 5), 'bake')
        [c.dot((a, b, 1.6), 1, 1, hexc('6c4c3c')) for a in (-10.4, 10.4) for b in (2, 14, 28, 40)]
    for i, dx in enumerate((68, 118)): big(s, made(30, 56, door, 0, 4, 10), x + dx, y - 62, 2)
    f32(s); r = np.random.default_rng(4)
    for i in range(7): px, py = r.uniform(180, 520), r.uniform(200, 300); rect(s, px - 6, py, px + 8, py + 2, 'ffffff'); rect(s, px, py - 6, px + 2, py + 8, 'ffffff')                 # it shines
    f32(s); big(s, boy('rest', 1, nod=-6), 556, 424, 3, True); s.vignette(); dark(s, 424, 452, .2); return s


def planks(s, x0=0, x1=640, y0=0, y1=480, cork=True, light=False):
    """The wall between two cabins, all of it Riva's board and boards like that one. It is new, so it is lighter than on board today."""
    yy, xx = grid(); w = 106; i = np.floor((xx - 24) / w); u = (xx - 24) % w; f = noise(480, 640, 5, 2, 6); s.a[:] = 0
    for j in range(-1, 7):
        m = i == j; kn = (326, 214) if j == 2 else (24 + w * j + (30, 70, 0, 78, 26, 60, 44, 40)[j + 1], (90, 330, 0, 120, 380, 60, 250, 0)[j + 1]); dx, dy = xx - kn[0], yy - kn[1]; push = np.sign(dx + .1) * 26 * np.exp(-(dy / 52) ** 2) * np.exp(-(dx / 46) ** 2); g = np.sin((xx + push * -1.) * (.32 + .03 * (j % 3)) + 1.6 * np.sin(yy / 60 + j) + j * 2) * .5 + .5; s.a[m] = (hx(('c4905c', 'd09c64', 'cc9660', 'd8a870')[j % 4]) * (.86 + .16 * g + .10 * (f - .5))[..., None])[m]; e = m & (g < .10); s.a[e] *= .80
    s.a[(u < 3)] = hx('4c2c24'); s.a[(u >= 3) & (u < 6)] = hx('f0cc94'); s.a[u > w - 4] *= .72
    for j in range(-1, 7):
        for y in (40, 440): m = np.hypot(xx - 24 - w * (j + .5), yy - y) < 4; s.a[m] = hx('6c5458'); m = np.hypot(xx - 23 - w * (j + .5), yy - y + 1) < 1.8; s.a[m] = hx('e4d4d0')
    return f32(s)


def knothole(s, x, y, r, full=True):
    yy, xx = grid(); d = np.hypot(xx - x, (yy - y) * .96) + 2.2 * np.sin(5 * np.arctan2(yy - y, xx - x)) * r / 40; m = d < r + r * .22; s.a[m] = hx('8c5838'); m = d < r + r * .12; s.a[m] = hx('6c4030'); m = d < r; s.a[m] = hx('1c1018'); f32(s)
    if full: d = np.hypot(xx - x, yy - y); m = d < r * .90; f = noise(480, 640, 4, 2, 8); s.a[m] = (ramp(clip(.62 - (yy - y) / r * .3 - (xx - x) / r * .18 + .3 * (f - .5)), [(0, 'a86c44'), (.5, 'dcac74'), (1, 'fce4bc')]))[m]; e = m & (f < .28); s.a[e] = hx('9c6440'); f32(s)
    return s


def wall():
    """He sits on his side of a wall and hums. No light comes through the knothole, for there is a cork in it."""
    s = planks(Stage()); yy, xx = grid(); s.a *= (.66 + .30 * np.exp(-(((xx - 300) / 330) ** 2 + ((yy - 200) / 240) ** 2)))[..., None]; f32(s); s.glow(330, 60, 560, 420, 'ffdca0', .20); knothole(s, 326, 214, 19)
    def lamp(c): c.tube([(0, 0, 0), (0, 26, 0)], [.7], 'black'); c.hull((0, -3, 0), drum(4, 11, 18, 4), 'teal'); c.blob((0, -8, 0), (5, 4, 5), 'warm')
    big(s, made(34, 50, lamp, 0, -8, 18), 470, 74, 3); f32(s); s.glow(470, 96, 190, 150, 'ffe0a0', .4)
    def bunk(c):                                                                                    # his bunk with the blanket still folded
        c.hull((0, 10, 0), slab(58, 3, 14, .8), 'bake'); [c.hull((x, 5, z), slab(2, 5, 2), 'bake') for x in (-54, 54) for z in (-10, 10)]; c.hull((0, 15, 0), slab(56, 3, 13, 2), 'cream'); c.hull((-44, 20, 0), slab(10, 3, 11, 2.4), 'white'); c.hull((32, 20, 0), slab(15, 1.7, 12, 1), 'teal'); c.hull((32, 23, 0), slab(14, 1.4, 11.6, 1), 'mustard')
    rect(s, 0, 392, 640, 398, '5c3838'); rect(s, 0, 398, 640, 480, '7c5444'); f32(s); big(s, made(130, 40, bunk, 0, 8), 330, 420, 4); big(s, tau('sit', 0, nod=-6, eyes='shut'), 214, 398, 4)
    for x, y, k in ((278, 128, 0), (322, 96, 1), (368, 122, 0)):                                              # what he hums
        rect(s, x, y, x + 10, y + 8, '3c2440'); rect(s, x + 8, y - 26, x + 12, y + 4, '3c2440'); k and rect(s, x + 8, y - 26, x + 24, y - 20, '3c2440'); k and rect(s, x + 20, y - 26, x + 24, y, '3c2440'); k and rect(s, x + 14, y - 2, x + 24, y + 6, '3c2440')
    f32(s); s.vignette(); dark(s, 424, 452, .2); return s


def peep():
    """The cork has fallen out. On the other side there is an eye, and the edge of a mask that he does not know yet."""
    s = planks(Stage()); yy, xx = grid(); s.a[:] = 0; zoom = planks(Stage()).a; x, y, R0 = 326, 214, 104; u, v = np.clip(326 + (xx - x) / 4.4, 0, 639).astype(int) // 2 * 2, np.clip(214 + (yy - y) / 4.4, 0, 479).astype(int) // 2 * 2; f = noise(480, 640, 6, 3, 3); d = np.hypot(xx - x, (yy - y) * .98) + 3 * np.sin(5 * np.arctan2(yy - y, xx - x) + 1); a = np.sin(d / 7 + 1.1 * noise(480, 640, 90, 2, 5) * 6) * .5 + .5
    s.a[:] = hx('c8925c') * (.80 + .20 * a + .16 * (f - .5))[..., None]; s.a[a < .07] *= .80; s.a *= np.clip(1.12 - np.abs(xx - x)[..., None] / 760, .6, 1.2); m = d < R0 + 24; s.a[m] = (ramp(clip((d - R0) / 24), [(0, '4c2c24'), (1, 'a46c44')]) * (.9 + .2 * f)[..., None])[m]; hole = d < R0; s.a[hole] = hx('241828'); f32(s)
    slot = np.abs((xx - 338) / 88) ** 2.2 + np.abs((yy - 217 + .10 * (xx - 338)) / 47) ** 2.; t = clip(.80 - (yy - 214) / 340 - (xx - 326) / 420 + .06 * (f - .5)); s.a[hole] = ramp(t, [(0, 'a898a0'), (.5, 'e0d2c8'), (.8, 'fbf4e4'), (1, 'ffffff')])[hole]
    line = hole & (np.abs(xx - 262 - 5 * np.sin(yy / 40)) < 2.4); s.a[line] = hx('8c7888'); face = hole & (slot < 1); s.a[face] = (hx('f0c098') * (.80 + .24 * clip((yy - 170) / 90))[..., None])[face]; rim = hole & (slot >= 1) & (slot < 1.22); s.a[rim] = hx('6c5c74'); rim = hole & (slot >= 1.22) & (slot < 1.36); s.a[rim] = hx('ffffff'); mask = hole & ~face                     # one line runs over the brow and the chin, as it always did
    e, ex, ey = 1, 340, 218; white = hole & (((xx - ex) / 58) ** 2 + (np.abs(yy - ey) / 32) ** 1.7 < 1) & ~mask; s.a[white] = hx('fffaf4'); lid_ = white & (yy < ey - 20 + 12 * ((xx - ex) / 58) ** 2); s.a[lid_] = hx('d8c4cc'); iris = white & (np.hypot(xx - ex + 6, yy - ey) < 27); s.a[iris] = ramp(clip((yy - ey + 27) / 54), [(0, '1c5c8c'), (.6, '3c9ccc'), (1, '94e0ec')])[iris]
    m = white & (np.hypot(xx - ex + 6, yy - ey) < 27) & (np.hypot(xx - ex + 6, yy - ey) > 23); s.a[m] = hx('143c64'); m = np.hypot(xx - ex + 6, yy - ey) < 13; s.a[m & white] = hx('140c1c'); m = np.hypot(xx - ex + 15, yy - ey + 10) < 7; s.a[m & white] = hx('ffffff'); m = np.hypot(xx - ex - 6, yy - ey - 10) < 3.4; s.a[m & white] = hx('d8f4fc'); f32(s)
    out = np.roll(white, 4, 0) & ~white | np.roll(white, 4, 1) & ~white & (yy < ey); up = hole & ~white & np.roll(white, -6, 0); s.a[up] = hx('4c2c3c'); r = np.random.default_rng(2)
    for i, q in enumerate(np.linspace(-46, 50, 7)): [rect(s, ex + q * (1 + .012 * j) - 2, ey - 28 + 15 * (q / 58) ** 2 - j, ex + q * (1 + .012 * j) + 2, ey - 26 + 15 * (q / 58) ** 2 - j, '4c2c3c') for j in range(0, 12, 2)]
    f32(s); k = clip((R0 - d) / 26); up = clip(.6 - (yy - y) / 150 - (xx - x) / 220); s.a[hole] *= (1 - .60 * (1 - k) * up)[..., None][hole]
    c = Canvas(40, 40, 20, 12, yaw=20, pitch=20); T = rot('z', 34); c.hull((0, 6, 0), drum(8, 8.6, 18, 7), 'cork', R=T); r = np.random.default_rng(4); [c.mark((r.uniform(-7, 7), r.uniform(0, 14), 9), hexc('9c6440'), 4) for _ in range(26)]; big(s, (c.finish(MATS, front=1)[0], 20, 28), 418, 392, 3)
    for q in range(3): [rect(s, 392 + 26 * q, 326 + 2 * j, 394 + 26 * q, 328 + 2 * j, 'fff0d0') for j in range(8)]
    f32(s); s.vignette(); dark(s, 428, 456, .3); return s


# ---------------------------------------------------------------- supper of those days

def chair(c, o, T, m='bake'):
    g = lambda x, y, z=0.: np.array(o, float) + T @ np.array([x, y, z], float)
    for x in (-7, 7): c.tube([g(x, 0, 6), g(x, 17, 6)], [1.5], m); c.tube([g(x, 0, -6), g(x, 18, -6), g(x, 42, -8)], [1.6], m)
    c.hull(g(0, 18, 0), slab(9, 1.6, 8, .8), m, R=T); [c.tube([g(-7, y, -6.4 - .06 * (y - 18)), g(7, y, -6.4 - .06 * (y - 18))], [1.4], m) for y in (28, 35, 41)]


def guest(seed, laurel=False, turn=0):
    """One of those who sat here before anybody lost a case. laurel: a young man who has the same green in his hair as an old one much later."""
    skins = ('f0', ); wool, coat = (('bark', 'butter'), ('crust', 'shutter'), ('soot2', 'shawl'), ('boards', 'mint'), ('bake', 'navy'))[seed % 5]; wool = 'black' if wool == 'soot2' else wool
    def paint(c):
        chair(c, (0, 0, -4), np.eye(3), ('bake', 'boards', 'crust')[seed % 3]); F = rot('y', turn)
        for x in (-4.4, 4.4): c.tube([(x, 21, 0), (x, 21, 10), (x, 8, 12)], [4.2, 3.6], 'navy' if coat != 'navy' else 'boards')
        c.hull((0, 31, 0), drum(11, 10, 16, 7.4), coat); c.blob((0, 42, 0), (8.6, 4.4, 7), coat, new=False); c.hull((0, 45, 1), drum(1.4, 5, 12), 'white')
        for x in (-1, 1): c.tube([(8 * x, 41, 0), (12 * x, 32, 6), (6 * x, 29, 13)], [3.4, 2.9], coat); c.blob((5.4 * x, 29.4, 14.4), 2.8, 'face')
        h = lambda x, y, z: np.array([0, 54, 0]) + F @ np.array([x, y, z], float); c.blob(h(0, 0, 0), (8.6, 9, 8.6), 'face', R=F); c.blob(h(0, -1, 8.8), (1.6, 1.8, 1.8), 'face', new=False)
        for x in (-1, 1): c.dot(h(3.4 * x, 1.4, 8), 2, 3, hexc('241c2c')); c.blob(h(8.4 * x, 0, 0), (1.8, 2.8, 2.4), 'face')
        c.dot(h(0, -4.6, 8.2), 4, 1, hexc('8c4c4c')); c.dot(h(2, -4, 8.2), 1, 1, hexc('8c4c4c')); c.blob(h(0, 5, -1.4), (9.4, 6.4, 9), wool, R=F); [c.blob(h(-6 + 3 * i, 5.6 + (i % 2), 6), (2.6, 2.4, 2.4), wool, new=False) for i in range(5)]
        if seed % 5 == 1 and not laurel: c.blob(h(0, 11, -5), (4, 4, 4), wool)
        if seed % 5 == 3: c.hull(h(0, 9.6, 0), drum(1, 11.4, 18), 'wicker'); c.hull(h(0, 13, 0), drum(3, 7, 16, 6), 'wicker')
        if seed % 5 == 4 and not laurel: c.blob(h(0, -6.4, 5), (6, 4.4, 4.6), wool, new=False)
        if laurel: [c.hull(h(9.4 * np.sin(a), 7 + 1. * (i % 2), 9.2 * np.cos(a)), slab(2.4, 1.1, .7, .2), 'green', R=F @ rot('y', np.degrees(a)) @ rot('z', 24)) for i, a in enumerate(np.linspace(-1.5, 1.5, 8))]
    return made(50, 82, paint, 0, 9, 6)


def roundtable(w=78, d=30, h=27, things=None, plate=True):
    """The same round table as on board, when all of its legs were still alike."""
    def paint(c):
        for a in (.5, 2.6, 3.7, 5.7): c.tube([(w * .62 * np.cos(a), h - 2, d * .6 * np.sin(a)), (w * .68 * np.cos(a), 0, d * .66 * np.sin(a))], [3, 2.4], 'bake')
        A = np.arange(48) * .1309; N = [np.array([np.cos(a) / w, 0, np.sin(a) / d]) for a in A]; E = [(n / np.linalg.norm(n), 1 / np.linalg.norm(n)) for n in N]; c.hull((0, h, 0), [((0, 1, 0), 1.8), ((0, -1, 0), 1.8)] + E, 'bake')
        for z in np.arange(-d + 4, d, 6.5): q = w * np.sqrt(max(0, 1 - (z / d) ** 2)) - 2; [c.mark((x, h + 2, z), -1) for x in np.arange(-q, q, .5)]
        for i, a in enumerate(np.arange(9) * .698 + .2) if plate else (): x, z = (w - 14) * np.cos(a), (d - 7) * np.sin(a); c.hull((x, h + 2.4, z), drum(.5, 7, 18, 7.6), ('white', 'mint', 'butter')[i % 3]); c.hull((x, h + 3.2, z), drum(1.6, 4, 16, 5), 'white'); c.hull((x, h + 5, z), drum(.2, 4.4, 14), 'copper')
        things and things(c, h + 2)
    return made(2 * w + 20, h + 60, paint, 0, 17, 10)


def candles(c, y):
    c.hull((0, y + 6, 0), drum(6, 11, 20, 12.4), 'copper'); c.hull((0, y + 12.4, 0), drum(.8, 13, 20), 'brass'); c.hull((0, y + 13, 0), drum(.4, 11.4, 20), 'custard'); [c.tube([(s * 12, y + 8, 0), (s * 16, y + 9.4, 0), (s * 12.4, y + 11, 0)], [1.2], 'copper') for s in (-1, 1)]; c.tube([(5, y + 12, 1), (13, y + 26, 2)], [1], 'bake')
    for x in (-34, 34): c.hull((x, y + .8, 0), drum(.8, 4, 14), 'brass'); c.tube([(x, y, 0), (x, y + 13, 0)], [1.6], 'cream'); c.blob((x, y + 16.4, 0), (1.4, 2.8, 1.4), 'warm')


def then():
    """The table before anybody lost a case. One of them is writing, and the chair beside him is free."""
    s = place('supper', rays=.5, show=lambda x, k: k < .5 or x < 100 or x > 560); f32(s); s.glow(330, 280, 620, 330, 'ffd890', .34); L = [(1, 214, False), (3, 286, False), (4, 356, False), (0, 426, False)]
    for seed, x, _ in L: big(s, guest(seed, False, (330 - x) * .22), x, 330, 2)
    big(s, guest(2, False, 60), 134, 352, 2); big(s, guest(4, True, -40), 534, 360, 2)
    big(s, roundtable(86, 30, 27, candles), 334, 392, 2); f32(s)
    big(s, made(40, 56, lambda c: chair(c, (0, 0, 0), rot('y', 118), 'boards'), 0, 9, 6), 262, 414, 2)                   # nobody sits on it
    def stool(c): c.hull((0, 24, 0), drum(2, 10, 18), 'bake'); [c.tube([(7 * np.cos(a), 23, 7 * np.sin(a)), (9 * np.cos(a), 0, 9 * np.sin(a))], [1.7], 'bake') for a in (.8, 2.4, 3.9, 5.5)]
    big(s, made(36, 40, stool, 0, 9, 6), 184, 414, 2); big(s, mouse('stand', 0, young=True, handN=(16, 15, 6), handF=(14, 13, -4), nod=8), 184, 364, 2)
    def letter(c): c.hull((0, 1, 0), slab(8, .4, 5.4), 'white', R=rot('y', -10)); c.tube([(5, 2, 1), (10, 13, 2)], [.8, .5], 'navy'); [c.mark((x, 2, z), hexc('2c4c8c'), 4) for z in (-1.6, 1.4) for x in np.arange(-5, 3, .6)]
    big(s, made(34, 24, letter, 0, 20, 4), 214, 334, 2); s.glow(334, 270, 300, 160, 'ffe4a8', .25); f32(s); s.vignette(); dark(s, 420, 450, .2); return s


def lastpage():
    """A calendar with one single leaf. Whoever tears it off has nothing left behind it."""
    s = Stage(); s.a[:] = 0; yy, xx = grid(); n, f = noise(480, 640, 60, 3, 5), noise(480, 640, 5, 2, 9); s.a[:] = hx('f0cc90') * (.88 + .16 * (n - .5) + .10 * (f - .5))[..., None]; f32(s)
    for i in range(6): y = 420 - 7 * i; s.a[(yy > y) & (yy < y + 3)] *= .9
    s.glow(420, 100, 520, 380, 'fff4c0', .3); x0, y0, x1, y1 = 196, 60, 444, 384; m = (xx > x0) & (xx < x1) & (yy > y0) & (yy < y1); s.a[np.roll(m, (12, 10), (0, 1)) & ~m] *= .66; f32(s); rect(s, x0 - 8, y0 - 8, x1 + 8, y1 + 8, '94603c'); rect(s, x0 - 8, y0 - 8, x1 + 8, y0 - 4, 'd8a468'); rect(s, x0, y0, x1, y1, 'fffaec'); rect(s, x0, y0, x1, y0 + 62, '3c7c8c'); rect(s, x0, y0 + 58, x1, y0 + 62, '2c5c6c')
    for i in range(9): x = x0 + 16 + 27 * i; rect(s, x, y0 - 14, x + 6, y0 + 12, '6c7088'); rect(s, x, y0 - 14, x + 2, y0 + 12, 'd8dcec')
    for i in range(41): rect(s, x0 + 6 * i, y0 + 16, x0 + 6 * i + 2, y0 + 18, '8cc4c8')                                    # where all the others were torn off
    f32(s); s.glow((x0 + x1) / 2, 214, 200, 170, 'ffe8a0', .30)
    cx, cy = 320, 212; d = np.hypot(xx - cx, yy - cy)                                                                        # no number: a table from above, all of its places taken but one
    for i in range(12):
        a = 2 * np.pi * i / 12 - .26; q = np.hypot(xx - cx - 66 * np.cos(a), yy - cy - 66 * np.sin(a)); s.a[q < 13] = hx('fffaec' if i == 8 else '3c5c8c'); e = (q < 13) & (q > 9); s.a[e] = hx('3c5c8c')
    s.a[d < 46] = hx('d89c58'); s.a[(d < 46) & (d > 41)] = hx('94603c'); s.a[d < 13] = hx('fff0c0'); f32(s)
    for y, w in ((304, 82), (322, 60)): [rect(s, x, y, x + r_, y + 6, '5c4c6c') for x, r_ in _dashes(320 - w, 320 + w, y)]
    m = (xx + (yy) * 1.0 > x1 + y1 - 44) & (xx < x1) & (yy < y1) & (yy > y0 + 62); s.a[m] = hx('e4d4b8'); m &= (xx + yy > x1 + y1 - 40) & (xx + yy < x1 + y1 - 34); s.a[m] = hx('fffff8'); m = (xx + yy > x1 + y1 - 26) & (xx < x1) & (yy < y1); s.a[m] = hx('c8a878'); f32(s)          # its corner has begun to come up
    s.vignette(); dark(s, 420, 450, .3); return s


def _dashes(a, b, seed):
    r = np.random.default_rng(seed); out = []
    while a < b - 8: w = 2 * int(r.integers(5, 16)); w = min(w, int(b - a) // 2 * 2); out.append((a, w)); a += w + 8
    return out


def posted():
    """He rubs his paws. The other one stands beside it and has known the end of this for a long time."""
    s = soften(place('supper', rays=.5, show=lambda x, k: k < .5), 2); f32(s); s.glow(300, 250, 560, 400, 'ffd890', .28); big(s, sy.pillar(1, False)[4] and made(44, 60, sy.pillar(1, False)[4], -14, 9, 8), 338, 398, 5)
    big(s, mouse('stand', 0, young=True, nod=-10, handN=(13, 17, 3), handF=(13, 16, -3)), 178, 400, 5, True); big(s, mouse('stand', 0, turn=10, nod=10), 526, 404, 4)
    def env(c): c.hull((0, 0, 0), slab(9, 5.4, .5, .2), 'white', R=rot('z', 24)); c.poly([(-7, 4, 1), (7, 7, 1), (1, 1, 1.2)], 'cream', normal=(0, .3, 1))
    big(s, made(30, 24, env, 0, 0, 12), 300, 220, 4); f32(s); s.vignette(); dark(s, 412, 446, .2); return s


# ---------------------------------------------------------------- the last collection

def square(hour=None, **kw): s = place('closing', rays=.4, far={None: None, 6: 'closing_six_far', 'rain': 'closing_dusk_far'}[hour], **kw); return f32(s)


def held(c, k=1., bent=0.):
    """The envelope of those days. Its corners are round from being carried."""
    c.hull((0, 0, 0), slab(10 * k, 6.4 * k, .6, .8), 'cream'); [c.mark((x, 1.6 * k - 3. * k * j, 1.2), hexc('2c4c8c'), 4) for j in range(2) for x in np.arange(-6 * k, 5 * k - 2 * j, .5) if int(x * 2.1) % 5]; c.hull((7 * k, 3.6 * k, .8), slab(1.7 * k, 1.8 * k, .3), 'mustard')


def five():
    """Five to six, and he has the one letter in his bag that he has carried since then."""
    s = square(show=lambda x, k: k < .9); silver(s, [(690, 440), (560, 430), (460, 414), (360, 404)], 40, 32); big(s, snail('idle', 1, trail=None), 420, 408, 2); f32(s)
    def bag(c): c.hull((0, 8, 0), slab(11, 8, 5, 2), 'crust'); c.hull((0, 13, 5.2), slab(11.4, 5, .8, 1.4), 'bake'); c.blob((0, 9, 6.4), 1.4, 'brass')
    big(s, made(30, 30, held, 0, 4, 12), 462, 372, 2, tint=np.array([1.1, 1.08, 1.0], np.float32)); big(s, made(34, 28, bag, 0, 8, 4), 462, 404, 2); big(s, boy('rest', 1, nod=-6, handR=(18, 24, 8)), 92, 414, 3); big(s, girl('rest', 1, nod=-4, mask='up'), 172, 416, 3); s.vignette(); dark(s, 420, 450, .2); return s


def pocket():
    """The old envelope, so near that one sees how often it was taken out and put back."""
    s = Stage(); yy, xx = grid(); f, n = noise(480, 640, 3, 2, 4), noise(480, 640, 60, 3, 9); s.a[:] = hx('8c5838') * (.86 + .16 * (f - .5) + .3 * (n - .5))[..., None]; y0 = 250; flap = yy < 96 + 26 * np.cos((xx - 320) / 190); s.a[flap] *= .78; e = np.abs(yy - 96 - 26 * np.cos((xx - 320) / 190)) < 3; s.a[e] = hx('4c2c24'); f32(s)
    inside = (yy > 110) & (yy < y0 + 10); s.a[inside & ~flap] *= .46; sheet_(s, 320, 196, 212, 128, -5, back=True); front = yy > y0 + 12 * np.cos((xx - 320) / 230); s.a[front] = (hx('ac7044') * (.90 + .16 * (f - .5) + .3 * (n - .5) - .12 * clip((yy - y0) / 230))[..., None])[front]; e = np.abs(yy - y0 - 12 * np.cos((xx - 320) / 230)) < 5; s.a[e] = hx('d89c64'); e = np.abs(yy - y0 - 8 - 12 * np.cos((xx - 320) / 230)) < 2; s.a[e] = hx('5c3428')
    st = front & (np.abs(yy - y0 - 22 - 12 * np.cos((xx - 320) / 230)) < 1.6) & (xx % 14 < 8); s.a[st] = hx('f0cc90'); m = np.hypot(xx - 320, yy - 384) < 26; s.a[m] = hx('a87428'); m = np.hypot(xx - 320, yy - 382) < 22; s.a[m] = hx('f0bc48'); m = np.hypot(xx - 314, yy - 376) < 8; s.a[m] = hx('fff0b0'); f32(s); s.glow(320, 160, 520, 260, 'fff0c0', .10); s.vignette(); dark(s, 430, 458, .3); return s


def sheet_(s, cx, cy, w, h, deg, text=None, size=20, back=False):
    """The envelope itself, round at its corners, with a stamp that nobody has postmarked yet."""
    a = np.radians(deg); yy, xx = grid(); u, v = (xx - cx) * np.cos(a) + (yy - cy) * np.sin(a), -(xx - cx) * np.sin(a) + (yy - cy) * np.cos(a); n, f = noise(480, 640, 50, 4, 3), noise(480, 640, 4, 2, 8); q = np.hypot(np.maximum(np.abs(u) - w + 10, 0), np.maximum(np.abs(v) - h + 10, 0)) + 2 * (noise(480, 640, 10, 2, 5) - .5); m = q < 10; s.a[np.roll(m, (10, 8), (0, 1)) & ~m] *= .6; e = np.minimum(w - np.abs(u), h - np.abs(v)); s.a[m] = (hx('f4e4bc') * (.95 + .10 * (f - .5) + .16 * (n - .5) - .20 * np.exp(-np.clip(e, 0, 99) / 10))[..., None])[m]
    c = m & ((np.abs(v - .32 * u - 22) < 1.4) | (np.abs(u + .4 * v - w * .5) < 1.2)); s.a[c] *= .88; b = np.maximum(np.abs(u - w + 42) / 24, np.abs(v + h - 42) / 28); st = (b < 1) & ~((b > .88) & (((u + v) // 5) % 2 == 0)); s.a[st] = hx('fffcf0'); st = b < .76; s.a[st] = hx('4c94a4'); g = np.hypot(u - w + 42, v + h - 42) < 12; s.a[g] = hx('fcd46c'); f32(s)
    if back:                                                                                                                # its other side: the flap, never lifted, and a paw print instead of a seal
        s.a[m] = np.roll(s.a, 90, 1)[m] * 0 + (hx('f0dcb0') * (.95 + .10 * (f - .5) + .16 * (n - .5))[..., None])[m]; t = v + h - (1 - np.abs(u) / w) * h * 1.16; fl = m & (t < 0); s.a[fl] = np.clip(s.a[fl] * 1.05, 0, 1); e = m & (np.abs(t) < 2); s.a[e] = hx('a88c68'); e = m & (t >= 2) & (t < 9); s.a[e] *= .84; e = m & (np.abs(v - h + (1 - np.abs(u) / w) * h * .8) < 1.6) & (t > 6); s.a[e] = hx('c8ac80'); q = np.hypot(u, v - h * .12) < 15; s.a[q] = hx('4c94a4')
        for a0, b0, r0 in ((0, 3, 6), (-7, -4, 2.8), (-2.4, -7.6, 2.8), (2.8, -7.6, 2.8), (7.4, -4, 2.8)): s.a[np.hypot(u - a0, v - h * .12 - b0) < r0] = hx('d8f0ec')
        f32(s)
    if text: [write(s, line, cx - w + 34 + 6 * i, cy - h * .16 + i * size * 2.7, size, seed=5 + i, tilt=np.tan(a)) for i, line in enumerate(text)]
    return s


def envelope():
    """The address. It was read as no name at all for a hundred years."""
    s = Stage(); counter(s, 0, '6c5470', '6c5470', '6c5470'); s.glow(320, 220, 620, 460, 'ffe0a8', .22); sheet_(s, 318, 216, 268, 158, -3, ('To the one', 'who always', 'brings the post.'), 26); s.vignette(); dark(s, 430, 460, .3); return s


def house_(s, pose, i, x, y, k, **kw): big(s, snail(pose, i, **kw), x, y, k)


def crack():
    """He opens, no wider than an envelope. Somebody has rung at his door."""
    s = Stage(); yy, xx = grid(); f, n = noise(480, 640, 4, 2, 3), noise(480, 640, 50, 3, 7); row = (yy + 3 * np.sin(xx / 90)) % 46; s.a[:] = hx('ecdcb8') * (.90 + .10 * (f - .5) + .16 * (n - .5) + .10 * (row < 5) - .34 * (row > 41) - .06 * (row / 46))[..., None]; f32(s)      # the boards of his house
    x0, x1, y0, y1 = 170, 432, 28, 426; out = (xx > x0 - 30) & (xx < x1 + 30) & (yy > y0 - 30) & (yy < y1); sh = np.roll(out, (8, 12), (0, 1)) & ~out; s.a[sh] *= .7; s.a[out] = (hx('cc9c74') * (.94 + .12 * (n - .5) + .10 * (f - .5))[..., None])[out]; e = out & ((xx < x0 - 26) | (yy < y0 - 26)); s.a[e] = hx('f4d0a4'); e = out & ((xx > x1 + 24) | ((np.abs(xx - x0 + 4) < 4) & (yy > y0 - 4)) | ((np.abs(yy - y0 + 4) < 4) & (xx > x0) & (xx < x1))); s.a[e] = hx('7c4c3c')
    hole = (xx > x0) & (xx < x1) & (yy > y0) & (yy < y1); s.a[hole] = hx('1c1428'); edge = 296 - .02 * (yy - 226); q = hole & (xx > edge - 40); s.a[q] = (hx('2c2038') + .10 * clip(1 - np.hypot((xx - 360) / 90, (yy - 230) / 200))[..., None] * hx('f0a860'))[q]; f32(s)                # inside it is dark, but a lamp is on somewhere
    def eye(x, y, r, look):
        st = (np.abs(xx - x - 10 * np.sin((yy - y) / 60)) < 13) & (yy > y) & (yy < y1 - 6) & (xx > edge) & hole; s.a[st] = (hx('b4a8d4') * (.74 + .30 * clip((x + 13 - xx) / 26))[..., None])[st]
        d = np.hypot(xx - x, (yy - y) * .96); m = (d < r + 4) & hole & (xx > edge); s.a[m] = hx('4c4070'); m = (d < r) & hole & (xx > edge); s.a[m] = (hx('fffaf0') * (1 - .22 * clip((yy - y + (xx - x) * .4) / r))[..., None])[m]; d = np.hypot(xx - x + look, yy - y - 4); m = (d < r * .46) & hole & (xx > edge); s.a[m] = hx('241c3c'); m = np.hypot(xx - x + look + 5, yy - y - 1) < 4; s.a[m & hole] = hx('ffffff')
        lid = (np.hypot(xx - x, (yy - y) * .96) < r + 1) & (yy < y - r * .34 + .10 * (xx - x)) & hole & (xx > edge); s.a[lid] = (hx('c0b4dc') * (1 - .16 * clip((yy - y + r) / r))[..., None])[lid]; li = (np.hypot(xx - x, yy - y) < r + 1) & (np.abs(yy - y + r * .34 - .10 * (xx - x)) < 2.2) & hole & (xx > edge); s.a[li] = hx('4c4070')      # tired, and very much awake
    eye(396, 214, 26, 9); eye(338, 142, 30, 9); f32(s)
    a = np.radians(-9); u, v = (xx - 352) * np.cos(a) + (yy - 334) * np.sin(a), -(xx - 352) * np.sin(a) + (yy - 334) * np.cos(a); env = (np.abs(u) < 74) & (np.abs(v) < 44) & (xx > edge - 44) & (xx < x1); s.a[np.roll(env, (6, 6), (0, 1)) & hole & ~env] *= .5; s.a[env] = (hx('f4e4bc') * (.96 + .10 * (n - .5) + .08 * (f - .5) - .16 * np.exp(-np.minimum(74 - np.abs(u), 44 - np.abs(v)) / 7))[..., None])[env]; m = env & (np.abs(v + 44 - (1 - np.abs(u) / 74) * 50) < 1.8); s.a[m] = hx('a88c68'); f32(s)       # he holds it against himself
    leaf = (xx > x0) & (xx < edge) & (yy > y0) & (yy < y1) & ~(env & (xx > edge - 26)); b = np.floor((xx - x0) / 32); s.a[leaf] = (hx('d8983c') * (.92 + .08 * (b % 2) + .14 * (n - .5) + .12 * (f - .5))[..., None])[leaf]; m = leaf & ((xx - x0) % 32 < 3); s.a[m] = hx('8c5424'); m = leaf & ((xx - x0) % 32 >= 3) & ((xx - x0) % 32 < 6); s.a[m] = hx('f4c470'); m = leaf & (xx > edge - 7); s.a[m] = hx('fce0a0'); m = leaf & (xx < x0 + 10); s.a[m] *= .7
    for y in (76, 372): m = leaf & (np.abs(yy - y) < 9) & (xx < edge - 24); s.a[m] = hx('3c4c84'); m &= yy < y - 5; s.a[m] = hx('7c94cc'); [s.a.__setitem__(leaf & (np.hypot(xx - x, yy - y) < 4), hx('e0ecfc')) for x in (186, 222, 254)]
    m = np.hypot(xx - 268, yy - 244); s.a[m < 14] = hx('6c4418'); s.a[m < 12] = hx('f0bc48'); s.a[np.hypot(xx - 264, yy - 239) < 5] = hx('fff4c0'); f32(s)
    s.glow(360, 260, 130, 330, 'ffdca0', .14); d = np.abs(xx - 532 - .10 * (yy - 60)); m = (d < 2) & (yy > 74) & (yy < 124); s.a[m] = hx('4c3448'); rect(s, 512, 62, 556, 76, '3c4c84'); rect(s, 512, 62, 556, 66, '7c94cc')                                                    # the bell is still swinging
    a = np.radians(14); u, v = (xx - 538) * np.cos(a) + (yy - 122) * np.sin(a), -(xx - 538) * np.sin(a) + (yy - 122) * np.cos(a); w = 14 + 21 * clip(v / 62) ** 2.2 + 8 * (v > 56); bell = (v > 0) & (v < 66) & (np.abs(u) < w); s.a[np.roll(bell, (8, 10), (0, 1)) & ~bell] *= .7; s.a[bell] = ramp(clip(.72 - u / (w * 2.2) - .1 * (v > 56)), [(0, '7c4818'), (.45, 'e0a038'), (.8, 'fcdc80'), (1, 'fff8d8')])[bell]; o = np.hypot(u + 3, v - 71) < 9; s.a[o & ~bell] = hx('8c5424'); m = bell & (np.abs(v - 54) < 2); s.a[m] = hx('9c6424')
    for r, k in ((60, .42), (74, .30)):
        for c0 in (0, np.pi): m = (np.abs(np.hypot(xx - 532, yy - 160) - r) < 2) & (np.abs(np.angle(np.exp(1j * (np.arctan2(yy - 160, xx - 532) - c0)))) < k); s.a[m] = hx('fff8e0')
    m = np.abs(yy - 432) < 8; s.a[m & (xx > 120) & (xx < 486)] = hx('8c94b4'); f32(s); s.vignette(); dark(s, 430, 460, .3); return s


def six():
    """The clock jumps. He takes off his cap, and one sees for the first time that he has got a roof."""
    s = square(6, show=lambda x, k: k < .9); s.glow(320, 80, 260, 200, 'fff0c0', .4); silver(s, [(560, 430), (460, 420), (380, 412), (300, 410)], 34, 30); house_(s, 'bare', 0, 470, 408, 2); big(s, mouse('stand', 0, nod=-8, handN=(12, 16, 4)), 236, 410, 3, True); big(s, boy('rest', 1), 142, 414, 3); big(s, girl('rest', 1, mask='up'), 66, 416, 3); s.vignette(); dark(s, 420, 450, .2); return s


def letter():
    """He has opened it himself. It is short, and there was enough room for it on every one of all those days."""
    s = Stage(); counter(s, 0, '6c5470', '6c5470', '6c5470'); s.glow(300, 210, 620, 460, 'ffe0a8', .24); paper(s, 66, 30, 574, 398, folds=(.5,))
    for i, l in enumerate(('There is a free seat', 'next to me,', 'please come in.')): write(s, l, 98, 104 + 62 * i, 20, seed=11 + i)
    write(s, 'Supper is at six.', 98, 330, 20, seed=21); rect(s, 96, 346, 98 + int(wide('Supper is at six.', 20)) - 8, 350, '8ca4cc'); f32(s); s.vignette(); dark(s, 430, 460, .3); return s


def reverse():
    """And something on the back, smaller, as things are that one only remembers at the door."""
    s = Stage(); counter(s, 0, '6c5470', '6c5470', '6c5470'); s.glow(300, 210, 620, 460, 'ffe0a8', .24); paper(s, 66, 30, 574, 398, 'f4e8cc', (.5,), 5)
    ghost = Stage(); ghost.a[:] = 1; [write(ghost, l, 98, 104 + 62 * i, 20, seed=11 + i) for i, l in enumerate(('There is a free seat', 'next to me,', 'please come in.'))]; g = ghost.a[:, ::-1]; m = (g < .9).any(-1); s.a[m] = s.a[m] * .93                                        # the front shines through
    for i, l in enumerate(('P.S. There is soup,', 'and please wipe', 'your foot.')): write(s, l, 186 + 8 * i, 292 + 38 * i, 14, seed=31 + i)
    x, y = 470, 366; yy, xx = grid(); d = (np.abs(xx - x) / 26) ** 2 + (np.abs(yy - y) / 8) ** 2; m = (d < 1) & (d > .62); s.a[m] = hx('2c4c8c'); m = np.abs(np.hypot((xx - x), (yy - y + 22) * 1.) - 14) < 1.8; s.a[m & (yy < y - 6)] = hx('2c4c8c'); f32(s)                                                  # a very small drawing of a foot with a shell on it
    s.vignette(); dark(s, 430, 460, .3); return s


def melt(a, seed, k):
    """Paper in the rain: the colours run down, and where they are gone there is only paper."""
    run = np.clip((noise(3, 640, 50, 2, seed)[1] + .10 * noise(3, 640, 9, 1, seed + 1)[1] - .34) * 260 * k, 0, None).astype(int) // 2 * 2; b = a.copy()
    for x in range(640): q = int(run[x // 4 * 4]); q and b.__setitem__((slice(q, None), x), a[:480 - q, x]); q and b.__setitem__((slice(0, q), x), a[0, x])
    yy, xx = grid(); t = clip((noise(480, 640, 90, 4, seed + 7) + .30 * (1 - yy / 480) - .86 + .46 * k) * 9)[..., None]; P = hx('f8f2e2') * (.95 + .08 * noise(480, 640, 4, 2, 3))[..., None]; b = b * (1 - t) + P * t; e = np.exp(-((t - .5) / .24) ** 2); return b * (1 - .30 * e) + hx('9c84b0') * .30 * e


def rain():
    """First the street, then the bay, and the square at last. All of them were painted on paper."""
    s = Stage(); xx = grid()[1]; yy = grid()[0]; A = [melt(place(n, rays=.4).a, 3 + i, k) for i, (n, k) in enumerate((('lane', .60), ('noon', .50), ('supper', .32)))]; off = (110, 0, 0); edge = lambda x0, q: x0 + 9 * np.sin(yy / 17 + q) + 16 * (noise(480, 640, 12, 2, 40 + q)[:, 300:301] - .5) * 2 - (yy - 200) * .12
    for i, a in enumerate(A): m = (xx >= (edge(214 * i, i) if i else 0)); shift = np.roll(a, (214 * i + 107 - 320) // 2 * 2 if i < 2 else 215, 1); s.a[m] = shift[m]
    for i in (1, 2): e = np.abs(xx - edge(214 * i, i)) < 4; s.a[e] = hx('fffcf0'); e = np.abs(xx - edge(214 * i, i) + 5) < 2; s.a[e] = hx('a898a8')
    f32(s); r = np.random.default_rng(5)
    for i in range(170): x, y, l = r.uniform(0, 640), r.uniform(-20, 420), 2 * int(r.integers(5, 13)); [rect(s, x - j * .24, y + j, x - j * .24 + 2, y + j + 2, 'e4f0ff') for j in range(0, l, 2)]
    f32(s); big(s, made(40, 56, lambda c: chair(c, (0, 0, 0), rot('y', 24), 'boards'), 0, 9, 6), 566, 406, 3); s.glow(566, 350, 160, 170, 'fff0c0', .4)                                   # the chair stays, and it comes along
    big(s, tau('rest', 1, nod=4), 330, 412, 3); big(s, riva('rest', 1, nod=-6), 240, 414, 3); f32(s); s.vignette(); dark(s, 420, 450, .2); return s


# ---------------------------------------------------------------- on board

def galley(back=None, lamp=.42):
    from galley import kitchen
    from story_refund import room
    return room(back=back, lamp=lamp)


def table(gap=0., wood=True, pot_=True, half=40, bowls=(-48, -30, 34, 54), at=7, knot=-6):
    """The table on board. gap: how far it is pulled apart. wood: the board from Riva's cabin lies in it, in another colour and never mended."""
    def paint(c):
        for k in (-1, 1): c.hull((k * (gap + half / 2), 21, 0), slab(half / 2, 1.8, 13), 'plank2'); c.hull((k * (gap + half - 6), 9.6, 0), slab(2.4, 9.8, 8), 'bark'); [c.mark((k * gap + k * x, 23, z), -1) for z in (-7, 0, 7) for x in np.arange(1, half - 1, .5)]
        if wood:
            c.hull((0, 21.4, 0), slab(gap - .6, 1.9, 14), 'board')
            for j, z in enumerate((-11, -7.6, -4, -.4, 3.2, 6.8, 10.4)):
                for x in np.arange(-gap + 1.6, gap - 1, .5):
                    d = z - 1.4; z2 = z + np.sign(d) * 3.8 * np.exp(-((x - knot) / 5) ** 2) * np.exp(-(d / 6) ** 2); int(x * 1.3 + j * 5 + 40) % 9 and c.mark((x, 23.6, z2), hexc('7c4c34'), 3)
            c.hull((knot, 22.6, 5), drum(.8, 5, 18), 'hole'); c.hull((knot, 24, 5), drum(1.6, 3.8, 18, 3.4), 'cork'); [c.mark((knot + a, 26, 5 + b), hexc('9c6440'), 4) for a, b in ((-1.6, 0), (1, 1.2), (.4, -1.4), (2, .2))]
            for x in (-gap + 2, gap - 2): c.dot((x, 23.4, 11), 1, 1, hexc('4c2c24'))
        if pot_: x = at; c.hull((x, 29, -2), drum(5.6, 7.6, 18), 'tin'); c.hull((x, 35.2, -2), drum(.9, 8.4, 18), 'tin'); c.hull((x, 36.2, -2), drum(.3, 7, 16), 'copper'); [c.tube([(x + 7.4 * k, 31, -2), (x + 10.8 * k, 32, -2), (x + 7.4 * k, 28.4, -2)], [1.1], 'black') for k in (-1, 1)]; c.tube([(x + 3, 35, -1), (x + 8, 46, 0)], [.8], 'bake')
        for i, x in enumerate(bowls): z = 3 + 2 * (i % 2); c.blob((x, 26, z), (5.6, 3.2, 5.2), 'white'); c.hull((x, 28.2, z), drum(1.2, 5, 14), 'white', new=False); c.hull((x, 29.6, z), drum(.3, 4.2, 14), 'copper'); i == 0 and c.tube([(x + 1.8, 29.4, z + 5.4), (x + .4, 27.4, z + 6), (x + 2, 26, z + 6), (x + 1, 24.6, z + 5.4)], [.5], 'black')
    keep = dict(MATS); MATS['plank2'] = MATS['crust']; im = made(int(2 * (half + gap)) + 24, 66, paint, 0, 16, 8); MATS.pop('plank2'); return im


def apart():
    """There is no more room at this table, so they put the wall in the middle."""
    s = galley(); pull = dict(handR=(20, 25, 8), handL=(20, 25, -6), elbowR=(0, -1, .4), lean=-8, nod=4); c = Canvas(120, 60, 60, 8, yaw=0, pitch=12); T = rot('z', 90) @ rot('y', 0); plank.board(c, (36, 23, 2), T=T, cork=True); big(s, table(17, False, False, 40, (-46, 46)), 324, 414, 3); big(s, (c.finish(MATS, front=1)[0], 60, 52), 324, 338, 3)
    for x in (258, 390): [rect(s, x, 318 + 6 * j, x + 2, 322 + 6 * j, 'fff0c0') for j in range(4)]
    f32(s); big(s, tau('rest', 1, **pull), 140, 420, 4); big(s, riva('rest', 1, **pull), 512, 422, 4, True); s.vignette(); dark(s, 426, 454, .16); return s


def inlay():
    """Another colour than all the rest, and nothing about it is broken."""
    s = Stage(); yy, xx = grid(); f, n = noise(480, 640, 4, 2, 6), noise(480, 640, 60, 3, 7); g = lambda q: np.sin(yy / 5.4 + 3 * np.sin(xx / 90 + q) + 6 * noise(480, 640, 80, 2, 5)) * .5 + .5; s.a[:] = hx('6c4a44') * (.84 + .20 * g(1) + .12 * (f - .5) + .16 * (n - .5))[..., None]; m = (xx > 176) & (xx < 464); kx, ky = 250, 292; dy, dx = yy - ky, xx - kx; push = np.sign(dy + .1) * 30 * np.exp(-(dx / 60) ** 2) * np.exp(-(dy / 50) ** 2); gg = np.sin((yy - push) / 6.4 + 1.4 * np.sin(xx / 70)) * .5 + .5; s.a[m] = (hx('d8a468') * (.82 + .20 * gg + .12 * (f - .5))[..., None])[m]; e = m & (gg < .10); s.a[e] *= .74
    for x in (176, 464): e = np.abs(xx - x) < 3; s.a[e] = hx('301c20'); e = np.abs(xx - x - (5 if x == 176 else -5)) < 2; s.a[e] = hx('f8dca8')
    for x, y in ((196, 40), (444, 40), (196, 410), (444, 410)): d = np.hypot(xx - x, yy - y); s.a[d < 6] = hx('4c2c24'); s.a[np.hypot(xx - x - 1, yy - y - 2) < 3] = hx('8c5c40')
    f32(s); knothole(s, kx, ky, 26); d = np.hypot(xx - 372, (yy - 170) * 1.02)                                                                               # the pot from above, and bowls around it
    sh = np.hypot(xx - 384, (yy - 186)) < 104; s.a[sh] *= .7
    for q, c in ((100, '5c6474'), (95, 'c4ccd8'), (86, '7c8494'), (80, 'c87838'), (74, 'e8a048')): s.a[d < q] = hx(c)
    r = np.random.default_rng(3)
    for i in range(16): a, q = r.uniform(0, 6.3), 64 * np.sqrt(r.random()); m = np.hypot(xx - 372 - q * np.cos(a), yy - 170 - q * np.sin(a)) < r.uniform(5, 9); s.a[m] = hx(('fcc868', '8cb458', 'f4e0a0', 'c86c34')[i % 4])
    for k in (-1, 1): m = (np.abs(xx - 372 - 108 * k) < 13) & (np.abs(yy - 170) < 17) & ~((np.abs(xx - 372 - 106 * k) < 6) & (np.abs(yy - 170) < 9)); s.a[m] = hx('3c3c50')
    f32(s)
    for i in range(3):                                                                                                      # steam
        for j in range(24): y = 150 - 5 * j; x = 340 + 32 * i + 7 * np.sin(j * .5 + i); rect(s, x, y, x + 6, y + 6, 'fff0dc') if j % 7 else None
    for x, y, c, crackd in ((84, 120, 'e8ecf4', 1), (74, 334, 'c8e0d4', 0), (560, 96, 'f4dcae', 0)):
        d = np.hypot(xx - x, yy - y); s.a[np.hypot(xx - x - 8, yy - y - 10) < 62] *= .72; s.a[d < 60] = hx(c); s.a[d < 52] = hx(c) * .82; s.a[d < 46] = hx('e8a048'); s.a[np.hypot(xx - x + 12, yy - y + 14) < 11] = hx('fcd080')
        if crackd: [rect(s, x + 36 + 3 * j, y - 40 + 3 * j + 4 * (j % 2), x + 40 + 3 * j, y - 36 + 3 * j + 4 * (j % 2), '5c5468') for j in range(8)]
    f32(s); s.glow(330, 200, 640, 480, 'ffd8a0', .16); s.vignette(); dark(s, 430, 460, .3); return s


def low_chair(c): c.hull((0, 4.4, 0), slab(17, 1.4, 11, .8), 'boards'); [c.tube([(x, 0, z), (x, 4, z)], [1.6], 'boards') for x in (-14, 14) for z in (-8, 8)]; [c.tube([(x, 4, -9), (x, 24, -11)], [1.7], 'boards') for x in (-14, 0, 14)]; [c.tube([(-14, y, -9.6 - .1 * (y - 4)), (14, y, -9.6 - .1 * (y - 4))], [1.6], 'boards') for y in (13, 19, 24)]


def spare(s, x=556, y=186):
    """A small shelf with the bowl that nobody has filled. No line says a word about it."""
    rect(s, x - 34, y, x + 34, y + 6, 'a87048'); rect(s, x - 34, y, x + 34, y + 2, 'd8a070'); rect(s, x - 34, y + 6, x + 34, y + 8, '3c2834'); [rect(s, x + k, y + 8, x + k + 4, y + 16, '6c4438') for k in (-26, 22)]
    for i, w in enumerate((18, 18, 17, 16, 15, 13, 11, 9)): rect(s, x - w, y - 18 + 2 * i, x + w, y - 16 + 2 * i, 'd8d8e4' if i else 'f4f0f0'); rect(s, x + w - 8, y - 18 + 2 * i, x + w, y - 16 + 2 * i, 'a8a8c0')
    rect(s, x - 14, y - 18, x + 14, y - 16, '7c7c98'); rect(s, x - 8, y - 2, x + 8, y, 'b4b4c8'); f32(s)


def beside():
    """One very low chair more. Whoever sits on it is on time."""
    s = galley(); spare(s); big(s, mouse('stand', 0, turn=16, nod=-8, handN=(13, 16, 5)), 196, 346, 3, True); big(s, snail('bare', 0, trail=None), 446, 340, 2); big(s, table(17, at=-11, knot=8, bowls=(-48, -30, 40)), 326, 420, 3); steam(s, (294, 226)); f32(s); big(s, tau('sit', 0, nod=-2), 66, 418, 4); big(s, riva('sit', 0, nod=2), 586, 420, 4, True); s.glow(320, 250, 460, 280, 'ffc880', .22); s.vignette(); dark(s, 426, 454, .16); return s


def doorway(s):
    """The door of the ship, wide open, and the end of the evening behind it."""
    yy, xx = grid()
    x0, y0_, x1, y1 = 34, 92, 170, 366; rect(s, x0 - 12, y0_ - 12, x1 + 12, y1, '34344c'); rect(s, x0 - 8, y0_ - 8, x1 + 8, y1, '8c94ac'); rect(s, x0 - 8, y0_ - 8, x1 + 8, y0_ - 4, 'c8d0dc'); rect(s, x0 - 2, y0_ - 2, x1 + 2, y1, '3c405c')
    night = (xx >= x0) & (xx < x1) & (yy >= y0_) & (yy < y1); t = clip((yy - y0_) / 200); s.a[night] = ramp(t, [(0, '181c48'), (.55, '34407c'), (.85, '7c6ca4'), (1, 'd8a0a0')])[night]                                      # outside: the end of the evening over the hills
    r = np.random.default_rng(12)
    for _ in range(16): px, py = r.integers(x0 + 6, x1 - 8), r.integers(y0_ + 6, 210); s.a[py:py + 2, px:px + 2] = hx('f4f0ff')
    m = np.hypot(xx - 128, yy - 132) < 13; s.a[m] = hx('fff0c8'); m &= np.hypot(xx - 121, yy - 128) < 12; s.a[m] = hx('2c3468')
    for h0, a0, k0, col in ((286, 9, 34, '4c4880'), (306, 6, 21, '343464'), (328, 3, 15, '24284c')): m = night & (yy > h0 + a0 * np.sin(xx / k0)); s.a[m] = hx(col)
    for px, py in ((78, 296), (96, 300), (140, 292)): rect(s, px, py, px + 4, py + 4, 'ffd880')                                         # and somebody else is still up
    m = night & (xx > x0) & (yy > 352); s.a[m] = hx('a8a4b8')
    leaf = (xx > x1 + 4) & (xx < x1 + 52) & (yy > y0_ - 6 - .16 * (xx - x1)) & (yy < y1 + 4 + .34 * (xx - x1)); s.a[leaf] = (hx('6c7490') * (1.06 - .004 * (xx - x1))[..., None])[leaf]; e = leaf & ((xx < x1 + 8) | (xx > x1 + 47) | (yy < y0_ - 2 - .16 * (xx - x1)) | (yy > y1 - 2 + .34 * (xx - x1))); s.a[e] = hx('343850')  # the door itself stands wide open
    m = leaf & ~e & (xx > x1 + 14) & (xx < x1 + 41) & (((yy > 122) & (yy < 206)) | ((yy > 226) & (yy < 346))); s.a[m] = hx('5c6480'); m &= (xx < x1 + 17); s.a[m] = hx('4c5270')
    for px, py in ((x1 + 11, 104), (x1 + 43, 100), (x1 + 11, 216), (x1 + 43, 216), (x1 + 11, 360), (x1 + 43, 370)): rect(s, px, py, px + 3, py + 3, 'b8c0d0')
    rect(s, x1 + 38, 214, x1 + 48, 224, 'e4b048'); rect(s, x1 + 38, 214, x1 + 48, 217, 'fff0b0'); f32(s)


def arrived():
    """For the first time none of them leads out again."""
    s = galley(); spare(s); yy, xx = grid(); y0 = 330; f = noise(480, 640, 4, 2, 6); m = yy >= y0; z = 1 / np.clip((yy - y0 + 26) / 150, .1, 2); b = np.floor((xx - 320) * z / 60 + 40); s.a[m] = (hx('6c4c4c') * (1.16 - .10 * (b % 2) + .12 * (f - .5) - .3 * clip((yy - y0) / 150))[..., None])[m]; e = m & (np.abs(((xx - 320) * z / 60 + 40) % 1) < .04); s.a[e] = hx('3c2834'); rect(s, 0, y0 - 6, 640, y0, '3c2834'); f32(s)
    s.glow(330, 370, 660, 160, 'ffc880', .2)
    doorway(s)
    def matt(c): c.hull((0, .8, 0), slab(20, .8, 9, .4), 'crust'); [c.hull((x, 1.8, 0), slab(1, .3, 8), 'bake') for x in np.arange(-16, 17, 5)]
    silver(s, [(100, 372), (230, 440), (330, 372), (470, 398)], 17, 26, .86); big(s, made(50, 26, matt, 0, 20, 8), 102, 396, 3); big(s, made(50, 40, low_chair, -24, 14, 6), 486, 398, 4); s.glow(486, 370, 210, 130, 'ffe0a8', .34)
    def mop(c): c.tube([(0, 6, 0), (4, 66, -3)], [1.2], 'bake'); [c.tube([(0, 8, 0), (-6 + 2 * i, 4, 3), (-8 + 2.7 * i, 0, 5)], [1.4], 'white', new=i % 2 == 0) for i in range(7)]
    big(s, made(34, 78, mop, 0, 6, 4), 600, 386, 3); f32(s); s.vignette(); dark(s, 430, 458, .2); return s


def ask_first():
    """The wall beside the door. Emil has written on it, because it cannot be torn off."""
    s = Stage(); yy, xx = grid(); n, f = noise(480, 640, 70, 3, 5), noise(480, 640, 5, 2, 9); s.a[:] = hx('686c8c') * (.92 + .10 * (f - .5) + .24 * (n - .5) - .10 * yy / 480)[..., None]
    for x in (236, 612): m = np.abs(xx - x) < 2; s.a[m] = hx('343850'); m = (xx > x + 1) & (xx < x + 4); s.a[m] = hx('8c94b0')
    for y in (62, 316): m = np.abs(yy - y) < 2; s.a[m] = hx('343850'); m = (yy > y + 1) & (yy < y + 4); s.a[m] = hx('8c94b0')
    for x in range(252, 612, 42):
        for y in (76, 302): rect(s, x, y, x + 4, y + 4, 'a8b0c8'); rect(s, x, y + 4, x + 4, y + 6, '40445c')
    r = np.random.default_rng(7)
    for _ in range(9): x, y, l = r.integers(250, 580), r.integers(90, 290), r.integers(8, 26); rect(s, x, y, x + l, y + 2, '787c9c')                        # it has been flown for a while
    m = yy > 366; s.a[m] = (hx('6c4c4c') * (1.06 - .10 * (np.floor(((xx - 320) * 150 / np.maximum(yy - 330, 20)) / 60) % 2) + .12 * (f - .5) - .3 * clip((yy - 366) / 110))[..., None])[m]; rect(s, 0, 360, 640, 366, '3c2834'); f32(s); doorway(s)
    write(s, 'Please ask first,', 254, 180, 18, '34406c', 31, k=5); write(s, 'Please ask first,', 254, 178, 18, 'f8f0dc', 31, k=4); write(s, 'then deliver.', 262, 252, 18, '34406c', 32, k=5); write(s, 'then deliver.', 262, 250, 18, 'f8f0dc', 32, k=4)
    s.glow(420, 200, 320, 200, 'ffe0a8', .18); f32(s); s.vignette(); dark(s, 430, 460, .25); return s


def another_morning():
    """In the morning a second ship stands there. It is of the same make, and it has not got a single scratch."""
    s = place('meadow', sky=(1, .90, .84), land=(1, .94, .88), rays=.7, show=lambda x, k: k < .5); f32(s); im = ship.finish(ship.ship(ship.ORDER, turn=0, words=False)); g = im[..., :3].astype(float).mean(-1) / 255; sat = im[..., :3].max(-1).astype(int) - im[..., :3].min(-1); new = im.copy(); col = ramp(clip(g * 1.18 + .06), [(0, '2c4c5c'), (.35, '5ca49c'), (.65, 'c0ecd8'), (1, 'ffffff')]); acc = sat > 90; col[acc] = ramp(clip(g * 1.1), [(0, '6c4c50'), (.5, 'f0b8a0'), (1, 'fff4e0')])[acc]; new[..., :3] = (col * 255).astype(np.uint8)
    big(s, (new[:, ::-1], new.shape[1] - 150, 162), 436, 330, 2); big(s, (im, 150, 162), 84, 372, 2, tint=np.array([.96, .92, .92], np.float32)); r = np.random.default_rng(4)
    for i in range(9): px, py = r.uniform(290, 600), r.uniform(130, 270); rect(s, px - 6, py, px + 8, py + 2, 'ffffff'); rect(s, px, py - 6, px + 2, py + 8, 'ffffff')
    f32(s); big(s, tau('rest', 1), 250, 410, 3); big(s, riva('rest', 1), 336, 412, 3); s.vignette(); dark(s, 420, 450, .2); return s


def lane():
    """He is seven, he stands in the middle of the road, and he does not want to go to bed."""
    s = place('lane', rays=.6); f32(s); s.glow(320, 200, 640, 420, 'fff0c0', .12); N, H_ = nightboy.frames(), hopperegg.frames()
    big(s, (nightboy.draw(pick(N, 'idle', 1))[0], nightboy.OX, nightboy.H - nightboy.OY), 446, 404, 3); big(s, (hopperegg.draw(pick(H_, 'idle', 1))[0], hopperegg.OX, hopperegg.H - hopperegg.OY), 300, 410, 2)
    big(s, girl('rest', 1, nod=-6), 96, 410, 3); big(s, boy('rest', 1, nod=-6), 192, 406, 3); f32(s); s.vignette(); dark(s, 420, 450, .2); return s


def noon():
    """The sea is blue again, and somebody small has been digging in front of it for hours."""
    s = place('noon', rays=.6); f32(s); s.glow(320, 160, 640, 380, 'fff8d8', .12); Q = quarryprince.frames()
    big(s, (quarryprince.draw(pick(Q, 'build', 1))[0], quarryprince.OX, quarryprince.H - quarryprince.OY), 440, 404, 3)
    big(s, boy('rest', 1, nod=-4), 104, 408, 3); big(s, girl('rest', 1, nod=-6, mask='up'), 206, 404, 3); f32(s); s.vignette(); dark(s, 420, 450, .2); return s


def busstop():
    """The bus came yesterday, it always does. Whoever waits for it is still quite small."""
    s = place('lane', rays=.6, show=lambda x, k: x < 560); f32(s); s.glow(320, 200, 640, 420, 'fff0c0', .12)
    def sign(c):
        c.tube([(0, 0, 0), (0, 92, 0)], [2], 'iron'); c.hull((0, 1.4, 0), drum(1.4, 9, 14, 7), 'iron'); c.hull((0, 84, 1), slab(17, 13, 1.4, 2), 'teal'); c.hull((0, 84, 2.6), slab(14.6, 10.6, .5, 1), 'cream')
        c.hull((0, 86, 3.4), slab(9, 4.6, .6, 1.4), 'navy'); c.hull((0, 88, 4), slab(7.4, 1.6, .5, .3), 'white'); [c.hull((x, 80.6, 3.8), drum(.5, 1.7, 10), 'iron', R=rot('x', 90)) for x in (-5, 5)]; c.hull((0, 60, 1), slab(9, 8, 1, .5), 'white')
        for j in range(5): [c.mark((x, 65 - 2.6 * j, 2.2), hexc('5c4470'), 3) for x in np.arange(-6, 6, .5) if int((x + 20) * 1.3 + j) % 5]
    big(s, made(60, 116, sign, -8, 5, 8), 474, 392, 3); im, ox, oy = guest(1); big(s, (im, ox, oy), 380, 398, 2)
    big(s, girl('rest', 1, nod=-4, mask='up'), 112, 404, 3); big(s, boy('rest', 1, nod=-4), 206, 402, 3); f32(s); s.vignette(); dark(s, 416, 446, .2); return s


def logbook():
    """The page of the log book with the letter that was no case either."""
    from story_post import note_
    from story_rounds import page
    return page(soften(place('closing', rays=.4), 5), 'No case', 'One letter', lambda s: note_(s, 196, 146, 326, 268, ('To the one', 'who always', 'brings', 'the post.'), 8, 27, 174, '34509c'), 'On time')


ALL = ('glasshouse', 'gate', 'keeper', 'smaller', 'twodoors', 'wall', 'peep', 'then', 'lastpage', 'posted', 'five', 'pocket', 'crack', 'envelope', 'six', 'letter', 'reverse', 'rain', 'apart', 'inlay', 'beside', 'arrived', 'ask_first', 'another_morning', 'lane', 'noon', 'logbook')
NAMES = {'past_' + n: n for n in ALL if n != 'another_morning'}                                               # in the game they are called after the place they belong to. The other morning comes with the next act
ALL = tuple(NAMES)
