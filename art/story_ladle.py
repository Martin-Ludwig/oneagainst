"""The stills of the fifty-ninth act: half the village stands in line for a bad soup, and a gentleman with a very long nose writes it down.

Onion, bread, apple and pea have their colours back. Riva stands in every picture of a table."""
from story_course import *
from story_rusk import _there_
import breadheel, hopper, napkinring, scene_ladle as LA, secondspoon, souppot, thecritic

for k_, v_ in LA.low.SEA.items(): story_evenfield.MATS.setdefault(k_, v_)
BOWLS = ('c88c44', '6c98c8', 'c080b0', '7cb070', 'd8a848')


def deck(b=0, p='queueup'): LA.low.SCRIPT = 'scene_ladle.py'; s = _there_(p, ''); return soft(s, b) if b else s
def critic(an='idle', i=0): return foe(thecritic, an, i)
def small_hop(i=0): from boardbits import hopper_at; return hopper_at(120, 150, 60, 146, i), 60, 146


def bigpot(s, x, y, k=1., soup='e09848', leaf=False):
    """The big pot from the galley."""
    w, h = 92 * k, 96 * k; ell_(s, x, y, w, 17 * k, E); rect(s, x - w, y - h, x + w, y, E); ell_(s, x, y - 1, w - 4, 14 * k, '586c88'); rect(s, x - w + 4, y - h + 2, x + w - 4, y - 2, '586c88'); rect(s, x - w + 4, y - h + 2, x - w * .65, y - 2, '90a8c0'); rect(s, x + w * .63, y - h + 2, x + w - 4, y - 2, '445470'); [ell_(s, x + q * (w + 9 * k), y - h * .72, 13 * k, 9 * k, E) for q in (-1, 1)]
    ell_(s, x, y - h, w + 3, 20 * k, E); ell_(s, x, y - h, w - 2, 16 * k, 'b0c0d0'); ell_(s, x, y - h + 1, w - 11 * k, 12 * k, soup); [ell_(s, x + a * k, y - h + 1 + b * k, 9 * k, 3.4 * k, 'fcd898') for a, b in ((-34, 0), (8, 4), (40, -3))]
    return f32(s)


def vapour(s, x, y, h=90, n=3, w=20, a=.42):
    X, Y = XY()
    for i in range(n): u = x + (i - (n - 1) / 2) * w * 1.5; t = clip((y - Y) / h); m = clip(1 - np.abs(X - u - 9 * np.sin(Y / 15 + i * 2)) / (3 + 8 * t)) * (Y < y) * (Y > y - h) * (1 - t) * a; s.a[:] = s.a * (1 - m[..., None]) + m[..., None]
    return f32(s)


def guests_(s, L):
    """People with a bowl in front of them: (picture, x, foot, scale, looks to the right, height of the bowl)."""
    for n, (q, x, y, k, r, b) in enumerate(L):
        pic(s, q, x, y, k, r)
        if b: bowl(s, x + (26 if r else -26), y - b, .74, BOWLS[n % 5])
    return s


def L_ine(): return [(trader(), 470, 330, 3, False, 28), (smith(), 540, 328, 3, False, 28), (miller_(), 604, 326, 2, False, 40)]


# ---------------------------------------------------------------- the only soup
def ladle_i_can_taste_it():
    """It tastes the way it always does."""
    s = morning(galley_(.9, 4)); pic(s, tn('rest', 1), 92, 316, 4); pic(s, rn('rest', 1), 566, 312, 3, True); pic(s, emil_('stand', 0), 452, 312, 3, True); table_edge(s, 290); bigpot(s, 292, 330); vapour(s, 292, 226); golden(s, 130, 344, 1.6); return done(f32(s))


def ladle_because_of_my_soup():
    """Half the village stands in front of the gangway, and everybody has a bowl."""
    s = deck(2); guests_(s, [(trader(), 330, 338, 3, False, 34), (smith(), 420, 338, 3, False, 34), (miller_(), 556, 336, 2, False, 40), (captain_('idle' if 'idle' in oldcaptain_() else 'tired', 0), 606, 336, 1, False, 40)]); pic(s, small_hop(), 494, 344, 1); bowl(s, 460, 344, .9, 'd8a848'); pic(s, tn('rest', 1), 64, 344, 3); pic(s, rn('rest', 1), 226, 342, 3); pic(s, emil_('stand', 0), 146, 344, 2, True); return done(f32(s))


def ladle_could_i_have_some_more():
    """The line goes once round the mast."""
    s = deck(); bigpot(s, 168, 332, .8); vapour(s, 168, 246); pic(s, emil_('stand', 0), 60, 334, 3, True); pic(s, trader(), 322, 338, 4); bowl(s, 276, 292, 1.1, 'f0b060'); guests_(s, [(smith(), 436, 334, 3, False, 34), (miller_(), 520, 330, 2, False, 40), (captain_('idle' if 'idle' in oldcaptain_() else 'tired', 0), 588, 328, 1, False, 40)]); return done(f32(s))


def ladle_a_very_long_nose():
    """Who is that, and why is he writing?"""
    s = deck(2); bigpot(s, 330, 334, .8); vapour(s, 330, 248); pic(s, critic('writes', 0), 528, 342, 2); pic(s, emil_('stand', 0), 210, 336, 3, True); pic(s, tn('rest', 1), 78, 344, 3); return done(f32(s))


def ladle_the_pot():
    """A long shadow falls on the pot. Behind the nose somebody has already put up a sign."""
    s = deck(7); dim(s, .82); f32(s); X, Y = XY(); rect(s, 454, 96, 626, 186, E); rect(s, 459, 101, 621, 181, 'e8c890'); rect(s, 459, 101, 621, 108, 'fff0c8'); [rect(s, x - 5, 186, x + 5, 480, E) for x in (540,)]; f32(s); write(s, 'Closed', 478, 158, 11, '3c3458', 592, k=2.6); bigpot(s, 270, 350, 1.7, 'e09848'); vapour(s, 250, 178, 120, 3, 34)
    m = (seg(X, Y, (640, 252), (300, 214)) < 19) | (np.hypot((X - 296) / 27, (Y - 213) / 22) < 1); m &= (Y > 60); s.a[m] = s.a[m] * .30 + hx('1c1838') * .70; f32(s); return done(f32(s))


def ladle_one_at_a_time():
    """One at a time, please."""
    s = deck(); pic(s, foe(napkinring, 'idle', 0), 452, 344, 2); pic(s, tn('rest', 1), 78, 346, 3); pic(s, rn('rest', 1), 208, 344, 3); return done(f32(s))


# ---------------------------------------------------------------- Emil at the pot
def ladle_everybody_eats():
    """All of them eat standing up, and Emil holds the ladle."""
    s = deck(1); s.glow(320, 220, 330, 180, 'fff0c8', .25); f32(s); guests_(s, [(critic('b_idle', 0), 606, 322, 1, False, 0), (trader(), 44, 330, 3, True, 34), (smith(), 130, 330, 3, True, 34)]); pic(s, tn('rest', 1), 392, 336, 3, True); golden(s, 348, 300, .9); pic(s, rn('rest', 1), 488, 332, 3, True); bigpot(s, 288, 344, .74); vapour(s, 288, 268); pic(s, emil_('stand', 0), 224, 338, 2, True); X, Y = XY(); [s.a.__setitem__(seg(X, Y, (246, 306), (276, 258)) < r, hx(c)) for r, c in ((4.4, E), (2.4, 'c8d4e4'))]; f32(s); return done(f32(s))


def ladle_nobody_asked_for_mine():
    """They only took the best of everything."""
    s = galley_(.8, 6); s.glow(320, 190, 280, 180, 'ffe8b8', .3); f32(s); pic(s, emil_('stand', 0), 202, 322, 4, True); pic(s, rn('rest', 1), 506, 320, 4, True); table_edge(s, 296); bigpot(s, 344, 344, .86); vapour(s, 344, 252); return done(f32(s))


def ladle_emil_stirs():
    """He stirs for a while and does not say anything."""
    s = galley_(.6, 8); dim(s, .86); s.glow(330, 200, 260, 190, 'ffe8b8', .45); f32(s); pic(s, emil_('idle', 0), 208, 330, 5, True); table_edge(s, 300); bigpot(s, 420, 350, 1.1); X, Y = XY(); [s.a.__setitem__(seg(X, Y, (286, 212), (400, 244)) < r, hx(c)) for r, c in ((7, E), (4.4, 'a87850'), (1.4, 'dcac74'))]; f32(s); vapour(s, 440, 226, 110); return done(f32(s))


def ladle_not_that_polite():
    """He holds out his third plate already."""
    s = galley_(.8, 6); s.glow(320, 190, 280, 180, 'ffe8b8', .3); f32(s); pic(s, tn('rest', 1), 118, 322, 4); pic(s, rn('rest', 1), 566, 314, 3, True); pic(s, emil_('stand', 0), 446, 314, 3); table_edge(s, 296); bigpot(s, 338, 340, .78); vapour(s, 338, 256); golden(s, 208, 288, 1.7); [bowl(s, 116 + 3 * (i % 2), 356 - 12 * i, 1.2, BOWLS[i], full=False) for i in (0, 1)]; return done(f32(s))


def ladle_a_bay_leaf():
    """A bay leaf swims in the pot. Nobody has put it in."""
    s = galley_(.4, 9); dim(s, .6); s.a[330:] = hx('5c3830'); f32(s); X, Y = XY(); x, y = 320, 196
    for a, b, c in ((292, 150, E), (286, 145, 'b0c0d0'), (264, 128, '6c809c'), (258, 122, E), (254, 119, 'e09848')): ell_(s, x, y, a, b, c)
    n = noise(480, 640, 40, 3, 59); m = np.hypot((X - x) / 254, (Y - y) / 119) < 1; s.a[m] = ramp(clip(.4 + .9 * (n[m] - .5) + (y - Y[m]) / 400), [(0, 'c87830'), (.5, 'e8a048'), (1, 'fcd088')]); [ell_(s, x + a, y + b, r, r * .5, 'fce4a8') for a, b, r in ((-150, -30, 22), (-90, 62, 15), (140, 50, 24), (176, -20, 13), (20, -86, 17), (-40, -52, 9))]
    c, d = np.cos(-.42), np.sin(-.42); u, v = (X - 326) * c + (Y - 196) * d, -(X - 326) * d + (Y - 196) * c; w = 36 * np.clip(1 - (np.abs(u) / 96) ** 2, 0, 1) ** .8; L = lambda g: (np.abs(v) < w + g) & (np.abs(u) < 96 + g); q = np.roll(np.roll(L(3), 12, 0), 5, 1) & m; s.a[q] = s.a[q] * .7; s.a[L(4)] = hx(E); s.a[L(0)] = hx('5c8c48'); s.a[L(0) & (v < 0)] = hx('88b860'); s.a[(np.abs(v) < 2.2) & (np.abs(u + 10) < 108)] = hx('d8eca8'); [s.a.__setitem__(L(-5) & (np.abs(np.abs(v) - (u - e) * .8) < 1.4) & (u > e), hx('c0dc90')) for e in range(-80, 70, 24)]; f32(s); return done(f32(s))


def ladle_logbook():
    """One soup, no stars, and a very long line."""
    s = paper_(Stage()); s.a = s.a * .95; f32(s); [write(s, t, 84, 104 + 54 * i, 11, '3c4c8c', 593 + i, k=2.2) for i, t in enumerate(('One soup, no stars,', 'and a very long queue.'))]; bigpot(s, 470, 312, .8); return end_page(f32(s))


def ladle_the_second_course(): return menu(2)


def ladle_so_quiet_in_there():
    """Night. The critic sits under a lamp post and turns the pages of his oldest notebook."""
    s = night_(f32(Stage())); ground_(s, 318, '5c5c88', '34345c'); X, Y = XY(); x = 430; s.glow(x, 118, 250, 220, 'ffe0a0', .75); f32(s); m = (np.abs(X - x) < (Y - 130) * .62) & (Y > 130) & (Y < 340); s.a[m] = s.a[m] * .82 + hx('ffe8b0') * .18; f32(s)
    rect(s, x - 6, 130, x + 6, 336, E); rect(s, x - 3, 130, x + 3, 336, '5c6890'); rect(s, x - 26, 132, x + 26, 140, E); rect(s, x - 20, 88, x + 20, 132, E); rect(s, x - 16, 92, x + 16, 130, 'fff0b8'); rect(s, x - 28, 80, x + 28, 90, E); rect(s, x - 14, 72, x + 14, 82, E); rect(s, x - 20, 334, x + 20, 342, E)
    rect(s, 180, 286, 380, 298, E); rect(s, 183, 288, 377, 295, 'a87850'); [rect(s, u - 5, 298, u + 5, 340, E) for u in (200, 360)]; pic(s, critic('reads', 0), 300, 340, 2); return done(f32(s))


ORDER = 'i_can_taste_it:ich-schmecke-es because_of_my_soup:wegen-meiner-suppe could_i_have_some_more:noch-etwas-bitte a_very_long_nose:eine-sehr-lange-nase the_pot:der-topf one_at_a_time:einer-nach-dem-anderen everybody_eats:alle-essen nobody_asked_for_mine:keiner-wollte-meine emil_stirs:emil-ruehrt not_that_polite:so-hoeflich-nicht a_bay_leaf:ein-lorbeerblatt logbook:logbuch the_second_course:der-zweite-gang so_quiet_in_there:so-still-dort'
SCENES = {f'ladle_{a}': b for a, b in (q.split(':') for q in ORDER.split())}
NAMES = {n: n for n in SCENES}


if __name__ == '__main__':
    import sys
    for n in sys.argv[1:] or SCENES: globals()[n]().save(NAMES[n])
