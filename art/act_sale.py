"""The pictures of the act "sale". acts.py says what may stand here."""
import numpy as np


def FOES():
    import abacus, latefee
    return [latefee, abacus]


def BOSSES():
    import exactchange
    return [exactchange]


def FIGURES():
    """The real uncle, she herself on the roof, the small one who paints signs, and what is thrown from the right."""
    import gift, grandma as g, penny, unclecarat as u
    return [('real_carat', u.real(), u.draw, u.OX, u.OY, u.H), ('grandmother_magpie', g.boss(), g.draw, g.OX, g.OY, g.H), ('penny', penny.frames(), penny.draw, penny.OX, penny.OY, penny.H), ('gift', gift.frames(), gift.draw, gift.OX, gift.OY, gift.H)]


def ICONS():
    from types import SimpleNamespace
    import skillicons_sale
    return [SimpleNamespace(PAINT=skillicons_sale.OWN)]


def LIDS():
    from tin import R
    return {'longreceipt': ('8c6430 c09054 e4c088 f8e0b0 fff4d8 ffffff', R('24406c 3c6ca4 74a8d4 bce0f4 f4fcff ffffff')), 'counting': ('143440 1c5460 3c8488 78b8b0 b4e4d4 f0fff4', R('4c2c14 9c6420 dca038 fcd870 fffad0 ffffff'))}


def STICKERS():
    el = lambda u, v, x, y, a, b: np.hypot((u - x) / a, (v - y) / b) < 1; bx = lambda u, v, x0, y0, x1, y1: (u > x0) & (u < x1) & (v > y0) & (v < y1)

    def slip(u, v):
        """A receipt with one empty line."""
        return 'dcecfc', [(bx(u, v, -8, -13, 8, 12 ), 'a08c74'), (bx(u, v, -7, -12, 7, 11 + 0) & (v < 10 + 1.6 * np.abs((u % 4) - 2)), 'fffcf0')] + [(bx(u, v, -5, y, x, y + 1.6), '6474a4') for y, x in ((-9, 1), (-5, 3), (3, 0), (7, 2))] + [(bx(u, v, 4, y, 6, y + 1.6), 'd09448') for y in (-9, -5, 3, 7)]

    def coins(u, v):
        """Two towers, one a coin higher."""
        return 'f0fff4', [m for x, n, a, b in ((-5.6, 5, '9c6420', 'fcd870'), (5.6, 6, '94502c', 'f0b080')) for i in range(n) for m in ((bx(u, v, x - 5, 8 - 3.4 * i, x + 5, 11.4 - 3.4 * i), a), (bx(u, v, x - 4.4, 8.6 - 3.4 * i, x + 4.4, 10.4 - 3.4 * i), b))]

    return dict(longreceipt=slip, counting=coins)


def GEMS():
    from gear import ramp
    return {'ulexite': ramp('8c94a8', 'c4ccd8', 'ecf0f4', 'fcfcff', 'ffffff'), 'rutile_quartz': ramp('8c5c24', 'd8a044', 'f8dc94', 'fcf8e4', 'ffffff')}


SHINE = {'ulexite': .5, 'rutile_quartz': 1.5}


def SOUVENIRS():
    """What was kept in the 35th act (one of three), and from the end of this one on a cape that nobody has to keep on."""
    import keepsake as k
    return dict(kept_mitten=lambda: kept(k.mitten, 58), kept_spoon=lambda: kept(k.spoon, 70), kept_bell=lambda: kept(k.bell, 44), cape_on_hook=lambda: hung('cape'), blank_tag=lambda: hung('tag'))


def less(im, h):
    from PIL import Image
    im = Image.fromarray(im).convert('RGBA'); im = im.crop(im.getbbox()); k = min(h / im.height, 24 / im.width); a = np.asarray(im.resize((max(1, round(im.width * k)), max(1, round(im.height * k))), Image.LANCZOS)).copy(); a[..., 3] = np.where(a[..., 3] > 120, 255, 0); return a


def kept(paint, h):
    import story_sale as S
    return less(np.asarray(S.made(56, h, paint, 0, 10)[0]), 18)


def hung(what):
    """Painted twice on two colors: whatever is the same both times belongs to it."""
    import story_sale as S
    got = []
    for v in (0., 1.):
        s = S.Stage(); s.a = np.full((480, 640, 3), v, np.float32)
        if what == 'cape': S.cape_(s, 150, 88, 1.25); S.big_hook(s, 150, 60, 1.3)
        else: S.tag(s, 300, 200, 2., lines=1, a=84); X, Y = S.XY(); a = np.radians(84); U, V = (X - 300) * np.cos(a) + (Y - 200) * np.sin(a), -(X - 300) * np.sin(a) + (Y - 200) * np.cos(a); s.a[(np.abs(U - 5) < 30) & (np.abs(V) < 17)] = S.hx('fff4d8')
        got.append(np.asarray(s.a))
    m = np.abs(got[0] - got[1]).max(-1) < .02; return less(np.dstack([np.clip(got[0], 0, 1) * 255, m * 255.]).astype(np.uint8), 20)


def LATER():
    """Step 5 of the map of the tree: the upper bough and the crown."""
    import map_nestborough as m
    return {'nestborough_5': ('nestborough', lambda o: m.paint(o, 5))}


def STILLS():
    """The stills of the act, under the keys of the game: the scale tips once for everything that was kept."""
    from types import SimpleNamespace
    import story_sale as S
    kept = {'sale_the_scale_tips_the_mitten': 'sale_the_scale_tips', 'sale_the_scale_tips_the_bent_spoon': 'sale_the_scale_tips_2', 'sale_the_scale_tips_the_silent_bell': 'sale_the_scale_tips_3'}
    names = {n: f for n, f in S.NAMES.items() if not n.startswith('sale_the_scale_tips')} | kept
    paint = {n: getattr(S, f) for n, f in names.items()}
    return [SimpleNamespace(ALL=tuple(paint), NAMES={n: n for n in paint}, **paint)]
