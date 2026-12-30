"""The stills of the fifty-second act: the day of Case 288, when the harbour was still full. He brings a wet plank to make himself slip, and puts it down again.

The most important picture is plank_best_day_of_his_life: the captain in the last row, younger, watching somebody else win."""
from story_scarf import *
from story_rusk import _there_
import story_yesterday as past
from story_yesterday import arc
import bucketchain, lifebuoy, loudestgull, oldcaptain, scene_plank as PL, ticketgull

for k_, v_ in PL.low.SEA.items(): story_evenfield.MATS.setdefault(k_, v_)


past.GLYPHS |= {'8': (.95, [arc(.45, 1.3, .36, .42, 90, 450, 17), arc(.45, .44, .45, .45, 90, 450, 17)]), '2': (.9, [arc(.44, 1.26, .42, .48, 160, -30, 11) + [(.02, .04), (.9, .06)]])}


def sea_(p, kind='', b=0): PL.low.SCRIPT = 'scene_plank.py'; s = _there_(p, kind); return soft(s, b) if b else s
def captain_(an='tired', i=0, **kw): p = oldcaptain.younger()[an][i] | kw; return oldcaptain.draw(p)[0], oldcaptain.OX, oldcaptain.H - oldcaptain.OY


def drop_(s, x, y, k=1., ice=False):
    """The same shape every time: on the sand, in his hands, and frozen on the chain."""
    X, Y = XY(); f = lambda g: np.where(Y < y, np.abs(X - x) < (clip((Y - (y - 30 * k) + 2 * g) / (30 * k + 2 * g)) ** 1.35) * (15 * k + g), np.hypot(X - x, Y - y) < 15 * k + g) & (Y > y - 30 * k - 2 * g)
    s.a[f(2.4)] = hx('14385c'); q = f(0); s.a[q] = ramp(clip(.35 + (Y - y) / (50 * k) + (X - x) / (60 * k)), [(0, 'f0fcff'), (.5, '8cd8f0'), (1, '3c94c8')] if ice else [(0, 'c8f0fc'), (.5, '4cb0dc'), (1, '1c6498')])[q]
    ell_(s, x - 5 * k, y - 1 * k, 3.6 * k, 5 * k, 'ffffff')
    if ice: [s.a.__setitem__((seg(X, Y, a, b) < 1.1) & q, hx('ffffff')) for a, b in (((x, y - 26 * k), (x + 4 * k, y)), ((x + 4 * k, y), (x + 13 * k, y + 4 * k)), ((x + 4 * k, y), (x - 6 * k, y + 13 * k)))]
    return f32(s)


def plank_(s, a, b, w=9):
    """One wet board."""
    X, Y = XY(); d = seg(X, Y, a, b); s.a[d < w + 3] = hx('1c1420'); s.a[d < w] = hx('8c5c3c'); s.a[seg(X, Y, (a[0], a[1] - w * .5), (b[0], b[1] - w * .5)) < w * .3] = hx('d0a878'); m = lambda t: (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
    for i, t in enumerate((.15, .5, .86)): x, y = m(t); drop_(s, x, y + w + 13 + 5 * (i % 2), .26)
    return f32(s)


def seat_(s, x, y, k=1., c='4c94bc', n=None):
    """A chair from behind, it stands in front of whoever sits on it."""
    for d in (-1, 1): rect(s, x + d * 44 * k - 6 * k, y - 104 * k, x + d * 44 * k + 6 * k, y, '1c2434'); rect(s, x + d * 44 * k - 3 * k, y - 101 * k, x + d * 44 * k + 3 * k, y, 'a87850')
    rect(s, x - 50 * k, y - 94 * k, x + 50 * k, y - 40 * k, '1c2434'); rect(s, x - 47 * k, y - 91 * k, x + 47 * k, y - 43 * k, c); rect(s, x - 47 * k, y - 74 * k, x + 47 * k, y - 60 * k, 'fff8ec'); n and write(s, n, x - 6 * len(n) * k, y - 60 * k, 9, '2c3450', 5, k=1.4 * k); return f32(s)


def row_(b=0, *skip):
    """Behind the last row of chairs."""
    s = sea_('frontseats', b=b); return s


def plank_how_much_water():
    """The harbour is full, all the boats float, and chairs stand on the pier."""
    s = sea_('fullharbour'); X, Y = XY(); [rect(s, x, 150, x + 10, 350, '1c1420') or rect(s, x + 2, 150, x + 8, 350, 'a87850') for x in (384, 566)]; rect(s, 350, 128, 610, 236, '1c1420'); rect(s, 355, 133, 605, 231, 'fff4d8'); rect(s, 355, 133, 605, 141, 'e0a048'); f32(s)
    write(s, 'Case 288 today.', 374, 160, 10, '2c4468', 521, k=2.); write(s, 'Bring a hat.', 396, 196, 10, '2c4468', 522, k=2.); return done(f32(pair(s, 74)))


def plank_if_i_lose_today():
    """He pulls his scarf tight."""
    s = sea_('fullharbour', b=2); pic(s, rn('rest', 1), 160, 348, 4); pic(s, tn('raise', 0) if False else tn('rest', 1, nod=-4), 446, 350, 4, True); return done(f32(s))


def plank_one_wet_board():
    """He lifts a board, and the water runs off it."""
    s = sea_('fullharbour', b=1); pic(s, rn(), 128, 348, 4); pic(s, tn('rest', 1), 440, 350, 4, True); plank_(s, (320, 296), (560, 268), 10); X, Y = XY(); [ell_(s, x, 336, 26, 4, '7cbcd8') for x in (340, 520)]; return done(f32(s))


def plank_closer_to_the_edge():
    """A life ring wants to save them."""
    s = sea_('fullharbour'); pic(s, foe(lifebuoy, 'waves', 1), 486, 350, 3); return done(f32(pair(s, 74)))


def plank_in_front_of_a_spoon():
    """At the front a small one in a red scarf bows, and the other one wears a helmet of brass."""
    s = sea_('frontseats', b=1); X, Y = XY(); rect(s, 120, 40, 520, 260, 'a4d4dc'); rect(s, 120, 176, 520, 216, '4c9cc0'); [rect(s, 130 + 70 * i, 186 + 9 * (i % 3), 166 + 70 * i, 189 + 9 * (i % 3), 'f0fcf8') for i in range(6)]; rect(s, 100, 214, 540, 262, '1c1420'); rect(s, 104, 218, 536, 258, 'f0cc90'); [rect(s, 118 + 44 * i, 220, 140 + 44 * i, 258, 'e0a048') for i in range(10)]
    [rect(s, x, 40, x + 10, 218, 'b07c50') for x in (112, 518)]; [rect(s, 112 + 52 * i, 34, 164 + 52 * i, 66 + 4 * (i % 2), 'fffaf0' if i % 2 else '4c94bc') for i in range(8)]; f32(s); pic(s, young('rest', 1), 220, 218, 2); helm(s, 418, 218)
    for i in range(6): seat_(s, 60 + 104 * i, 366, .92, 'e0a048' if i % 2 else '4c94bc')
    return done(f32(s))


def helm(s, x, y):
    """Somebody in a coat with a helmet of brass. Nobody can see who it is."""
    X, Y = XY()
    for g, c in ((3, '1c2434'), (0, '5c6884')): s.a[(np.abs(X - x) < 26 + (Y - y + 70) * .16 + g) & (Y > y - 74 - g) & (Y < y - 8 + g)] = hx(c)
    for d in (-1, 1): rect(s, x + d * 15 - 11, y - 11, x + d * 15 + 11, y, '1c2434')
    [s.a.__setitem__(seg(X, Y, (x - 14, y - 58), (x - 48, y - 46)) < r, hx(c)) for r, c in ((11, '1c2434'), (8, '6c7894'))]; cy = y - 106; q = np.hypot((X - x) / 42, (Y - cy) / 40); s.a[q < 1.07] = hx('3c2410'); m = q < 1; s.a[m] = ramp(clip(.6 - (X - x) / 130 - (Y - cy) / 120), [(0, '8c5c14'), (.5, 'e0a838'), (1, 'fff0a8')])[m]; u = x - 16
    ell_(s, u, cy + 2, 25, 24, '3c2410'); ell_(s, u, cy + 2, 21, 20, '20465c'); ell_(s, u - 7, cy - 6, 6, 5, '9cd8e8'); s.a[(np.abs(X - u) < 1.6) & (np.abs(Y - cy - 2) < 21)] = hx('3c2410'); rect(s, x - 38, cy + 38, x + 38, cy + 52, '3c2410'); rect(s, x - 35, cy + 41, x + 35, cy + 49, 'c88c2c'); return f32(s)


def plank_i_also_accept_bread():
    """She wants to see tickets."""
    s = sea_('frontseats'); pic(s, foe(ticketgull, 'asks', 0), 486, 350, 3); return done(f32(pair(s, 74)))


def last_row(s, cap=('looks', 0), **kw):
    """The captain on his chair on the right, seen from behind the row."""
    behind(s, captain_(*cap), 424, 400, 3); return seat_(s, 420, 366, 1.05, 'e0a048', None)


def behind(s, who, x, y, k, flip=False, cut=316):
    """Somebody who sits: below the back of the chair one does not see them."""
    a = s.a.copy(); pic(s, who, x, y, k, flip); s.a[cut:] = a[cut:]; return s


def plank_best_day_of_his_life():
    """The captain sits in the last row, younger and tired already, and smiles at the one with the red scarf."""
    s = sea_('frontseats', b=3); dim(s, .9); pic(s, tn(), 180, 350, 4); last_row(s, ('tired', 1)); seat_(s, 560, 366, 1.05); return done(f32(s))


def hat_(s, x, y, k=1.): ell_(s, x, y, 44 * k, 11 * k, '1c1c30'); ell_(s, x, y - 1, 41 * k, 8.4 * k, 'f4f8ff'); rect(s, x - 27 * k, y - 27 * k, x + 27 * k, y - 2 * k, '1c1c30'); rect(s, x - 24 * k, y - 24 * k, x + 24 * k, y - 3 * k, 'f4f8ff'); rect(s, x - 24 * k, y - 10 * k, x + 24 * k, y - 3 * k, 'e0a838'); return f32(s)


def plank_waiting_for_a_tide():
    """He puts his hat on his knees."""
    s = sea_('frontseats', b=5); dim(s, .84); pic(s, captain_('looks', 0, bare=True), 340, 440, 4, False); hat_(s, 262, 322, 1.2); X, Y = XY(); ell_(s, 300, 312, 15, 11, '1c1c30'); ell_(s, 300, 312, 12, 8.6, 'e0a078'); return done(f32(s))


def plank_put_it_down():
    """He sits beside the captain, the wet plank in his hand."""
    s = sea_('frontseats', b=3); dim(s, .88); behind(s, tn('rest', 1), 214, 400, 4, cut=320); last_row(s, ('tired', 1)); plank_(s, (100, 262), (300, 246), 10); seat_(s, 214, 374, 1.15); return done(f32(s))


def plank_everybody_claps():
    """Somebody wins at the front, and everybody claps."""
    s = sea_('frontseats', b=1); X, Y = XY(); s.glow(320, 60, 220, 90, 'fff0b0', .4); f32(s)
    for i in range(26): x, y = 40 + (i * 97) % 560, 24 + (i * 53) % 130; rect(s, x, y, x + 6, y + 6, ('f0b04c', 'fffaf0', '4c94bc', '8cc48c')[i % 4])
    for i, x in enumerate((70, 200, 440, 570)):
        c = ('c89860', '5c4030', 'e8c078', '3c3040')[i]
        for d in (-1, 1): [s.a.__setitem__(seg(X, Y, (x + d * 30, 280), (x + d * 9, 208)) < r, hx(t)) for r, t in ((12, '1c2434'), (9, ('7ca08c', '8c84b4', '6c94b0', 'c8a060')[i]))]; ell_(s, x + d * 7, 200, 11, 13, '1c2434'); ell_(s, x + d * 7, 200, 8, 10, 'e8b48c')
        ell_(s, x, 252, 33, 33, '1c2434'); ell_(s, x, 252, 30, 30, c); seat_(s, x, 366, 1., '4c94bc' if i % 2 else 'e0a048')
    f32(s); behind(s, captain_('claps', 0), 322, 400, 3); seat_(s, 318, 366, 1., '4c94bc'); return done(f32(s))


def plank_hed_have_hated_it():
    """The plank lies on the ground."""
    s = sea_('frontseats', b=2); pic(s, rn('rest', 1), 160, 344, 4); pic(s, tn('rest', 1), 460, 346, 4, True); plank_(s, (240, 350), (380, 356), 8); return done(f32(s))


def plank_whole_sea_into_boxes():
    """People in grey coats carry the sea away, bucket by bucket. Half a fish sticks out of one coat."""
    s = sea_('bucketchain', 'low'); pic(s, foe(bucketchain, 'idle', 3), 446, 352, 2); return done(f32(pair(s, 20)))


def plank_did_anybody_count():
    """They lie on top of each other like dominoes, and one of them lifts his hat."""
    s = sea_('bucketchain', 'low'); pic(s, foe(bucketchain, 'domino', 2), 446, 352, 2); return done(f32(pair(s, 20)))


def sand(k=.5): s = sea_('bucketchain', 'low', b=9); X, Y = XY(); n = noise(480, 640, 70, 4, 52) - .5; m = Y > 130 + 26 * n; s.a[m] = ramp(clip(k + .3 * n + (Y - 240) / 700 + .06 * np.sin(Y * .16 + 9 * n)), [(0, 'a07c5c'), (.5, 'd8b484'), (1, 'f4dca8')])[m]; return f32(s)


def plank_a_drop_on_the_sand():
    """One drop is left, and it trembles."""
    s = sand(); dim(s, .86); s.glow(320, 236, 190, 120, 'f0fcff', .4); f32(s); ell_(s, 320, 272, 56, 9, '8c6848'); drop_(s, 320, 246, 1.7); X, Y = XY()
    for d in (-1, 1): [s.a.__setitem__((np.abs(np.hypot((X - 320) / (44 + 14 * i), (Y - 232) / (52 + 14 * i)) - 1) < .024) & ((X - 320) * d > 34 + 12 * i) & (np.abs(Y - 232) < 26), hx('fffaf0')) for i in (0, 1)]
    return done(f32(s))


def hands_(s, x, y, k=1.):
    """His two hands, held together like a bowl, with something small in them."""
    X, Y = XY()
    for d in (-1, 1): [s.a.__setitem__(seg(X, Y, (x + d * 170 * k, y + 130 * k), (x + d * 62 * k, y + 26 * k)) < r * k, hx(c)) for r, c in ((33, '1c1420'), (29, '8c5838'), (9, 'b07850'))]; [s.a.__setitem__(seg(X, Y, (x + d * 190 * k, y + 146 * k), (x + d * 150 * k, y + 112 * k)) < r * k, hx(c)) for r, c in ((42, '1c1420'), (38, 'f0e4cc'))]
    for r, c in ((4, '1c1420'), (0, '8c5838')): ell_(s, x, y + 14 * k, 74 * k + r, 36 * k + r, c)
    ell_(s, x, y + 2 * k, 56 * k, 18 * k, '6c4028'); ell_(s, x, y + 6 * k, 48 * k, 12 * k, 'a87048')
    for d in (-1, 1): [s.a.__setitem__(seg(X, Y, (x + d * (66 - 9 * i) * k, y + (4 + 9 * i) * k), (x + d * (24 - 7 * i) * k, y + (24 + 8 * i) * k)) < r * k, hx(c)) for i in range(3) for r, c in ((8.6, '3c2018'), (6.6, 'a46c44'))]
    return f32(s)


def plank_where_to_put_a_drop():
    """He has carried it over the dunes to a lake."""
    s = old_('lake', 2); s.a = clip(s.a * 1.1); f32(s); s.glow(320, 200, 160, 110, 'c8f0fc', .4); f32(s); hands_(s, 320, 262, 1.2); drop_(s, 320, 250, 1.3); return done(f32(s))


def plank_somebody_did():
    """He reaches for his neck. There hangs the frozen drop."""
    s = old_('lake', 6); dim(s, .8); X, Y = XY(); n = noise(480, 640, 50, 3, 8) - .5
    q = (np.abs(X - 320) < 150 + (Y - 120) * .5) & (Y > 120 - 0 * X + (np.abs(X - 320) / 26) ** 2 * .7); s.a[q] = hx('f0e4cc') * (1 + .1 * n[q][:, None]); s.a[(np.abs(X - 320) < 52) & (Y < 150)] = hx('5c3422'); s.a[(np.abs(X - 320) < 47) & (Y < 147)] = hx('8c5838')
    # the scarf lies round the neck in two folds
    for y0, w, h, c, e in ((150, 150, 44, 'b01c38', '4c0c24'), (120, 126, 40, 'dc2c44', '4c0c24')):
        U = (X - 320) / w; mid = y0 + 34 * np.sqrt(clip(1 - U ** 2)) - 26; th = h * (.62 + .38 * np.sqrt(clip(1 - U ** 2))) / 2; f = lambda g: (np.abs(X - 320) < w + g) & (np.abs(Y - mid) < th + g)
        s.a[f(4)] = hx(e); q = f(0); v = (Y - mid) / th; s.a[q] = (hx(c) * (1.08 - .3 * v + .14 * np.sin(v * 7 + U * 3 + 2 * n))[..., None])[q]; s.a[q & (np.abs(v + .5 - .1 * U) < .07)] = hx('f87c84')
    t = np.linspace(0, 1, 60); P = [(320 + 104 * (2 * a - 1), 168 + 66 * (1 - (2 * a - 1) ** 2)) for a in t]
    for i, (x, y) in enumerate(P[::3]): ell_(s, x, y, 5, 4, '2c3448'); ell_(s, x, y, 3.2, 2.2, 'dce8f8')
    f32(s); s.glow(320, 270, 120, 90, 'a4e4fc', .5); f32(s); ell_(s, 320, 236, 7, 7, '2c3448'); ell_(s, 320, 236, 4, 4, 'dce8f8'); drop_(s, 320, 278, 1.3, True)
    for i in range(3): a, b = (468 - 4 * i, 330 + 14 * i), (356 - 2 * i, 288 + 15 * i); s.a[seg(X, Y, a, b) < 13] = hx('3c2018'); s.a[seg(X, Y, a, b) < 10] = hx('a46c44')
    s.a[seg(X, Y, (470, 350), (640, 420)) < 34] = hx('1c1420'); s.a[seg(X, Y, (470, 350), (640, 420)) < 30] = hx('8c5838'); return done(f32(s))


def plank_shoes_off():
    """Today, on the beach of Low Tide. The captain holds the minute in his hand."""
    s = sea_('fullharbour', 'low', b=0); X, Y = XY(); n = noise(480, 640, 60, 3, 77) - .5; m = Y > 292 + 8 * n; s.a[m] = ramp(clip(.6 + .3 * n + (Y - 330) / 400), [(0, 'b89468'), (1, 'f4dca8')])[m]; f32(s); pic(s, (oldcaptain.draw(oldcaptain.frames()['idle'][0])[0], oldcaptain.OX, oldcaptain.H - oldcaptain.OY), 480, 350, 3)
    ball_(s, 455, 226, 11); [ell_(s, x, 354, 19, 7, '1c1c30') or ell_(s, x - 2, 353, 16, 5, '5c5064') for x in (556, 592)]; return done(f32(pair(s, 74)))


def plank_logbook():
    """Case 288 is still won."""
    s = paper_(Stage()); s.a = s.a * .95; f32(s); [write(s, t, 84, 104 + 54 * i, 13, '3c4c8c', 560 + i, k=2.4) for i, t in enumerate(('Case 288 is still won.', 'We left one drop behind,', 'on purpose.'))]; drop_(s, 470, 268, 1.5); return end_page(f32(s))


def plank_tomorrow_then():
    """Night in the mill. The bird stands on a bucket as if it were a stage, takes a deep breath, and nothing happens."""
    s = at_('millworks', b=2); dim(s, .72); s.glow(330, 200, 200, 210, 'fff0c8', .5); f32(s); X, Y = XY(); m = (Y > 296) & (Y < 366) & (np.abs(X - 330) < 44 + (Y - 296) * .22); e = (Y > 293) & (Y < 369) & (np.abs(X - 330) < 47 + (Y - 296) * .22); s.a[e] = hx('1c1420'); s.a[m] = ramp(clip(.7 - (X - 290) / 130), [(0, '4c5878'), (1, 'd0dcec')])[m]; rect(s, 278, 356, 382, 361, '4c5878'); ell_(s, 330, 296, 46, 8, '1c1420'); ell_(s, 330, 295, 43, 6, 'b0bcd4'); f32(s); pic(s, bird('idle', 1), 336, 296, 3); return low(f32(s))


ORDER = 'how_much_water:so-viel-wasser if_i_lose_today:wenn-ich-heute-verliere one_wet_board:ein-nasses-brett closer_to_the_edge:naeher-an-den-rand in_front_of_a_spoon:vor-einem-loeffel i_also_accept_bread:auch-brot best_day_of_his_life:sein-bester-tag waiting_for_a_tide:warten-auf-die-flut put_it_down:leg-sie-hin everybody_claps:alle-klatschen hed_have_hated_it:er-haette-es-gehasst whole_sea_into_boxes:das-meer-in-kisten did_anybody_count:hat-jemand-gezaehlt a_drop_on_the_sand:ein-tropfen-im-sand where_to_put_a_drop:wohin-mit-einem-tropfen somebody_did:jemand-hat-ihn-gefunden shoes_off:schuhe-aus logbook:das-logbuch tomorrow_then:morgen-dann'
SCENES = {f'plank_{a}': b for a, b in (q.split(':') for q in ORDER.split())}
NAMES = {n: n for n in SCENES}


if __name__ == '__main__':
    import sys
    for n in sys.argv[1:] or SCENES: globals()[n]().save(NAMES[n])
