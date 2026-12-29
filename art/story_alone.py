"""The stills of the thirty-first act: thirty boats around somebody who is fine, and on Thursday two bowls.

Where she lives everything stands with much room around it. Out on the boats it is full and warm and loud."""
from story_slice import *
from story_low import child
from story_peak import scout
import deckhand, emil, goose, map_quietside as MQ, philippa, scene_alone as SA

for m_ in (goose, philippa): story_evenfield.MATS |= {k: v for k, v in m_.MATS.items() if k not in story_evenfield.MATS}
DUSKY = np.array([.80, .74, .92], np.float32)


def phil(an='looks', i=0, **kw): return foe(philippa, an, i, **kw)
def goose_(an='idle', i=0, **kw): return foe(goose, an, i, **kw)
def hand_(an='idle', i=0, **kw): return foe(deckhand, an, i, **kw)
def pia(prop='bucket'): return child(prop)
def emil_(an='idle', i=0): return foe(emil, an, i)
def thing(fn, *a): i, ox, oy = fn(*a); return i, ox, oy


def lake(s, y=150, night_=False, seed=3):
    """Water up to the horizon. It is so quiet that one can hear a piano across it."""
    yy, xx = grid(); X, Y = xx // 2 * 2, yy // 2 * 2; n = noise(480, 640, 90, 3, seed) - .5; t = (Y - y) / (340 - y)
    s.a[:] = ramp(clip(Y / y + .12 * n), [(0, '141c48'), (.7, '2c3c78'), (1, '5468a4')] if night_ else [(0, '8cb0dc'), (.6, 'c8dcf0'), (1, 'fcecdc')]); m = Y > y - 10 - 8 * np.sin(X / 70) - 4 * np.sin(X / 23); s.a[m] = hx('34487c' if night_ else 'ccd8ec')
    m = Y > y; s.a[m] = ramp(clip(t + .10 * n), [(0, '5470ac'), (.4, '34508c'), (1, '1c2c60')] if night_ else [(0, 'c8e4f0'), (.4, '8cbcdc'), (1, '5c94c4')])[m]; w = m & (np.sin(np.clip(t, 0, 2) ** .7 * 44 + 1.5 * np.sin(X / 47) + 2 * n) > .90); s.a[w] = s.a[w] * .5 + hx('8ca4d8' if night_ else 'eef8fc') * .5; return f32(s)


def island(s, x, y, k=3, light=0., tint=None):
    """The whole of it: a house, a tree, a chair."""
    yy, xx = grid(); X, Y = xx // 2 * 2, yy // 2 * 2; q = np.hypot((X - x) / (46 * k), (Y - y + 2 * k) / (11 * k)); s.a[(q < 1.08)] = hx('b8d4ec') * (tint if tint is not None else 1); m = q < 1; s.a[m] = ramp(clip(.86 - (Y - y + 2 * k) / (26 * k)), [(0, 'a4b4dc'), (.5, 'dce4f8'), (1, 'fcfcff')])[m] * (tint if tint is not None else 1); f32(s)
    big(s, thing(MQ.tree_), x - 22 * k, y + 1 * k, k, tint=tint); big(s, thing(MQ.cabin), x + 16 * k, y + 2 * k, k, tint=tint); f32(s); light and (s.glow(x + 12 * k, y - 8 * k, 46 * k, 36 * k, 'ffc860', light), f32(s)); return s


def potboat(s, x, y, k, i, pot=True, tint=1.): yy, xx = grid(); keep = (SA.XX, SA.YY); q = int(max(2, k * 1.6)) ; SA.XX, SA.YY = xx // q * q, yy // q * q; SA.boat(s.a, x, y, k, i, pot); SA.XX, SA.YY = keep; f32(s); pot and steam(s, x, y - 19 * k, 2 if k > 1.4 else 1, 3); return s


def shore(s, y=300, warm=False):
    yy, xx = grid(); X, Y = xx // 2 * 2, yy // 2 * 2; n = noise(480, 640, 60, 3, 11) - .5; t = y + 5 * np.sin(X / 60) + 3 * np.sin(X / 23); m = Y > t; s.a[m] = ramp(clip(.92 - (Y - y) / 120 + .2 * n), [(0, '7888c0'), (.5, 'b8c4e4'), (1, 'f4f6ff')])[m]; s.a[(Y > t - 3) & (Y <= t + 1)] = hx('fcfeff'); return f32(s)


def staging(s, y=286):
    """The landing stage: planks, and snow in the joints."""
    yy, xx = grid(); X, Y = xx // 2 * 2, yy // 2 * 2; n = noise(480, 640, 30, 3, 12) - .5; m = Y > y; row = np.floor((Y - y) / 20); s.a[m] = ramp(clip(.72 + .10 * np.sin(row * 7) + .16 * n - (Y - y) / 300), [(0, '3c3848'), (.5, '7c7080'), (1, 'bcaca8')])[m]; s.a[m & ((Y - y) % 20 < 3)] *= .6; rect(s, 0, y - 4, 640, y + 4, 'ece8f4'); return f32(s)


def parlour(piano=False, **kw): return f32(place('oneroom', rays=.35, show=NONE, **({} if piano else {'far': 'oneroom_philippa_far'}), **kw))


# ---------------------------------------------------------------- thirty boats

def alone_island():
    """An island with a house, a tree and one chair. There is nothing else on it, and that is not a mistake."""
    s = lake(Stage(), 140); island(s, 410, 216, 3); shore(s, 284); big(s, riva('rest', 1), 92, 340, 3); big(s, tau('rest', 1), 196, 342, 3); return done(f32(s))


def alone_ring_of_pots():
    """All around it lie boats, and in every one of them somebody has cooked."""
    s = lake(Stage(), 118); island(s, 330, 158, 2)
    for i, (x, y, k) in enumerate([(x, 130 + (j % 2) * 5, .7) for j, x in enumerate(range(20, 640, 44)) if not 236 < x < 420] + [(60, 150, 1.1), (150, 136, .9), (520, 138, .9), (600, 152, 1.1), (30, 196, 1.7), (610, 200, 1.7), (130, 232, 2.1), (330, 248, 2.3), (520, 236, 2.1)]): potboat(s, x, y, k, i)
    staging(s, 290); big(s, riva('rest', 1), 84, 340, 3); big(s, tau('rest', 1, nod=-4), 186, 342, 3); big(s, hand_('idle', 1), 520, 342, 3); return done(f32(s))


def alone_take_a_number():
    """He has drawn a number. It is not the lowest."""
    s = lake(Stage(), 96); s.a = blurred(s.a, 3); f32(s); staging(s, 250); s.a = s.a * .92; f32(s); big(s, tau('rest', 1, nod=8), 176, 372, 5); f32(s); yy, xx = grid(); a = np.radians(7); X, Y = xx // 2 * 2 + 1, yy // 2 * 2 + 1; U, V = (X - 452) * np.cos(a) + (Y - 176) * np.sin(a), -(X - 452) * np.sin(a) + (Y - 176) * np.cos(a)
    q = lambda g: (np.abs(U) < 92 + g) & (np.abs(V) < 122 + g) & (V > -122 - g + 7 * np.abs((U / 12) % 2 - 1)); s.a[np.roll(q(4), (10, 8), (0, 1))] *= .6; s.a[q(5)] = hx('3c2c48'); s.a[q(0)] = hx('fcf0d0'); s.a[q(-10) & ~q(-14)] = hx('c890a8'); f32(s); D = {'3': ('1110', '0001', '0110', '0001', '1110'), '1': ('010', '110', '010', '010', '111')}
    for ch, x0 in (('3', -66), ('1', 20)):
        for j, row in enumerate(D[ch]):
            for i, on in enumerate(row):
                if on == '1': s.a[(np.abs(U - x0 - 9 - 18 * i) < 9.6) & (np.abs(V + 44 - 24 * j) < 12.6)] = hx('4c3458')
    [s.a.__setitem__((np.abs(U) < w) & (np.abs(V - y) < 2.4), hx('a894a8')) for y, w in ((-82, 40), (88, 56))]; return done(f32(s))


def palm(s, x, y, k, skin=('8c5434', 'e8b088', 'fcdcb8'), cuff='34a49c', flat=True):
    """A hand from above that lies on something. The fingers point to the left."""
    yy, xx = grid(); q = 3; X, Y = xx // q * q + 1, yy // q * q + 1; T = [((0, 0), (62, 6), 21)] + [((-8, -15 + 10.5 * i), (-(44, 54, 51, 38)[i], -21 + 13 * i), 6.4) for i in range(4)] + [((12, 17), (-14, 42), 7)]
    P = lambda t: (x + t[0] * k, y + t[1] * k); d = [seg(X, Y, P(a), P(b)) - r * k for a, b, r in T]; m = np.min(d, 0); s.a[np.roll(m < 2, (6, 5), (0, 1)) & (m > 3)] *= .72; s.a[m < 3.4] = hx('3c2030'); s.a[m < 0] = hx(skin[1])
    for e, (a, b, r) in zip(d, T): s.a[(e < 0) & (e > -2.6) & (Y > y - 30 * k)] = s.a[(e < 0) & (e > -2.6) & (Y > y - 30 * k)] * .86; lit = (seg(X, Y - 0 * k, np.subtract(P(a), (0, r * k * .35)), np.subtract(P(b), (0, r * k * .35))) < r * k * .42); s.a[lit & (m < -2)] = hx(skin[2])
    [s.a.__setitem__(np.hypot((X - P(b)[0] - 1) / (4.2 * k), (Y - P(b)[1] + 1) / (3 * k)) < 1, hx('fff0e0')) for _, b, r in T[1:]]
    c = lambda g: (X > x + 58 * k - g) & (np.abs(Y - y - 6 * k - (X - x - 60 * k) * .08) < 25 * k + g + (X - x - 58 * k) * .10); s.a[c(4)] = hx('1c2438'); s.a[c(0)] = hx(cuff); s.a[c(0) & (Y > y + 18 * k)] *= .8; s.a[c(0) & (X < x + 68 * k)] = hx('f4ecd8'); return f32(s)


def alone_snowless_bench():
    """On every bench there is snow, only not on this one. She lays her own hand on it."""
    s = Stage(); yy, xx = grid(); X, Y = xx // 2 * 2 + 1, yy // 2 * 2 + 1; n = noise(480, 640, 50, 3, 6) - .5; s.a[:] = ramp(clip(.5 + .3 * n), [(0, '2c4878'), (1, '6c9cc8')]); hull = np.abs(Y - 180) < 172 - ((X - 320) / 420) ** 2 * 120; s.a[np.abs(Y - 180) < 182 - ((X - 320) / 420) ** 2 * 120] = hx('2c2438'); s.a[hull] = hx('d0a070'); inn = np.abs(Y - 180) < 152 - ((X - 320) / 420) ** 2 * 120; s.a[inn] = ramp(clip(.56 + .16 * n + .05 * (np.floor(Y / 34) % 2)), [(0, '4c3440'), (.6, '845c50'), (1, 'b08468')])[inn]; s.a[inn & (Y % 34 < 3)] *= .7
    for x0, x1, clear in ((-20, 74, False), (208, 420, True), (556, 660, False)):
        b = (X > x0) & (X < x1) & hull; s.a[(X > x0 + 8) & (X < x1 + 14) & inn] *= .72; s.a[b] = (hx('c8946c') * (1 + .16 * n + .05 * np.sin(Y / 9 + 3 * n))[..., None])[b]; s.a[b & ((X < x0 + 4) | (X > x1 - 5))] = hx('7c5444'); s.a[b & (np.abs(X - (x0 + x1) / 2) < 1.6)] = hx('946450')
        if not clear: w = (X > x0 + 6 + 5 * np.sin(Y / 14)) & (X < x1 - 6 + 6 * np.sin(Y / 17 + 1)) & (np.abs(Y - 180) < 146); s.a[w] = hx('eef2ff'); s.a[w & (X > x1 - 18 + 6 * np.sin(Y / 17))] = hx('b8c8ec')
        else:
            for sg in (-1, 1): w = b & (sg * (Y - 180) > 122 + 7 * np.sin(X / 13 + sg)); s.a[w] = hx('eef2ff')
    f32(s); palm(s, 338, 176, 1.7); return done(f32(s))


def alone_all_night():
    """That is how it must have been: one boat right at the back, and in the house a light and music."""
    s = lake(Stage(), 128, True); yy, xx = grid(); r = np.random.default_rng(3); [s.a.__setitem__(np.abs(xx // 2 * 2 - x) + np.abs(yy // 2 * 2 - y) < q, hx('f4f0ff')) for x, y, q in zip(r.uniform(0, 640, 46), r.uniform(0, 104, 46), r.uniform(2, 4.4, 46))]; N_ = np.array([.44, .48, .78], np.float32); island(s, 440, 172, 2, .5, N_)
    for y in range(180, 262, 6): w = 16 + (y - 180) * .16 + 5 * np.sin(y); rect(s, 466 - w, y, 466 + w, y + 3, 'e8b868')
    f32(s); s.glow(466, 220, 90, 110, 'ffc060', .22); f32(s)
    for i, (x, y, q) in enumerate(((420, 98, 1), (386, 84, 1), (344, 90, 1))): rect(s, x, y, x + 8, y + 6, 'f8d068'); rect(s, x + 6, y - 18, x + 8, y + 4, 'f8d068'); rect(s, x + 6, y - 18, x + 13, y - 14, 'f8d068')
    f32(s); im, ox, oy = scout(); im = im[:int(im.shape[0] * .66)]; im = im.copy(); big(s, (im, ox, im.shape[0]), 176, 284, 2, tint=np.array([.34, .38, .62], np.float32)); f32(s); keep = s.a.copy(); potboat(s, 176, 272, 4.6, 4, False); m = np.abs(s.a - keep).max(-1) > .01; s.a[m] = s.a[m] * np.array([.36, .40, .66], np.float32); return done(f32(s))


# ---------------------------------------------------------------- one room

def alone_at_the_piano():
    """What has happened to her? She has had breakfast."""
    s = parlour(); big(s, riva('rest', 1), 72, 340, 3); big(s, tau('rest', 1, nod=-4), 176, 342, 3); big(s, phil('looks', 1), 440, 338, 2); return done(f32(s))


def alone_a_letter():
    """There was indeed a letter. There is a loaf on it."""
    s = parlour(); s.a = s.a * .62; f32(s); s.glow(330, 170, 420, 320, 'ffe8b8', .26); f32(s); yy, xx = grid(); a = np.radians(-5); X, Y = xx // 2 * 2 + 1, yy // 2 * 2 + 1; U, V = (X - 330) * np.cos(a) + (Y - 176) * np.sin(a), -(X - 330) * np.sin(a) + (Y - 176) * np.cos(a); n = noise(480, 640, 12, 3, 5) - .5
    q = lambda g: (np.abs(U) < 168 + g) & (np.abs(V) < 142 + g); s.a[np.roll(q(3), (10, 8), (0, 1))] *= .55; s.a[q(4)] = hx('3c2430'); m = q(0); s.a[m] = (hx('fff4d8') * (1 + .06 * n)[..., None])[m]; [s.a.__setitem__(m & (np.abs(V - v) < 1.4), hx('dcc8a4')) for v in (-46, 48)]; ink = hx('5c4c78')
    L = np.hypot((U + 62) / 66, (V + 62) / 34); body_ = (L < 1) & (V < -46) | (np.abs(U + 62) < 62) & (V >= -50) & (V < -24); s.a[(np.hypot((U + 62) / 70, (V + 62) / 38) < 1) & (V < -46) | (np.abs(U + 62) < 66) & (V >= -50) & (V < -20)] = ink; s.a[body_] = hx('d8944c'); s.a[body_ & (V < -66)] = hx('ecb870'); [s.a.__setitem__(body_ & (np.abs(U + 62 - x - (V + 62) * .5) < 3), hx('fce4b0')) for x in (-30, 0, 30)]
    for v, w in ((-104, 90), (-92, 70), (-80, 84), (-20, 40), (6, 280), (22, 250), (38, 286), (62, 270), (78, 290), (94, 180)): x0 = 26 if v < 0 else -146; s.a[(U > x0) & (U < x0 + w) & (np.abs(V - v + 1.6 * np.sin(U / 7)) < 2) & (np.sin(U / 17 + v) > -.9)] = ink
    return done(f32(s))


def alone_right_length():
    """She nods. It was exactly long enough."""
    s = parlour(); s.glow(456, 160, 280, 300, 'ffe8b8', .18); f32(s); big(s, phil('nods', 0), 460, 336, 2); big(s, tau('rest', 1, nod=6), 206, 342, 4); big(s, riva('rest', 1, nod=4), 78, 340, 4); return done(f32(s))


def alone_he_looked_back():
    """Through her window she saw him go. Twice he turned round."""
    s = lake(Stage(), 150, True); s.a = s.a * np.array((1.3, 1.02, 1.0), np.float32); f32(s); yy, xx = grid(); X, Y = xx // 2 * 2 + 1, yy // 2 * 2 + 1; s.glow(330, 150, 420, 90, 'f8a890', .55); f32(s)
    for i in range(5): m = (np.abs(Y - 206 - 13 * i) < 1.6) & (np.abs(X - 408 - 0 * i) < 34 + 20 * i) & (np.sin(X / 9 + i * 2) > -.5); s.a[m] = hx('c8a8c8')
    im, ox, oy = scout(); im = im[:int(im.shape[0] * .62)]; big(s, (im, ox, im.shape[0]), 408, 198, 1, tint=np.array([.24, .22, .42], np.float32)); f32(s); keep = s.a.copy(); potboat(s, 408, 194, 2.2, 4, False); m = np.abs(s.a - keep).max(-1) > .01; s.a[m] = hx('342c58'); f32(s)
    fr = lambda g: (np.abs(X - 320) > 196 - g) | (Y < 34 + g) | (Y > 268 - g); s.a[fr(0)] = hx('4c3444'); s.a[fr(-6)] = hx('a87c64'); s.a[fr(-14)] = hx('5c3c44'); rect(s, 314, 34, 326, 268, 'a87c64'); rect(s, 314, 34, 317, 268, 'd0a484'); rect(s, 124, 118, 516, 126, 'a87c64'); n = noise(480, 640, 60, 3, 5) - .5; w = (np.abs(X - 320) > 212) | (Y < 18) | (Y > 286); s.a[w] = ramp(clip(.42 + .2 * n), [(0, '34443c'), (1, '64806c')])[w]; f32(s)
    for x0, x1 in ((72, 140), (500, 568)): u = (X - x0) / (x1 - x0); m = (u > 0) & (u < 1) & (Y > 4) & (Y < 300 + 5 * np.sin(X / 6)); s.a[m] = ramp(clip(.42 + .24 * np.sin(u * 16) + .1 * n), [(0, '3c2c4c'), (.6, '7c6088'), (1, 'a88cac')])[m]
    rect(s, 40, 0, 600, 10, '5c3c34'); rect(s, 112, 268, 528, 284, 'c89c78'); rect(s, 112, 280, 528, 286, '4c3444'); return done(f32(s))


def alone_tired():
    """Now she is tired, and nothing has become better by it."""
    s = parlour(); s.a = s.a * np.array((.70, .72, .92), np.float32); f32(s); big(s, phil('down', 3, sleep=-1.), 440, 338, 2, tint=np.array([.84, .86, 1.], np.float32)); big(s, riva('rest', 1, nod=12), 72, 340, 3, tint=np.array([.86, .88, 1.], np.float32)); big(s, tau('rest', 1, nod=14), 176, 342, 3, tint=np.array([.86, .88, 1.], np.float32)); return done(f32(s))


# ---------------------------------------------------------------- out on the water again

def alone_empty_boat_talk():
    """She points to the boat beside hers. Nobody sits in it."""
    s = lake(Stage(), 124); island(s, 470, 160, 2); potboat(s, 440, 250, 5., 4, False); staging(s, 292); big(s, riva('rest', 1), 68, 340, 3); big(s, tau('rest', 1), 166, 342, 3); big(s, pia('up'), 282, 342, 3); return done(f32(s))


def alone_go_home():
    """She is fine, and they may all go home. Only: thirty casseroles."""
    s = lake(Stage(), 118); island(s, 330, 156, 2); [potboat(s, x, y, k, i) for i, (x, y, k) in enumerate(((80, 200, 1.7), (560, 206, 1.7), (330, 238, 2.2)))]; staging(s, 290); big(s, tau('rest', 1), 78, 342, 3); big(s, riva('rest', 1, nod=-4), 180, 340, 3)
    for i, (x, y) in enumerate(((560, 340), (610, 340), (586, 296))): big(s, prop(SA.pots, 2 + i % 2 if y > 300 else 2), x, y, 2)
    f32(s); big(s, hand_('hurt', 1), 458, 342, 3); return done(f32(s))


def alone_towel():
    """Of thirty-one people one has brought a question, and a towel."""
    s = lake(Stage(), 126); yy, xx = grid(); X, Y = xx // 2 * 2 + 1, yy // 2 * 2 + 1; shore(s, 268); rect(s, 340, 0, 640, 300, '34242c'); rect(s, 346, 0, 640, 300, '94685a'); [rect(s, 346, y, 640, y + 3, '6c4844') for y in range(18, 300, 26)]; rect(s, 414, 40, 560, 302, '34242c'); rect(s, 420, 46, 554, 302, 'fce0a0'); rect(s, 326, 296, 640, 312, 'f4f6ff'); rect(s, 326, 308, 640, 314, 'a4b4dc'); f32(s); s.glow(488, 170, 200, 260, 'ffd890', .30); f32(s)
    big(s, phil('stands', 0), 506, 306, 2); f32(s); big(s, pia('up'), 268, 342, 3); f32(s); m = (np.abs(X - 312 - 3 * np.sin(Y / 9)) < 17) & (Y > 226) & (Y < 300); s.a[(np.abs(X - 312 - 3 * np.sin(Y / 9)) < 20) & (Y > 223) & (Y < 303)] = hx('2c3458'); s.a[m] = hx('9cd0e8'); s.a[m & ((Y // 12) % 3 == 0)] = hx('fcfcff'); f32(s); big(s, riva('rest', 1), 62, 340, 3); big(s, tau('rest', 1), 150, 342, 3) ; return done(f32(s))


def alone_why_doesnt_he():
    """From the shore one still sees the light in her window, and beside it the boat that belongs to nobody."""
    s = lake(Stage(), 140); s.a = s.a * np.array((1.02, .82, .92), np.float32); f32(s); s.glow(400, 130, 420, 120, 'ffb890', .4); f32(s); island(s, 430, 200, 2, .5, np.array([.92, .80, .94], np.float32)); potboat(s, 340, 258, 3.2, 4, False); shore(s, 288); s.a[288:] = s.a[288:] * np.array((.86, .78, .94), np.float32); f32(s); big(s, riva('sit', 0, nod=-4), 104, 344, 3, tint=np.array([1., .88, .94], np.float32)); big(s, tau('sit', 0, nod=-8), 214, 346, 3, tint=np.array([1., .88, .94], np.float32)); return done(f32(s))


def alone_logbook():
    s, pen = page(('One lady, and', 'nothing was', 'wrong.', '', 'We asked the', 'wrong question', 'all day.'), size=10.2, seed=9, gap=32)
    pen([(118, 190), (150, 176), (240, 174), (282, 190)]); pen([(196, 176), (196, 140), (246, 140), (246, 175)]); pen([(188, 144), (221, 118), (254, 144)], 'a87848'); pen([(208, 176), (208, 154), (222, 154), (222, 176)]); pen([(230, 150), (240, 150), (240, 160), (230, 160), (230, 150)]); pen([(152, 176), (152, 144), (142, 130)]); pen([(152, 150), (164, 132)]); pen(ring_(141, 124, 9)); pen(ring_(165, 125, 9)); pen(ring_(153, 116, 9)); pen([(166, 176), (166, 168), (176, 168), (176, 158)], 'a87848'); pen([(176, 168), (176, 176)], 'a87848')
    for i, a in enumerate(np.linspace(.25, 2.9, 7)): x, y = 200 + 92 * np.cos(a), 214 + 44 * np.sin(a); pen([(x - 13, y - 4), (x - 8, y + 6), (x + 8, y + 6), (x + 13, y - 4), (x - 13, y - 4)]); pen([(x - 4, y - 5), (x - 4, y - 11), (x + 4, y - 11), (x + 4, y - 5)], 'a87848')
    return end_page(s)


# ---------------------------------------------------------------- Thursday

def alone_friday_is_fine():
    """He has found his house, but not its door. On Friday is early enough."""
    s = f32(kitchen(None, .34)); big(s, lookout(), 470, 342, 3, True); big(s, tau('rest', 1), 236, 342, 4); return done(f32(s))


def alone_two_bowls():
    """She is cooking for two. He knows who is coming."""
    s = f32(kitchen(None, .24)); s.a = s.a * np.array((.78, .66, .70), np.float32); f32(s); s.glow(500, 210, 300, 260, 'ff9c48', .30); f32(s); big(s, riva('rest', 1), 282, 340, 4, tint=WARMTH); big(s, tau('rest', 1, nod=-4), 100, 342, 4, tint=WARMTH); f32(s); rect(s, 470, 252, 620, 262, 'e4b484'); rect(s, 470, 262, 620, 266, '5c3834'); [rect(s, x, 266, x + 7, 340, '5c3834') for x in (480, 604)]; bowl(s, 510, 252, .9, '34a49c', False); bowl(s, 580, 252, .9, 'c04c58', False); return done(f32(s))


def alone_moon():
    """All of them stand on the deck on tiptoe and look at the moon, which has never been so interesting."""
    s = f32(night(300, 5, False)); s.a = s.a * .94; yy, xx = grid(); X, Y = xx // 2 * 2, yy // 2 * 2; r = np.random.default_rng(8); [s.a.__setitem__(np.abs(X - x) + np.abs(Y - y) < q, hx('f4f0ff')) for x, y, q in zip(r.uniform(0, 640, 54), r.uniform(0, 220, 54), r.uniform(2, 4.4, 54))]; f32(s); s.glow(486, 84, 240, 230, 'c8d8ff', .36); m = np.hypot(X - 486, Y - 84) < 46; s.a[m] = hx('fff8e0'); [s.a.__setitem__(np.hypot(X - x, Y - y) < q, hx('ece0c4')) for x, y, q in ((470, 74, 9), (500, 98, 12), (496, 66, 5))]
    top = 282 + .0007 * (xx - 330) ** 2; m = yy > top; s.a[m] = ramp(clip(.6 - (yy - top) / 90), [(0, '2c2c50'), (1, '6c7ca8')])[m]; s.a[m & ((yy - top) < 5)] = hx('c8643c'); s.a[m & ((xx + 20) % 90 < 3)] *= .7; f32(s); d = np.hypot((X - 226), (Y - 318)); s.a[d < 30] = hx('241c34'); s.a[d < 25] = hx('ffc870'); s.a[(d < 25) & (np.abs(X - 226) < 2)] = hx('5c3834'); f32(s); s.glow(226, 312, 130, 80, 'ffb050', .4); f32(s)
    L_ = ((lookout('sing'), 78, 292, 3), (trader(), 188, 286, 3), (smith(), 396, 284, 3), (emil_('stand'), 294, 284, 3)); [(big(s, i, x, y, k, tint=COOL), f32(s)) for i, x, y, k in L_]; return done(f32(s))


def alone_salt_in_the_middle():
    """One lamp, two bowls, the salt in the middle. They talk, and nobody hears them."""
    s = Stage(); yy, xx = grid(); X, Y = xx // 2 * 2 + 1, yy // 2 * 2 + 1; k = f32(kitchen(None, .10)); s.a = blurred(k.a, 4) * np.array((.30, .24, .36), np.float32); f32(s); s.glow(320, 178, 420, 330, 'ffb458', .50); f32(s)
    big(s, riva('sit', 0, nod=2), 116, 380, 6, tint=np.array([1.08, .92, .78], np.float32)); big(s, tau('sit', 0, nod=2), 524, 388, 6, True, tint=np.array([1.08, .92, .78], np.float32)); f32(s)
    table_edge(s, 262, ('4c2c30', 'a86c44', 'f0bc78')); s.a[262:] *= .92; e = np.hypot((X - 320) / 300, (Y - 270) / 80); s.a[262:] = s.a[262:] * (clip(1.16 - .55 * e)[..., None] ** 1)[262:]; f32(s)
    bowl(s, 214, 316, 1.5, '34a49c'); bowl(s, 426, 316, 1.5, 'c04c58'); steam(s, 214, 272, 2, 4); steam(s, 426, 272, 2, 4); m = (np.abs(X - 320) < 11 - (314 - Y) * .10) & (Y > 280) & (Y < 316); s.a[(np.abs(X - 320) < 14 - (314 - Y) * .10) & (Y > 272) & (Y < 319)] = hx('241c34'); s.a[m] = hx('e4f0fc'); s.a[m & (Y > 292)] = hx('ffffff'); s.a[m & (X > 325)] = hx('b4c8e4'); rect(s, 313, 274, 327, 282, 'a4b0c8')
    rect(s, 318, 0, 322, 58, '241c34'); q = (Y > 56) & (Y < 96) & (np.abs(X - 320) < 14 + (Y - 56) * .85); s.a[(Y > 53) & (Y < 99) & (np.abs(X - 320) < 18 + (Y - 56) * .85)] = hx('241c34'); s.a[q] = hx('d89838'); s.a[q & (X < 312)] = hx('f0b858'); q = np.hypot(X - 320, Y - 99) < 12; s.a[q] = hx('fff8d8'); f32(s); s.glow(320, 108, 120, 110, 'fff0b8', .60); f32(s); s.glow(320, 230, 300, 160, 'ffcc78', .30); return done(f32(s))


def boot(s, x, y, k, left, hole=False, ang=0., col='6c84c0'):
    """A print in the snow, from above, the toes up."""
    yy, xx = grid(); X, Y = xx // 2 * 2 + 1., yy // 2 * 2 + 1.; a = np.radians(ang); U, V = ((X - x) * np.cos(a) + (Y - y) * np.sin(a)) / k, (-(X - x) * np.sin(a) + (Y - y) * np.cos(a)) / k; U = U * (-1 if left else 1); sole = lambda g: (np.hypot((U + .6) / (11 + g), (V + 13) / (20 + g)) < 1) | (np.hypot(U / (8 + g), (V - 21) / (10 + g)) < 1) | ((np.abs(U) < 7 + g) & (V > -8) & (V < 18))
    s.a[sole(2.4)] = hx('fcfeff'); m = sole(0); s.a[m] = hx(col); s.a[m & (np.floor(V / 4) % 2 == 0)] = hx(col) * .84; s.a[sole(0) & ~sole(-2)] = hx(col) * .74
    if hole: q = np.hypot((U + 1) / 5.4, (V + 16) / 5) < 1; s.a[np.hypot((U + 1) / 7.4, (V + 16) / 7) < 1] = hx(col) * .7; s.a[q] = hx('f0f4ff')
    return f32(s)


def alone_boot_prints():
    """In the morning there are prints before the hatch. The left boot has a hole."""
    s = Stage(); yy, xx = grid(); X, Y = xx // 2 * 2, yy // 2 * 2; n = noise(480, 640, 120, 4, 6) - .5; s.a[:] = ramp(clip(.80 + .5 * n - Y / 2400), [(0, 'a4b8e4'), (.5, 'd4e0f8'), (1, 'fcfeff')]); m = Y < 74; s.a[m] = hx('8c5444'); s.a[m & (Y % 24 < 3)] = hx('5c3438'); rect(s, 180, 0, 460, 66, '241c34'); rect(s, 188, 0, 452, 60, 'c8a070'); rect(s, 188, 52, 452, 60, '8c6448'); rect(s, 0, 72, 640, 80, 'fcfeff'); rect(s, 150, 74, 490, 92, 'b4c4e8'); f32(s); s.glow(500, 60, 400, 300, 'ffe8d0', .22); f32(s)
    for i, (x, y) in enumerate(((286, 142), (366, 168))): boot(s, x, y, 1.55, i == 0, i == 0, 8 if i else -8)
    for i, (x, y, k, a) in enumerate(((470, 246, 1.25, 118), (438, 306, 1.25, 124), (566, 256, 1.15, 112), (546, 318, 1.15, 118))): boot(s, x, y, k, i % 2 == 1, i % 2 == 1, a)
    return done(f32(s))


def alone_window_open():
    """At night she opens the window beside the piano. The boat still lies there, and there is nobody in it."""
    s = lake(Stage(), 168, True); yy, xx = grid(); X, Y = xx // 2 * 2 + 1, yy // 2 * 2 + 1; r = np.random.default_rng(5); [s.a.__setitem__(np.abs(X - x) + np.abs(Y - y) < 4, hx('f4f0ff')) for x, y in zip(r.uniform(60, 360, 22), r.uniform(20, 130, 22))]; f32(s); s.glow(120, 70, 160, 140, 'c8d8ff', .3); s.a[np.hypot(X - 120, Y - 70) < 22] = hx('fff8e0'); keep = s.a.copy(); potboat(s, 200, 232, 3, 4, False); m = np.abs(s.a - keep).max(-1) > .01; s.a[m] = s.a[m] * np.array([.50, .54, .80], np.float32); f32(s)
    n = noise(480, 640, 60, 3, 5) - .5; room_ = (X > 372) | (X < 36) | (Y < 14) | (Y > 284); s.a[room_] = ramp(clip(.52 + .2 * n + (X - 372) / 1400), [(0, '2c3440'), (.6, '586c64'), (1, '8c9c84')])[room_]; fr = ~((X > 48) & (X < 360) & (Y > 26) & (Y < 270)) & ~room_; s.a[fr] = hx('b08464'); rect(s, 20, 268, 388, 288, 'd0a47c'); rect(s, 20, 284, 388, 290, '4c3438')
    a = [(48, 26), (48, 268)]; w = (X > 8) & (X < 48) & (Y > 40 - (48 - X) * .4) & (Y < 254 + (48 - X) * .5); s.a[w] = hx('b08464'); w = (X > 16) & (X < 42) & (Y > 52) & (Y < 250); s.a[w] = hx('5c78b0')
    f32(s); s.glow(520, 150, 330, 330, 'ffc070', .42); f32(s); big(s, phil('stands', 0), 486, 384, 3, False, tint=np.array([1.04, .94, .90], np.float32)); return done(f32(s))


SCENES = {n: i for n, i in zip(('alone_island', 'alone_ring_of_pots', 'alone_take_a_number', 'alone_snowless_bench', 'alone_all_night', 'alone_at_the_piano', 'alone_a_letter', 'alone_right_length', 'alone_he_looked_back', 'alone_tired', 'alone_empty_boat_talk', 'alone_go_home', 'alone_towel', 'alone_why_doesnt_he', 'alone_logbook', 'alone_friday_is_fine', 'alone_two_bowls', 'alone_moon', 'alone_salt_in_the_middle', 'alone_boot_prints', 'alone_window_open'),
    ('die-insel', 'der-ring', 'nummer-31', 'die-bank-ohne-schnee', 'die-ganze-nacht', 'am-klavier', 'ein-brief', 'die-richtige-laenge', 'er-sah-sich-um', 'muede', 'das-leere-boot', 'geht-nach-hause', 'das-handtuch', 'warum-kommt-er-nicht', 'logbuch', 'freitag-geht-auch', 'zwei-schuesseln', 'der-mond', 'das-salz-in-der-mitte', 'stiefelspuren', 'das-offene-fenster'))}
NAMES = {n: n for n in SCENES}
