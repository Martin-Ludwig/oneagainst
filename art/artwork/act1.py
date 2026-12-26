"""The pictures of the first act: python3 art/artwork/act1.py <folder> [name ...] [-w width] [-s samples]"""
import sys
import numpy as np
from PIL import Image
import cv2
from model import FLIP, Model, V, record, rot, unit
import craft
from people import cast, riva, tau
from clock import disc
from raster import slab
from sets import *
from trace import screen

STAND = dict(lean=0, pelvis=(0, 19.8, 0), footR=(-3, 0, 5), footL=(3, 0, -5))


def letters(c, s, at, color, shade):
    """The words on the hull, each letter cut from a plate."""
    import ship; x = 0; c.mats['letter'] = ([shade, color, color, color], .1, .15); q = 1.055; at = V(*at)
    for ch in s:
        if ch == ' ': x += 5; continue
        rows = ship.HULL[ch].split(); c.new()
        for j, row in enumerate(rows):
            i = 0
            while i < len(row):
                n = len(row[i:]) - len(row[i:].lstrip('#'))
                if n: c.hull(at + V((x + i + n / 2) * q, -(j + .5) * q, 0), slab(n / 2 * q, .53 * q, .7), 'letter', new=False)
                i += n or 1
        x += len(rows[0]) + 2


def put_ship(sc, at, yaw=0., k=1.3, have=craft.small.ORDER, words=True, T=None):
    m = craft.craft(have, letters if words else None); m.put(sc, at, yaw, k, T=T, tag='ship'); return m


def morning(W, H, spp):
    """Tau and Riva on a hill in the morning, their ship behind them."""
    sky = Sky(W, H, [(0, '3c78c0'), (.35, '74b4dc'), (.62, 'f0dcb8'), (.8, 'ffd890'), (1, 'ffe8b8')]).glow(.70, .33, .30, 'ffe8a0', .9).glow(.70, .33, .10, 'fff8e0', .9)
    for a in ((.14, .24, .46, .17, 11), (.93, .27, .34, .14, 5), (.50, .34, .28, .07, 8), (.30, .36, .2, .05, 3), (.80, .10, .22, .05, 21)): sky.cloud(*a[:4], 'fffaf0', 'fce0c8', 'b4b8dc', (.6, -.8), a[4])
    sky.range(.40, .030, '8cb0c0', 3, .2, 'f4e0b8').range(.43, .03, '6c9c94', 5, .1, 'e0d8a0', spiky=.004)
    sc = Scene(); hill = lambda x, z: 26 * np.exp(-((x / 170) ** 2 + ((z - 10) / 130) ** 2)) - 26 + 7 * np.sin(x / 90 + 1) * np.cos(z / 110) * np.clip(-z / 160, 0, 1) - np.clip(-z - 120, 0, 9e9) * .05
    ground(sc, hill, x=(-1500, 1500), z=(-2200, 200), power=1.5); near = lambda x, z: np.abs(x) < 190 - z * .85
    p = scatter(150000, (-900, 900), (-900, 135), 1, 1.8, near); blades(sc, hill, p, 6.5, 1.1, bend=(2.4, 0)); flowers(sc, hill, scatter(420, (-420, 420), (-420, 120), 3, 1.5, near), k=1.1)
    for i, (x, z, t) in enumerate(((-330, -330, 260), (-460, -520, 300), (430, -420, 280), (600, -640, 320), (-700, -800, 330), (180, -980, 260), (-160, -1050, 250))): tree(sc, (x, hill(V(x), V(z))[0] - 4, z), t, t * .78, i, leaves=9000, size=6 if t < 300 else 7)
    for i, (x, z) in enumerate(((-250, -190), (300, -240), (-560, -300), (520, -330))): bush(sc, (x, hill(V(x), V(z))[0], z), 34, i + 20)
    put_ship(sc, (200, 66, -600), -18, 1.3, T=rot('z', 5))
    tau(lean=-2, pelvis=(0, 19.8, 0), footR=(-5, 0, 6), footL=(4, 0, -5), handR=(-2.5, 20.5, 12.5), elbowR=(-1, .1, 1.2), dirR=(1, -.2, -.6), handL=(6, 33, -13), hold='gun', aim=68, twist=6, nod=3, mouth='grin', wind=.15).put(sc, (-50, hill(V(-50), V(30))[0], 30), -62)
    riva(lean=-1, pelvis=(0, 19.6, 0), footR=(-4, 0, 5.5), footL=(5, 0, -5), handR=(9, 33, 11), elbowR=(.2, -1, .8), dirR=(0, 1, 0), handL=(-1, 20, -12.5), elbowL=(-1, .1, -1.2), dirL=(1, -.2, .6), worn=True, nod=4, mouth='smile', wind=.4, flare=.25, tail_up=.25).put(sc, (6, hill(V(6), V(26))[0], 26), -112)
    eye, at, fov = (0, 24, 262), (14, 56, 0), 48; img, far, sh = shoot(sc, sky.a, eye, at, fov, spp, lens=.35, focus=234, sun=(.72, .62, -.12), sun_col=(1.35, 1.15, .8), sky=(.60, .74, 1.), ground=(.6, .62, .42), amb=.72, rim=(.75, .5, -.6), rim_col=(1.3, 1.05, .65), fog=.0011, fog_from=260, fog_col='f4e4c4', fog_max=.8)
    img = finish(img, far, sh, .5, (W * .70, W * .33, .5, 'ffe0a0')); return specks(img, 90, (0, .35, 1, 1), 'fff0b0', (1.5, 5), 3, .7)


def stand(sc, module, p, at, left=False, turn=34, k=1., call=None, mats=None, **kw):
    """A figure of the game with its face to the viewer."""
    m = cast(module, p, call); m.mats.update(mats or {}); m.put(sc, at, 180 + turn if left else -turn, k, T=FLIP if left else None, tag=module.__name__, **kw); return m


def night_trees(sc, height, spots, mats=('0c1c34', '14304c', '1f4c5c', '3c7468', '88b088')):
    for i, (x, z, t) in enumerate(spots): tree(sc, (x, height(V(x), V(z))[0] - 4, z), t, t * .8, i + 30, leaf=mats, bark=('100c1e', '221a34', '3c2e4c', '5c4a68', '90809c'), leaves=9000, size=6)


NIGHT = [('0c2034', '143848', '20584c', '3c8458', '98c878'), ('0a1c34', '10304a', '1c4c50', '34745c', '84b480')]


def case(W, H, spp):
    """Case 400: two champions in the ring of light, the ship above them."""
    import another
    sky = Sky(W, H, [(0, '0a0e30'), (.4, '182460'), (.75, '34408c'), (1, '5058a0')]).stars(520, .5).moon(.80, .115, .045)
    for q in ((.30, .20, .5, .06, 2), (.78, .27, .5, .07, 6), (.05, .33, .35, .07, 9)): sky.cloud(*q[:4], '8c98d8', '4c58a4', '28306c', (.4, -.9), q[4])
    sky.range(.40, .04, '1c2858', 3, .12, '34448c', spiky=.008)
    sc = Scene(); land = lambda x, z: 5 * np.sin(x / 150) * np.cos(z / 130) * np.clip((np.hypot(x, z) - 150) / 100, 0, 1)
    ground(sc, land, x=(-1100, 1100), z=(-1300, 330), mat=NIGHT[0]); keep = lambda x, z: np.abs(np.hypot(x, z) - 126) > 9
    blades(sc, land, scatter(90000, (-620, 620), (-620, 300), 1, 1.6, keep), 6., 1.1, mats=NIGHT); flowers(sc, land, scatter(160, (-300, 300), (-250, 230), 3, 1.4, keep), ('a8c8f0', 'c8a8f0', 'f0f0ff'))
    night_trees(sc, land, ((-330, -210, 260), (-470, -80, 300), (350, -230, 270), (480, -100, 290), (-210, -420, 260), (230, -440, 250), (-620, -330, 320), (640, -360, 320), (20, -560, 260)))
    ring(sc, (0, 2.5, 0), 128, height=land, w=2.4); [sc.light((128 * np.cos(q), 5, 128 * np.sin(q)), 'ffc868', .34, 4, 42) for q in np.arange(10) * .6283]
    put_ship(sc, (10, 150, -190), -12, 1.25, words=False, T=rot('z', 3)); sc.light((10, 128, -120), 'ffe0a0', 1.5, 10, 130)
    tau(footR=(-9, 0, 5), footL=(8, 0, -5), pelvis=(-1, 17.6, 0), lean=4, handR=(-9, 21, 13), blade=(0, -40, 0), handL=(16, 30, -6), aim=6, elbowR=(-1, .1, .4), eyes='fierce', wind=.2).put(sc, (-74, 0, 34), -14, 1.12)
    F = another.frames(); stand(sc, another, F['idle'][2], (80, 0, 14), True, 30, 1.25)
    eye, at, fov = (-24, 66, 350), (2, 74, 0), 54; img, far, sh = shoot(sc, sky.a, eye, at, fov, spp, lens=.3, focus=300, sun=(.55, .7, -.45), sun_col=(.42, .52, .95), sky=(.40, .50, 1.), ground=(.3, .3, .5), amb=.50, rim=(.6, .6, -.7), rim_col=(.55, .75, 1.3), fog=.0011, fog_from=330, fog_col='34408c', fog_max=.8)
    top = screen((10, 158, -150), eye, at, fov, W, H); foot = screen((0, 0, 0), eye, at, fov, W, H); img = beam(img, top, foot, W * .02, W * .25, 'ffd890', .34)
    return specks(finish(img, far, sh, .8, vig=.45), 70, (.1, .3, .9, .95), 'ffe49c', (1.5, 5), 4, .8)


def strokes(W, H, spp):
    """Thirteen strokes, and with every one the ship loses a part."""
    import another, ship
    sky = Sky(W, H, [(0, '080a2a'), (.45, '1c2060'), (.8, '4a3c84'), (1, '7c5490')]).stars(900, .55, 3).moon(.20, .15, .075)
    for q in ((.16, .36, .55, .08, 2), (.86, .40, .6, .10, 6), (.55, .43, .5, .05, 12)): sky.cloud(*q[:4], 'a08cd0', '58489c', '2c2864', (-.6, -.8), q[4])
    sky.range(.47, .04, '241f58', 8, .2, '54408c').range(.50, .03, '181a44', 3, .1, '34306c', spiky=.008)
    sc = Scene(); land = lambda x, z: 10 * np.sin(x / 210 + 1) * np.cos(z / 180) + 14 * np.exp(-((x + 112) / 130) ** 2 - ((z - 60) / 120) ** 2)
    ground(sc, land, x=(-2200, 2200), z=(-2600, 330), mat=NIGHT[0], power=1.4); blades(sc, land, scatter(90000, (-800, 800), (-900, 300), 1, 2., lambda x, z: np.abs(x) < 420 - z), 7, 1.2, mats=NIGHT)
    night_trees(sc, land, ((-560, -420, 230), (-420, -700, 230), (520, -520, 250), (700, -400, 280), (330, -900, 230), (-760, -300, 280), (60, -1100, 220)))
    put_ship(sc, (30, 285, -330), -20, 1.25, have=(), words=False, T=rot('z', -9)); sc.light((30, 300, -240), 'ffb860', 1.4, 10, 110)
    fall = (('hatch', (232, 60, 40), 1.0, 28), ('hearth', (-250, 150, -160), 1.0, -30), ('scanner', (120, 100, -120), 1.0, 60), ('bunks', (330, 190, -190), 1.1, 24), ('engine', (-120, 235, -240), 1.0, 40), ('core', (-20, 130, -60), 1.0, -18)); marks = []
    for n, at, k, turn in fall:
        m = craft.dressed(n); mid = V(0, 38, 0); T = rot('z', turn) @ rot('x', 14); m.put(sc, V(*at) - T @ mid * k, 0, k, T=T, tag='ship'); marks.append(at); sc.light(V(*at) + (0, 8, 30), 'ffc070', .5, 6, 40)
    ring(sc, (-112, 17, 66), 58, w=1., cut=13); sc.light((-112, 30, 66), 'ffc868', .8, 8, 50)
    y = 14; tau(**STAND | dict(nod=-26), handR=(-2, 19, 12), handL=(5, 20, -12), hold='none', wind=.3).put(sc, (-140, y, 84), 62, .9); F = another.frames(); stand(sc, another, F['wait'][0] | dict(nod=-20, unarmed=True), (-84, y, 72), False, -58, .98)
    eye, at, fov = (0, 46, 420), (20, 150, 0), 66; img, far, sh = shoot(sc, sky.a, eye, at, fov, spp, sun=(-.6, .7, -.25), sun_col=(.50, .56, 1.0), sky=(.42, .46, 1.), ground=(.4, .3, .5), amb=.52, rim=(-.6, .5, -.7), rim_col=(.7, .8, 1.35), fog=.0008, fog_from=400, fog_col='4a3c84', fog_max=.8)
    s = np.zeros_like(img); a = screen((30, 285, -300), eye, at, fov, W, H); near = np.zeros((H, W), np.float32); g = np.random.default_rng(2); ends = [screen(q, eye, at, fov, W, H) for q in marks] + [(W * x, H * y_, 900) for x, y_ in ((.05, .44), (.12, .10), (.44, .06), (.71, .07), (.97, .28), (.60, .60), (.30, .60))]
    for i, e in enumerate(ends):                                                             # each part draws a line of fire behind it
        big = i < 6
        for t in np.linspace(.10, 1, 240):
            b = a[:2] + (np.array(e[:2]) - a[:2]) * t; b[1] -= np.sin(np.pi * t) * H * .05; w = (22 if big else 7) * t ** 1.5 * W / 2560; cv2.circle(s, (int(b[0] * 8), int(b[1] * 8)), int(w * 8) + 4, [float(q) * t ** 2.2 * (.55 if big else 1.) for q in hx('ffb45c')], -1, cv2.LINE_AA, 3)
        if not big: cv2.circle(s, (int(e[0]), int(e[1])), max(int(7 * W / 2560), 1), (1., .95, .8), -1, cv2.LINE_AA)
    hide = np.clip((far - 420) / 60, 0, 1)[..., None]; s = cv2.GaussianBlur(s, (0, 0), 3 * W / 2560); img = img + (s + cv2.GaussianBlur(s, (0, 0), 26 * W / 2560) * 1.2) * hide * (1.1 - np.clip(img, 0, 1)); return finish(img, far, sh, .8, vig=.42)


def landing(W, H, spp):
    """The evening after: a ship in a meadow, and thirteen parts are missing."""
    sky = Sky(W, H, [(0, '4c5ca8'), (.35, 'a878b0'), (.6, 'f0946c'), (.8, 'ffc070'), (1, 'ffd890')]).glow(.13, .36, .30, 'ffd070', 1.).disc(.13, .345, .030, 'fff4c8')
    for q in ((.45, .20, .5, .08, 4), (.88, .26, .4, .12, 7), (.12, .22, .36, .05, 2), (.68, .08, .3, .04, 9)): sky.cloud(*q[:4], 'ffe0a8', 'f0907c', '7c5c9c', (-.8, .4), q[4])
    sky.range(.41, .03, 'b87890', 8, .2, 'ffb878').range(.435, .025, '7c5878', 3, .1, 'e08c6c', spiky=.005)
    sc = Scene(); trench = lambda x, z: np.exp(-((z + 95 + x * .05) / 62) ** 2) * np.clip((330 - x) / 60, 0, 1) * np.clip((x + 900) / 100, 0, 1)
    land = lambda x, z: 5 * np.sin(x / 130) * np.cos(z / 110) - 15 * trench(x, z) + 9 * np.exp(-((z + 6 + x * .05) / 16) ** 2) * (np.abs(x) < 290) * (.5 + .5 * np.sin(x / 19) * np.sin(x / 7.3)) * np.clip((290 - np.abs(x)) / 60, 0, 1)
    G = [('24344c', '3c5c44', '7c9440', 'd8c454', 'ffe890'), ('20304c', '34583c', '6c8c3c', 'c4b84c', 'f8dc80')]; earth = lambda x, z: (trench(x, z) < .30) & ~((np.abs(z + 6 + x * .05) < 17) & (np.abs(x) < 270))
    ground(sc, land, x=(-1300, 1300), z=(-1600, 230), mat=G[0], power=1.3, n=(420, 260)); X = lambda x, z: land(x, z) + .7
    ground(sc, lambda x, z: np.where(earth(x, z), land(x, z) - 3, land(x, z) + 1.2), x=(-900, 330), z=(-240, 26), mat=('2c1c30', '54323c', '8c5644', 'c88858', 'f4c07c'), n=(420, 120), grain=.6)
    blades(sc, land, scatter(130000, (-700, 700), (-700, 205), 1, 1.8, lambda x, z: earth(x, z) & (np.abs(x) < 330 - z)), 7, 1.1, mats=G); flowers(sc, land, scatter(260, (-300, 300), (-300, 190), 3, 1.3, earth), ('fff0d8', 'ffc05c', 'f08c98', 'd8a0e8'))
    for i, (x, z, t) in enumerate(((-420, -330, 280), (-640, -230, 330), (430, -330, 300), (620, -230, 330), (240, -480, 270), (-200, -560, 260))): tree(sc, (x, land(V(x), V(z))[0] - 4, z), t, t * .8, i + 3, leaf=('28284c', '40503c', '848444', 'e0ac4c', 'ffe08c'), size=6)
    g = np.random.default_rng(6)
    for i in range(34): x = g.uniform(-270, 270); rock(sc, (x, land(V(x), V(4))[0], -6 - x * .05 + g.normal(0, 9)), g.uniform(3, 9), i, ('2c1c30', '54323c', '8c5644', 'c88858', 'f4c07c'))
    put_ship(sc, (6, -20, -96), -12, 1.32, have=(), T=rot('z', -3.5)); sc.light((70, 44, -30), 'ffa050', 1.0, 6, 46)
    for i in range(13): q = 118 + i * 4.6; h = land(V(q), V(44))[0]; tube(sc, [(q, h + .5, 44), (q, h + 5, 44)], [.7], ('505878', '8c98b4', 'd8e0ec', 'ffffff'), ink=1); tube(sc, [(q, h + 5, 44), (q, h + 6.2, 44)], [1.5], ('505878', '8c98b4', 'd8e0ec', 'ffffff'), ink=1)
    tau(**STAND, handR=(1, 19, 12), handL=(6, 20, -11), hold='gun', aim=-66, wind=.35, nod=-10, tails=((36, 6, 3, 0., 4.4), (25, -8, -4, 1.9, 3.8))).put(sc, (92, land(V(92), V(66))[0], 66), 142, 1.05)
    eye, at, fov = (24, 40, 335), (24, 70, 0), 56; img, far, sh = shoot(sc, sky.a, eye, at, fov, spp, lens=.5, focus=240, sun=(-.80, .38, .42), sun_col=(1.45, .95, .55), sky=(.62, .58, 1.), ground=(.7, .5, .5), amb=.62, rim=(-.8, .4, -.5), rim_col=(1.4, .9, .5), fog=.0010, fog_from=330, fog_col='f8a878', fog_max=.8)
    return specks(finish(img, far, sh, .55, (W * .13, W * .345, .55, 'ffc070'), vig=.4), 110, (0, .4, 1, 1), 'ffe08c', (1.5, 5), 7, .7)


def door(W, H, spp):
    """A door without a house. The hoppers jump through it and come out braver every time."""
    import hopper, ship
    sky = Sky(W, H, [(0, '2c78cc'), (.4, '64b4e8'), (.75, 'b8e4f0'), (1, 'f0f8e0')]).glow(.82, .05, .4, 'fff4c0', .8)
    for q in ((.18, .20, .42, .15, 4), (.78, .24, .5, .17, 7), (.50, .09, .26, .05, 2)): sky.cloud(*q[:4], 'ffffff', 'dcecf8', '8cb0dc', (.6, -.8), q[4])
    sky.range(.43, .03, '78b0b8', 8, .2, 'c8e8d8').range(.455, .025, '4c9480', 3, .1, 'a0d4a0', spiky=.005)
    sc = Scene(); land = lambda x, z: 8 * np.sin(x / 120 + .5) * np.cos(z / 100) + 10 * np.exp(-(x / 90) ** 2 - (z / 70) ** 2); y = lambda x, z: land(V(x), V(z))[0]; ground(sc, land, x=(-1400, 1400), z=(-1800, 220), power=1.4)
    blades(sc, land, scatter(140000, (-800, 800), (-800, 200), 1, 1.9, lambda x, z: np.abs(x) < 300 - z), 7.5, 1.1); flowers(sc, land, scatter(620, (-420, 420), (-420, 190), 3, 1.4), k=1.15)
    for i, (x, z, t) in enumerate(((-430, -330, 280), (-640, -230, 330), (450, -380, 300), (640, -260, 330), (150, -620, 270), (-190, -660, 260))): tree(sc, (x, y(x, z) - 4, z), t, t * .8, i + 3, size=6)
    for i, (x, z) in enumerate(((-260, -120), (270, -160), (-330, 20))): bush(sc, (x, y(x, z), z), 30, i)
    m = craft.dressed('hatch'); m.put(sc, (-10, y(0, 0) - 2, 0), -16, 1.32, tag='ship')
    J = lambda pitch, **k: hopper.pose(pos=(4, 9, 0), pitch=pitch, armN=(24, 40, 9), armF=(26, 43, -6), clawN=50, clawF=60, jaw=2.5, wing=.7, footN=(-13, 4, 8), footF=(-9, 5, -8), midN=(16, 15, 8), midF=(20, 17, -7), body=0, **k)
    for kind, x, h, z, p in (('hopper', -88, 10, 60, J(-22)), ('blue', -58, 50, 10, J(-14)), ('hopper', -8, 44, 6, J(4)), ('blue', 33, 16, 74, J(24))): stand(sc, hopper, None, (x, y(x, z) + h, z), False, 26, .8, call=lambda: hopper.draw((kind, p)), mats=hopper.KINDS[kind]['mats'])
    stand(sc, hopper, None, (140, y(140, -20), -20), True, 34, 1.3, call=lambda: hopper.draw(hopper.frames('locust')['idle'][1]), mats=hopper.KINDS['locust']['mats'])
    tau(**STAND, handR=(6, 33, 13), handL=(3, 20, -12), hold='none', mouth='open', nod=4, wind=.2, dirR=(.2, 1, .2), curlR=.1, spreadR=.6).put(sc, (-136, y(-136, 30), 30), -30, 1.1)
    eye, at, fov = (0, 44, 345), (0, 66, 0), 56; img, far, sh = shoot(sc, sky.a, eye, at, fov, spp, lens=.4, focus=335, sun=(.6, .8, .34), sun_col=(1.4, 1.25, .95), sky=(.56, .74, 1.), ground=(.55, .66, .4), amb=.70, rim=(.7, .6, -.5), rim_col=(1.1, 1.0, .7), fog=.0008, fog_from=330, fog_col='c0e4e8', fog_max=.8)
    return specks(finish(img, far, sh, .4, vig=.25), 70, (0, .3, 1, 1), 'fffce0', (1.5, 5), 8, .5)


# ---- the foundry, the jungle, the graves, the tower and the alley

IRONWALL = ('140c1a', '2c1c2c', '503038', '7c4a40', 'b87850')


def box(sc, at, half, mat, bevel=1., T=None, ink=0, grain=.2, gloss=.05, glow=False):
    m = Model(); m.mats['b'] = (mat, 'glow') if glow else (mat, gloss, 0, grain); m.hull(V(*at), slab(*half, bevel), 'b', R=T); m.put(sc, ink=ink)


def mother(W, H, spp):
    """Foundry Mother keeps the hearth of the ship, and her children keep warm."""
    import mother as fm, ship, wick
    y, x = np.mgrid[0:H, 0:W].astype(np.float32) / W; plate = ramp(y / (H / W), [(0, '180c1c'), (.5, '4c1c28'), (1, '7c2c24')])
    sc = Scene(); g = np.random.default_rng(3); R = ('1c1018', '3a2026', '643630', '945844', 'd09468')
    ground(sc, lambda x, z: 0 * x, x=(-700, 700), z=(-700, 330), mat=IRONWALL, grain=.35, n=(60, 60))
    for i in range(-6, 7):                                                                  # iron plates of the floor
        for j in range(-6, 4): box(sc, (i * 74 + (j % 2) * 37, .4, j * 62), (35.5, 1.2, 29.5), ('1c1424', '342838', '584450', '8c6c68', 'c89c80'), .8, grain=.5)
    for i in range(-7, 8): box(sc, (i * 66, 160, -330), (30, 190, 14), IRONWALL, 3, grain=.5); box(sc, (i * 66 + 33, 160, -322), (5, 190, 14), R, 2)
    for x0, z0, r, h in ((-250, -210, 34, 300), (250, -230, 40, 300), (-160, -285, 22, 300), (140, -290, 20, 300)):
        tube(sc, [(x0, 0, z0), (x0, h, z0)], [r], IRONWALL, 28, grain=.3)
        for q in (40, 120, 200): tube(sc, [(x0, q, z0), (x0, q + 7, z0)], [r + 4], R, 28)
        box(sc, (x0, 70, z0 + r), (r * .42, 13, 2), ('f86a1c', 'ff9628', 'ffbe46', 'ffe27c'), 3, glow=True); sc.light((x0, 70, z0 + r + 16), 'ff8c3c', .55, 6, 60)
    for x0 in (-60, 74):                                                                    # iron runs down at the back
        sc.triangles(*grid_mesh(np.array([[(x0 + u * (9 + 2 * np.sin(t * 9)), 230 - 230 * t, -300 + 24 * t * t + 5 * np.cos(u * 1.5)) for u in np.linspace(-1, 1, 9)] for t in np.linspace(0, 1, 40)])), sc.material('melt', ('f8641c', 'ff9628', 'ffc850', 'fff4b0'), 0, 0, 1.2), ink=0); sc.light((x0, 60, -250), 'ff8030', 1.1, 10, 80); box(sc, (x0, 236, -318), (22, 14, 26), R, 4)
    for x0 in (-190, -110, 118, 205):                                                       # chains
        for q in range(22): a = q % 2 * 90; m = Model(); m.mats['c'] = (IRONWALL, .4); m.tube([V(x0 + 3 * np.cos(b) * (q % 2 == 0), 250 - q * 7.4 + 5 * np.sin(b), -120 + 3 * np.cos(b) * (q % 2)) for b in np.linspace(0, 6.283, 14)], [1.1], 'c', sides=8); m.put(sc, ink=0)
    stand(sc, fm, fm.frames()['idle'][2] | dict(door=.62, lids=.25, handN=(30, 26, 44)), (34, 1, -70), True, 40, 1.65); sc.light((6, 50, 20), 'ff9a48', 2.0, 9, 70)
    m = craft.dressed('hearth'); m.put(sc, (-82, 1, -20), 14, 1.0, tag='ship'); sc.light((-76, 24, 16), 'ffb050', 1.0, 5, 50)
    F = wick.frames()
    for i, (x0, z0, k, left) in enumerate(((-140, 26, .92, 0), (-44, 44, 1.0, 1), (-104, 66, .86, 0), (12, 76, .95, 0), (70, 70, .84, 1), (122, 26, .95, 1), (150, 74, 1.0, 1))): stand(sc, wick, F['idle'][i % len(F['idle'])] | dict(eyes='shut' if i in (3, 6) else 'open'), (x0, 1, z0), bool(left), 34, k); sc.light((x0, 58 * k, z0 + 5), 'ffb860', .42, 3, 30)
    eye, at, fov = (-6, 62, 350), (0, 62, 0), 52; img, far, sh = shoot(sc, plate, eye, at, fov, spp, lens=.4, focus=330, sun=(-.4, .8, .5), sun_col=(.34, .28, .50), sky=(.55, .42, .75), ground=(.9, .45, .3), amb=.42, rim=(.3, .4, -.8), rim_col=(1.4, .65, .3), fog=.0016, fog_from=330, fog_col='7c3028', fog_max=.8)
    img = specks(img, 170, (0, .1, 1, 1), 'ffb050', (1.5, 4.5), 2, 1., (.4, -1.8)); return finish(img, far, sh, .8, vig=.5)


ZZ = ('6c9c94', 'a8d4b0', 'e4f8d0', 'ffffff')


def sleeper(W, H, spp):
    """Mantis had smelled everything since the crash. Now the scanner is gone, and she sleeps."""
    import mantis, ship
    sky = Sky(W, H, [(0, '0c2440'), (.4, '1c5468'), (.8, '58a08c'), (1, 'a4d4a0')]).glow(.62, .10, .28, 'e8ffd0', 1.)
    L = ('0c2430', '144038', '28684a', '60a458', 'c4e47c'); B = ('141824', '28303c', '46484c', '706c5c', 'a89c7c')
    for i in range(3): sky.range(.42 + i * .02, .10, ('4c948c', '2c6c70', '1c4c58')[i], 3 + i, .1, 'a0d8b0', spiky=.02)
    sc = Scene(); land = lambda x, z: 7 * np.sin(x / 80 + 1) * np.cos(z / 90) + 16 * np.exp(-(x / 120) ** 2 - ((z + 30) / 90) ** 2); ht = lambda x, z: land(V(x), V(z))[0]; G = [('0c2830', '184c3c', '388450', '88c05c', 'd8f088'), ('0a2430', '143f3c', '2c6c4c', '70a854', 'c8e87c')]
    ground(sc, land, x=(-900, 900), z=(-1000, 260), mat=G[0], power=1.3); blades(sc, land, scatter(60000, (-500, 500), (-450, 240), 1, 1.6), 8, 1.5, mats=G)
    for i, (x, z, r) in enumerate(((-250, -120, 30), (270, -150, 36), (-120, -330, 26), (130, -380, 28), (-400, -300, 40), (420, -330, 42), (10, -520, 30))):      # trunks without a top
        tube(sc, [(x, ht(x, z) - 6, z), (x + 5, 90, z), (x - 4, 250, z), (x + 8, 460, z)], [r * 1.25, r * .9, r * .85, r], B, 26, grain=.5)
        for a in np.arange(7) * .9: tube(sc, [(x + np.cos(a) * r * .5, r * 1.6, z + np.sin(a) * r * .5), (x + np.cos(a) * r * 1.5, r * .4, z + np.sin(a) * r * 1.5), (x + np.cos(a) * r * 3, ht(x + np.cos(a) * r * 3, z + np.sin(a) * r * 3) - 2, z + np.sin(a) * r * 3)], [r * .5, r * .36, r * .12], B, 12, grain=.4)
    g = np.random.default_rng(4)
    for i in range(46):                                                                     # large leaves, in rosettes
        x, z = g.uniform(-330, 330), g.uniform(-300, 190); big = g.uniform(26, 58)
        if abs(x) < 125 and z > -110: continue
        for a in np.arange(7) * .8976 + g.uniform(0, 1): leaf(sc, V(x, ht(x, z), z), a, big * g.uniform(.8, 1.1), big * .23, L, g.uniform(.7, 1.2))
    for i in range(16): x, z = g.uniform(-380, 380), g.uniform(-300, -40); s = g.uniform(20, 50); tube(sc, [(x, 330, z), (x + s * .3, 200, z), (x + s, 130 + g.uniform(0, 60), z)], [1.6, 1.3, .7], L, 8); [leaf(sc, V(x + s * .3 * t, 330 - 150 * t, z), g.uniform(0, 6), 14, 4, L, -.6) for t in np.linspace(.1, 1, 9)]
    for a, b, c in ((-300, 200, 70), (300, 210, 80)): [leaf(sc, V(a + np.sign(a) * 30, b + 46 * j - 60, c + 90), np.pi * (a > 0) + g.uniform(-.7, .7), 120, 30, ('08182c', '0c2a34', '144038', '28604c'), .5) for j in range(4)]
    P = mantis.frames()['idle'][0] | dict(eyes='shut', nod=30, tilt=20, head=(3, -7), lean=4, pos=(0, -17, 0), armN=(-66, 40, -100), armF=(-58, 44, -96), wing=0.); lid = mantis.MATS['jade']; stand(sc, mantis, P, (16, ht(0, -30) - 1, -34), True, 36, 1.55, mats={'eye': lid, 'gaze': lid})
    m = craft.dressed('scanner'); m.put(sc, (-92, ht(-92, 60), 60), 22, .8, tag='ship'); sc.light((-74, ht(-92, 60) + 40, 80), '54b8f4', .7, 5, 34)
    for i, (x, h, q) in enumerate(((-44, 112, 3.4), (-56, 124, 4.8), (-73, 139, 6.6))): T = rot('z', 8 - 12 * i); tube(sc, [V(x, h, 20) + T @ V(u * q, v * q, 0) for u, v in ((-1, 1), (1, 1), (-1, -1), (1, -1))][:2], [q * .17], ZZ, 10, ink=1); tube(sc, [V(x, h, 20) + T @ V(q, q, 0), V(x, h, 20) + T @ V(-q, -q, 0)], [q * .17], ZZ, 10, ink=1); tube(sc, [V(x, h, 20) + T @ V(-q, -q, 0), V(x, h, 20) + T @ V(q, -q, 0)], [q * .17], ZZ, 10, ink=1)
    tau(**STAND | dict(pelvis=(0, 15, 0), lean=12), knees=(1, .1, 0), handR=(17, 38, 6), dirR=(-.2, 1, 0), elbowR=(.6, -1, .6), handL=(20, 20, -8), hold='none', mouth='smile', wind=.1, eyes='open').put(sc, (-134, ht(-134, 48), 48), -30, 1.12)
    eye, at, fov = (-8, 54, 330), (-8, 72, 0), 56; img, far, sh = shoot(sc, sky.a, eye, at, fov, spp, lens=.5, focus=330, sun=(.35, .85, -.30), sun_col=(1.0, 1.15, .75), sun_soft=.05, sky=(.42, .72, .85), ground=(.35, .6, .45), amb=.62, rim=(.4, .75, -.5), rim_col=(1.0, 1.25, .75), fog=.0018, fog_from=310, fog_col='6cb098', fog_max=.88)
    for x0, w, k in ((.66, .05, .30), (.52, .035, .2), (.80, .04, .2)): img = beam(img, (W * x0, -H * .3), (W * (x0 - .20), H * .92), W * w * .5, W * w * 1.6, 'e4ffc8', k)
    return specks(finish(img, far, sh, .5, vig=.45), 90, (.05, .2, .95, .95), 'e4ff9c', (1.5, 5.5), 9, .9)


def leaf(sc, foot, a, long, wide, mat, up=.9):
    """One large leaf that rises and hangs over."""
    d = V(np.cos(a), 0, np.sin(a)); s = V(-np.sin(a), 0, np.cos(a)); P = [[foot + d * long * t + V(0, long * (up * t - 1.0 * t * t), 0) + s * u * wide * np.sin(np.pi * min(t * 1.02, 1)) ** .7 + V(0, abs(u) * wide * .35, 0) for u in np.linspace(-1, 1, 7)] for t in np.linspace(0, 1, 14)]
    sc.triangles(*grid_mesh(np.array(P)), sc.material('leaf' + mat[1], mat, .25), ink=1)


def guests(W, H, spp):
    """Whoever lies in one of the two bunks is remembered for an evening. So the dead stand in line."""
    import ghoul, lich, ship, zombie
    sky = Sky(W, H, [(0, '0c1034'), (.5, '2c2c6c'), (1, '4c5c94')]).stars(500, .5, 4).moon(.50, .10, .07); ST = ('1c1a34', '34325a', '5a5880', '8c8cac', 'ccd0dc')
    for q in ((.38, .17, .4, .05, 2), (.62, .22, .5, .05, 6)): sky.cloud(*q[:4], '94a0dc', '5058a0', '2c306c', (0, -1), q[4])
    sc = Scene(); ground(sc, lambda x, z: 0 * x, x=(-700, 700), z=(-900, 330), mat=ST, grain=.5, n=(50, 50)); g = np.random.default_rng(2)
    for i in range(-7, 8):
        for j in range(-6, 5): box(sc, (i * 58 + g.normal(0, 1), g.uniform(-.6, .8), j * 50), (27.6, 1.6, 23.6), ST, 1, grain=.7)
    for s in (-1, 1):                                                                       # what stands of the walls and their windows
        for i, z in enumerate((-300, -190, -80, 40)):
            h = (230, 200, 240, 150)[i] if s < 0 else (240, 220, 170, 215)[i]; box(sc, (s * 215, h / 2, z), (15, h / 2, 15), ST, 3, grain=.6); box(sc, (s * 208, h * .6, z), (20, 5, 20), ST, 2)
            if i < 3: box(sc, (s * 222, 30, z + 55), (8, 30, 42), ST, 2, grain=.6); box(sc, (s * 222, 62, z + 55), (12, 4, 44), ST, 1); box(sc, (s * 224, 108, z + 55), (1, 46, 17), ('2c50b8', '4878e0', '88b8ff', 'd8f0ff'), 6, glow=True); box(sc, (s * 222, 108, z + 55), (2, 48, 1.4), ST, .3); box(sc, (s * 222, 112, z + 55), (2, 1.4, 18), ST, .3)
    a = np.linspace(0, np.pi, 40); tube(sc, [(60 * np.cos(q), 120 + 76 * np.sin(q) ** .8, -330) for q in a], [9], ST, 14, grain=.5); [box(sc, (s * 60, 60, -330), (11, 62, 11), ST, 2, grain=.5) for s in (-1, 1)]; [box(sc, (s * 150, 95, -330), (78, 95, 9), ST, 2, grain=.6) for s in (-1, 1)]
    for i in range(26): rock(sc, (g.choice([-1, 1]) * g.uniform(140, 205), 0, g.uniform(-300, 90)), g.uniform(4, 13), i, ST)
    cl = lambda x, y0, z, h: (tube(sc, [(x, y0, z), (x, y0 + h, z)], [1.9], ('9c8c84', 'd8c8a8', 'f8f0d0', 'fffbe8'), 10), sc.ellipsoids([V(x, y0 + h + 3.4, z)], [np.diag([1.3, 3.2, 1.3])], sc.material('candle', ('ff9828', 'ffd050', 'fff4b0', 'ffffff'), 0, 0, 1.2), ink=0), sc.light((x, y0 + h + 6, z + 3), 'ffb860', .26, 2, 34))
    for x, y0, z, h in ((-98, 2, 34, 9), (-91, 2, 40, 14), (-106, 2, 42, 6), (96, 2, 60, 12), (104, 2, 54, 7), (60, 2, -150, 14), (-60, 2, -160, 12), (-12, 2, 90, 8)): cl(x, y0, z, h)
    m = craft.dressed('bunks'); m.put(sc, (-22, 1, -40), 14, 1.45, tag='ship'); sc.light((-22, 130, 20), 'ffd890', 1.0, 10, 80)
    Z = zombie.frames()['idle']; q = ghoul.frames()['idle'] if 'idle' in ghoul.frames() else None
    lying = record(zombie, lambda: zombie.draw(Z[0] | dict(eyes='shut', lean=0, tilt=0, nod=0, handN=(9, 24, 6), handF=(9, 27, -4), jaw=.1))); lying.mats.update(zombie.MATS); lying.put(sc, V(46, 99, -36), 14, .95, T=rot('z', 90), tag='zombie')
    stand(sc, lich, lich.frames()['idle'][1], (106, 1, -4), True, 40, 1.4); sc.light((72, 66, 40), '6cf0d8', .7, 5, 50)
    for i, (x, z, k, w) in enumerate(((-112, 4, 1.02, 0), (-150, 44, 1.1, 1), (-196, 92, 1.2, 0))): stand(sc, zombie if w else ghoul, (Z if w else q)[i + 1], (x, 1, z), False, 34 - i * 6, k)
    eye, at, fov = (-6, 58, 350), (-8, 76, 0), 56; img, far, sh = shoot(sc, sky.a, eye, at, fov, spp, lens=.4, focus=345, sun=(-.15, .7, -.55), sun_col=(.55, .65, 1.15), sky=(.42, .5, 1.), ground=(.42, .38, .6), amb=.48, rim=(0, .6, -.8), rim_col=(.65, .8, 1.35), fog=.0016, fog_from=330, fog_col='4c5c9c', fog_max=.85, mist=.55, mist_h=16)
    return specks(finish(img, far, sh, .75, vig=.45), 60, (.1, .3, .9, .95), 'a0f8e8', (1.5, 5), 3, .8)


def minute(W, H, spp):
    """The Timekeeper holds the last minute before twelve, because he knows what comes after it."""
    import clock, keeper, ship
    plate = np.zeros((H, W, 3), np.float32) + hx('1c1a44').astype(np.float32); sc = Scene(); BR = ('3c2030', '6c3c34', 'b07038', 'e8b050', 'fff0a8'); WALL = ('14102c', '2a2250', '463c74', '6c60a0', 'a098cc'); WD = ('180e24', '34203c', '603c54', '94606c', 'd09c88')
    for j in range(-8, 6): box(sc, (0, -2, j * 26), (420, 2.5, 12.4), WD, .8, grain=.6)
    for x in range(-6, 7):
        for y0 in range(9): box(sc, (x * 66 + (y0 % 2) * 33, 17 + y0 * 34, -262), (32.2, 16.2, 10), WALL, 2, grain=.5)
    C = V(0, 146, -240); R0 = 118; a = np.linspace(0, 2 * np.pi, 97); disc_ = lambda r, z, mat, glow=0: sc.triangles([(C + V(0, 0, z), C + V(r * np.cos(p), r * np.sin(p), z), C + V(r * np.cos(q), r * np.sin(q), z)) for p, q in zip(a, a[1:])], np.tile([0, 0, 1.], (96, 3, 1)), sc.material('disc' + mat[1], mat, 0, 0, glow), ink=0)
    disc_(R0, 8, ('e8a860', 'ffd890', 'fff0c0', 'fff8e0'), 1.); tube(sc, [C + V(R0 * np.cos(q), R0 * np.sin(q), 9) for q in a], [8], BR, 20, ink=1); tube(sc, [C + V(R0 * .84 * np.cos(q), R0 * .84 * np.sin(q), 9) for q in a], [1.4], BR, 10)
    for i in range(12): q = i * np.pi / 6; L = 15 if i % 3 == 0 else 8; box(sc, C + V(np.sin(q), np.cos(q), 0) * (R0 * .93 - L / 2) + V(0, 0, 10), (3 if i % 3 == 0 else 1.8, L / 2, 1), WD, .5, T=rot('z', -30 * i), ink=1)
    for ang, L, w in ((-6, 92, 3.4), (-30.5, 62, 5)): T = rot('z', -ang); box(sc, C + T @ V(0, L * .42, 14 + w), (w, L * .56, 1.4), ('100c20', '241c38', '403454', '685878'), 1, T=T, ink=1)
    m = Model(); m.mats.update(clock.METAL); clock.gear(m, V(-196, 120, -190), np.eye(3), 62, 22, 0, 'brass', 'copper', 7); clock.gear(m, V(-128, 214, -184), np.eye(3), 38, 14, 8, 'copper', 'brass', 6); clock.gear(m, V(198, 190, -186), np.eye(3), 52, 18, 4, 'copper', 'brass', 7); clock.gear(m, V(228, 92, -180), np.eye(3), 56, 20, 0, 'brass', 'copper', 7); clock.gear(m, V(-236, 24, -176), np.eye(3), 44, 16, 0, 'copper', 'brass', 6)
    m.mats.update(craft.MATS)
    for (x, y, z), r, w in (((-196, 120, -190), 62, 7), ((-128, 214, -184), 38, 6), ((198, 190, -186), 52, 7), ((228, 92, -180), 56, 7), ((-236, 24, -176), 44, 6)):          # ribs, rings and screws on the wheels
        p = V(x - np.sign(x) * w, y, z); at = lambda q: V(0, np.cos(q), np.sin(q)); craft.ringof(m, p, r * .80, 2.2, 'copper', craft.SIDE); craft.ringof(m, p, r * .36, 2.4, 'trim', craft.SIDE)
        for i in range(6): d, e = at(i * np.pi / 3 + r), at(i * np.pi / 3 + r + .52); m.tube([p + d * r * .38, p + d * r * .79], [2.6, 1.8], 'copper'); m.hull(p + e * r * .58, disc(1, r * .13, 18), 'dark'); m.blob(p + e * r * .885, 1.7, 'bare'); m.blob(p + e * r * .27, 1.5, 'bare')
    m.tube([V(-196, 120, -260), V(-196, 120, -170)], [9], 'brass'); m.tube([V(198, 190, -260), V(198, 190, -170)], [8], 'brass'); m.put(sc, ink=1, grain=.2)
    for x in (-88, 92): tube(sc, [(x, 330, -120), (x, 150, -120)], [.9], BR, 8); tube(sc, [(x, 150, -120), (x, 112, -120)], [8.5], BR, 24, ink=1)
    sc.light((0, 146, -170), 'ffe0a0', 2.3, 34, 170)
    m = craft.dressed('engine'); m.put(sc, (112, 1, -30), -152, 1.25, tag='ship'); sc.light((84, 56, 14), '54b8f4', 1.1, 7, 46)
    stand(sc, keeper, keeper.frames()['idle'][1] | dict(minute=354., hour=329.), (6, 1, -28), True, 38, 1.55); sc.light((-24, 70, 46), 'fff0d0', .45, 8, 50)
    tau(**STAND, handR=(2, 20, 12), handL=(8, 24, -11), hold='gun', aim=-52, wind=.2, nod=-14, mouth='flat').put(sc, (-122, 1, 44), -10, 1.12)
    paper(sc, 34, (-90, 0, -90, 130), 5, 1.2)
    eye, at, fov = (-20, 50, 335), (-4, 82, 0), 56; img, far, sh = shoot(sc, plate, eye, at, fov, spp, lens=.4, focus=335, sun=(-.6, .65, .5), sun_col=(.40, .42, .80), sky=(.5, .5, 1.), ground=(.6, .45, .5), amb=.44, rim=(0, .5, -.8), rim_col=(1.35, 1.0, .55), fog=.0011, fog_from=330, fog_col='5c4880', fog_max=.7)
    return specks(finish(img, far, sh, .7, vig=.5), 130, (.1, .05, .9, .95), 'ffe8a8', (1.2, 4), 3, .7)


def paper(sc, n, area, seed, k=1.):
    """Sheets on the floor, everything he wrote down."""
    g = np.random.default_rng(seed); m = sc.material('paper', ('7c6c78', 'b8a89c', 'ece0c8', 'fffaf0'), 0, .05); ln = sc.material('line', ('3c2c4c', '584868', '7c6c88'), 0)
    for i in range(n):
        x, z, a = g.uniform(area[0], area[1]), g.uniform(area[2], area[3]), g.uniform(-60, 60); T = rot('y', a) @ rot('z', g.uniform(-3, 3)); y = .9 + i * .03; q = lambda u, v, h=0.: V(x, y + h, z) + T @ V(u, 0, v) * k; up = np.tile([0, 1., 0], (2, 3, 1)); sq = lambda u0, v0, u1, v1, h: [(q(u0, v0, h), q(u1, v0, h), q(u1, v1, h)), (q(u0, v0, h), q(u1, v1, h), q(u0, v1, h))]
        sc.triangles(sq(-5, -7, 5, 7, 0), up, m, ink=1); [sc.triangles(sq(-3.6, v, g.uniform(1, 3.6), v + .6, .06), up, ln, ink=0) for v in (-4.6, -2.6, -.6, 1.4, 3.4)]


def rain(W, H, spp):
    """Somebody lifts the core out of a puddle and carries it through the rain, as gently as a child."""
    import another, ship
    sky = Sky(W, H, [(0, '080a24'), (.6, '1c1848'), (1, '3c2468')]).glow(.5, .34, .22, 'c04c98', .5); sc = Scene(); g = np.random.default_rng(9); WL = ('0c0c24', '1a1a40', '302e60', '504c88', '8078b8'); N = dict(p=('d02890', 'ff5cb8', 'ffb0e0', 'ffffff'), c=('1c9ce8', '54d8ff', 'b0f4ff', 'ffffff'), y=('ff9828', 'ffc850', 'fff0a8', 'ffffff'), v=('7038e8', 'a070ff', 'd8c0ff', 'ffffff'), g=('18b088', '48f0b8', 'b8ffe0', 'ffffff'))
    X, Z = np.meshgrid(np.linspace(-500, 500, 60), np.linspace(340, -900, 80)); P = np.stack([X, 0 * X, Z], -1); v, n = grid_mesh(P); n = np.abs(n); sc.triangles(v, n, sc.material('street', ('0c0c20', '1c1a38', '302c54', '544c7c'), .3, 0, 0, .3, 1.), ink=0)
    for s in (-1, 1):
        z = 160
        for i in range(9):
            d = g.uniform(46, 70); h = g.uniform(150, 330); x = s * (150 + g.uniform(-8, 16) + 150); box(sc, (x, h / 2, z - d), (150, h / 2, d - 1), WL, 2, grain=.4); face = x - s * 150; mid = z - d
            box(sc, (face - s * 3, h * .52, mid), (4, 3, d), WL, 1); box(sc, (face - s * 7, 44, mid), (9, 1.6, d * .8), ('241830', '4c2848', '80405c', 'b86c74'), .6, T=rot('z', s * 14))
            for wy in np.arange(66, h - 20, 34):
                for wz in (-.5, .1, .62):
                    lit = g.random() < .45; box(sc, (face - s * .5, wy, mid + wz * d), (1.4, 10, 7), N['y' if g.random() < .6 else 'c'][:3] if lit else ('0c1030', '182048', '283468'), .5, glow=lit)
            c = 'pcvgy'[g.integers(5)]; y0 = g.uniform(74, 130); long = g.uniform(26, 46); xx = face - s * g.uniform(16, 30); box(sc, (xx, y0, mid), (12, long, 3), ('100c24', '201c44', '383468'), 1.5, ink=1)
            for zz in (3.8, -3.8): glowtube(sc, [V(xx + a * 9.5, y0 + b * (long - 3), mid + zz) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1), (-1, -1))], N[c], .95); [glowtube(sc, sign(int(g.integers(5)), V(xx, y0 + q * (long - 12) , mid + zz), 5.4), N['pcvgy'[g.integers(5)]], .95) for q in (-.8, 0, .8)]
            sc.light((xx, y0, mid + 16), N[c][1], .55, 8, 60); box(sc, (face - s * 1, 22, mid), (2, 20, d * .45), N[c][:3], 1, glow=True) if i % 3 == 1 else None; z -= 2 * d
    for z0, y0 in ((-40, 176), (-240, 214), (-420, 190)): tube(sc, [(-170, y0 + 20, z0), (0, y0, z0), (170, y0 + 26, z0)], [.8], WL, 6); [(sc.ellipsoids([V(x, y0 + 4 + abs(x) * .06, z0)], [np.diag([6, 8, 6])], sc.material('lampion', ('d83820', 'ff7c3c', 'ffc070', 'ffe8b0'), 0, 0, 1.), ink=1), sc.light((x, y0 - 6, z0 + 6), 'ff9850', .3, 5, 40)) for x in (-110, -58, -4, 52, 106)]
    F = another.frames()['carry'][0]; at_ = V(-16, 0, 60); stand(sc, another, F, at_, False, 40, 1.55); m = craft.dressed('core'); T = rot('y', -40); m.put(sc, at_ + T @ V(16.2, 18, 1) * 1.55, -30, .62, T=rot('z', -6), tag='ship'); sc.light(at_ + T @ V(36, 36, 14) * 1.5, 'ff7cc8', 1.7, 8, 50)
    eye, at, fov = (0, 34, 270), (0, 66, 0), 54; img, far, sh = shoot(sc, sky.a, eye, at, fov, spp, lens=.5, focus=212, sun=(.2, .9, .4), sun_col=(.22, .24, .48), sky=(.45, .42, 1.), ground=(.55, .35, .7), amb=.40, rim=(-.5, .5, -.7), rim_col=(.5, 1.0, 1.35), fog=.0020, fog_from=280, fog_col='4c2c78', fog_max=.85)
    l = np.zeros((H, W), np.float32); k = W / 2560
    for _ in range(1500): x, y, q = g.uniform(-.1, 1.05) * W, g.uniform(-.1, 1) * H, g.uniform(.3, 1); cv2.line(l, (int(x), int(y)), (int(x + 14 * q * k), int(y + 90 * q * k)), float(q * .5), max(int(2.4 * q * k), 1), cv2.LINE_AA)
    for _ in range(170): x, y = g.uniform(0, W), g.uniform(.74, 1) * H; r = (y / H - .6) * 70 * k * g.uniform(.4, 1); cv2.ellipse(l, (int(x), int(y)), (int(r) + 1, int(r * .26) + 1), 0, 0, 360, .30, max(int(1.6 * k), 1), cv2.LINE_AA)
    img = img + cv2.GaussianBlur(l, (0, 0), 1. * k)[..., None] * hx('b8c8ff').astype(np.float32) * .55; return finish(img, far, sh, .95, vig=.5, sat=1.12)


def glowtube(sc, pts, col, r):
    m = Model(); m.mats['n'] = (col, 'glow'); m.tube(pts, [r], 'n', sides=8); m.put(sc, ink=0)


def sign(i, at, r):
    """What the alley writes on its walls: an eye, a star, a drop, a ring and waves."""
    a = np.linspace(0, 2 * np.pi, 25)
    if i == 0: return [at + V(r * np.cos(q), r * .55 * np.sin(q), 0) for q in a] + [at + V(r * .35 * np.cos(q) + 0, r * .35 * np.sin(q), 0) for q in a]
    if i == 1: return [at + V((r if k % 2 == 0 else r * .45) * np.sin(k * np.pi / 5), (r if k % 2 == 0 else r * .45) * np.cos(k * np.pi / 5), 0) for k in range(11)]
    if i == 2: return [at + V(r * .7 * np.sin(q) * np.sin(q / 2) , r * np.cos(q), 0) for q in a]
    if i == 3: return [at + V(r * .8 * np.cos(q), r * .8 * np.sin(q), 0) for q in a]
    return [at + V(r * (u - .5) * 2, r * .4 * np.sin(u * 12), 0) for u in np.linspace(0, 1, 25)]


# ---- the roof of the clock tower at first light

SLATE = ('1c1634', '342a54', '584a74', '8c7090', 'e0a090')
COPPER = ('10242e', '1e4448', '356860', '4c8878', 'a4d0a8')


def dawn(W, H, x=.5, y=.36, low=0.):
    """The first morning since the crash, with the town of Midnight below."""
    s = Sky(W, H, [(0, '1c2468'), (.28, '54408c'), (.5, 'a8588c'), (.68, 'f08468'), (.82, 'ffbc68'), (1, 'ffd890')]).stars(260, .16).glow(x, y, .30, 'ff9c58', .75).glow(x, y, .11, 'ffd890', .7)
    for q in ((.12, .17, .5, .09, 4), (.90, .15, .46, .10, 7), (.46, .09, .4, .04, 2), (.72, .26, .3, .035, 12), (.24, .27, .26, .03, 15)): s.cloud(*q[:4], 'ffd090', 'e87880', '6c4488', (x - q[0], .5), q[4])
    s.disc(x, y, .046, 'fffbe0'); g = np.random.default_rng(8); yy = y + .028 + low
    for row, (base, col, lit, n) in enumerate(((yy, 'b86078', 'ffd088', 46), (yy + .03, '7c4470', 'ffc070', 36), (yy + .065, '4c305c', 'ffc070', 28))):          # roofs, gables and a few windows
        for i in range(n):
            cx, w, h = (i + g.uniform(.2, .8)) / n, g.uniform(.010, .017) * (1 + row * .35), g.uniform(.015, .05); top = base - h * (1 - .7 * np.exp(-((cx - x) / .09) ** 2)); roof = w * g.uniform(1., 2.2); f = hx(col) * g.uniform(.86, 1.14); f = f + (hx('ff9c68') - f) * .5 * np.exp(-((cx - x) / .16) ** 2); dx = np.abs(s.x - cx); m = ((dx < w) & (s.y > top)) | ((dx < (s.y - top + roof) * w / roof) & (s.y > top - roof) & (s.y <= top)); s.a[m] = f.astype(np.float32)
            for u in (-.4, .4):
                if g.random() < .4: q = (np.abs(s.x - cx - u * w) < w * .15) & (np.abs(s.y - top - h * .35) < w * .24); s.a[q] = hx(lit).astype(np.float32)
    return s


def roof(sc, rows=True, back=-150):
    """Slates, the balustrade with its copper caps and the house of the bell."""
    import scene_roof as sr
    g = np.random.default_rng(4); up = lambda x, z: 0 * x - 2; ground(sc, up, x=(-600, 600), z=(back - 14, 330), mat=SLATE, n=(30, 30))
    for j in range(12):
        for i in range(-9, 10): box(sc, (i * 62 + (j % 2) * 31, g.uniform(-.6, .5), back + 18 + j * 40), (30, 1.6, 18.8), SLATE, 1, grain=.55)
    for y, h, d in ((3, 3, 8), (36, 3, 8)): box(sc, (0, y, back), (620, h, d), SLATE, 1, grain=.3)
    for i in range(-40, 41): tube(sc, [(i * 15, 5, back), (i * 15, 13, back), (i * 15, 25, back), (i * 15, 34, back)], [3.2, 5.2, 2.8, 3.4], SLATE, 14)
    for x in (-330, -120, 120, 330):
        box(sc, (x, 24, back), (12, 26, 12), SLATE, 2, grain=.4); box(sc, (x, 50, back), (16, 3, 16), SLATE, 1); m = Model(); m.mats['c'] = (COPPER, .3, 0, .3); m.hull(V(x, 53, back), [((0, -1, 0), 0)] + [((np.cos(t) * .92, .39, np.sin(t) * .92), 15) for t in np.arange(8) * np.pi / 4], 'c'); m.put(sc); sc.ellipsoids([V(x, 93, back)], [np.eye(3) * 3.6], sc.material('ball', ('5c3418', '9c6424', 'dca03c', 'f8d468', 'fff8c8'), .6))
    return sr


def furniture(sc, sr, what, at, yaw, k=1.):
    m = record(sr, lambda: getattr(sr, what)((0, 1.))); m.mats.update(sr.MATS); m.put(sc, at, yaw, k, tag='roof')


def tag(sc, at, T, k=1., string=True):
    """A price tag: two corners are cut, there is a hole in it and somebody has written on it."""
    m = Model(); m.mats.update({'t': (('7c6450', 'b09470', 'e4cc98', 'fcecc0', 'fff8e0'), .05, .05), 'h': (('3c2018', '6c4028', '8c5c34'), 0), 'l': (('5c4870', '8c70a0', 'a890b8'), 0)}); q = .5 ** .5
    m.hull(V(0, 0, 0), [((0, 0, 1), .22), ((0, 0, -1), .22), ((1, 0, 0), 4), ((-1, 0, 0), 4), ((0, -1, 0), 6.5), ((0, 1, 0), 5.5), ((q, q, 0), 5.0), ((-q, q, 0), 5.0)], 't')
    for s in (-1, 1): m.blob(V(0, 3.6, .2 * s), (.9, .9, .12), 'h'); m.hull(V(0, .3, .24 * s), slab(2.6, .4, .06), 'l'); m.hull(V(-.4, -1.6, .24 * s), slab(2.2, .4, .06), 'l'); m.hull(V(.2, -3.6, .24 * s), slab(2.7, .4, .06), 'l')
    if string: m.tube([V(0, 3.6, .3), V(1.4, 6.5, 1), V(.2, 9.5, .4)], [.22], 'h', curve=True, sides=6)
    m.put(sc, at, 0, k, T=T, tag='tag')


def spin(g): return rot('y', g.uniform(-60, 60)) @ rot('z', g.uniform(-70, 70)) @ rot('x', g.uniform(-40, 40))


ROOF = dict(sun=(.10, .34, -.80), sun_col=(1.7, 1.05, .55), sun_soft=.04, sky=(.80, .62, 1.), ground=(.8, .52, .6), amb=.66, ao=26, rim_col=(1.7, 1.1, .55), fog=.0007, fog_from=420, fog_col='f09c80', fog_max=.5)


def auction(W, H, spp):
    """Baron Magpie opens the auction. Six parts, lot 13, and nobody sits on the chairs."""
    import another, magpie
    X, Y = .60, .262; sky = dawn(W, H, X, Y); sc = Scene(); sr = roof(sc)
    furniture(sc, sr, 'bell', (-255, 0, -92), 14, 1.); furniture(sc, sr, 'case', (-6, 1.5, 20), 0, 1.05)
    P = magpie.stills()['call'] | dict(eyes='wide', beak=.9); stand(sc, magpie, P, (-34, 1.5, -26), False, 36, 1.42)
    furniture(sc, sr, 'chair', (-148, 1.5, 6), -40, 1.25); stand(sc, another, another.stills()['tied_sit'], (-146, 1.5, 7), False, 42, 1.2)
    tau(footR=(-7, 0, 5), footL=(7, 0, -5), pelvis=(0, 18.6, 0), lean=2, twist=8, handR=(8, 34, 9), elbowR=(-.2, -1, 1), dirR=(-.6, 1, 0), upR=(0, 0, -1), curlR=.8, handL=(13, 22, -9), hold='gun', aim=-34, eyes='fierce', mouth='flat', wind=.4).put(sc, (124, 1.5, 4), 206, 1.15)
    for j, (z, n) in enumerate(((112, 7), (166, 6))):
        for i in range(n): furniture(sc, sr, 'chair', ((i - (n - 1) / 2) * 62 + 8 * (j % 2) + 12, 1.5, z), 90, 1.0)
    g = np.random.default_rng(3)
    for _ in range(9): tag(sc, (g.uniform(-190, 190), 2.6, g.uniform(20, 90)), rot('y', g.uniform(0, 360)) @ rot('x', -88), 1.1, False)
    sc.light((-20, 90, 150), 'ffc8a0', .55, 20, 170); eye, at, fov = (4, 78, 370), (-4, 66, 0), 54
    img, far, sh = shoot(sc, sky.a, eye, at, fov, spp, lens=.4, focus=380, **ROOF | dict(rim=(.25, .4, -.85), sun=(.22, .34, -.80))); return specks(finish(img, far, sh, .5, (W * X, W * Y, .7, 'ffb868'), vig=.45), 70, (0, .2, 1, .9), 'ffe0a0', (1.2, 4), 5, .7)


def tatters(sc, seed, n, box_):
    g = np.random.default_rng(seed)
    for _ in range(n): tag(sc, [g.uniform(*q) for q in box_], spin(g), g.uniform(.8, 1.3), g.random() < .5)


def cord(sc, at, r=17):
    a = np.linspace(0, 6.283 * 2.3, 150); g = np.random.default_rng(1); P = [V(*at) + V(np.cos(q) * r * (1 - .05 * q), 1.4 + .18 * q, np.sin(q) * r * .62 * (1 - .04 * q)) for q in a]; tube(sc, P, [1.15], ('6c4420', 'b07c38', 'e8bc60', 'fff0b0'), 10, ink=1)


SEAT = dict(pelvis=(-3, 13.8, 0), footR=(8, 0, 5), footL=(9, 0, -5), lean=0)


def unmask(W, H, spp):
    """The costume was only light. It goes out, and there she is."""
    import another
    X, Y = .53, .235; sky = dawn(W, H, X, Y); eye, at, fov = (0, 52, 196), (0, 45, 0), 50; shots = []
    for real in (0, 1):
        sc = Scene(); sr = roof(sc); furniture(sc, sr, 'chair', (-50, 1.5, 0), -34, 1.28); cord(sc, (-8, 1.5, 40)); tatters(sc, 11, 14, ((-150, 150), (30, 130), (-130, -20))); g = np.random.default_rng(7)
        for _ in range(8): tag(sc, (g.uniform(-120, 120), 2.6, g.uniform(-60, 60)), rot('y', g.uniform(0, 360)) @ rot('x', -88), 1., False)
        if real: riva(**SEAT, handR=(11, 21, 11), dirR=(1, 0, 0), handL=(9, 21, -9), worn=True, cape=17., nod=-3, mouth='smile', wind=.3).put(sc, (-48, 1.5, 2), -46, 1.24); sc.light((-10, 60, 60), '9cf0dc', .35, 8, 40)
        else: P = another.stills()['sit']; stand(sc, another, P, (-48, 1.5, 2), False, 46, 1.36)
        tau(**STAND | dict(lean=6, footR=(-4, 0, 5), footL=(4, 0, -5)), handR=(6, 33, 9), elbowR=(-.2, -1, 1), dirR=(-.5, 1, .2), upR=(0, 0, -1), curlR=.85, handL=(4, 20, -11), hold='none', mouth='open', eye=dict(open_=1.05, brow_y=.7), nod=12, wind=.6).put(sc, (62, 1.5, -4), 218, 1.24)
        sc.light((20, 80, 140), 'ffc8a0', .6, 20, 130); shots.append(shoot(sc, sky.a, eye, at, fov, spp, lens=.4, focus=196, seed=1, **ROOF | dict(rim=(.05, .4, -.85))))
    k = W / 2560; yy, xx = np.mgrid[0:H, 0:W]; b = max(int(7 * k), 1); yb = yy // b; g = np.random.default_rng(5); rows = g.normal(0, 1, H // b + 2); cx = screen((-48, 60, 2), eye, at, fov, W, H)[0]; edge = cx - 7 * k + 30 * k * np.sin(yy / (90. * k)) + (rows[yb] * 26 * k) * (np.abs(rows[yb]) > .8)
    old, new = shots[0][0].copy(), shots[1][0]; m = (np.abs(old - new).max(-1) > .05); m = cv2.dilate(cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)), np.ones((int(9 * k) | 1,) * 2, np.uint8)) > 0; cl, cr = [screen((q, 40, 2), eye, at, fov, W, H)[0] for q in (-96, 4)]; only = m & (xx > cl) & (xx < cr) & (yy > screen((-48, 98, 2), eye, at, fov, W, H)[1])
    for y in range(0, H // b):                                                              # the picture of light tears line by line
        if abs(rows[y]) > 1.1: old[y * b:(y + 1) * b] = np.roll(old[y * b:(y + 1) * b], int(rows[y] * 13 * k), 1)
    scan = ((yy // max(int(4 * k), 1)) % 3 == 0)[..., None] * .16; old = np.where(only[..., None], old * (1 - scan) + hx('3cc8b4').astype(np.float32) * (.10 + scan * .5), old)
    left = (xx < edge)[..., None]; img = np.where(left & only[..., None], old, new); far, sh = shots[1][1], shots[1][2] + shots[0][2] * left
    line = np.exp(-((xx - edge) / (5. * k)) ** 2) * only; img = img + line[..., None] * hx('a8ffe8').astype(np.float32) * .9; sh = sh + line[..., None].astype(np.float32) * hx('48e8c8').astype(np.float32) * 1.4
    y0, y1 = [int(screen((-48, q, 2), eye, at, fov, W, H)[1]) for q in (84, 8)]; q = np.zeros_like(img)
    for _ in range(210): y = g.uniform(y0, y1); d = (6 + g.exponential(120)) * k; x = edge[int(np.clip(y, 0, H - 1)), 0] + d; s = int(g.uniform(4, 13) * k * np.exp(-d / (260 * k))) + 1; x, y = int(x) // b * b, int(y - d * .25) // b * b; cv2.rectangle(q, (x, y), (x + s, y + s), [float(c) * np.exp(-d / (330 * k)) for c in hx(g.choice(['3cb0a4', '9cecd0', '48e8c8', 'e0fff4']))], -1)
    return finish(img + q * .9, far, sh + q, .65, (W * X, W * Y, .45, 'ffb868'), vig=.42)


def soup(W, H, spp):
    """She always cooked for two, and he never asked."""
    X, Y = .50, .24; sky = dawn(W, H, X, Y); sc = Scene(); sr = roof(sc); furniture(sc, sr, 'chair', (-60, 1.5, 0), -24, 1.28); furniture(sc, sr, 'chair', (60, 1.5, -2), 204, 1.28); cord(sc, (4, 1.5, 34), 15); g = np.random.default_rng(6)
    for _ in range(14): tag(sc, (g.uniform(-150, 150), 2.6, g.uniform(-110, 66)), rot('y', g.uniform(0, 360)) @ rot('x', -88), 1.05, False)
    tatters(sc, 9, 5, ((-150, 150), (70, 130), (-130, -60)))
    r = riva(**SEAT | dict(lean=10), handR=(20.5, 25, 8), elbowR=(-.4, -1, .6), dirR=(1, 0, -.4), curlR=.35, handL=(20.5, 25.5, -8), dirL=(1, .1, .5), elbowL=(-.4, -1, -.6), worn=True, bowl=True, cape=17., nod=2, mouth='grin', wind=.3, bowl_at=(25.5, 24.5, 0)); at_ = V(-58, 1.5, 2); r.put(sc, at_, -24, 1.24)
    t = tau(**SEAT | dict(lean=8), handR=(17, 25, 7), elbowR=(-.4, -1, .6), dirR=(1, .1, 0), upR=(0, .3, -1), curlR=.35, spreadR=.4, handL=(17, 26, -8), elbowL=(-.4, -1, -.6), dirL=(1, .1, 0), upL=(0, .3, 1), curlL=.35, spreadL=.4, hold='none', nod=8, mouth='smile', eye=dict(open_=.96, brow_y=.6), wind=.25, tails=((24, -12, 3, 0., 4.2), (18, -17, -4, 1.9, 3.8))); t.put(sc, (58, 1.5, 0), 204, 1.24)
    sc.light((0, 74, 130), 'ffc8a0', .7, 20, 130); eye, at, fov = (0, 48, 206), (0, 43, 0), 50; img, far, sh = shoot(sc, sky.a, eye, at, fov, spp, lens=.4, focus=206, **ROOF | dict(rim=(0, .4, -.85), sun=(.0, .34, -.80)))
    b = at_ + rot('y', -24) @ V(25.5, 31, 0) * 1.1 * 1.24; x, y, _ = screen(b, eye, at, fov, W, H); img = finish(img, far, sh, .5, (W * X, W * Y, .6, 'ffb868'), vig=.42); return np.clip(specks(steam(img, x, y, H * .24, 'fff4e4', .75, 3), 70, (0, .1, 1, .9), 'ffe0a0', (1.2, 4), 5, .7), 0, 1)


def takeoff(W, H, spp):
    """The ship flies again. In the meadow only the furrow is left, and the wind of the start goes through the grass."""
    sky = Sky(W, H, [(0, '3478c8'), (.38, '78bce0'), (.68, 'ffd8c0'), (1, 'ffe4b0')]).glow(.14, .52, .30, 'ffe8a8', 1.).disc(.14, .50, .030, 'fffbe4')
    for q in ((.86, .30, .5, .16, 7), (.10, .24, .40, .10, 4), (.50, .10, .36, .06, 12), (.62, .56, .40, .07, 15)): sky.cloud(*q[:4], 'fffaf0', 'fcd4c4', 'a4a8d4', (-.7, -.3), q[4])
    sky.range(.515, .03, '90b8c4', 8, .2, 'f8dcc0').range(.53, .02, '5c9484', 3, .1, 'd0c8a0', spiky=.004)
    sc = Scene(); furrow = lambda x, z: np.exp(-((z + 150 + x * .12) / 46) ** 2) * np.clip((250 - x) / 70, 0, 1) * np.clip((x + 1000) / 200, 0, 1)
    land = lambda x, z: 5 * np.sin(x / 130) * np.cos(z / 110) - 13 * furrow(x, z); y = lambda x, z: land(V(x), V(z))[0]; clear = lambda x, z: furrow(x, z) < .3; soil = ('2c1c30', '54323c', '8c5644', 'c88858', 'f4c07c')
    ground(sc, land, x=(-2200, 2200), z=(-2600, 330), power=1.4, n=(420, 260)); ground(sc, lambda x, z: np.where(clear(x, z), land(x, z) - 3, land(x, z) + 1.2), x=(-1000, 330), z=(-300, 40), mat=soil, n=(420, 160), grain=.6)
    blades(sc, land, scatter(150000, (-900, 900), (-1000, 330), 1, 1.9, lambda x, z: clear(x, z) & (np.abs(x) < 460 - z)), 7.5, 1.1, bend=(5.5, 1)); flowers(sc, land, scatter(420, (-480, 480), (-420, 300), 3, 1.4, clear), k=1.1); g = np.random.default_rng(6)
    for i in range(46): x = g.uniform(-420, 240); rock(sc, (x, y(x, -100 - x * .12), -98 - x * .12 + g.normal(0, 8)), g.uniform(3, 9), i, soil)
    for i, (x, z, t) in enumerate(((-560, -430, 250), (-760, -330, 300), (620, -430, 270), (800, -330, 300), (380, -900, 270), (-330, -900, 260), (60, -1200, 270))): tree(sc, (x, y(x, z) - 4, z), t, t * .8, i + 3, size=6)
    T = rot('z', 11); S = V(-4, 50, -60); k = 1.14; put_ship(sc, S, -20, k, T=T); on = lambda *v: S + rot('y', -20) @ T @ V(*v) * k
    sc.light(on(-150, 63, 10), '54b8f4', 1.2, 12, 90); sc.light(on(-32, 109, 60), 'ffc868', .5, 8, 40)
    tau(**STAND, handR=(3, 48, 13), elbowR=(-.2, -.5, 1), dirR=(-.1, 1, .1), curlR=.05, spreadR=.8, handL=(4, 20, -12), hold='none', mouth='open', wind=.5, nod=-2).put(sc, on(47, 105, 7), -66, .98)
    riva(**STAND, handR=(9, 27, 12), elbowR=(-.2, -.5, 1), dirR=(.8, .1, 0), handL=(2, 20, -12), worn=True, mouth='grin', flare=.45, tail_up=.35, wind=.5).put(sc, on(68, 105, 8), -96, .98)
    eye, at, fov = (0, 112, 420), (4, 124, 0), 58; img, far, sh = shoot(sc, sky.a, eye, at, fov, spp, lens=.3, focus=420, sun=(-.72, .50, .42), sun_col=(1.45, 1.15, .78), sky=(.60, .72, 1.), ground=(.70, .66, .46), amb=.72, rim=(-.7, .5, -.6), rim_col=(1.2, .95, .6), fog=.0007, fog_from=480, fog_col='f0dcc8', fog_max=.8)
    a, b = (np.array(screen(on(*v), eye, at, fov, W, H)[:2]) for v in ((-134, 63, 0), (-330, 40, 0))); s = np.zeros((H, W, 3), np.float32)                                             # what the engine blows out
    for q in np.linspace(0, 1, 160): p = a + (b - a) * q; cv2.circle(s, (int(p[0]), int(p[1])), int((46 + 60 * q) * W / 2560), [float(v) * (1 - q) ** 1.6 for v in hx('7cd0ff')], -1, cv2.LINE_AA)
    s = cv2.GaussianBlur(s, (0, 0), 16 * W / 2560); img = img + s * .8 * (1.1 - np.clip(img, 0, 1))
    img = finish(img, far, sh, .5, (W * .14, W * .28, .45, 'ffe0a0'), vig=.28); return specks(img, 90, (0, .5, 1, 1), 'ffe8c0', (2, 5), 8, .5, drift=(4, -1))


def flat(W, H):
    """The painted ground of the cover: seven fields that open from the middle like a fan, one for every boss."""
    k = W / 2560; a = np.zeros((H, W, 3), np.float32); C = np.array([.5 * W, .56 * H]); col = lambda h: [float(q) for q in hx(h)]; far = lambda d: C + 2 * W * V(np.cos(np.radians(d)), -np.sin(np.radians(d)))
    def poly(p, h, a_=None): cv2.fillPoly(a if a_ is None else a_, [np.round(np.array(p) * 8).astype(np.int32)], col(h) if isinstance(h, str) else h, cv2.LINE_AA, 3)
    fields = ((-90, 196, 'e8622c', 'c83c28'), (196, 158, '3c8c50', '28704c'), (158, 118, '8cc4d8', 'f4e0a0'), (118, 62, 'f8b848', 'f08c3c'), (62, 22, '5c3498', '40247c'), (22, -16, '3c68a8', '2c4c88'), (-16, -90, '3c3c7c', '2a2860'))
    for i, (d0, d1, c0, c1) in enumerate(fields):
        d0 = 270 if i == 0 else d0; n = max(int(abs(d1 - d0) / 7), 2); e = np.linspace(d0, d1, n + 1)
        for j in range(n): poly([C, far(e[j]), far(e[j + 1])], c0 if j % 2 else c1)
    g = np.random.default_rng(5); xy = lambda x, y: V(x * W, y * H)
    def spot(p, r, h): cv2.circle(a, tuple(int(q * 8) for q in p), int(r * k * 8), col(h), -1, cv2.LINE_AA, 3)
    for x in np.linspace(0, .42, 15): h = g.uniform(.10, .24); poly([xy(x - .02, 1.02), xy(x - .012, 1 - h * .5), xy(x + .004, 1 - h), xy(x + .010, 1 - h * .55), xy(x + .022, 1.02)], ('f89038', 'fcc050')[int(g.integers(2))])          # fire
    for i in range(13):                                                                        # leaves of the jungle
        p = xy(g.uniform(-.01, .10), g.uniform(.40, .72)); d = g.uniform(-60, 60); u = V(np.cos(np.radians(d)), np.sin(np.radians(d))); v = V(-u[1], u[0]); L = g.uniform(120, 230) * k; poly([p + u * L * t + v * L * .20 * np.sin(np.pi * t) for t in np.linspace(0, 1, 14)] + [p + u * L * t - v * L * .20 * np.sin(np.pi * t) for t in np.linspace(1, 0, 14)], ('4ca858', '1c5444', '74c058')[i % 3]); cv2.line(a, tuple(int(q) for q in p), tuple(int(q) for q in p + u * L * .9), col('184838'), max(int(5 * k), 1), cv2.LINE_AA)
    for x, y, r in ((.06, .10, 70), (.095, .075, 95), (.135, .10, 76), (.255, .055, 60), (.29, .035, 80), (.325, .06, 56)): spot(xy(x, y), r, 'fff8ec')           # clouds over the meadow
    poly([xy(.03, .10), xy(.17, .10), xy(.17, .148), xy(.03, .148)], 'fff8ec'); poly([xy(.235, .05), xy(.345, .05), xy(.345, .085), xy(.235, .085)], 'fff8ec')
    spot(xy(.5, .24), 420, 'fcd878'); spot(xy(.5, .24), 350, 'fff0b8')                         # the first sun on the roof
    for x, y, d in ((.37, .10, 20), (.41, .28, -25), (.63, .09, -16), (.60, .30, 30), (.355, .23, 40), (.655, .22, 8)):                                           # price tags
        T = rot('z', d)[:2, :2]; q = lambda u, v: xy(x, y) + T @ V(u, v) * k; poly([q(-34, 56), q(34, 56), q(34, -34), q(14, -58), q(-14, -58), q(-34, -34)], '7c2c38'); poly([q(-29, 51), q(29, 51), q(29, -31), q(12, -52), q(-12, -52), q(-29, -31)], 'fff4d8'); spot(q(0, -36), 7, '7c2c38'); [cv2.line(a, tuple(int(v) for v in q(-17, v0)), tuple(int(v) for v in q(17, v0)), col('7c2c38'), max(int(7 * k), 1), cv2.LINE_AA) for v0 in (-6, 12, 30)]
    for x, y, w, h, c, m in ((.735, .13, 62, 190, 'ff5cb8', 0), (.965, .16, 66, 210, '54e0f4', 1), (.79, .05, 50, 130, 'fcd468', 2), (.93, .03, 54, 120, 'ff8c5c', 0)):   # signs of the alley
        p = xy(x, y); b = V(w, h) * k; cv2.rectangle(a, tuple(int(q) for q in p - b), tuple(int(q) for q in p + b), col('1c1440'), -1); cv2.rectangle(a, tuple(int(q) for q in p - b), tuple(int(q) for q in p + b), col(c), max(int(9 * k), 1), cv2.LINE_AA)
        for s in (-.55, 0, .55): z = p + V(0, s * b[1]); L = b[0] * .5; (cv2.circle(a, tuple(int(q) for q in z), int(L), col(c), max(int(8 * k), 1), cv2.LINE_AA) if (s > 0) ^ (m == 1) else cv2.polylines(a, [np.round([z + V(q * L, L * .5 * np.sin(q * 5)) for q in np.linspace(-1, 1, 20)]).astype(np.int32)], False, col(c), max(int(8 * k), 1), cv2.LINE_AA))
    for x, y, r, n, c in ((.985, .47, 170, 14, 'd8a048'), (.80, .60, 100, 10, 'b87838'), (.955, .72, 84, 9, 'e8c068')):                                             # gears
        p = xy(x, y); poly([p + r * k * (1 + .14 * (i // 2 % 2)) * V(np.cos(i * np.pi / 2 / n + .4), np.sin(i * np.pi / 2 / n + .4)) for i in range(4 * n)], c); spot(p, r * .62, '2c4c88'); spot(p, r * .26, c); [cv2.line(a, tuple(int(q) for q in p + V(np.cos(d), np.sin(d)) * r * k * .7), tuple(int(q) for q in p - V(np.cos(d), np.sin(d)) * r * k * .7), col(c), max(int(r * .13 * k), 1), cv2.LINE_AA) for d in (.3, 1.35, 2.4)]
    spot(xy(.70, .86), 150, 'fff4d0'); spot(xy(.690, .845), 26, 'e8d8b0'); spot(xy(.712, .88), 18, 'e8d8b0')
    for x, h in ((.60, .10), (.655, .14), (.72, .09), (.965, .15), (.99, .1)): poly([xy(x - .020, 1.02), xy(x - .020, 1 - h)] + [xy(x + .020 * np.sin(q), 1 - h - .035 * np.cos(q)) for q in np.linspace(-1.57, 1.57, 12)] + [xy(x + .020, 1.02)], '191838')      # stones
    return a


def pencil(img, far, W, H):
    """Turns the picture into a print: every group cut out with a light edge, shadows hatched by pen, lines that tremble, paper."""
    k = W / 2560; fig = cv2.GaussianBlur((far < 5e4).astype(np.float32), (0, 0), 1.2 * k); fat = lambda r: cv2.GaussianBlur(cv2.dilate(fig, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (int(2 * r * k) | 1,) * 2)), (0, 0), 1.4 * k)[..., None]
    sh = np.roll(fat(13), (int(14 * k), int(-14 * k)), (0, 1)); return fig[..., None], fat(12), fat(4), sh


def cover(W, H, spp):
    """The cover of the first act, drawn flat like a poster: all bosses round the ship, Tau and Riva in front."""
    import hopper, keeper, lich, magpie, mainframe, mantis, mother as fm
    back = flat(W, H); sc = Scene(); I = lambda m, a, i=0: m.frames()[a][i]
    stand(sc, magpie, I(magpie, 'idle', 1), (-4, 136, -160), False, 30, 1.5)
    stand(sc, hopper, None, (-172, 170, -60), False, 30, .88, call=lambda: hopper.draw(hopper.frames('locust')['idle'][1]), mats=hopper.KINDS['locust']['mats'])
    stand(sc, mantis, I(mantis, 'idle', 1), (-190, 64, 0), False, 34, .95); stand(sc, fm, I(fm, 'idle', 1) | dict(lids=.1), (-176, -30, 70), False, 34, 1.22)
    stand(sc, mainframe, I(mainframe, 'idle', 1), (178, 146, -60), True, 34, .86); stand(sc, keeper, I(keeper, 'idle', 1), (184, 44, 0), True, 34, .82); stand(sc, lich, I(lich, 'cast', 0), (164, -30, 70), True, 34, 1.12)
    put_ship(sc, (0, 56, -40), -24, .92, T=rot('z', 7))
    tau(lean=-2, pelvis=(0, 19.8, 0), footR=(-5, 0, 6), footL=(4, 0, -5), handR=(-2.5, 20.5, 12.5), elbowR=(-1, .1, 1.2), dirR=(1, -.2, -.6), handL=(6, 34, -13), hold='gun', aim=66, twist=6, nod=2, mouth='grin', wind=.4).put(sc, (-36, -14, 130), -58, 1.42)
    riva(lean=-1, pelvis=(0, 19.6, 0), footR=(-4, 0, 5.5), footL=(5, 0, -5), handR=(10, 36, 12), elbowR=(.2, -1, .8), dirR=(0, 1, 0), handL=(-1, 20, -12.5), elbowL=(-1, .1, -1.2), dirL=(1, -.2, .6), worn=True, nod=3, mouth='smile', wind=.4, flare=.45, tail_up=.35).put(sc, (30, -14, 126), -116, 1.42)
    return poster(back, sc, spp)


def poster(back, sc, spp):
    """Prints a cover: the figures of the scene cut out and hatched by pen, on a painted ground."""
    H, W = back.shape[:2]; k = W / 2560
    eye, at, fov = (0, 118, 1150), (0, 118, 0), 24; img, far, sh = shoot(sc, back, eye, at, fov, spp, sun=(-.45, .62, .75), sun_col=(1.6, 1.5, 1.3), sun_soft=.0, sky=(.72, .74, .86), ground=(.74, .68, .72), amb=.62, ao=9, rim_col=(0, 0, 0), line=3.8, cel=1.)
    fig, rim, ink, drop = pencil(img, far, W, H); img = np.clip(img + sh * .1, 0, 1); img = cv2.bilateralFilter(img, 0, .10, 3.2 * k); L = img.mean(-1); g = L[..., None]; img = np.clip(g + (img - g) * 1.22, 0, 1)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); j = lambda s, seed: cv2.resize(np.random.default_rng(seed).random((max(int(H / (s * k)), 2), max(int(W / (s * k)), 2)), np.float32), (W, H), interpolation=cv2.INTER_CUBIC) - .5
    d = cv2.GaussianBlur(L, (0, 0), 5 * k); u = (xx + yy) / k + j(60, 3) * 16; v = (xx - yy) / k + j(60, 4) * 16; pen = lambda q, w: np.clip((np.abs(((q / 13) % 1) - .5) * -2 + w) * 5, 0, 1); hatch = np.clip(pen(u, .42) * np.clip((.40 - d) * 9, 0, 1) + pen(v, .36) * np.clip((.24 - d) * 9, 0, 1), 0, 1) * (d > .10); img = img * (1 - .42 * (hatch * fig[..., 0])[..., None])
    ground_ = back * (1 - .55 * np.clip(drop, 0, 1)); paint = ground_ * (1 - rim) + hx('fff6e0').astype(np.float32) * rim; paint = paint * (1 - ink) + hx('1a1026').astype(np.float32) * ink; img = paint * (1 - fig) + img * fig
    tone = np.clip(.5 + 1.2 * j(5, 7), 0, 1)[..., None] * .05 + j(220, 8)[..., None] * .06; img = img * (1 - tone * 1.2) + .012 * j(2.2, 9)[..., None]
    img = cv2.remap(img.astype(np.float32), xx + (j(26, 11) * 3.4 + j(120, 13) * 5) * k, yy + (j(26, 12) * 3.4 + j(120, 14) * 5) * k, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    m = np.minimum(np.minimum(xx, W - 1 - xx), np.minimum(yy, H - 1 - yy)) / k + j(40, 15) * 5; e = np.clip((m - 34) / 2, 0, 1)[..., None]; return img * e + hx('fff6e0').astype(np.float32) * (1 - e)


PICTURES = dict(cover=cover, case=case, strokes=strokes, landing=landing, door=door, mother=mother, sleeper=sleeper, guests=guests, minute=minute, rain=rain, auction=auction, unmask=unmask, soup=soup, takeoff=takeoff, morning=morning)


def main():
    a = sys.argv[1:]; opt = lambda f, d: int(a.pop(a.index(f) + 1)) if f in a else d
    W, spp = opt('-w', 2560), opt('-s', 25); a = [q for q in a if q[0] != '-']; out, names = a[0], a[1:] or list(PICTURES)
    for n in names: img = PICTURES[n](W, W * 9 // 16, spp); Image.fromarray((np.clip(img, 0, 1) * 255).round().astype(np.uint8)).save(f'{out}/{n}.png'); print(n, flush=True)


if __name__ == '__main__': main()
