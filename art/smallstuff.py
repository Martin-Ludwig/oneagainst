"""What the figures behind the stove have in common: wood of matches, walnut, tin, wool, soot, and light that comes from below."""
from nest import *

STOVE = NEST | {
    'matchw': (R('8c6840', 'c89c68', 'ecc894', 'fce8c0', 'fff8e4'), .05, .05),
    'headm':  (R('54240c', '9c4c18', 'dc7c2c', 'f8ac58', 'fcd8a0'), .3, .04),        # the heads of matches are orange, red belongs to the cloth
    'flamem': (R('d86818', 'f89830', 'ffc454', 'ffe890', 'fffbd8'), .1, .0),
    'boxb':   (R('1c2c54', '34508c', '6484bc', 'a4c0e0', 'dcecfc'), .1, .04),
    'boxp':   (R('6c5a50', 'a89080', 'd8c4ac', 'f4e8d4', 'fffcf4'), .05, .05),
    'stripb': (R('241c28', '3c303c', '5c4c58', '7c6c78'), .02, .10),
    'walnut': (R('3c2018', '744430', 'a8704c', 'd4a078', 'f0ccA4'.lower()), .2, .07),
    'acorn':  (R('34281c', '64502c', '98803c', 'c8b060', 'e8dc98'), .1, .08),
    'tinm':   (R('343c58', '5c6884', '8c98b4', 'c0ccdc', 'f8fcff'), 1.2, .03),
    'skina':  (R('5c3430', '98604c', 'cc9470', 'ecc4a0', 'fce4cc'), .1, .05),
    'skinb':  (R('341c24', '5c3430', '8c5848', 'b88068', 'd8ac90'), .1, .05),
    'tealw':  (R('0c4450', '18747c', '34b0a8', '90ecd4', 'dcfcf0'), .1, .05),
    'plumw':  (R('34184c', '5c307c', '8c58b0', 'bc90d4', 'e4c4f0'), .1, .05),
    'mustw':  (R('5c3c14', '9c7424', 'd4a83c', 'f4d47c', 'fff0bc'), .05, .06),
    'leafw':  (R('1c3c28', '34683c', '64a054', 'a8d484', 'e0f4b8'), .1, .05),
    'navyw':  (R('14183c', '242c60', '3c4c8c', '6c80bc', 'a8b8e0'), .1, .05),
    'whitew': (R('8c8ca8', 'c4c4d8', 'ececf4', 'ffffff'), .1, .06),
    'sootw':  (R('0c0c1c', '1c1c34', '34344c', '5c5c78', '8c8ca4'), .1, .08),
}


def ball_eye(c, o, F, r=2.6, e='open', wet=0.):
    """An eye with a white, for whoever has only one."""
    if e in ('shut', 'glad'): [c.mark(o + F @ np.array([u, (.8 if e == 'glad' else -.8) * (1 - abs(u) / r), r]), INK, 12) for u in np.arange(-r, r + .1, .4)]; return
    c.blob(o, (r, r * 1.15, r * .8), 'whitew', R=F); [c.mark(o + F @ np.array([u - r * .25, v, r]), INK, 14) for u in np.arange(-r * .5, r * .55, .4) for v in np.arange(-r * .6, r * .65, .4) if np.hypot(u, v) < r * .6]


def pale_lids(c, h, e, gap, y=0., r=4., mat='whitew', w=.9):
    """Closed eyes for somebody dark: two light lines, bent up when glad."""
    k = 1.8 if e == 'glad' else -1.8; [c.tube([h(gap * s - r, y), h(gap * s, y + k), h(gap * s + r, y)], [w * .8, w, w * .8], mat) for s in (-1, 1)]
