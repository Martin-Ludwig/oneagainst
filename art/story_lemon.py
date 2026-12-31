"""The stills of the sixty-first act: a warm blue room, three bowls of lemon sorbet, and somebody who eats much too fast."""
from story_pinch import *
from story_rusk import _there_
import auntwinter, brainfreeze, coldspoon, lemonbits, scene_lemon as LE, smallcube, wim

for k_, v_ in LE.low.SEA.items(): story_evenfield.MATS.setdefault(k_, v_)


def box_(b=0): LE.low.SCRIPT = 'scene_lemon.py'; s = _there_('icebox', ''); return soft(s, b) if b else s
def aunt(an='idle', i=0, **kw): return foe(auntwinter, an, i, **kw)
def freeze(an='idle', i=0): return foe(brainfreeze, an, i)
def bit_(name, an='idle', **kw): f = {n: (q, F, w, h, ox, oy) for n, q, F, w, h, ox, oy in lemonbits.ALL}[name]; return f[0](kw or f[1][an][0])[0], f[4], f[3] - f[5]


def window_(s, x, y, w=140, h=150, dusk=False):
    """The window of the room, with snow outside."""
    X, Y = XY(); rect(s, x - w / 2 - 12, y - 12, x + w / 2 + 12, y + h + 12, E); rect(s, x - w / 2 - 9, y - 9, x + w / 2 + 9, y + h + 9, 'f4ecdc'); rect(s, x - w / 2 - 3, y - 3, x + w / 2 + 3, y + h + 3, E); m = (np.abs(X - x) < w / 2) & (Y > y) & (Y < y + h); s.a[m] = ramp(clip((Y - y) / h), [(0, '5c80bc'), (.7, 'a8cce8'), (1, 'd4ecfc')])[m]; l = y + h * .76 - 9 * np.sin((X - x) / 34); s.a[m & (Y > l)] = hx('ffffff'); s.a[m & (Y > l + 14)] = hx('dcecfa'); f32(s)
    r = np.random.default_rng(int(x)); [ell_(s, x + r.uniform(-.46, .46) * w, y + r.uniform(.05, .7) * h, q, q, 'ffffff') for q in r.choice((1.6, 2.4, 3), 26)]; rect(s, x - 3, y, x + 3, y + h, 'f4ecdc'); rect(s, x - w / 2, y + h * .46, x + w / 2, y + h * .46 + 6, 'f4ecdc'); rect(s, x - w / 2 - 18, y + h + 9, x + w / 2 + 18, y + h + 22, E); rect(s, x - w / 2 - 15, y + h + 12, x + w / 2 + 15, y + h + 19, 'fffaf0'); return f32(s)


def room_(win=(330, 40, 150, 150), door=None):
    """Aunt Winter's room in a warm blue: striped paper, a rug, a lamp that is always on."""
    s = Stage(); X, Y = XY(); s.a[:] = ramp(clip(Y / 290), [(0, '4c74a8'), (1, '7ca8cc')]); s.a[(X // 32) % 2 < 1] *= 1.07; m = (((X - 16) % 64 - 32) ** 2 + ((Y + 20 * ((X - 16) // 64 % 2)) % 56 - 28) ** 2 < 20) & (Y < 270); s.a[m] = hx('b4d4ec'); s.a[(Y > 262) & (Y < 290)] = hx('ecf0f4'); s.a[(np.abs(Y - 262) < 1.6) | (np.abs(Y - 290) < 1.6)] = hx(E); m = Y > 291; s.a[m] = ramp(clip((Y - 291) / 150), [(0, 'a87c5c'), (1, '6c4838')])[m]; s.a[m & (((Y - 291) % 24) < 1.8)] *= .78; f32(s)
    if win: window_(s, *win); s.glow(win[0], win[1] + 80, 190, 190, 'd4ecff', .25); f32(s)
    ell_(s, 320, 352, 290, 40, E); ell_(s, 320, 351, 286, 37, '3c6ca0'); ell_(s, 320, 350, 256, 30, 'dcecf8'); ell_(s, 320, 350, 244, 26, '5c90c0'); f32(s)
    if door:
        x, o = door; rect(s, x - 62, 66, x + 62, 312, E); rect(s, x - 59, 69, x + 59, 310, 'ecf4fc')
        if o: rect(s, x - 49, 79, x + 49, 310, E); m = (np.abs(X - x) < 46) & (Y > 82) & (Y < 310); s.a[m] = ramp(clip((Y - 82) / 228), [(0, 'c4e4fc'), (.6, 'f0faff'), (1, 'ffffff')])[m]; m = m & (X < x - 26); s.a[m] = hx('a4c4e4'); s.a[m & (X > x - 29)] = hx(E); f32(s); s.glow(x, 210, 120, 170, 'e8f8ff', .4); f32(s)
        else: rect(s, x - 49, 79, x + 49, 310, E); rect(s, x - 46, 82, x + 46, 307, 'c4dcf0'); ell_(s, x + 32, 204, 6, 6, E); ell_(s, x + 32, 204, 4, 4, 'f4c84c')
        [tri_(s, x - 59 + 14 * i, 69, 14, 10 + 7 * (i * 5 % 3)) for i in range(8)]
    s.glow(110, 60, 300, 240, 'ffdca0', .3); return f32(s)


def tri_(s, x, y, w, h): X, Y = XY(); s.a[(np.abs(X - x - w / 2) < w / 2 * (1 - (Y - y) / h)) & (Y >= y) & (Y < y + h)] = hx('ffffff'); return s
def cup_(s, x, y, full=True, k=2): pic(s, bit_('lemoncup', full=full), x, y, k); return f32(s)


def armchair(s, x, foot, k=1.):
    """The large blue one with a crocheted cloth."""
    B = lambda u0, v0, u1, v1, c, r=14: (rr(s, x + u0 * k, foot + v0 * k, x + u1 * k, foot + v1 * k, r * k + 3, E, 3), rr(s, x + u0 * k, foot + v0 * k, x + u1 * k, foot + v1 * k, r * k, c, 0)); B(-46, -128, 46, -20, '5c78b8', 26); B(-32, -118, 32, -52, '7c98d0', 18); B(-28, -120, 28, -92, 'f4f0ec', 8); B(-52, -52, 52, -10, '6c88c4', 10); B(-64, -74, -38, -4, '5c78b8', 12); B(38, -74, 64, -4, '5c78b8', 12); return f32(s)


def rr(s, x0, y0, x1, y1, r, c, g): X, Y = XY(); q = np.hypot(np.maximum(np.abs(X - (x0 + x1) / 2) - (x1 - x0) / 2 + r - g, 0), np.maximum(np.abs(Y - (y0 + y1) / 2) - (y1 - y0) / 2 + r - g, 0)); s.a[q < r] = hx(c)


# ---------------------------------------------------------------- her room
def lemon_may_not_hurry():
    """Snow outside the window, and three bowls on the table."""
    s = room_(); pic(s, aunt('kind', 0), 520, 322, 2); pic(s, rn('rest', 1), 78, 326, 3); pic(s, tn('rest', 1), 200, 328, 3); table_edge(s, 300); [cup_(s, x, 340) for x in (262, 340, 418)]; return done(f32(s))


def lemon_i_can_taste_it():
    """She stands there with a spoon and pauses."""
    s = room_((420, 40, 150, 150)); s.a = s.a * .97; f32(s); pic(s, aunt('kind', 0), 530, 322, 2); pic(s, rn('rest', 1, handR=(13, 27, 8)), 220, 332, 4); table_edge(s, 300); pic(s, bit_('lemonspoon'), 330, 210, 2); cup_(s, 330, 340); cup_(s, 160, 340); return done(f32(s))


def lemon_all_at_once():
    """He has emptied his bowl in one go, and holds his head with both hands."""
    s = room_((500, 40, 130, 150)); pic(s, tn('rest', 1, handR=(1, 55, 13), handL=(1, 55, -13), elbowR=(-.2, .3, 1.), elbowL=(-.2, .3, -1.), eyes='shut', lean=6, nod=-12), 300, 330, 4); [finger_(s, [(x, y), (x + a, y - 9), (x + b, y - 24)], 5.4, HIS2) for x, y, a, b in ((266, 108, -5, -9), (275, 105, -1, -1), (284, 108, 4, 8))]; finger_(s, [(275, 116), (275, 106)], 11, HIS2); [finger_(s, [(352 + 2 * i, 66 + 11 * i), (334 + 2 * i, 62 + 11 * i)], 5.2, HIS2) for i in range(3)]; table_edge(s, 300); cup_(s, 440, 350, False, 3); X, Y = XY(); [s.a.__setitem__(seg(X, Y, p, q) < 2.4, hx('e8f8ff')) for p, q in (((196, 60), (218, 76)), ((190, 98), (214, 102)), ((394, 48), (374, 62)), ((394, 92), (372, 94)))]; return done(f32(s))


def lemon_much_too_fast():
    """Beside the armchair stands an icicle with a headband."""
    s = room_((330, 34, 130, 140)); armchair(s, 560, 330, 1.1); pic(s, freeze('talk', 0), 430, 344, 2); pic(s, rn('rest', 1), 78, 346, 3); pic(s, tn('rest', 1), 200, 348, 3); return done(f32(s))


def lemon_the_open_icebox():
    """He goes into the icebox and leaves the door open."""
    s = room_((230, 40, 120, 140), (560, True)); pic(s, freeze('opens', 0), 436, 338, 2); pic(s, rn('rest', 1), 78, 346, 3); pic(s, tn('rest', 1), 206, 348, 3); return done(f32(s))


def lemon_could_you_listen():
    s = box_(1); pic(s, foe(smallcube, 'idle', 0), 440, 342, 3); pic(s, tn('rest', 1), 78, 348, 3); pic(s, rn('rest', 1), 206, 346, 3); return done(f32(s))


# ---------------------------------------------------------------- afterwards
def lemon_three_spoons():
    """Three at the window, each with a spoon."""
    s = room_((320, 24, 190, 160)); pic(s, aunt('kind', 0), 520, 322, 2); pic(s, rn('rest', 1), 90, 326, 3); pic(s, tn('rest', 1), 214, 328, 3); table_edge(s, 300)
    for x, k in ((96, 1), (246, 1), (420, 1)): cup_(s, x, 350); pic(s, bit_('lemonspoon'), x + 44, 332, 2)
    return done(f32(s))


def lemon_not_on_her_list():
    s = room_((330, 34, 130, 140)); armchair(s, 320, 326, .9); pic(s, aunt('idle', 0), 500, 344, 2); pic(s, rn('rest', 1), 78, 346, 3); pic(s, tn('rest', 1), 206, 348, 3); return done(f32(s))


def lemon_i_hold_it_open():
    """She stands at the door and holds it open."""
    s = room_((210, 40, 130, 140), (392, True)); pic(s, aunt('hold', 0, worry=0., eyes='glad'), 528, 344, 2); pic(s, tn('rest', 1), 78, 348, 3); pic(s, rn('rest', 1), 206, 346, 3); return done(f32(s))


def lemon_logbook():
    """Nothing much happened, and it took all day."""
    s = paper_(Stage()); s.a = s.a * .95; f32(s); [write(s, t, 84, 104 + 54 * i, 11, '3c4c8c', 611 + i, k=2.2) for i, t in enumerate(('Nothing much happened,', 'and it took all day.'))]; cup_(s, 506, 330, False, 3); return end_page(f32(s))


def lemon_the_fourth_course(): return menu(4)


def halves(s, x, y, bite=False):
    """A box with two halves of cheese bread. One has a bite in it."""
    rect(s, x - 40, y - 22, x + 40, y + 8, E); rect(s, x - 37, y - 19, x + 37, y + 5, '7c9cc0'); rect(s, x - 37, y - 19, x + 37, y - 14, 'c4d8ec'); rect(s, x - 40, y - 10, x + 40, y - 7, E); rect(s, x - 7, y - 13, x + 7, y - 2, E); rect(s, x - 4, y - 10, x + 4, y - 5, 'f0c450'); return f32(s)


def lemon_tastes_of_tin():
    """A slope in the evening. He packs lunch boxes, has bitten into one half and stops chewing."""
    s = Stage(); X, Y = XY(); s.a[:] = ramp(clip(Y / 250 + .08 * (noise(480, 640, 90, 3, 63) - .5)), [(0, '34406c'), (.55, 'a47ca0'), (1, 'fcc490')]); f32(s)
    for y, a, c, q in ((190, 26, '6c7cb0', 1), (236, 18, '8ca0cc', 2)): s.a[Y > y - a * np.sin(X / 90 + q)] = hx(c)
    l = 286 - .10 * (X - 320) + 5 * np.sin(X / 60); m = Y > l; s.a[m] = ramp(clip((Y - l) / 130), [(0, 'f4ecf8'), (1, '8c94c4')])[m]; s.a[np.abs(Y - l) < 1.6] = hx('ffffff'); f32(s); s.glow(330, 250, 260, 150, 'ffd8a0', .3); f32(s)
    pic(s, foe(wim, 'offers', 0, la=(-13, 47, 19), eyes='wide', brow=1.5, look_=-.6), 360, 342, 3); [halves(s, x, y) for x, y in ((150, 330), (150, 302), (236, 336), (520, 326))]; return done(f32(s))


ORDER = 'may_not_hurry:nicht-eilen i_can_taste_it:ich-schmecke-es all_at_once:auf-einmal much_too_fast:viel-zu-schnell the_open_icebox:das-offene-eisfach could_you_listen:hoerst-du-zu three_spoons:drei-loeffel not_on_her_list:nicht-auf-der-liste i_hold_it_open:ich-halte-sie-auf logbook:logbuch the_fourth_course:der-vierte-gang tastes_of_tin:schmeckt-nach-blech'
SCENES = {f'lemon_{a}': b for a, b in (q.split(':') for q in ORDER.split())}
NAMES = {n: n for n in SCENES}


if __name__ == '__main__':
    import sys
    for n in sys.argv[1:] or SCENES: globals()[n]().save(NAMES[n])
