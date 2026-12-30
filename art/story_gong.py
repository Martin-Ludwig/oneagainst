"""The stills of the thirty-second act: somebody has stood in the corner since the first day, and everybody took him for furniture.

Blue moonlight in the ring room, warm lamplight in the kitchen. He belongs to the first and moves to the second."""
from story_alone import *
import minihopper, scene_gong as SR, thegong

story_evenfield.MATS |= {k: v for k, v in thegong.MATS.items() if k not in story_evenfield.MATS}
MOONY = np.array([.86, .88, 1.08], np.float32)


def gong(an='idle', i=0, **kw): return foe(thegong, an, i, **kw)
def ringroom(him=True): return f32(place('ringroom', rays=.35, show=NONE, **({} if him else {'far': 'ringroom_the_gong_far'})))


def chair(k=1., face=0, mat='planks'):
    """A kitchen chair. face 0: from the front, 1: from behind."""
    def paint(c):
        z = -1 if not face else 1; c.hull((0, 27, 0), slab(16, 2.2, 14, 1.2), mat); [c.tube([(x, 26, y), (x * 1.08, 1, y * 1.08)], [2.2], 'planks2') for x in (-13, 13) for y in (-11, 11)]; [c.tube([(x, 27, 12 * z), (x, 64, 15 * z)], [2.2], 'planks2') for x in (-13, 13)]; [c.hull((0, y, 14 * z), slab(14, 3.2, 1.4, .8), mat) for y in (46, 59)]
    return made(56, 84, paint, 16, 12, 10, k)


def cap_and_hopper(k=2.):
    """The little hopper holds the cap for him. It is as large as he is."""
    def paint(c): minihopper.sits(c, lambda x, y, z=0.: np.array([x, y, z], float), 1.5, 'leaf', 'planks'); thegong.cap_(c, np.array([13., 17, 5]), rot('z', 6), .82)
    return made(70, 56, paint, 14, 10, 8, k)


def gong_counting_heads():
    """There is one bowl too many, or one name too few. He has counted four times."""
    s = f32(kitchen(None, .26)); big(s, riva('rest', 1), 76, 342, 4); big(s, tau('rest', 1, nod=4), 196, 344, 4); f32(s); table_edge(s, 272); big(s, emil_('stand', 1), 330, 282, 3, True); f32(s)
    for i, x in enumerate((236, 288, 392, 446, 500, 554, 608)): bowl(s, x, 284, .82, ('34a49c', 'c04c58', '4c78ac', 'd89c3c', '7c9c5c', 'a878a8', 'c4bccc')[i])
    [steam(s, x, 262, 1, 3) for x in (500,)]; return done(f32(s))


def gong_moonlit_mats():
    """Behind a door that nobody opens any more there is moonlight on rolled up mats. On the left somebody stands and says nothing."""
    s = ringroom(); yy, xx = grid(); X, Y = xx // 2 * 2 + 1, yy // 2 * 2 + 1; big(s, riva('rest', 1), 330, 330, 3, tint=MOONY); big(s, tau('rest', 1, nod=-4), 440, 332, 3, True, tint=MOONY); f32(s)
    for x0, x1, hinge in ((-1, 58, 58), (582, 641, 582)): m = (X > x0) & (X < x1); s.a[m] = hx('2c2034'); s.a[(X > x0 + (0 if x0 < 0 else 8)) & (X < x1 - (8 if x0 < 0 else 0))] = hx('5c4048')
    m = Y < 16; s.a[m] = hx('5c4048'); s.a[(Y > 12) & (Y < 18)] = hx('2c2034'); return done(f32(s))


def gong_never_here():
    """He trains here every night in secret, and he swears that he does not."""
    s = ringroom(); big(s, riva('rest', 1), 84, 340, 3, tint=MOONY); big(s, tau('rest', 1), 190, 342, 3, tint=MOONY); big(s, hop('idle', 0), 442, 342, 3, True, tint=MOONY); f32(s); big(s, prop(SR.mats, 1), 576, 340, 2, tint=MOONY); return done(f32(s))


def gong_hand_on_the_frame():
    """She lays her own hand on his frame. He heard every note that she ever hummed."""
    s = ringroom(False); s.a = blurred(s.a, 3) * .72; f32(s); s.glow(250, 170, 360, 320, 'ffd890', .24); f32(s); big(s, gong('bare', 1, arms=0.), 226, 452, 5); f32(s); palm(s, 486, 200, 1.25); return done(f32(s))


def round_one(s, x, y, w=170):
    yy, xx = grid(); X, Y = xx // 2 * 2 + 1, yy // 2 * 2 + 1; el = lambda dy, a, b: np.hypot((X - x) / a, (Y - y - dy) / b) < 1; m = (np.abs(X - x) < 14) & (Y > y) & (Y < 340); s.a[m] = hx('6c4438'); s.a[el(6, w + 3, 26)] = hx('3c2430'); s.a[el(5, w, 23)] = hx('8c5c44'); s.a[el(0, w, 23)] = hx('d8a470'); s.a[el(-3, w - 14, 17)] = hx('e8bc88'); return f32(s)


def gong_first_chair():
    """He has a chair now, and he is almost too wide for it. The cap is held for him."""
    s = f32(kitchen(None, .30)); big(s, riva('sit', 0), 104, 330, 3); big(s, tau('sit', 0, nod=-4), 214, 334, 3); f32(s); big(s, gong('sits', 1), 470, 334, 2); f32(s); round_one(s, 306, 292, 118); [bowl(s, x, y, .8, c) for x, y, c in ((242, 288, 'c04c58'), (300, 296, 'd89c3c'), (364, 288, '34a49c'))]; big(s, cap_and_hopper(1.), 594, 340, 2); return done(f32(s))


def gong_logbook():
    s, pen = page(('One gong, since', 'the first day.', '', 'He has a', 'chair now.'), size=10.6, seed=12, gap=34); pen(ring_(200, 146, 34)); pen(ring_(200, 146, 26), 'a87848'); pen([(150, 230), (150, 100), (250, 100), (250, 230)]); pen([(142, 100), (258, 100)]); pen([(190, 100), (190, 113)]); pen([(210, 100), (210, 113)])
    [pen([(x, 138), (x, 144)]) for x in (189, 211)]; pen([(188, 156), (194, 161), (206, 161), (212, 156)]); pen([(138, 206), (262, 206)], 'a87848'); pen([(142, 206), (142, 246)], 'a87848'); pen([(258, 206), (258, 246)], 'a87848'); pen([(266, 206), (272, 140)], 'a87848'); pen([(222, 98), (222, 90), (232, 84), (246, 88), (250, 98)]); return end_page(s)


def gong_empty_kitchen():
    """Everybody is asleep, and he counts the chairs. One of them has always stood there like this."""
    s = f32(kitchen(None, .06)); s.a = s.a * np.array((.44, .48, .78), np.float32); f32(s); s.glow(470, 190, 200, 260, 'b8d0ff', .16); f32(s); N_ = np.array([.62, .66, .96], np.float32); big(s, gong('bare', 0, hand=.35), 150, 340, 2, tint=N_); f32(s); round_one(s, 440, 268, 126); m = (np.abs(grid()[1] - 440) < 134) & (grid()[0] > 240) & (grid()[0] < 341); s.a[m] = s.a[m] * np.array((.50, .54, .82), np.float32); f32(s)
    [big(s, chair(1., 1), x, y, 2, tint=N_) for x, y in ((330, 344), (404, 352), (546, 344))]; f32(s); s.glow(478, 300, 60, 90, 'd8e4ff', .30); f32(s); big(s, chair(1., 1, 'mustard'), 476, 330, 2, tint=np.array([.9, .92, 1.1], np.float32)); return done(f32(s))


def hop(an, i=0):
    import hopper; im = hopper.draw(hopper.frames('hopper')[an][i])[0]; w, h, ox, oy = hopper.KINDS['hopper']['size']; return im, ox, im.shape[0] - oy


SCENES = {n: i for n, i in zip(('gong_counting_heads', 'gong_moonlit_mats', 'gong_never_here', 'gong_hand_on_the_frame', 'gong_first_chair', 'gong_logbook', 'gong_empty_kitchen'), ('einer-zu-viel', 'matten-im-mondlicht', 'nie-hier-gewesen', 'hand-am-rahmen', 'der-erste-stuhl', 'logbuch', 'die-leere-kueche'))}
NAMES = {n: n for n in SCENES}
