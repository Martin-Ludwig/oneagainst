"""Covers of the acts after the first: python3 art/artwork/covers.py <folder> [dusk|low|case] [-w width] [-s samples]

Spoilers: the owner of the game wants to play these acts first, so nothing of this is shown or described to them.
"""
import sys
import numpy as np
from PIL import Image
import cv2
from act1 import poster, put_ship, stand                                    # first, it opens the way to art/
from model import V, rot
import hero
import rig
import partner
from people import RIVA, TAU, figure, riva, riva_dress, tau_dress
from sets import Scene, hx

GUN_UP = dict(lean=-2, pelvis=(0, 19.8, 0), footR=(-5, 0, 6), footL=(4, 0, -5), handR=(-2.5, 20.5, 12.5), elbowR=(-1, .1, 1.2), dirR=(1, -.2, -.6), handL=(6, 34, -13), hold='gun', aim=66, twist=6, nod=2, mouth='grin', wind=.4)
FIST_UP = dict(lean=-1, pelvis=(0, 19.6, 0), footR=(-4, 0, 5.5), footL=(5, 0, -5), handR=(10, 36, 12), elbowR=(.2, -1, .8), dirR=(0, 1, 0), handL=(-1, 20, -12.5), elbowL=(-1, .1, -1.2), dirL=(1, -.2, .6), worn=True, nod=3, mouth='smile', wind=.4, flare=.45, tail_up=.35)


def tau_in(coat, **kw): return figure(rig.pose(**kw), hero.BUILD, TAU | {k: v for k, v in coat.items() if k in ('coat', 'shirt', 'dawn', 'glass', 'lining', 'patch', 'stripe', 'salt', 'paint')}, tau_dress)


def riva_in(coat, **kw): return figure(rig.pose(**kw), partner.BUILD, RIVA | {k: v for k, v in coat.items() if k in ('suit', 'pants', 'tie')}, riva_dress)


class Ground:
    """The painted ground of a cover. Places are parts of the width and the height."""

    def __init__(s, W, H): s.W, s.H, s.k = W, H, W / 2560; s.a = np.zeros((H, W, 3), np.float32); s.g = np.random.default_rng(5)
    def xy(s, x, y): return V(x * s.W, y * s.H)
    def col(s, h): return [float(q) for q in hx(h)]
    def poly(s, pts, h): cv2.fillPoly(s.a, [np.round(np.array(pts) * 8).astype(np.int32)], s.col(h), cv2.LINE_AA, 3)
    def spot(s, x, y, r, h): cv2.circle(s.a, tuple(int(q * 8) for q in s.xy(x, y)), int(r * s.k * 8), s.col(h), -1, cv2.LINE_AA, 3)
    def ring(s, x, y, r, h, w=8): cv2.circle(s.a, tuple(int(q) for q in s.xy(x, y)), int(r * s.k), s.col(h), max(int(w * s.k), 1), cv2.LINE_AA)
    def line(s, pts, h, w): cv2.polylines(s.a, [np.round(np.array(pts)).astype(np.int32)], False, s.col(h), max(int(w * s.k), 1), cv2.LINE_AA)

    def fan(s, fields, at=(.5, .56)):
        """Fields that open from the middle, one for every boss: (from degree, to degree, colour, colour)."""
        C = s.xy(*at); far = lambda d: C + 2 * s.W * V(np.cos(np.radians(d)), -np.sin(np.radians(d)))
        for d0, d1, c0, c1 in fields:
            n = max(int(abs(d1 - d0) / 7), 2); e = np.linspace(d0, d1, n + 1)
            for j in range(n): s.poly([C, far(e[j]), far(e[j + 1])], c0 if j % 2 else c1)

    def shape(s, x, y, size, pts, h, turn=0.):
        """A small shape around a place, pts in units of size."""
        T = rot('z', turn)[:2, :2]; s.poly([s.xy(x, y) + T @ V(*p) * size * s.k for p in pts], h)


def dusk(W, H, spp):
    """Long Dusk: the four who keep the evening from ending, each before the colours of the own place."""
    import diva, hush, nightmayor, ringmaster
    p = Ground(W, H); p.fan(((200, 128, '4c3c8c', '3c2c74'), (128, 52, '8c5cb0', '744898'), (52, -20, 'c04c7c', 'a03868'), (270, 200, '2c8c94', '1c707c'), (-20, -90, 'e88848', 'd07038')))
    p.spot(.5, .23, 400, 'f8c878'); p.spot(.5, .23, 330, 'fff0c0')                                      # the lamp that was never put out
    for x, h, w in ((.02, .30, .07), (.10, .22, .06), (.165, .34, .05), (.225, .20, .06)):                    # roofs with chimneys and lit windows
        top = .52 - h * .6; p.poly([p.xy(x - w * .55, .54), p.xy(x - w * .55, top), p.xy(x, top - .06), p.xy(x + w * .55, top), p.xy(x + w * .55, .54)], '241c54'); p.poly([p.xy(x + w * .2, top - .02), p.xy(x + w * .2, top - .09), p.xy(x + w * .36, top - .09), p.xy(x + w * .36, top)], '241c54')
        for q in (-.24, .16): p.poly([p.xy(x + w * q, top + .03), p.xy(x + w * (q + .2), top + .03), p.xy(x + w * (q + .2), top + .075), p.xy(x + w * q, top + .075)], 'f8c060')
    for x, y, r, c in ((.055, .66, 80, 'f8a0c8'), (.03, .80, 60, 'a0f0e8'), (.12, .74, 46, 'fcd878'), (.10, .90, 70, 'f8a0c8'), (.20, .93, 50, 'a0f0e8')): p.spot(x, y, r, '14505c'); p.spot(x, y, r * .82, c); p.shape(x, y, r * .8, ((-.5, .3), (.3, -.6), (.5, -.45), (-.3, .5)), 'ffffff')                       # mirrors of the fair
    for i, x in enumerate(np.linspace(.80, 1.0, 8)): c = ('7c1c44', '9c2c54')[i % 2]; p.poly([p.xy(x, 0), p.xy(x + .03, 0), p.xy(x + .03 + .008 * np.sin(i), .50), p.xy(x + .015, .535), p.xy(x - .002, .50)], c)                                              # the curtain
    for x in np.linspace(.80, 1.0, 9): p.spot(x, .012, 30, 'f0c060')
    for x, y, d in ((.695, .10, -12), (.745, .22, 10), (.70, .35, -4)): p.shape(x, y, 40, [(-1, .9)] + [(np.cos(a) * .5 - 1.4, np.sin(a) * .4 + .95) for a in np.linspace(0, 6.3, 14)] + [(-1, .9), (-1, -1.2), (.5, -1.5), (.5, .5), (.35, .5), (.35, -1.0), (-.85, -.75), (-.85, .9)], 'ffd8e8', d)                   # notes nobody hears
    for x, y, r in ((.80, .64, 70), (.965, .62, 86), (.93, .84, 64), (.78, .90, 80), (.70, .95, 50)):          # sounds in jars
        p.shape(x, y, r, ((-.7, -.8), (.7, -.8), (.8, -.5), (.8, 1), (-.8, 1), (-.8, -.5)), 'fff0d0'); p.shape(x, y, r, ((-.6, -.4), (.6, -.4), (.66, .86), (-.66, .86)), 'f0a868'); p.shape(x, y, r, ((-.75, -1.1), (.75, -1.1), (.75, -.8), (-.75, -.8)), '7c3c50'); p.spot(x, y + .012, r * .3, 'fff8e0')
    sc = Scene(); I = lambda m, i=1: m.frames()['idle'][i]
    stand(sc, nightmayor, I(nightmayor), (-172, 128, -40), False, 30, 1.12); stand(sc, ringmaster, I(ringmaster), (-176, -14, 60), False, 30, 1.18); stand(sc, diva, I(diva), (170, 112, -40), True, 30, 1.0); stand(sc, hush, I(hush), (172, -14, 60), True, 30, 1.26)
    put_ship(sc, (0, 62, -40), -24, .92, T=rot('z', 7), have=('engine', 'hearth', 'bunks', 'core', 'hatch', 'scanner'))
    tau_in(hero.DUSK, **GUN_UP, long=7).put(sc, (-36, -14, 130), -58, 1.42); riva(**FIST_UP).put(sc, (30, -14, 126), -116, 1.42); return poster(p.a, sc, spp)


def low(W, H, spp):
    """Low Tide: a coast without its sea, and the one who has it."""
    import lakequeen, oldcaptain, oldstag, puddle, quarryking, tide
    p = Ground(W, H); p.fan(((200, 136, '9c94a4', '847c90'), (136, 44, '5c74b4', '485c9c'), (44, -20, '58a0d0', '4488bc'), (270, 200, '3c8c58', '2c7448'), (-20, -90, 'e8a878', 'd89060')))
    p.spot(.5, .20, 380, 'ffd0a0'); p.spot(.5, .20, 310, 'fff4d8')
    for x, y, w, h in ((.03, .30, .10, .10), (.12, .36, .09, .13), (.055, .43, .13, .09), (.17, .46, .08, .08), (.02, .16, .06, .08), (.20, .30, .05, .07)):           # cut blocks
        c = p.xy(x, y); a, b = w * W / 2, h * H / 2; p.poly([c + V(-a, -b), c + V(a, -b), c + V(a, b), c + V(-a, b)], '645c74'); p.poly([c + V(-a, -b), c + V(a, -b), c + V(a - 14 * p.k, -b + 14 * p.k), c + V(-a + 14 * p.k, -b + 14 * p.k)], 'c0b8c4')
    for i in range(15): x, y = p.g.uniform(-.01, .24), p.g.uniform(.58, 1.); L = p.g.uniform(70, 130); d = p.g.uniform(0, 360); p.shape(x, y, L, [(t * 2 - 1, .42 * np.sin(np.pi * t)) for t in np.linspace(0, 1, 12)] + [(1 - t * 2, -.42 * np.sin(np.pi * t)) for t in np.linspace(0, 1, 12)], ('58b064', '1c5438', '90c858')[i % 3], d)
    for x, y, r in ((.32, .07, 70), (.36, .045, 90), (.40, .075, 66), (.62, .06, 80), (.66, .085, 60), (.585, .085, 60)): p.spot(x, y, r, 'f4f8ff')
    for x, y in ((.345, .20), (.655, .22)): p.shape(x, y, 90, ((-.1, -1), (.5, -1), (.15, -.2), (.55, -.2), (-.35, 1.1), (-.05, .1), (-.45, .1)), 'fff090')                  # lightning
    for x, h, w in ((.80, .34, .10), (.90, .44, .13), (.99, .36, .10)): p.poly([p.xy(x - w * .6, .54), p.xy(x, .54 - h), p.xy(x + w * .6, .54)], 'a8d8f0'); p.poly([p.xy(x - w * .2, .54 - h * .66), p.xy(x, .54 - h), p.xy(x + w * .2, .54 - h * .66), p.xy(x + w * .08, .54 - h * .72), p.xy(x, .54 - h * .62), p.xy(x - w * .08, .54 - h * .72)], 'ffffff')
    for i in range(16): x, y, r = p.g.uniform(.72, 1), p.g.uniform(.6, .98), p.g.uniform(18, 74); p.spot(x, y, r, ('ffd8e8', 'c8f0f8')[i % 2]); p.ring(x, y, r, 'ffffff', 7); p.spot(x - .3 * r / 2560, y - .35 * r / 1440, r * .2, 'ffffff')           # soap bubbles
    for j, (y, c) in enumerate(((.93, '38a0a8'), (.965, '1c7c90'))): p.poly([p.xy(0, 1.02)] + [p.xy(x, y + .012 * abs(np.sin(x * 40 + j))) for x in np.linspace(0, 1, 160)] + [p.xy(1, 1.02)], c)
    sc = Scene(); boss = lambda m, at, left, k: stand(sc, tide, None, at, left, 30, k, call=lambda: m.draw(m.frames()['idle'][1]))          # they all paint on the canvas of tide
    boss(quarryking, (-178, 132, -40), False, 1.12); boss(oldstag, (-174, -14, 60), False, 1.06); boss(lakequeen, (182, 128, -40), True, .98); boss(puddle, (166, -14, 60), True, 1.2)
    boss(oldcaptain, (6, 142, -140), False, 1.0)
    put_ship(sc, (0, 56, -40), -24, .92, T=rot('z', 7)); tau_in(hero.LOW, **GUN_UP, low='salt').put(sc, (-36, -14, 130), -58, 1.42); riva(**FIST_UP).put(sc, (30, -14, 126), -116, 1.42); return poster(p.a, sc, spp)


def case(W, H, spp):
    """Case 400: the four who want everything in order, and what they put into order."""
    import archivist, beige, inspector, surveyor, tide
    p = Ground(W, H); p.fan(((200, 128, '9cc85c', '84b44c'), (128, 52, 'c8505c', 'b03c4c'), (52, -20, 'c8b498', 'b8a488'), (270, 200, '8c6448', '785038'), (-20, -90, '3c4870', '303a60')))
    p.spot(.5, .21, 390, 'f4e0b0'); p.spot(.5, .21, 320, 'fffaf0')
    x0, y0, x1, y1 = (.03, .10, .245, .50); p.poly([p.xy(x0, y0), p.xy(x1, y0), p.xy(x1, y1), p.xy(x0, y1)], 'e4ecf0')            # a square of the meadow is gone, graph paper shows
    for i, x in enumerate(np.arange(x0, x1, .0125)): p.line([p.xy(x, y0), p.xy(x, y1)], '5c8cc0' if i % 4 == 0 else 'a8c8e0', 5 if i % 4 == 0 else 3)
    for i, y in enumerate(np.arange(y0, y1, .0222)): p.line([p.xy(x0, y), p.xy(x1, y)], '5c8cc0' if i % 4 == 0 else 'a8c8e0', 5 if i % 4 == 0 else 3)
    for x, y in ((.015, .07), (.02, .54), (.262, .09), (.268, .40), (.12, .56)):                               # flowers around it
        for a in np.arange(5) * 1.257: p.spot(x + .011 * np.cos(a), y + .0195 * np.sin(a), 20, 'fff8ec')
        p.spot(x, y, 17, 'f8c048')
    for i, x in enumerate((.765, .82, .875, .93, .985)):                                                         # a street that has lost its colours
        h = (.36, .43, .33, .41, .37)[i]; c = ('a89880', '988870')[i % 2]; p.poly([p.xy(x - .029, .55), p.xy(x - .029, .55 - h), p.xy(x, .55 - h - .06), p.xy(x + .029, .55 - h), p.xy(x + .029, .55)], c)
        for q in range(3): p.poly([p.xy(x - .012, .55 - h + .04 + q * .10), p.xy(x + .012, .55 - h + .04 + q * .10), p.xy(x + .012, .55 - h + .09 + q * .10), p.xy(x - .012, .55 - h + .09 + q * .10)], 'dcd0b8')
    for i, c in enumerate(('e04c44', 'f09038', 'f8d048', '58b060', '4898d8', '7c5cb8')): x = .705 + .0085 * i; L = .16 + .05 * (i * 5 % 4); p.line([p.xy(x, .0), p.xy(x, L)], c, 22); p.spot(x, L, 14, c)       # the last paint runs down
    for j in range(5):                                                                                       # cabinets without an end
        for i in range(6):
            x, y = .005 + .047 * i, .585 + .088 * j; p.poly([p.xy(x, y), p.xy(x + .044, y), p.xy(x + .044, y + .082), p.xy(x, y + .082)], ('b08860', 'a07850')[(i + j) % 2]); p.poly([p.xy(x + .012, y + .018), p.xy(x + .032, y + .018), p.xy(x + .032, y + .040), p.xy(x + .012, y + .040)], 'fff4dc'); p.spot(x + .022, y + .058, 9, 'f0c860')
    for x, y, d in ((.74, .66, -14), (.955, .60, 12), (.965, .86, -8), (.76, .90, 16), (.70, .80, 4)):       # stamped forms
        p.shape(x, y, 100, ((-.7, -1), (.7, -1), (.7, 1), (-.7, 1)), 'fff8e8', d); T = rot('z', d)[:2, :2]
        for v in (-.7, -.45, -.2): p.line([p.xy(x, y) + T @ V(q, v) * 100 * p.k for q in (-.5, .5)], '9cb4d0', 8)
        q = p.xy(x, y) + T @ V(.1, .4) * 100 * p.k; p.ring(q[0] / W, q[1] / H, 40, 'd8343c', 11); p.line([q + T @ V(-26, 0) * p.k, q + T @ V(26, 0) * p.k], 'd8343c', 11)
    sc = Scene(); boss = lambda m, at, left, k: stand(sc, tide, None, at, left, 30, k, call=lambda: m.draw(m.frames()['idle'][1]))
    boss(surveyor, (-172, 122, -40), False, .92); boss(archivist, (-172, -14, 60), False, 1.32); boss(beige, (172, 128, -40), True, 1.1); boss(inspector, (166, -14, 60), True, 1.24)
    put_ship(sc, (0, 62, -40), -24, .92, T=rot('z', 7)); tau_in(hero.COURT | {'paint': (hero.COURT['paint'][0][:4], .2, -.12)}, **GUN_UP | dict(hold='both', handR=(-7, 25, 17), elbowR=(-1, -.6, .6), blade=(0, 118, 0)), low='court').put(sc, (-36, -14, 130), -58, 1.42); riva_in(partner.COURT, **FIST_UP, court=True).put(sc, (30, -14, 126), -116, 1.42); return poster(p.a, sc, spp)


PICTURES = dict(dusk=dusk, low=low, case=case)


def main():
    a = sys.argv[1:]; opt = lambda f, d: int(a.pop(a.index(f) + 1)) if f in a else d
    W, spp = opt('-w', 2560), opt('-s', 25); a = [q for q in a if q[0] != '-']; out, names = a[0], a[1:] or list(PICTURES)
    for n in names: img = PICTURES[n](W, W * 9 // 16, spp); Image.fromarray((np.clip(img, 0, 1) * 255).round().astype(np.uint8)).save(f'{out}/{n}.png'); print(n, flush=True)


if __name__ == '__main__': main()
