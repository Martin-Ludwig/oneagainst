"""Renders all sprites, packs them into assets and writes atlas.go.

python3 build.py          sprites and props
python3 build.py wick     only these figures and the props; the rest of atlas.go stays
python3 scene.py          layers of the diorama
"""
import os, re, sys
from concurrent.futures import ProcessPoolExecutor
from functools import partial
import numpy as np
from PIL import Image
import cinder, clock, hero, partner, hopper, wick, bellows, slagback, mother
import windup, cuckoo, polisher, keeper
import graveyard, zombie, ghoul, phantom, lich
import ape, spider, troll, mantis, jungle_props
import neon, scrapcat, doorman, patchwork, mainframe
import magpie, gavel, bolster
import pickpocket, sootowl, lamplighter, nightmayor
import monkey, cardshark, ticketman, ringmaster, usher, prompter, understudy, diva, hush
import sprig, bristle, sporecap, oldstag, pebbler, mudling, quarryking, snowhare, icefisher, frozensailor, lakequeen, sparkfly, deckhand, oldcaptain, puddle, shore
import dandelion, gnome, toast, sloth, rabbit, brick, penguin, weathercock
import tapemeasure, clip, paperstack, watercooler, surveyor, surveyor_short, beige, archivist, cabinet, inspector, desk
import depot_props, crate, label, rolling_ladder, packer, stocktaker, stopper, claimant, emil
import winter_props, letterbox, sunshade, peppermill, beachball, sirshovel, nosedealer, lifeguard, nanaflake, summerbox
import dumpling, whisk, glimmer, tunerbat, oven, echo
import crumbguard, sugarporter, kingant
import doormat, sleepwalker, number44
import custardpie, oldjoke, oldlaugh, squib, straightman
import paperplane, gluebug, fragile, nightmail, thestring
import nightboy, quarryprince, sandtower, tablecloth, postsnail, kite, deckchair, napkin, hopperegg
import acts
import hattipper, foldingchair, pricetag, doorman_away
import undertow, tangle, emptyshell, drifter, somebody, clipper, raisedhand, ringer, nextdoor, speaker, thenod, topiary, turnip, twins, yesbird
import bay, drip, raincoat, paintpot, lightpainter, flagbearer, oldblue
import raster, xbr
from raster import Canvas, crag, hexc, rot, slab

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', 'assets'); os.makedirs(OUT, exist_ok=True)


def crop(img):
    ys, xs = np.nonzero(img[..., 3]); return xs.min(), ys.min(), xs.max() + 1, ys.max() + 1


def pack(items, width, gap=1):
    """Shelf packing, highest first. items: list of (w, h); returns positions and height."""
    pos = [None] * len(items); x = y = shelf = 0
    for i in sorted(range(len(items)), key=lambda i: -items[i][1]):
        w, h = items[i][0] + 2 * gap, items[i][1] + 2 * gap
        if x + w > width: x, y, shelf = 0, y + shelf, 0
        pos[i] = (x + gap, y + gap); x += w; shelf = max(shelf, h)
    return pos, y + shelf


def save(img, name, colors=255):
    """Palette PNG: small on disk, the sprites have few colours anyway."""
    flat = img.reshape(-1, 4); u, inv = np.unique(flat, axis=0, return_inverse=True)
    if len(u) <= 256:
        im = Image.fromarray(inv.reshape(img.shape[:2]).astype(np.uint8), 'P')
        im.putpalette(u[:, :3].astype(np.uint8).tobytes()); im.save(f'{OUT}/{name}.png', optimize=True, transparency=u[:, 3].astype(np.uint8).tobytes())
    else:
        im = Image.fromarray(img, 'RGBA'); im = im.quantize(256, method=Image.Quantize.FASTOCTREE, dither=Image.Dither.NONE) if name.endswith('_light') else im; im.save(f'{OUT}/{name}.png', optimize=True)  # nobody sees it in the light
    print(name, img.shape[:2], len(u), 'colours', os.path.getsize(f'{OUT}/{name}.png') // 1024, 'KB')


# What the game never shows larger than it is painted: signs, and things beside the fight in half the size.
ONCE = set('back_door barhead bellseat bench bigbowl calmring dishes emptycushion fists fivestars floathopper fresh glasses hushjar insidedoor jailcell latch lemonhopper listrow opennet riders rowsign saltgrains '
           'shoeseat sleeper0 sleeper1 sleeper2 sleeper3 spark stove tally taste thebest thirdchair threelines turn wetboat'.split())
FINE = 2    # pixels of everything else for one sprite pixel, as pixel in sprite.go


def finely(fine, fn, p):
    with raster.fine(fine): return fn(p)


def even(b, F):
    """A box that begins and ends between two sprite pixels, so that it can be shown half as large."""
    return (b[0] // F * F, b[1] // F * F, -(-b[2] // F) * F, -(-b[3] // F) * F)


def dimmed(a, F):
    """The light twin is soft, one pixel for every sprite pixel is enough."""
    if F == 1: return a
    q = a.reshape(a.shape[0] // F, F, a.shape[1] // F, F, 4).astype(float); w = (q[..., 3:] > 0) * 1.; n = w.sum((1, 3)); out = (q * w).sum((1, 3)) / np.maximum(n, 1); out[n[..., 0] < F * F / 2] = 0
    return (out // 8 * 8).astype(np.uint8)


def doubled(a):
    """Something small that was set by hand, twice as fine with round edges."""
    a = xbr.double(a / 255.); a[..., 3] = a[..., 3] > .5; return (a * (a[..., 3:] > 0) * 255).round().astype(np.uint8)


def sharp(img, F=2):
    """A picture with F pixels for every unit, whoever painted it."""
    f, img = getattr(img, 'F', 1), np.asarray(img)
    while f < F: img = doubled(img); f *= 2
    return img


def figure(name, frames, fn, ox, oyb, h, ex):
    jobs = [(a, p) for a, ps in frames.items() for p in ps]
    res = list(ex.map(partial(finely, 1 if name in ONCE else FINE, fn), [j[1] for j in jobs]))
    F = max(1, res[0][0].shape[0] // h)                                       # a few are set by hand and stay as they are
    first = {}      # pictures that come twice are stored once
    same = [first.setdefault(r[0].tobytes(), i) for i, r in enumerate(res)]
    boxes = [even(crop(r[0]), F) for r in res]
    kept = sorted(set(same)); sizes = [(boxes[i][2] - boxes[i][0], boxes[i][3] - boxes[i][1]) for i in kept]; W = 512 * F
    at, H = pack(sizes, W, F)
    if H > 4096: W = 4096; at, H = pack(sizes, W, F)                          # many devices take no larger texture
    assert H <= 4096 or F == 1, f'{name} does not fit into 4096 x 4096 pixels'
    pos = [at[kept.index(i)] for i in same]
    base, twin = (np.zeros((H, W, 4), np.uint8) for _ in range(2))
    anims = {}
    for (a, _), r, b, (x, y) in zip(jobs, res, boxes, pos):
        w, hh = b[2] - b[0], b[3] - b[1]
        base[y:y + hh, x:x + w] = r[0][b[1]:b[3], b[0]:b[2]]
        twin[y:y + hh, x:x + w] = r[1][b[1]:b[3], b[0]:b[2]]
        k = r[2]
        anims.setdefault(a, []).append((x / F, y / F, w / F, hh / F, b[0] / F - ox, b[1] / F - (h - oyb), *k['hilt'], *k['tip'], *k['off'], F))
    save(base, name); save(dimmed(twin, F), name + '_light')
    return anims


FLOWER = [
 ["....oo.oo..", "...oPPoPPo.", "..oPPPPPPPo", "..oPpYYpPPo", "..opPYyPppo", "...oppPppo.", "....oopoo..", "......s....", "......s....", "..ll..s.ll.", "...ll.sll..", "....lss....", ".....s....."],
 ["...........", "....ooo....", "...oPPPo...", "...oPYyoo..", "...oppPpo..", "....ooooo..", "......s....", "......s....", "......s....", "..ll..s.l..", "...ll.sl...", "....lss....", ".....s....."],
 ["...........", "...........", "...........", "....sss....", "...s...s...", "..ooo..s...", ".oppo..s...", ".opdo..s...", "..oo...s...", "..kk..s....", "....k.sk...", ".....ss....", ".....s....."],
 ["..........."] * 9 + ["...k.......", "....k..k...", ".....kk....", "......k...."],
]
PETALS = {'hero': dict(P='fffbe8', p='f4c890', Y='ffc030', y='d8801c', o='5a3428', d='b88050'),
          'foe': dict(P='e8b0ff', p='a868d8', Y='fff0a0', y='e8a040', o='341a4c', d='684088')}
GREEN = dict(s='4c8838', l='86b844', k='4a4434')


def grid(rows, pal):
    img = np.zeros((len(rows), len(rows[0]), 4), np.uint8)
    for y, row in enumerate(rows):
        for x, ch in enumerate(row):
            if ch != '.': img[y, x] = (*hexc(pal[ch]), 255)
    return img


def tuft(seed, w, h, n, flowers):
    r = np.random.default_rng(seed); img = np.zeros((h, w, 4), np.uint8)
    ramp = [hexc(c) for c in ('123634', '1f5440', '3a7a42', '6ca044', 'b0c850', 'e4dc78')]
    for i in range(n):
        x0 = w / 2 + r.normal(0, w * .13); lean = (x0 - w / 2) * .9 + r.normal(0, 1.4); L = h * (.55 + .42 * r.random()) - abs(lean) * .4
        k0 = r.integers(0, 3) if i < n * .6 else r.integers(1, 4)
        for j in range(int(L)):
            t = j / L; x = int(round(x0 + lean * t * t)); y = h - 1 - j
            if 0 <= x < w and y >= 0:
                img[y, x] = (*ramp[min(int(k0 + t * 2.4), 5)], 255)
                if t < .55 and x + 1 < w: img[y, x + 1] = (*ramp[min(int(k0 + t * 2.4 + 1), 5)], 255)
    for _ in range(flowers):
        x, y = int(r.integers(3, w - 3)), int(r.integers(1, h // 2)); c = hexc(r.choice(['f8d048', 'f4f0dc', 'f08858']))
        for yy in range(y, h - 2): img[yy, x] = (*ramp[2], 255) if img[yy, x, 3] == 0 else img[yy, x]
        img[y, x - 1:x + 2] = (*c, 255); img[max(y - 1, 0), x] = (*c, 255); img[y + 1, x] = (*[int(v * .7) for v in c], 255)
    return img


def match(state):
    """What the foes of the Cinder Works have for flowers: a burning match, a low flame, a glow, a dead stick."""
    rows = [
        ["....oo.....", "...oro..o..", "...orro.o..", "..orYroo...", "..oryyrro..", ".orywYyro..", ".oryWWyro..", "..ryWwyo...", "...oywo....", ".....k.....", "..e..k..e..", "...eekee...", "....eee...."],
        ["...........", "...........", "....o......", "....oo.....", "...oro.....", "...oryo....", "...oyWo....", "....yYo....", ".....k.....", ".....k.....", "..e..k..e..", "...eekee...", "....eee...."],
        ["...........", "...........", "...........", "...........", "...........", "...........", "....oo.....", "....ry.....", "....kr.....", ".....k.....", "..e..k..e..", "...eekee...", "....eee...."],
        ["...........", "...........", "...........", "...........", "...........", "...........", "...........", "...kk......", ".....k.....", ".....k.....", "..d..k..d..", "...ddkdd...", "....ddd...."],
    ][state]
    return grid(rows, dict(o='a8201c', r='ff6a1c', y='ffb032', Y='ffe07a', W='fffbd8', w='ffd860', k='46303a', e='c8442a', d='3c2c38'))


def stones(seed, w, h, parts):
    """Slag that stands up like the grass elsewhere. parts: (x, height, width, lean, hot)."""
    c = Canvas(w, h, w / 2, 1, yaw=20, pitch=12)
    for i, (x, tall, wide, lean, hot) in enumerate(parts):
        c.hull((x, tall * .30, i * 1.5), crag(seed + i, wide, tall * .72, wide * .8, 11, .24), 'slag', R=rot('z', -lean))
        if hot: c.tube([(x - 1.2, .5, i * 1.5 + wide * .8), (x - .2, tall * .30, i * 1.5 + wide * .8), (x + .3, tall * .55, i * 1.5 + wide * .5)], [1.0, .8, .4], 'coal')
    c.cut(h - 1)
    return c.finish({'slag': ([hexc(x) for x in ('120e18', '201a26', '322936', '4a3d48', '78625e')], .3), 'coal': cinder.FIRE['coal']}, front=1, ember=cinder.EMBER)[0]


def chain(seed, w, h):
    """A broken chain that hangs over a rusty hook in the ground."""
    img = np.zeros((h, w, 4), np.uint8); dark, mid, light = hexc('241a26'), hexc('6a4238'), hexc('c08a5c')
    for y in range(h): img[y, 3:5] = [(*dark, 255), (*mid, 255)]
    img[0, 3:9] = (*mid, 255); img[1, 8:10] = (*light, 255); img[2:4, 9] = (*mid, 255)
    for i, y in enumerate(range(4, h - 1, 3)):
        x = 9 + (i % 2)
        img[y:y + 3, x - 1] = (*dark, 255); img[y:y + 3, x + 1] = (*mid, 255); img[y, x] = (*light, 255)
    for x in range(8, w - 1, 3): img[h - 2, x:x + 2] = (*mid, 255); img[h - 1, x:x + 3] = (*dark, 255)
    return img


# ---- Midnight Tower

def cog(state):
    """What the foes of the Midnight Tower have for flowers: a wheel on a stalk of wire, then a bent one, a stump of it, a bare wire."""
    rows = [
        ["...oo.oo...", "..oYYoYYo..", ".ooYyyyYoo.", "oYYyoooyYYo", "oYyyoWoyydo", ".oyyoooydo.", "oYyyyyyyddo", "oddooydoddo", ".oo.odo.oo.", ".....k.....", "..s..k..s..", "...sskss...", "....sss...."],
        ["...........", "...........", "...........", "...oo.oo...", "..oYyoydo..", "..oyyyydo..", ".oyyoWoddo.", "..oyyyddo..", "..oddoddo..", "...ookoo...", "..s..k..s..", "...sskss...", "....sss...."],
        ["...........", "...........", "...........", "...........", "...........", "...........", ".oo........", ".odokk.....", "..odokk....", ".odddo.k...", "..oo.k.k...", "...sskss...", "....sss...."],
        ["...........", "...........", "...........", "...........", "...........", "...........", "...........", "...........", "....kk.....", "...k..k....", "......k....", "...ssks....", "....sss...."],
    ][state]
    return grid(rows, dict(o='4a2430', d='9a5a2c', y='dca03c', Y='fce080', W='c8f0ff', k='7c86ac', s='4a5078'))


def parts(kind):
    """What fell off the clocks and stayed: a wheel in the floor, a spring, a screw, two small wheels."""
    w, h = ((26, 19), (18, 17), (20, 9), (28, 13))[kind]
    c = Canvas(w, h, w / 2, 1, yaw=24, pitch=12)
    face = rot('y', -62)
    if kind == 0: clock.gear(c, (0, 5, 0), rot('z', 12) @ face, 9, 10, 8)
    if kind == 1: clock.spring(c, (-1, 0, 0), (1.5, 13, 0), 4.2, 4, 'steel', 1.0)
    if kind == 2:
        c.tube([(-6, 2, 0), (4, 3.4, 0)], [1.5], 'steel'); c.hull((5.5, 3.6, 0), clock.disc(1.2, 3.2, 8), 'brass', R=rot('z', 8))
    if kind == 3:
        clock.gear(c, (-6, 2.5, 0), rot('z', -14) @ face, 5.6, 8, 0, 'copper', 'brass'); clock.gear(c, (6, 1.5, 2), rot('z', 20) @ face, 3.8, 7, 10)
    c.cut(h - 1)
    dim = {k: ([tuple(int(v * .60) for v in x) for x in m[0]], *m[1:]) for k, m in clock.METAL.items()}
    return c.finish(dim, front=1, ember=clock.GLOW)[0]


# ---- Graveyard

def soul(state):
    """What the foes of the Graveyard have for flowers: a candle that burns down, its flame cold."""
    rows = [
        ["....oo.....", "...oTo.....", "...oTto....", "..oTttTo...", "..oTwwTo...", "..oTwwTo...", "...oTTo....", "...wcccd...", "...wwccd...", "...wcccd...", "..cwwccd...", "..wwcccdd..", "...ddddd..."],
        ["...........", "...........", "...........", "....oo.....", "...oTo.....", "...oTto....", "...TwwT....", "...oTTo....", "....k......", "..cwccd....", "..wwcccd...", ".cwwcccdd..", "..dddddd..."],
        ["...........", "...........", "...........", "...........", "...........", "...........", "...........", "....oo.....", "...oTto....", "....Tw.....", "....k.cd...", "..cwcccdd..", "..dddddd..."],
        ["..........."] * 9 + ["....m......", "...m.......", "..ddk.dd...", ".dddddddd.."],
    ][state]
    return grid(rows, dict(o='127c88', T='34dcc4', t='8cfce0', w='fbfff0', c='c8c4d4', d='7c7098', k='30284c', m='544c74'))


def grave(seed, w, h, parts):
    """Headstones with moss on them. parts: (kind, x, height, width, lean, turn)."""
    c = Canvas(w, h, w / 2, 2, yaw=0, pitch=12)
    for i, (kind, x, tall, wide, lean, turn) in enumerate(parts):
        D = rot('z', -lean) @ rot('y', turn); at = lambda v: np.array([x, 0, i * 2.0]) + D @ np.array(v, float)
        if kind == 'round':
            c.hull(at((0, tall * .36, 0)), slab(wide, tall * .40, 2.2, .8), 'stone', R=D)
            c.hull(at((0, tall * .72, 0)), [(np.array([np.cos(a), np.sin(a), 0]), wide) for a in np.linspace(0, 2 * np.pi, 18, endpoint=False)] + [(np.array([0, 0, s]), 2.2) for s in (-1, 1)], 'stone', R=D, new=False)
            for y, l in ((.74, .42), (.58, .5), (.44, .3)): c.tube([at((-wide * l, tall * y, 2.5)), at((wide * l, tall * y, 2.5))], [.62], 'carved')
        elif kind == 'pillar':
            c.hull(at((0, 2, 0)), slab(wide * 1.5, 2.4, wide * 1.4, .8), 'stone', R=D)
            c.hull(at((0, tall * .45, 0)), slab(wide, tall * .42, wide, 1), 'stone', R=D); c.hull(at((0, tall * .86, 0)), slab(wide * 1.35, 1.2, wide * 1.3, .6), 'stone', R=D)
            c.blob(at((0, tall * .86 + 3.4, 0)), (wide * .95, wide * 1.0, wide * .95), 'stone')
        elif kind == 'broken':
            c.hull(at((0, tall * .40, 0)), slab(wide, tall * .46, 2.2, .8) + [(np.array([-.45, .9, 0]), tall * .30)], 'stone', R=D)
            c.hull(at((wide * 1.7, 1.2, 4)), crag(seed, 3.6, 2.2, 2.6, 10), 'stone')
        elif kind == 'candle':
            c.tube([at((0, 0, 4)), at((0, tall, 4))], [wide, wide * .9], 'wax'); c.tube([at((0, tall + .6, 5)), at((.2, tall + 3.6, 5))], [1.5, .5], 'soul1'); c.blob(at((0, tall + 1.4, 7)), .8, 'soul3')
        if kind in ('round', 'broken', 'pillar'):
            for k in range(3): c.blob(at((wide * (-.8 + .7 * k), .8 + .5 * (k % 2), 2.6)), (2.6, 1.7, 1.4), 'moss')
    c.cut(h - 1)
    mats = graveyard.GHOST | {'stone': ([hexc(x) for x in ('1c2038', '363c5c', '5a6484', '8c98ac', 'ccd8d8')], .3, .02), 'carved': ([hexc(x) for x in ('1c2038', '262b48', '363c5c')], 0),
                              'moss': ([hexc(x) for x in ('16302e', '24504a', '3c7862', '68a47c')], .1), 'wax': ([hexc(x) for x in ('544c74', '9890b0', 'd8d4dc', 'fbfff0')], .2)}
    return c.finish(mats, front=1, ember=graveyard.MIST)[0]


def hay(seed, w, h, n, heads=0):
    """Dry grass that bends to one side, silver in the moonlight."""
    r = np.random.default_rng(seed); img = np.zeros((h, w, 4), np.uint8)
    ramp = [hexc(c) for c in ('18203a', '2c3854', '4c5c74', '7c8890', 'b0b8a8', 'e0e4cc')]
    for i in range(n):
        x0 = w / 2 + r.normal(0, w * .14); lean = -2.5 + (x0 - w / 2) * .8 + r.normal(0, 2.4); L = h * (.45 + .52 * r.random()) - abs(lean) * .3; k0 = r.integers(0, 3)
        for j in range(int(L)):
            t = j / L; x = int(round(x0 + lean * t ** 2.2)); y = int(round(h - 1 - j + max(t - .75, 0) * 4))
            if 0 <= x < w and 0 <= y < h: img[y, x] = (*ramp[min(int(k0 + t * 2.6), 5)], 255)
        if i < heads and 1 <= x < w - 1 and 0 <= y < h - 1: img[y, x - 1:x + 1] = (*ramp[5], 255); img[y + 1, x - 1] = (*ramp[4], 255)
    return img


# ---- Neon Alley

def tube(state):
    """What the foes of the Neon Alley have for flowers: a tube bent into a blossom, then one that flickers, a stub, broken glass."""
    rows = [
        ["...oooo....", "..oPPPPo...", ".oPo..oPo..", "oPo.CC.oPo.", "oPo.CC.oPo.", ".oPo..oPo..", "..oPPPPo...", "...oPPo....", "....kk.....", "....k..g...", "..g.k.gg...", "...ggkg....", "..bbbbbb..."],
        ["...........", "...oooo....", "..opppPo...", ".opo..opo..", ".opo..opo..", "..opo.opo..", "...oppo....", "....oo.....", "....kk.....", "....k..g...", "..g.k.gg...", "...ggkg....", "..bbbbbb..."],
        ["...........", "...........", "...........", "...........", "...........", ".dd........", "d..d..d....", "...dppd....", "....kk.....", "....k......", "..g.k.g....", "...gkg.....", "..bbbbbb..."],
        ["...........", "...........", "...........", "...........", "...........", "...........", "...........", "...........", "...........", "...k.......", "....k...w..", ".w.kk.w....", "..bbbbbb..."],
    ][state]
    return grid(rows, dict(o='a81468', P='ffb0dc', C='a0fff4', p='e03c90', d='54406c', k='5c6498', g='1c8c90', b='342a58', w='8cc8d8'))


def litter(kind):
    """What grows and lies between the slabs: weeds, a carton of noodles, a trodden can, a coil of cable."""
    if kind == 0:
        r = np.random.default_rng(5); img = np.zeros((9, 18, 4), np.uint8); shades = [hexc(x) for x in ('141c3c', '1c3850', '2c6468', '4c9484')]
        for i in range(9):
            x0, lean, L = 9 + r.normal(0, 2.2), r.normal(0, 4), int(r.integers(3, 9))
            for j in range(L): x = int(round(x0 + lean * (j / 8) ** 1.6)); img[8 - j, np.clip(x, 0, 17)] = (*shades[min(int(j / L * 3 + r.random() * 1.2), 3)], 255)
        return img
    w, h = ((14, 13), (18, 18), (13, 8), (24, 9))[kind]; c = Canvas(w, h, w / 2, 1, yaw=26, pitch=14)
    if kind == 1:
        c.hull((0, 4.4, 0), slab(4.4, 4.4, 4.0, .6), 'white', R=rot('y', 18)); c.hull((0, 4.4, .3), slab(2.2, 2.0, 4.1, .4), 'red', R=rot('y', 18))
        for x in (-2, 1): c.tube([(x, 8, 0), (x + 3, 15, -1)], [.6], 'rust')
        for x in (-3, 0, 3): c.blob((x * .9, 8.8, 0), (2.0, 1.2, 2.2), 'noodle')
    if kind == 2: c.hull((0, 2.4, 0), neon.disc(4.0, 2.5, 10), 'red', R=rot('y', 20)); c.hull((0, 2.4, 0), neon.disc(1.0, 2.8, 10), 'white', R=rot('y', 20)); c.hull((-4, 2.4, 0), neon.disc(.5, 2.1, 10), 'steel', R=rot('y', 20))
    if kind == 3:
        for r, y in ((7.6, 1.4), (6.4, 3.0), (7.2, 4.4)): c.tube([(r * np.cos(a), y, r * .7 * np.sin(a)) for a in np.linspace(0, 2 * np.pi, 21)], [1.2], 'rubber')
        c.tube([(7, 2, 0), (10, 1.4, 2)], [1.1], 'rubber'); c.blob((10.4, 1.5, 2), 1.3, 'steel')
    c.cut(h - 1); mats = {k: ([tuple(int(v * .56) for v in x) for x in m[0]], *m[1:]) for k, m in (neon.STREET | {
        'red': (neon.R('4c1030', '98203c', 'e04848', 'ff9470'), .5), 'white': (neon.R('4c4470', '9088ac', 'd4cce0', 'ffffff'), .3), 'noodle': (neon.R('8c5430', 'd89c48', 'ffdc88'), .2)}).items()}
    return c.finish(mats, front=1, ember=neon.PINK)[0]


# ---- Dusk Rooftops

def lamp(state):
    """What the foes of the Dusk Rooftops have for flowers: a small lamp that burns down until everybody sleeps."""
    rows = [
        ["....ooo....", "...okkko...", "..okkkkko..", "..oYyyyYo..", "..oyWWWyo..", "..oyWWWyo..", "..oyWWWyo..", "..oYyyyYo..", "..okkkkko..", "...ookoo...", ".....k.....", "....sss....", "...sssss..."],
        ["....ooo....", "...okkko...", "..okkkkko..", "..odyyydo..", "..odyWydo..", "..odyWydo..", "..oddyddo..", "..odddddo..", "..okkkkko..", "...ookoo...", ".....k.....", "....sss....", "...sssss..."],
        ["...........", "...........", "....ooo....", "...okkko...", "..okkkkko..", "..onnnnno..", "..onnynno..", "..onnynno..", "..okkkkko..", "...ookoo...", ".....k.....", "....sss....", "...sssss..."],
        ["...........", "...........", "...........", "...........", "...........", "...........", ".....g.....", "....g......", ".....g.....", "...........", ".....k.....", "....sss....", "...sssss..."],
    ][state]
    return grid(rows, dict(o='2a1838', k='6c4c7c', Y='ffc868', y='ffb048', W='fff4c0', d='b06c48', n='342850', s='54406c', g='9484b4'))


def roofs(kind):
    """What stands on the tiles: a pillow, a pot with lavender, a chimney cap, a slipper."""
    w, h = ((26, 14), (18, 19), (16, 16), (20, 10))[kind]; c = Canvas(w, h, w / 2, 1, yaw=26, pitch=14)
    if kind == 0:
        c.blob((0, 4.4, 0), (8.6, 4, 6.4), 'pillow')
        for x, z in ((-8, -5), (8, -5), (-8, 5), (8, 5)): c.blob((x, 4, z), 1.9, 'pillow', new=False)
        c.tube([(-3, 8.2, 3), (3, 8.2, 3)], [.5], 'patch')
    if kind == 1:
        c.hull((0, 3.4, 0), clock.drum(3.4, 4.6, 12, 3.4), 'clay')
        for i in range(7): a = i * .9; c.tube([(0, 6, 0), (3 * np.cos(a), 11 + i % 3, 3 * np.sin(a)), (4.6 * np.cos(a) - 1, 14 + i % 3, 4 * np.sin(a))], [.7, 1.2, .8], 'bloom' if i % 2 else 'leaf', new=i % 3 == 0)
    if kind == 2: c.hull((0, 5, 0), clock.drum(5, 3.6, 12, 3.2), 'clay'); c.hull((0, 10.6, 0), clock.drum(.9, 4.8, 12), 'clay'); c.tube([(0, 11, 0), (0, 12, 0)], [2.8], 'dark')
    if kind == 3: c.blob((0, 1.8, 0), (7, 1.8, 3.4), 'patch'); c.blob((3, 3.6, 0), (4.4, 3, 3.6), 'patch', new=False); c.blob((4.4, 6.6, 0), 1.8, 'pillow')
    c.cut(h - 1); return c.finish({'pillow': (clock.R('3c3860', '6c6890', '9c98b8', 'ccc8d8'), .1), 'patch': (clock.R('401c50', '68307c', '944c9c', 'c078b8'), .1), 'clay': (clock.R('341c34', '5c3444', '8c5450', 'b87c64'), .1),
        'bloom': (clock.R('402870', '6844a0', '9870c8', 'c8a4e4'), .1), 'leaf': (clock.R('143038', '205048', '387458', '609868'), .1), 'dark': (clock.R('100c1c', '1c1630'), 0)}, front=1)[0]


# ---- Glass Fair

def floss(state):
    """What the foes of the Glass Fair have for flowers: candy floss, until somebody has eaten it."""
    rows = [
        ["....ooo....", "..oopppoo..", ".oplWlpppo.", ".oplllpppo.", "oplllppppdo", "oppllpppddo", ".oppppppdo.", ".oodpppdoo.", "...oodoo...", ".....k.....", ".....k.....", ".....k.....", "....sss...."],
        ["...........", "....oo.....", "..oopploo..", ".oplllppo..", ".oplllpppo.", "opplpppddo.", ".oppppddo..", "..oodddo...", "....ookk...", ".....k.....", ".....k.....", ".....k.....", "....sss...."],
        ["...........", "...........", "...........", "...........", "....ooo....", "...oplpo...", "...oppdo...", "....odo....", ".....k.....", ".....k.....", ".....k.....", ".....k.....", "....sss...."],
        ["...........", "...........", "...........", "...........", "...........", "...........", "...........", "...........", "......k....", ".....k.....", ".....k.....", ".....k.....", "....sss...."],
    ][state]
    return grid(rows, dict(o='4c1c4c', p='f090c8', l='ffc4e4', W='ffffff', d='b85c98', k='ecd8c4', s='54406c'))


def fairground(kind):
    """What lies about at the Glass Fair: popcorn, a splinter, a duck from the pond, a prize ball."""
    w, h = ((18, 18), (20, 15), (18, 14), (15, 13))[kind]; c = Canvas(w, h, w / 2, 1, yaw=26, pitch=14)
    if kind == 0:
        for i in range(6): a = i * np.pi / 3; c.hull((0, 4.4, 0), [((np.cos(a), -.28, np.sin(a)), 3.6), ((np.cos(a + .52), -.28, np.sin(a + .52)), 3.7), ((0, 1, 0), 4.4), ((0, -1, 0), 4.4), ((1, 0, 0), 5.4), ((-1, 0, 0), 5.4), ((0, 0, 1), 5.4), ((0, 0, -1), 5.4)], 'rose', new=i == 0)
        for x, y, z in ((-2.6, 10, 1), (2, 10.4, 2), (0, 12.6, 0), (3, 9.6, -2), (-1, 10, 3.6)): c.blob((x, y, z), 2.3, 'corn')
    if kind == 1:
        for x, y, r, a in ((-4, 4, 2.6, 18), (2, 6, 3, -8), (6, 3, 2, -30)): c.hull((x, y, 0), crag(int(x) + 9, r, y, r, 12, .1), 'glass', R=rot('z', a))
    if kind == 2: c.blob((-1, 3.4, 0), (5.6, 3.4, 4), 'duck'); c.blob((4, 8, 0), 3, 'duck', new=False); c.tube([(6.6, 7.6, 0), (8.4, 7.2, 0)], [1.2, .8], 'beak'); c.blob((-6, 5, 0), (1.6, 1.4, 1.4), 'duck', new=False); c.dot((5.6, 8.8, 2.6), 1, 1, hexc('1c1030'))
    if kind == 3:
        c.blob((0, 5.2, 0), 5.2, 'glass'); c.tube([(5.2 * np.cos(t), 5.2 + 2.2 * np.sin(t), 5.2 * np.sin(t)) for t in np.linspace(0, 6.3, 16)], [1], 'rose')
    c.cut(h - 1); return c.finish({'rose': (clock.R('401c44', '7c3060', 'b45080', 'e490ac'), .1), 'corn': (clock.R('6c5c80', 'a898ac', 'd8ccc8', 'f8f0e0'), .1), 'glass': (clock.R('1c2c58', '34608c', '64a0c0', 'b8ecf4'), .9),
        'duck': (clock.R('5c3440', '9c6440', 'd09c4c', 'f0cc74'), .2), 'beak': (clock.R('7c2c34', 'c0503c', 'e88050'), .1)}, front=1)[0]


# ---- The Mute Opera

def thrown(state):
    """What the foes of the Mute Opera have for flowers: a rose from the last evening with applause."""
    rows = [
        ["...ooooo...", "..oppplpo..", ".oplldplpo.", ".opldWdlpo.", ".opplldlpo.", ".odppppddo.", "..odddddo..", "...ooooo...", ".gg..k.....", "..ggk......", "....kgg....", "....k.gg...", "....kk....."],
        ["...........", "...oooo....", "..opplpo...", ".oplldlpo..", ".opldlppo..", ".odpppddo..", "..odddoo...", "...oooo....", ".gg..k.....", "..ggk......", "....kgg....", "....k......", "....kk....."],
        ["...........", "...........", "...........", "...ooo.....", "..oplpo....", "..odpdo....", "...odo.....", "....ook....", ".....k.....", "...gk......", "..g.k......", "....k..oo..", "....kkopdo."],
        ["...........", "...........", "...........", "...........", "...........", "...........", "...........", "...........", "...........", "....k......", "....k......", "....k..oo..", ".oo.kkopdo."],
    ][state]
    return grid(rows, dict(o='3c1038', p='c060e8', l='e8a4ff', W='ffffff', d='7c34a8', k='4c7c58', g='6ca468'))


def stage(kind):
    """What lies about on the stage: glasses to see better, a programme, a mask, a candle from the rehearsal."""
    w, h = ((22, 13), (18, 13), (18, 13), (13, 18))[kind]; c = Canvas(w, h, w / 2, 1, yaw=26, pitch=16)
    if kind == 0:
        for z in (-3.4, 3.4): c.tube([(-5, 3.6, z), (0, 3.6, z), (6, 3.8, z)], [2.2, 2.6, 3.4], 'gold'); c.hull((8.4, 3.8, z), clock.disc(.9, 2.8, 12), 'glass')
        c.tube([(0, 4, -3), (0, 4, 3)], [1], 'rose')
    if kind == 1: c.poly([(-7, .6, -4), (0, 3, -4), (0, 3, 5), (-7, .6, 5)], 'paper', normal=(-.3, .9, .3)); c.poly([(0, 3, -4), (7, 6, -3), (7, 6, 6), (0, 3, 5)], 'paper', normal=(-.5, .8, .3)); c.tube([(2, 4.6, -1), (5, 5.8, -1)], [.6], 'rose'); c.tube([(2, 4.6, 2), (5, 5.8, 2)], [.6], 'rose')
    if kind == 2:
        c.blob((0, 5, 0), (5.4, 5.6, 2.4), 'paper', R=rot('z', -24) @ rot('x', -20))
        for x in (-1.6, 2): c.dot((x, 6.4 - .3 * x, 3), 2, 1, hexc('1c1030'))
        c.tube([(-1.8, 3, 3), (.6, 2, 3.2), (2.6, 3.4, 3)], [.7], 'rose')
    if kind == 3: c.hull((0, 1.4, 0), clock.drum(1.4, 4.6, 12), 'gold'); c.tube([(0, 2, 0), (0, 9.4, 0)], [2], 'paper'); c.tube([(0, 10, 0), (.4, 13, 0)], [1.5, .5], 'fire')
    c.cut(h - 1); return c.finish({'gold': (clock.R('4c2838', '8c5840', 'c89450', 'f4d48c'), .4), 'glass': (clock.R('1c2c58', '34608c', '64a0c0', 'b8ecf4'), .9), 'rose': (clock.R('401438', '7c2850', 'b84868', 'e48c94'), .1),
        'paper': (clock.R('5c5078', '9c90ac', 'd4c8d0', 'f8f0e8'), .1), 'fire': (clock.R('ffb050', 'ffe890', 'ffffff'), 'glow')}, front=1)[0]


EARLY = [
    "...............ll.", ".............ll...", "............l..ll.", "...........l.ll...", "...........ool....", "..oo......oGGoo...",
    ".oGGo....oGgRRo...", ".oGGGoo..oGgRwo...", "..oGGGGoooGgRRo...", "oooGGGGGGogggoo...", "oLogGGGGGGggo.....", "oLLogggggggoLo....",
    ".oLoddddddodoLo...", ".oLo.oLo.oLo.oo...", ".oLo.oLo.oLo......", ".oLLooLLooLLo.....", ".ooo.ooo.oooo....."]
TWITCH = ["............l.....", "............l..l..", "............l.l...", "...........l.l...."]


def early():
    """The very small Hopper that is always there before the hero. It moves its feelers and blinks."""
    pal = dict(o='241c2c', G='b4d450', g='7cac3c', d='4c7834', R='e83840', w='ffd8d0', L='e09838', l='b87028')
    shut = [r.replace('RR', 'gg').replace('Rw', 'oo') for r in EARLY]
    return [grid(g, pal) for g in (EARLY, EARLY, TWITCH + EARLY[4:], shut)]


def props():
    """All that stands upright on the ground, by name."""
    sets = {
        'white': [grid(g, PETALS['hero'] | GREEN) for g in FLOWER], 'violet': [grid(g, PETALS['foe'] | GREEN) for g in FLOWER],
        'match': [match(i) for i in range(4)],
        'cog': [cog(i) for i in range(4)], 'parts': [parts(i) for i in range(4)],
        'grass': [tuft(1, 20, 13, 14, 0), tuft(2, 24, 16, 18, 1), tuft(3, 18, 10, 11, 0), tuft(4, 26, 18, 18, 2)],
        'slag': [stones(1, 22, 13, ((-4, 12, 3.0, -16, 0), (2, 7, 3.4, 12, 0), (6, 4, 2.6, 24, 0))), stones(23, 26, 19, ((-5, 10, 3.4, -18, 0), (1, 19, 3.8, 6, 1), (7, 7, 3, 22, 1))),
                 stones(40, 22, 7, ((-6, 3, 3, -10, 0), (1, 6, 3.4, 8, 0), (6, 3, 2.6, 0, 1))), chain(4, 20, 20)],
        'tube': [tube(i) for i in range(4)], 'litter': [litter(i) for i in range(4)],
        'lamp': [lamp(i) for i in range(4)], 'roofs': [roofs(i) for i in range(4)],
        'floss': [floss(i) for i in range(4)], 'fair': [fairground(i) for i in range(4)],
        'rose': [thrown(i) for i in range(4)], 'stage': [stage(i) for i in range(4)],
        'candle': [soul(i) for i in range(4)],
        'graves': [hay(3, 22, 13, 15, 3), grave(5, 30, 22, (('round', -4, 19, 6.2, -9, 14), ('candle', 7, 4, 1.5, 0, 0), ('candle', 10.5, 2.4, 1.4, 0, 0))), hay(8, 18, 9, 11, 2),
                   grave(9, 30, 27, (('broken', 5, 15, 5.6, 12, -16), ('pillar', -6, 22, 3.8, -5, 20)))],
    } | jungle_props.sets() | shore.sets() | desk.sets() | depot_props.sets() | winter_props.sets() | bay.sets() | {'early': early()}
    ims = [i if getattr(i, 'F', 1) > 1 else doubled(i) for s in sets.values() for i in s]
    pos, H = pack([(i.shape[1], i.shape[0]) for i in ims], 256, FINE)
    sheet = np.zeros((H, 256, 4), np.uint8)
    for i, (x, y) in zip(ims, pos): sheet[y:y + i.shape[0], x:x + i.shape[1]] = i
    save(sheet, 'props')
    at = iter((x / FINE, y / FINE, i.shape[1] / FINE, i.shape[0] / FINE) for i, (x, y) in zip(ims, pos))
    return {k: [next(at) for _ in s] for k, s in sets.items()}


def parted(figures, size=80):
    """The Go source of all figures, {name: lines}, in several maps: a browser refuses a function of
    more than 7.6 MB, and the one that fills a map is written in one piece."""
    names = list(figures); parts = [names[i:i + size] for i in range(0, len(names), size)]
    go = ['// Code generated by art/build.py. DO NOT EDIT.', '', 'package main', '', 'import "maps"', '',
          '// atlas holds every frame of every figure. Offsets count sprite pixels from',
          '// the point between the feet; hilt, tip and off are where light gathers. The last number says',
          '// how fine the texture is.',
          'var atlas = joined(' + ', '.join(f'atlas{i}' for i in range(len(parts))) + ')', '',
          '// joined makes one map of all parts, see parted in art/build.py.',
          'func joined(parts ...map[string]map[string][]frame) map[string]map[string][]frame {',
          '\tall := map[string]map[string][]frame{}', '\tfor _, p := range parts {', '\t\tmaps.Copy(all, p)', '\t}', '\treturn all', '}', '']
    for i, part in enumerate(parts):
        go.append(f'var atlas{i} = map[string]map[string][]frame{{')
        for n in part: go += [f'\t"{n}": {{', figures[n].rstrip('\n'), '\t},']
        go += ['}', '']
    return go


def drawn():
    """The figures as atlas.go has them now."""
    lines = open(os.path.join(HERE, '..', 'atlas.go')).read().split('// props stand')[0]
    return dict(re.findall(r'^\t"(\w+)": \{\n(.*?)^\t\},$', lines, re.M | re.S))


def figures():
    """(name, frames, draw, ox, oy, h) of everything that moves."""
    figs = [(m.__name__, m.frames(), m.draw, m.OX, m.OY, m.H) for m in (hero, partner)]
    figs[1:1] = [(f'hero_{k}', hero.frames(), getattr(hero, f'draw_{k}'), hero.OX, hero.OY, hero.H) for k in ('dusk', 'daybreak', 'low', 'splinter', 'salt', 'brush', 'double', 'patch', 'sewn', 'spade', 'knit', 'holder', 'skies', 'picnic', 'tent', 'stamp', 'sail', 'fork', 'glove', 'cane', 'child')]
    figs[-1:-1] = [(f'partner_{k}', partner.frames(), getattr(partner, f'draw_{k}'), partner.OX, partner.OY, partner.H) for k in ('court', 'plain', 'vest', 'cave', 'hills', 'parcel', 'molted', 'robe', 'band', 'child')]
    for k in ('hopper', 'blue', 'locust'):
        w, h, ox, oy = hopper.KINDS[k]['size']; figs.append((k, hopper.frames(k), hopper.draw, ox, oy, h))
    for m in (wick, bellows, slagback, mother, windup, cuckoo, polisher, keeper, zombie, ghoul, phantom, lich, ape, spider, troll, mantis, scrapcat, doorman, patchwork, mainframe, magpie, gavel, bolster,
              pickpocket, sootowl, lamplighter, nightmayor,
              monkey, cardshark, ticketman, ringmaster, usher, prompter, understudy, diva, hush,
              sprig, bristle, sporecap, oldstag, pebbler, mudling, quarryking, snowhare, icefisher, frozensailor, lakequeen, sparkfly, deckhand, oldcaptain, puddle,
              tapemeasure, clip, paperstack, watercooler, surveyor, surveyor_short, beige, archivist, cabinet, inspector,
              dandelion, gnome, toast, sloth, rabbit, brick, penguin, weathercock,
              crate, label, rolling_ladder, stocktaker, emil,
              letterbox, sunshade, peppermill, beachball, sirshovel, lifeguard, nanaflake,
              dumpling, whisk, glimmer, tunerbat, echo, drip,
              crumbguard, sugarporter, kingant, custardpie, oldjoke, sleepwalker, number44, nightmail,
              nightboy, quarryprince, sandtower, tablecloth):
        w, h, ox, oy = m.SIZE; figs.append((m.__name__, m.frames(), m.draw, ox, oy, h))
    # those who change while one fights them: as they come, and then every other state under its number
    states = [(packer, '' if n == 4 else f'_{n}', packer.frames(), dict(wrap=n)) for n in range(4, -1, -1)]
    states += [(stopper, '', stopper.frames(), {}), (stopper, '_leak', stopper.frames(leak=2.), {})]
    states += [(claimant, '' if n == 5 else f'_{n - 1}', claimant.frames(n), dict(size=n, gone=tuple(range(5 - n)))) for n in range(5, 0, -1)]
    states += [(nosedealer, '' if n == 5 else f'_{n}', nosedealer.frames(n), {}) for n in range(5, -1, -1)]
    states += [(dumpling, '_empty', {a: [p | dict(empty=1.) for p in ps] for a, ps in dumpling.frames().items()}, {})]
    states += [(crumbguard, '_big', {a: [p | dict(big=1.) for p in ps] for a, ps in crumbguard.frames().items()}, {})]
    states += [(custardpie, '_big', {a: [p | dict(big=1.) for p in ps] for a, ps in custardpie.frames().items()}, {})]
    states += [(oldjoke, '_big', {a: [p | dict(big=1.) for p in ps] for a, ps in oldjoke.frames().items()}, {})]
    hugs = {a: ps for a, ps in doormat.frames().items() if a != 'hug'} | {'final': doormat.frames()['hug']}              # its big blow is a welcome
    states += [(doormat, '', hugs, {}), (doormat, '_big', {a: [p | dict(big=1.) for p in ps] for a, ps in hugs.items()}, {})]
    states += [(sleepwalker, '_big', {a: [p | dict(big=1.) for p in ps] for a, ps in sleepwalker.frames().items()}, {})]
    for m, own in ((paperplane, ''), (gluebug, 'hold'), (fragile, 'guard')):                                                # the champions of the post are larger
        fr = {'guard' if a == own else a: ps for a, ps in m.frames().items()} | ({'shield': m.frames()[own][:3]} if own else {})
        states += [(m, '', fr, {}), (m, '_big', {a: [p | dict(big=1.) for p in ps] for a, ps in fr.items()}, {})]
    for m in (kite, deckchair, napkin, hopperegg): states += [(m, '', m.frames(), {})]
    for m in (kite, napkin, hopperegg, drip, lamplighter): states += [(m, '_big', {a: [p | dict(big=1.) for p in ps] for a, ps in m.frames().items()}, {})]      # the champions of yesterday
    states += [(postsnail, '', postsnail.fight(), {})]
    for m in (clipper, turnip, yesbird, ringer, raisedhand, hattipper, foldingchair, pricetag): states += [(m, s, {a: [p | dict(big=b) for p in ps] for a, ps in m.frames().items()}, {}) for s, b in (('', 0.), ('_big', 1.))]
    states += [(m, '', {a: ps for a, ps in m.frames().items() if a not in ('urchin', 'two')}, {}) for m in (topiary, twins, speaker, thenod)]      # the rest is for the stills
    states += [(doorman_away, '', {a: ps for a, ps in doorman_away.frames().items() if a not in ('tip', 'offer')}, {})]      # the rest is for the stills
    for m in (tangle, emptyshell, drifter): states += [(m, s, {a: [p | dict(big=b) for p in ps] for a, ps in m.frames().items()}, {}) for s, b in (('', 0.), ('_big', 1.))]
    current = undertow.frames(); empty, tugs = current.pop('empty'), current.pop('pull')
    states += [(undertow, f'_{w}' if w else '', {a: [p | dict(wear=w) for p in ps] for a, ps in current.items()}, {}) for w in ('', 'helm', 'beard', 'plumes')]
    states += [(undertow, '_empty', {a: [p | dict(hem=0.) for p in ps] for a, ps in (current | {'idle': empty, 'pull': tugs}).items()}, {})]      # nothing is left in her hem
    ends = {a: ps for a, ps in thestring.frames().items() if a not in ('limp_a', 'limp_b', 'quick_alone', 'slow_alone', 'loose')}      # with both ends, and with one of them
    states += [(thestring, '', ends, {}), (thestring, '_quick', {a: [p | dict(limpB=1.) for p in ps] for a, ps in ends.items()}, {}), (thestring, '_slow', {a: [p | dict(limpA=1.) for p in ps] for a, ps in ends.items()}, {})]
    states += [(m, '', {a: ps for a, ps in m.frames().items() if a not in ('lit', 'bang', 'cloud', 'tell')}, {}) for m in (squib, straightman, oldlaugh)]  # the rest is for the stills
    states += [(oven, f'_{n}' if n else '', oven.frames(n / 4), {}) for n in range(5)]
    states += [(raincoat, '', raincoat.frames(), {}), (raincoat, '_town', raincoat.frames(town=1), {}), (paintpot, '', paintpot.frames(), {}), (paintpot, '_full', paintpot.frames(full=1.), {})]
    states += [(lightpainter, f'_{n}' if n else '', lightpainter.frames(wet=n / 4), {}) for n in range(5)]                          # how wet he still is
    states += [(flagbearer, f'_{n}' if n < 4 else '', flagbearer.frames(flag=n / 4), {}) for n in range(4, -1, -1)]                 # how far the flag is up
    states += [(oldblue, f'_{n}' if n else '', oldblue.frames(size=z), {}) for n, z in enumerate((1., .8, .62))]
    states += acts.states()
    for m, state, frames, kw in states:
        w, h, ox, oy = m.SIZE; figs.append((m.__name__ + state, frames, partial(m.draw, **kw), ox, oy, h))
    figs.append(('somebody', somebody.frames(), somebody.framed, somebody.FOX, somebody.FOY, somebody.FH))
    figs.append(('summerbox', summerbox.frames(), summerbox.framed, summerbox.OX, summerbox.OY, summerbox.H + 40))
    for name, who in (('neighbour', 'one'), ('neighbour_tall', 'other')): figs.append((name, dict(idle=[dict(nod=b) for b in (0, 1.5, 3, 1.5)], cast=[dict(does='arm')]), partial(nextdoor.figure, who), nextdoor.OX, nextdoor.OY, nextdoor.H))
    figs += [(f'{m.__name__}_{k}', m.frames(), getattr(m, f'draw_{k}'), m.OX, m.OY, m.H) for m, clothes in ((hero, 'HERO'), (partner, 'PARTNER')) for k in acts.all_of(clothes)] + acts.all_of('FIGURES')
    return list({f[0]: f for f in figs}.values())                            # two acts may bring the same one


if __name__ == '__main__':
    only = sys.argv[1:]; old = drawn() if only else {}
    all_figures = {}
    with ProcessPoolExecutor(4) as ex:
        for name, fr, fn, ox, oy, h in figures():
            if only and name not in only and name not in old: continue                                        # of an act that nobody has built yet
            if only and name not in only:
                all_figures[name] = old[name]; continue
            an = figure(name, acts.taught(name, fr), fn, ox, oy, h, ex)
            lines = []
            for a, fs in an.items():
                lines.append(f'\t\t"{a}": {{')
                lines += ['\t\t\t{' + ', '.join(f'{v:g}' for v in f) + '},' for f in fs]
                lines.append('\t\t},')
            all_figures[name] = '\n'.join(lines)
    go = parted(all_figures) + ['// props stand upright on the ground: flowers in four states, tufts in four kinds.', 'var props = map[string][4]frame{']
    with raster.fine(FINE): things = props()
    for k, ps in things.items():
        go += [f'\t"{k}": {{'] + ['\t\t{X: %g, Y: %g, W: %g, H: %g, Fine: %d},' % (*p, FINE) for p in ps] + ['\t},']
    go += ['}', '']
    open(os.path.join(HERE, '..', 'atlas.go'), 'w').write('\n'.join(go))
