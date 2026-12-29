"""The pictures of the act "inside". acts.py says what may stand here."""
import os, sys
import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'concept'))         # the small things need the stage

MOVES = [('dressed', 1)]                                                                        # all four buttons while the Doll has dressed them


def FOES():
    import waterbottle, teacosy, coathanger, costume212, umbrellastand
    return [waterbottle, teacosy, coathanger, costume212, umbrellastand]


def BOSSES():
    import armchair, tailorsdoll, sausage, auntwinter
    held = sausage.frames(); held['shield'] = held['guard'] * 2                                # his guard is his shield too
    return [armchair, tailorsdoll, (sausage, '', held, {}), auntwinter]


def stool(p):
    import armchair
    img = armchair.stool()[0]
    return img, np.zeros_like(img), dict(hilt=(0, 0), tip=(0, 0), off=(0, 0))


def FIGURES():
    """The blankets on the two and on a foe, and the footrest of the Armchair on which they sit."""
    import bedding
    return [('bedding', bedding.frames(), bedding.draw, bedding.SIZE[2], bedding.SIZE[3], bedding.SIZE[1]), ('stool', dict(idle=[{}]), stool, 65, 8, 50)]


def STILLS():
    import story_inside
    return [story_inside]


def TOWNS():
    """The kitchen, the only place in the house that is still theirs."""
    def kitchen_door():
        import story_inside as S                                                                 # village needs town.py, so only when it is painted
        s = S.f32(S.kitchen(None, .34)); S.big(s, S.foe(S.emil, 'stand', 0), 500, 342, 3); return S.done(S.f32(s))
    return dict(kitchen_door=kitchen_door)


def MAPS():
    import map_inside
    return dict(inside=map_inside)


def OVER():
    """The front door has a gap."""
    import map_inside
    return dict(inside=lambda open_way: map_inside.paint(open_way, True))


def LATER():
    """While the village is locked, Highbough lies under a cap of snow with a door in it."""
    import map as green, map_peak

    def asleep(open_way):
        s = green.Map(); s.a[:] = green.paint(open_way); x, y = green.PLACES['highbough']; s.put(map_peak.snowed_in(), x, y + 8); return s.a
    return dict(green_1=('green', asleep))


def PARTS():
    """The empty hook, the tag of a costume and the loose thread, as in concept/quiet.py."""
    import story_evenfield, story_inside as S
    from clock import drum
    from raster import slab

    def made(paint): return story_evenfield.made(60, 48, paint, -10, 14, 8)[0]

    def hook(c): c.hull((0, 30, 0), slab(10, 6, 2, 1.4), 'gold'); c.tube([(0, 28, 3), (0, 14, 4), (3, 7, 5), (10, 6, 5), (13, 12, 5)], [2.6], 'gold'); c.blob((13, 13, 5), 3, 'gold')

    def tag(c):
        c.hull((2, 18, 0), slab(18, 11, 1.4, 1), 'creamw'); [c.tube([(-10, y, 2), (16, y, 2)], [.8], 'tar') for y in (14, 20)]; c.tube([(-15, 24, 2), (-20, 32, 2), (-12, 36, 2)], [1], 'mustard')

    def thread(c): c.tube([(-20 + 40 * t, 14 + 8 * np.sin(t * 9) * (1 - t * .4), 6 * np.cos(t * 9)) for t in np.linspace(0, 1, 60)], [1.2], 'dachs'); c.hull((-23, 10, 0), slab(5, 9, 3, 1), 'uphol')
    return dict(empty_hook=made(hook), costume_tag=made(tag), loose_thread=made(thread))


def ICONS():
    import skillicons_inside
    return [skillicons_inside]


def LIDS():
    from tin import R
    return {
        'carpet': ('3c2430 6c4448 a07060 d0a07c ecc8a0 fff0d4', R('5c4478 8064a0 a88cc0 ccb4dc e8d8f0 ffffff')),
        'costumes': ('2c2044 4c3868 785c90 a88cb8 d0b8d8 f8ecfc', R('7c5820 b08838 dcb850 f4dc84 fcf0b8 ffffff')),
        'porch': ('1c2c44 34506c 58809c 8cb0c4 c0d8e0 f4fcff', R('6c4028 a06c48 cc9c6c ecc89c fce8c8 ffffff')),
    }


def STICKERS():
    from tin import rounded

    def one_nose(u, v):
        """Three blankets, one above the other, and out of them looks a nose."""
        v = -v; b = lambda y, w: rounded(u, v, 0, y, w, 3.2, 1.4) > 0; ch = lambda y: b(y, 9.4) & ((np.floor(u / 3) + np.floor(v / 3)) % 2 == 0)
        return 'f8dcb0', [(np.hypot(u, v - 6) < 6.4, 'c88c64'), (rounded(u, v, 0, 10.4, 6.6, 2.4, 2) > 0, '3c3050'), (np.hypot(u - 2.6, v - 7.4) < .9, '241c30'), (np.hypot(u + 2.6, v - 7.4) < .9, '241c30'), (b(1.6, 8), 'a888bc'), (b(-3.4, 9), 'e0b048'), (b(-8.4, 10), '4c988c'), (np.hypot(u, v - 5) < 1.5, 'a86c4c')]

    def number_399(u, v):
        """A hanger, and below it a label with a number."""
        v = -v; seg = lambda x0, y0, x1, y1, r: np.hypot(u - x0 - np.clip(((u - x0) * (x1 - x0) + (v - y0) * (y1 - y0)) / ((x1 - x0) ** 2 + (y1 - y0) ** 2), 0, 1) * (x1 - x0), v - y0 - np.clip(((u - x0) * (x1 - x0) + (v - y0) * (y1 - y0)) / ((x1 - x0) ** 2 + (y1 - y0) ** 2), 0, 1) * (y1 - y0)) < r
        hook = (np.abs(np.hypot(u, v - 9.4) - 2.6) < .8) & ~((u < 0) & (v < 9.4)) | seg(0, 4.4, 0, 6.8, .8); wood = seg(0, 4.4, -10, -.6, 1.3) | seg(0, 4.4, 10, -.6, 1.3) | seg(-10, -.6, 10, -.6, 1); L = [(hook, '7c84a0'), (wood, 'a8703c'), (rounded(u, v, 0, -7, 7.4, 4, 1) > 0, 'fff4d8')]
        for x, d in ((-4.4, 3), (0, 9), (4.4, 9)): L += [(seg(x - 1.1, y, x + 1.1, y, .5), '4c3060') for y in (-4.6, -7, -9.4)] + [(seg(x + 1.2, -4.6, x + 1.2, -9.4, .5), '4c3060')] + ([(seg(x - 1.2, -4.6, x - 1.2, -7, .5), '4c3060')] if d == 9 else [])
        return 'c8a8cc', L

    def both_ends(u, v):
        """A dog so long that he needs two stickers. This one has the front."""
        v = -v; el = lambda x, y, a, b: np.hypot((u - x) / a, (v - y) / b) < 1
        return 'b4d0e4', [(rounded(u, v, 5, -4, 12, 4, 3.4) > 0, 'd8a874'), ((np.abs(u - 5) < 1.6) & (np.abs(v + 4) < 4), 'e8c050'), ((np.abs(u - 10) < 1.4) & (np.abs(v + 4) < 4), '4c988c'), (el(-4, 2, 5, 4.6), 'd8a874'), (el(-9, .4, 4.6, 2.4), 'd8a874'), (el(-13, 1.2, 1.4, 1.3), '241c30'), (el(-1, .4, 2, 4.6), '8c5434'), (el(-6, 3.4, .8, 1.1), '241c30'), (rounded(u, v, -4, -8.6, 3.4, 1.4, 1) > 0, 'a86c44')]

    return dict(carpet=one_nose, costumes=number_399, porch=both_ends)


def GEMS():
    from gear import ramp
    return {'charoite': ramp('2c1850', '583090', '8c5cc4', 'c49cec', 'f4e4ff'), "cat's eye": ramp('5c3c0c', '9c6c18', 'd8a430', 'f8dc78', 'ffffe0'), 'snow quartz': ramp('8c94b0', 'b8c0d8', 'dce0ec', 'f4f6fc', 'ffffff')}


SHINE = {'charoite': .22, "cat's eye": .5, 'snow quartz': .12}


def PLANETS():
    """The ball in its quilt, with the house on top."""
    return dict(inside=indoor, inside_1=lambda: indoor(True))


def indoor(over=False):
    """A ball that somebody has wrapped in a quilt, and on top of it a house. over: afterwards its door has a gap."""
    import map_inside as indoors, map_peak as peak
    from chart import Ball, rgb
    s = Ball(34, 191); s.free = True; u, v = np.arctan2(s.x, np.sqrt(np.clip(1 - s.x ** 2 - s.y ** 2, .01, 1))) * 3.4 + 40.5, np.arcsin(np.clip(s.y, -1, 1)) * 3.4 + 40.5; c = (np.floor(u).astype(int) + 2 * np.floor(v).astype(int)) % 4; a, b = np.abs(u % 1 - .5), np.abs(v % 1 - .5)
    for i, pal in enumerate((('8c6cb0', 'a484c4', 'bca0d4'), ('e0b050', 'f0c868', 'f8dc90'), ('48988c', '64b0a0', '88c8b4'), ('d49870', 'e4b08c', 'f0c8a8'))): s.paint(s.on & (c == i), pal)
    e = s.on & (np.maximum(a, b) > .43); s.a[e, :3] = rgb('fcf4dc') / 255; e = s.on & (np.abs(np.maximum(a, b) - .30) < .035) & (np.floor((u + v) * 9) % 2 == 0); s.a[e, :3] = np.clip(s.a[e, :3] * 1.25, 0, 1)
    snow = s.on & (s.y > .56 + .07 * np.sin(s.x * 9)); s.paint(snow, ('b8c8ec', 'd8e4f8', 'f8fcff')); s.light(.7); s.put(indoors, lambda: indoors.cottage(over), .0, .92, .66)
    for i, (x, y) in enumerate(((-.58, .80), (.60, .78), (.80, .60))): s.put(peak, lambda i=i: peak.fir(i, .8), x, y, .56)
    s.put(indoors, indoors.dog, .02, -.10, .8); return s.finish('ffe8c8')
