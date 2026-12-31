"""The stills of Tau and Riva among themselves, painted by art/story.py: how they greet each other, and the evenings on board.

Most of them play in the kitchen of the ship. How far the pot stands from whom tells how things are between the two."""
import numpy as np
import hero, partner, scene_roof
import story_dusk, story_low
from clock import drum
from galley import HOB, WINDOW, kitchen, pipes, wall
from raster import Canvas, hexc, rot, slab
from scene import ramp
from stage import *
from story import NIGHT, big, dark, place, riva
from story_dusk import done, soften, stand
from story_low import beam, child, grid

CLOTH = {k: ([hexc(c) for c in cs], .1) for k, cs in dict(wool=('3c2c5c', '6c4c84', '9c74a8', 'ccA4c8'.lower(), 'f0d4e4'), check=('0f4650', '1c7478', '3cb0a4', '9cecd0'), thread=('18747c', '34b0a8', '90ecd4', 'd8fff4'), straw=('4c2c24', '845434', 'c08c4c', 'e8c078', 'fce8b0'), crust=('6c3420', 'a85c2c', 'e09c4c', 'f8cc80'), tin=('4c5470', '8890a8', 'c4ccd8', 'ffffff'), fruit=('7c1c2c', 'c0343c', 'f06850', 'ffa880'), leaf=('24482c', '447c3c', '7cb050', 'b8dc78'), batter=('8c5024', 'd08c38', 'f8cc70', 'ffecb0')).items()}
MATS = story_low.MATS | story_dusk.MATS | CLOTH
HF, PF = hero.frames(), partner.frames()


def tau(pose, i=-1, draw=hero.draw, **more): p = hero.stills()['sit'] if pose == 'sit' else HF[pose][i]; return draw(p | dict(sheathed=True, bare=True) | more)[0], hero.OX, hero.H - hero.OY


def her(pose, i=-1, **more): return partner.draw((partner.stills()[pose] if pose in partner.stills() else PF[pose][i]) | more)[0], partner.OX, partner.H - partner.OY


def seat(s, who, x, flip, y=388): _, _, _, _, img, ox, oy = scene_roof.chair((0, 1.05)); big(s, (img, ox, oy), x + (6 if flip else -6), y, 4, flip); big(s, who, x, y, 4, flip)


def bowl_(c, x, z=2, full=True, crack=False):
    """The one with the crack is his."""
    c.blob((x, 26, z), (5.6, 3.2, 5.2), 'enamel'); c.hull((x, 28.2, z), drum(1.2, 5, 14), 'enamel', new=False)
    if full: c.hull((x, 29.6, z), drum(.3, 4.2, 14), 'copper')
    if crack: c.tube([(x + 1.8, 29.4, z + 5.4), (x + .4, 27.4, z + 6), (x + 2, 26, z + 6), (x + 1, 24.6, z + 5.4)], [.5], 'dark')


def pot(c, x, y=22):
    c.hull((x, y + 5, 0), drum(5, 7.4, 16), 'tin'); c.hull((x, y + 10.6, 0), drum(.9, 8, 16), 'tin'); c.hull((x, y + 11.6, 0), drum(.3, 6.6, 16), 'copper')
    for k in (-1, 1): c.tube([(x + 7.4 * k, y + 7, 0), (x + 10.4 * k, y + 8, 0), (x + 7.4 * k, y + 4.6, 0)], [1.1], 'dark')


def board(s, things=lambda c: None, half=34, x=322, y=392):
    """The table with whatever stands on it. The salt has always been on the left."""
    c = Canvas(2 * half + 12, 60, half + 6, 4, yaw=0, pitch=8); c.hull((0, 21, 0), slab(half, 1.8, 10), 'plank')
    for k in (-1, 1): c.hull(((half - 6) * k, 9, 0), slab(2, 10, 7), 'bark')
    c.hull((3 - half, 24.6, -4), drum(2, 1.7, 12), 'enamel'); c.hull((3 - half, 27, -4), drum(.7, 1.3, 12), 'tin'); things(c); big(s, done(c, MATS), x, y, 4)


def steam(s, *at):
    for x, y in at:
        for j in range(9): u = y + j * 7; q = x + int(5 * np.sin(j * 1.1 + x)) // 4 * 4; s.a[u // 4 * 4:u // 4 * 4 + 8, q:q + 4] = s.a[u // 4 * 4:u // 4 * 4 + 8, q:q + 4] * .5 + .45


def cover(s, x, y, wide, tall, mats=('wool', 'rose'), k=4):
    """A blanket over whoever sits there. Its stripes lie across, or it would be a dress."""
    c = Canvas(wide + 24, tall + 20, wide // 2 + 12, 6, yaw=0, pitch=10); n = max(round(tall / 2.6), 4)
    for j in range(n):
        v = j / (n - 1); half = wide / 2 * (1 - .30 * v ** 2.2)
        c.tube([(half * u, 1.6 + tall * v * (1 - .30 * abs(u) ** 2.6) + .7 * np.sin(u * 7 + 1) * (1 - v), 6 * np.sqrt(max(1 - u * u, 0)) - 3 * v) for u in np.linspace(-1, 1, 19)], [2.4], mats[1] if j % 4 == 2 else mats[0], new=j % 4 in (0, 2, 3))
    c.tube([(wide / 2 * u, 6.4 + .6 * np.sin(u * 9), 10) for u in np.linspace(-.98, .98, 25)], [.9], 'thread')          # her stitches, all of them in one colour
    big(s, done(c, MATS), x, y, k)


def bridge():
    """The front room of the ship by night: a wall of plates, a door that sticks, and somewhere in the wall a small hole."""
    s = Stage(); yy, xx = np.mgrid[0:480, 0:640].astype(float) // 4 * 4; wall(s, xx, yy); pipes(s); s.a *= np.array([.80, .80, .96], np.float32)
    s.a[40:372, 452:612] = hx('1c1a34'); s.a[48:372, 460:604] = hx('6c6488'); s.a[48:56, 460:604] = hx('a09cb4'); s.a[48:372, 460:466] = hx('8c86a4'); s.a[210:216, 466:604] = hx('4c4668')
    for y in (72, 350): s.a[y:y + 8, 474:482] = hx('c8a0b8'); s.a[y:y + 8, 584:592] = hx('c8a0b8')
    m = np.hypot(xx - 532, yy - 128) < 40; s.a[m] = hx('2c2844'); m = np.hypot(xx - 532, yy - 128) < 32; s.a[m] = hx('54b8f4') * .5; s.a[236:252, 474:506] = hx('d09840'); s.a[236:240, 474:506] = hx('f8d470')
    s.a = s.a.astype(np.float32); s.glow(80, 60, 420, 360, 'ffb060', .3); return s


# ---------------------------------------------------------------- the pictures

def fist():
    """He holds out his fist, and nobody is there. Beside the door is a hole in the wall that is a little too round."""
    s = bridge(); s.a[196:206, 408:418] = hx('08060f'); s.a[206:208, 408:418] = hx('8c86a4'); s.glow(413, 201, 18, 18, 'ffd890', .5)
    big(s, tau('fist'), 236, 392, 4); dark(s, 352, 396, .12); return s


def nudge():
    """Two fists meet, and she knew where to hold hers."""
    s = place('meadow', sky=(1, .97, .92), rays=.8); s = soften(s, 3); big(s, her('fist'), 206, 392, 4); big(s, tau('fist'), 398, 392, 4, True)
    s.glow(322, 284, 170, 170, 'ffc070', .8); s.glow(322, 284, 60, 60, 'fff4d0', .9)
    for a in np.arange(8) * np.pi / 4:
        for q in range(26, 58, 4): x, y = int(322 + np.cos(a) * q) // 4 * 4, int(284 + np.sin(a) * q) // 4 * 4; s.a[y:y + 4, x:x + 4] = hx('fff0b8')
    dark(s, 352, 396, .12); return s


def whom():
    """He asks, and she takes her time with the answer."""
    s = soften(place('fair', rays=.5), 2); s.a *= np.array([.70, .64, .84], np.float32); s.glow(210, 190, 420, 360, 'ff90e0', .2); s.glow(520, 120, 300, 300, 'ffd070', .2)
    big(s, tau('rest', 1, hero.draw_dusk), 218, 392, 4); big(s, her('away'), 446, 392, 4, True); dark(s, 352, 396, .12); return s


def room():
    """The room next door. On the sill stand two bowls, one of them has never been used."""
    s = Stage(); yy, xx = grid(); s.a[:] = ramp(np.interp(np.hypot((xx - 330) / 1.4, yy - 170), [0, 380], [1, 0]), [(0, '241838'), (.5, '4c3868'), (1, '7c5c90')])
    for x in range(0, 640, 46): s.a[:, x:x + 2] *= .8
    s.a[44:236, 216:440] = hx('2c1c34'); s.a[52:228, 224:432] = hx('9c6c54'); view = soften(place('dusk', rays=.8), 1.5).a; s.a[60:220, 232:424] = view[96:256, 232:424]; s.a[60:220, 326:332] = hx('74484c'); s.a[136:142, 232:424] = hx('74484c')
    for a, b, k in ((196, 238, 1), (418, 460, -1)):                                     # curtains, already then
        for x in range(a, b, 6): s.a[40:232 + (x % 12), x:x + 6] = hx('b0586c') * (.8 + .25 * (x // 6 % 2))
    s.a[36:44, 180:476] = hx('d09840'); s.a[228:244, 200:456] = hx('c89868'); s.a[244:250, 200:456] = hx('4c3044'); s.a = s.a.astype(np.float32)
    r = np.random.default_rng(3); papers = ('fcf0d4', 'f8dcc8', 'e0e4f4', 'f4e8a8', 'ecd8f0')
    for y in range(20, 330, 30):
        for x in [*range(6, 170, 26), *range(490, 630, 26)]:
            X, Y = x + int(r.integers(-3, 4)), y + int(r.integers(-3, 4))
            if x > 480 and y < 70: continue                                               # the button to skip is there
            s.a[Y + 2:Y + 24, X + 2:X + 20] *= .6; s.a[Y:Y + 22, X:X + 18] = hx(papers[int(r.integers(5))]) * r.uniform(.8, 1)
            for q in (6, 12): s.a[Y + q:Y + q + 2, X + 2:X + 2 + int(r.integers(6, 14))] = hx('6c5878')
        for x, full in ((276, True), (380, False)): c = Canvas(24, 20, 12, 2, yaw=0, pitch=14); c.blob((0, 5, 0), (7, 4.4, 6.4), 'enamel'); c.hull((0, 8.4, 0), drum(1.2, 6.4, 14), 'enamel', new=False); c.hull((0, 9.8, 0), drum(.3, 5.4, 14), 'copper' if full else 'dark'); big(s, done(c, MATS), x, 236, 3)
    steam(s, (276, 140)); s.glow(328, 140, 320, 280, 'ffb080', .25); big(s, tau('rest', 1, hero.draw_daybreak), 130, 392, 4); big(s, her('rest', 1, tool=False), 520, 392, 4, True); dark(s, 340, 394, .12); return s


def quarrel():
    """Each of them sits at one end of the table and looks into a bowl, and the pot stands on the stove, where neither has to ask for it."""
    s = kitchen(story_low.sky().a, .1); c = Canvas(40, 24, 20, 4, yaw=0, pitch=8); pot(c, 0, 0); big(s, done(c, MATS), HOB[0] - 4, HOB[1] + 4, 4); s.a *= np.array([.74, .78, .96], np.float32)
    def things(c): bowl_(c, -40, crack=True); bowl_(c, 40)
    seat(s, tau('sit', draw=hero.draw_splinter, nod=16), 100, False); seat(s, her('sit', nod=14), 544, True); board(s, things, 48); s.a[:392] *= np.array([.86, .88, 1.], np.float32); dark(s, 344, 392, .1); return s


def promise():
    """The pot stands exactly in the middle."""
    s = kitchen(story_low.sky().a, .4)
    def things(c): bowl_(c, -21, crack=True); bowl_(c, 21); pot(c, 0)
    seat(s, tau('sit', draw=hero.draw_salt), 104, False); seat(s, her('sit'), 540, True); board(s, things); steam(s, (322, 178), (238, 214), (406, 214)); s.glow(322, 210, 420, 260, 'ffc080', .2); dark(s, 344, 392, .1); return s


def lists():
    """The wall of the galley from close by: what he has said yes to, and what she has repaired without being asked."""
    s = Stage(); yy, xx = grid(); wall(s, xx, yy); s.a *= np.array([.80, .76, .86], np.float32); s.a = s.a.astype(np.float32); s.glow(320, 160, 620, 420, 'ffc080', .32); s.a = s.a.astype(np.float32)
    for x0, paper, pin, title, rows in ((72, 'fcf0d4', 'd04c4c', 'Tau said yes', ('forty blankets', 'a choir, on Sunday', 'carrying a ladder', 'carrying it back')), (340, 'd8e8ec', '34a49c', 'Riva fixed', ('the tap', 'the stairs', 'one left sock', 'the tap again'))):
        x1 = x0 + 228; s.a[52:304, x0 + 8:x1 + 8] *= .5; s.a[44:296, x0:x1] = hx(paper); s.a[288:296, x0:x1] = hx(paper) * .8; s.a[44:296, x1 - 4:x1] = hx(paper) * .88
        s.a[36:52, x0 + 106:x0 + 122] = hx(pin); s.a[36:40, x0 + 106:x0 + 114] = np.minimum(hx(pin) * 1.5, 1)
        s.text(title, x0 + 114, 64, '4c2c54', 3, None, True); s.a[98:102, x0 + 20:x1 - 20] = hx('a08898')
        for i, row in enumerate(rows): s.text(row, x0 + 114, 116 + 42 * i, '6c4c74', 2, None, True)
    dark(s, 344, 392, .1); return s


def homely():
    """Somebody has cooked. On the hook hang two ladles."""
    s = kitchen(place('meadow', **NIGHT).a, .42, hers=False)
    def things(c): bowl_(c, -13, crack=True); pot(c, 14)
    seat(s, tau('sit'), 104, False); board(s, things); steam(s, (378, 178), (270, 214)); s.glow(322, 220, 420, 260, 'ffc080', .2); dark(s, 344, 392, .1); return s


def blanket():
    """He fell asleep at the table. The blanket has a hem of turquoise thread."""
    s = kitchen(place('meadow', **NIGHT).a, .2, hers=False); s.a *= np.array([.82, .80, .94], np.float32); p = hero.stills()['sit'] | dict(eyes='shut', nod=20, lean=8, handR=(13, 22, 10), handL=(13, 22, -8), sheathed=True, bare=True)
    seat(s, (hero.draw(p)[0], hero.OX, hero.H - hero.OY), 176, False); board(s, lambda c: bowl_(c, 6, full=False, crack=True)); cover(s, 164, 380, 34, 38); s.glow(170, 200, 300, 260, 'ffc080', .2); dark(s, 344, 392, .1); return s


def doze():
    """Both of them sleep where they sat, under half a blanket each."""
    s = kitchen(lamp=.2); s.a *= np.array([.82, .80, .94], np.float32); p = hero.stills()['sit'] | dict(eyes='shut', nod=14, lean=2, sheathed=True, bare=True)
    seat(s, her('sit', eyes='shut', nod=-10, lean=-8), 262, False); seat(s, (hero.draw(p)[0], hero.OX, hero.H - hero.OY), 366, True); cover(s, 314, 390, 62, 36); s.glow(314, 200, 420, 300, 'ffc080', .22); dark(s, 344, 392, .1); return s


def together():
    """An evening like many others: two bowls, one pot, and enough of everything."""
    s = kitchen(place('meadow', **NIGHT).a, .42)
    def things(c): bowl_(c, -21, crack=True); bowl_(c, 21); pot(c, 0)
    seat(s, tau('sit'), 104, False); seat(s, her('sit'), 540, True); board(s, things); steam(s, (322, 178)); s.glow(322, 210, 420, 260, 'ffc080', .2); dark(s, 344, 392, .1); return s


def court():
    """The Green World again, and she wears what one wears in court."""
    s = kitchen(place('meadow', **NIGHT).a, .42); p = partner.stills()['sit']
    def things(c): bowl_(c, -21, crack=True); bowl_(c, 21); pot(c, 0)
    seat(s, tau('sit', draw=hero.draw_salt), 104, False); seat(s, (partner.draw_court(p)[0], partner.OX, partner.H - partner.OY), 540, True); board(s, things); steam(s, (322, 178)); s.glow(322, 210, 420, 260, 'ffc080', .2); dark(s, 344, 392, .1); return s


def curtains():
    """Long Dusk outside, where it never gets dark. That is what the curtains are for."""
    s = kitchen(lamp=.4)
    def things(c): bowl_(c, -21, crack=True); bowl_(c, 21); pot(c, 0)
    seat(s, tau('sit', draw=hero.draw_dusk), 104, False); seat(s, her('sit'), 540, True); board(s, things); steam(s, (322, 178)); s.glow(322, 210, 420, 260, 'ffc080', .2); dark(s, 344, 392, .1); return s


def pancakes():
    """A tower of pancakes from the harbour, and somebody was faster."""
    s = kitchen(lamp=.4)
    def things(c):
        c.hull((0, 24, 0), drum(.9, 13, 20), 'enamel')
        for i in range(6): c.hull((1.2 * np.sin(i * 2.1), 26 + 2.6 * i, 0), drum(1.3, 9.6 - .3 * i, 20), 'batter', new=True)
        c.hull((1, 41.6, 0), slab(2.2, 1, 2), 'pillow')
    seat(s, tau('sit', draw=hero.draw_dusk), 104, False); seat(s, her('sit'), 540, True); board(s, things); yy, xx = np.mgrid[0:480, 0:640] // 4 * 4; m = np.hypot(xx - 288, yy - 232) < 13; s.a[m] = kitchen(lamp=.4).a[m]
    steam(s, (330, 146)); s.glow(322, 210, 420, 260, 'ffc080', .2); dark(s, 344, 392, .1); return s


def supper():
    """Low Tide outside, and over her knees a blanket that has seen many fish."""
    s = kitchen(story_low.sky().a, .4)
    def things(c): bowl_(c, -21, crack=True); bowl_(c, 21); pot(c, 0)
    seat(s, tau('sit', draw=hero.draw_low), 104, False); seat(s, her('sit'), 540, True); board(s, things); cover(s, 520, 392, 30, 22, ('check', 'pillow')); steam(s, (322, 178)); s.glow(322, 210, 420, 260, 'ffc080', .2); dark(s, 344, 392, .1); return s


def beam_():
    """The lighthouse looks in through the window."""
    s = kitchen(story_low.sky().a, .1); s.a *= np.array([.72, .72, .92], np.float32); p = hero.stills()['sit'] | dict(eyes='shut', nod=14, lean=2, sheathed=True, bare=True)
    seat(s, tau('sit', draw=hero.draw_low), 206, False); seat(s, her('sit'), 442, True); cover(s, 216, 390, 34, 24, ('check', 'pillow')); cover(s, 430, 390, 34, 24, ('check', 'pillow')); beam(s, *WINDOW, np.pi / 2, .5, .55); s.glow(*WINDOW, 200, 200, 'fff4c0', .6); dark(s, 344, 392, .1); return s


def swimmer():
    """The best swimmer of her school knows how it goes."""
    s = soften(place('quarry', rays=.7, show=lambda x, k: k < .5), 2); s.glow(320, 200, 520, 320, 'ffe0b0', .25); big(s, child('up'), 236, 396, 4); big(s, tau('fist', draw=hero.draw_salt), 420, 392, 4, True); s.glow(330, 180, 90, 90, 'fff4d0', .5); dark(s, 352, 396, .12); return s


def basket(hers=False):
    """In the morning a basket stands on the table."""
    s = kitchen(place('meadow', sky=(1, .93, .84), land=(1, .95, .88)).a, .2, hers); s.a = np.minimum(s.a * np.array([1.22, 1.12, .98], np.float32), 1); s.glow(*WINDOW, 420, 380, 'ffe8b0', .5)
    def things(c):
        for i in range(5): c.hull((0, 24.4 + 2.7 * i, 0), drum(1.5, 13 + .7 * i, 22), 'straw', new=True)
        for x, y, z, r, m in ((-8, 38, 2, 5.4, 'crust'), (-1, 40, -3, 5.6, 'crust'), (7, 38, 3, 4.6, 'fruit'), (11, 39, -3, 4.2, 'fruit'), (2, 38, 7, 4, 'leaf')): c.blob((x, y, z), (r * 1.2, r, r), m)
        c.hull((-13, 40, -4), drum(4.6, 3.4, 14), 'tin'); c.tube([(15.4 * np.cos(a), 36 + 17 * np.sin(a), 0) for a in np.linspace(0, np.pi, 21)], [1.3], 'straw')
    board(s, things); dark(s, 344, 392, .1); return s


def basket_two(): return basket(True)                                                    # once there are curtains


ALL = ('fist', 'nudge', 'whom', 'room', 'quarrel', 'promise', 'lists', 'homely', 'blanket', 'doze', 'together', 'curtains', 'court', 'pancakes', 'supper', 'beam', 'swimmer', 'basket', 'basket_two')
