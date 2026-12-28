"""The people of the harbour, in the size of the stills.

They come in three builds, so that no two in a row have the same outline: tall and thin, small and
round, and bent by many years at the nets. Each of them carries something from a time with water."""
import numpy as np
from clock import R, drum
from raster import Canvas, hexc

# leg: height of the hip; tall: from the hip to the shoulders; wide: of the body; lean: how far the shoulders are in front
BUILDS = dict(tall=dict(leg=21, tall=23, wide=.80, lean=0, head=.94), round=dict(leg=13, tall=18, wide=1.16, lean=0, head=1.04), bent=dict(leg=16, tall=18, wide=.92, lean=9, head=1.))
MATS = {'denim': (R('1c2444', '2c3c68', '486090', '7090bc'), .1), 'boot': (R('2c1c24', '543430', '845444', 'b8846c'), .2), 'oil': (R('6c3c24', 'b07028', 'e0a838', 'f8d868', 'fff4b0'), .3), 'rope': (R('5c4438', '947454', 'c8a878', 'f0dcb0'), .1)}
HANDS = {None: ((14, 14, 8), (-14, 14, 8)), 'lamp': ((22, 38, 12), (-14, 14, 8)), 'bucket': ((9, 19, 17), (-9, 19, 17)), 'point': ((13, 15, 9), (-26, 40, 8)), 'hat': ((8, 24, 15), (-8, 24, 15)),
         'up': ((16, 62, 4), (-16, 62, 4)), 'jersey': ((14, 28, 16), (-14, 28, 16)), 'cup': ((12, 27, 17), (6, 25, 18)), 'lap': ((9, 12, 16), (-9, 12, 16))}


def folk(coat='navy', hat='gold', prop=None, S=1., hair='silver', yaw=32, look='calm', hatless=False, build='round', gear=None, trousers='denim', sit=False, room=0):
    """Somebody from the harbour. Everybody there wears a hat, the pictures say when they take it off.

    prop is what the hands do, gear is what this one always has along: lamp, scarf, fork, net, buoy, pail or rope. room: so many more pixels to the sides."""
    b = BUILDS[build]; leg, wide = b['leg'], b['wide']; down = 22 if sit else 0; W, H = int(96 * S) + 30 + room, int((104 + down) * S) + 20 + (10 if room else 0)
    c = Canvas(W, H, W / 2, (16 if room else 6) + int(down * S), yaw=yaw, pitch=8); f = lambda *v: np.array(v, float) * S
    if sit: leg = 6
    sh = leg + b['tall']; up = sh - 33                                                                      # the shoulders, and how far they are from where the hands expect them
    lean = lambda y: b['lean'] * np.clip((y - leg) / b['tall'], 0, 1.3); g = lambda x, y, z: f(x, y + up, z + lean(y + up)); r = 13 * wide
    for x in (-1, 1):
        if sit:
            c.tube([f(5.4 * x, 5, 2), f(6 * x, 5.4, 15), f(6 * x, -9, 17)], [4.6 * S, 3.6 * S], trousers); c.hull(f(6 * x, -12, 17), drum(4.6 * S, 4.2 * S, 12, 4.8 * S), 'boot'); c.blob(f(6 * x, -17.4, 19.6), f(4.2, 3, 6.4), 'boot', new=False)
        else:
            c.tube([f(5.2 * wide * x, leg + 2, 0), f(6 * wide * x, 6, 0)], [5 * wide * S, 4 * wide * S], trousers); t = min(leg * .2, 3.8); c.hull(f(6 * wide * x, 1.6 + t, 0), drum(t * S, 4.2 * wide * S, 12, 4.9 * wide * S), 'boot'); c.hull(f(6 * wide * x, 1.8 + 2 * t, 0), drum(.8 * S, 5.4 * wide * S, 12), 'rope'); c.blob(f(6 * wide * x, 2.6, 3.4), f(4.6 * wide, 3, 6.6), 'boot', new=False)
    n = 6                                                                                                    # the jacket, in slices because some of them bend
    for i in range(n):
        y = leg - 1 + (b['tall'] + 1) * (i + .5) / n; q = (y - leg) / b['tall']; round_ = np.sin(np.clip(q * .8 + .2, 0, 1) * np.pi) * (3. if build == 'round' else .6); half = (b['tall'] + 1) / n * .62
        c.hull(f(0, y, lean(y)), drum(half * S, (r + 1.2 - 2.6 * q + round_) * S, 18, (r + .8 - 2.6 * (q + .16) + round_) * S), coat, new=i == 0)
    c.blob(f(0, sh - 1, lean(sh)), f(12 * wide, 6, 9.6 * wide), coat, new=False); c.hull(f(0, leg + .4, 0), drum(1.1 * S, (r + 1.9) * S, 18), 'cream' if coat != 'cream' else 'red')
    for k in range(3): y = leg + 5 + (b['tall'] - 9) * k / 2; q = (y - leg) / b['tall']; c.blob(f(0, y, lean(y) + r + .6 - 2.6 * q + (np.sin(np.clip(q * .8 + .2, 0, 1) * np.pi) * (3. if build == 'round' else .6))), 1.3 * S, 'brass')
    # the head
    k = b['head']; hy, hz = sh + 12.6, lean(sh + 6) + (2 if b['lean'] else 0); h = lambda x, y, z: f(x * k, hy + (y - 47) * k, hz + z * k); q = lambda *v: tuple(np.array(v) * S * k)
    c.blob(h(0, 47, 0), q(12, 11.2, 11.4), 'face'); c.blob(h(0, 44.4, 11.4), q(2.4, 2.2, 2.2), 'face', new=False)
    for x in (-1, 1):
        c.blob(h(7 * x, 43, 8), q(2.8, 2, 2), 'blush', new=False); c.blob(h(10.6 * x, 47, -1), q(3.6, 7.6, 7), hair)
        if look == 'shut': c.dot(h(4.4 * x, 47.6, 11), 4, 1, hexc('241c2c'))
        else: c.dot(h(4.4 * x, 48, 11), 2, 4, hexc('241c2c')); c.dot(h(4.4 * x, 48, 11), 1, 1, hexc('ffffff'), dy=-1)
        if look == 'cross': c.tube([h(2 * x, 51.6, 11.6), h(6.6 * x, 53.8, 10)], [1.1 * S], hair)
    if build == 'tall' and hair == 'silver': c.tube([h(-6, 39, 8), h(0, 36.4, 9.4), h(6, 39, 8)], [2.6 * S, 3.6 * S, 2.6 * S], hair)                                    # a sailor's beard below the chin
    c.dot(h(0, 40.6, 11), 5 if look == 'sing' else 4, 5 if look == 'sing' else 1, hexc('8c3444')); c.blob(h(0, 53, -3), q(12.4, 7.6, 10.4), hair)
    if build == 'bent' and hatless: c.blob(h(0, 60, -7), q(5, 4.6, 5), hair)                                 # a bun
    if not hatless:
        brim, crown = (14, 13) if hat == 'navy' else (18, 16); c.hull(h(0, 56.4, 0), drum(1.2 * S * k, brim * S * k, 20, crown * S * k), hat); c.hull(h(0, 61, 0), drum(4.6 * S * k, 11.6 * S * k, 18, 9 * S * k), hat, new=False); c.hull(h(0, 58.6, 0), drum(1.3 * S * k, 11.9 * S * k, 18), 'red' if hat != 'red' else 'cream')
    # what this one has along
    if gear in ('scarf', 'fork'): c.hull(f(0, sh + 1.6, lean(sh)), drum(2.6 * S, 11 * wide * S, 16, 9 * wide * S), 'turq'); c.tube([g(5, 33, 10 * wide), g(7, 26, 13 * wide + 1), g(6, 18, 14 * wide + 1)], [2.8 * S, 3.2 * S], 'turq')
    if gear == 'lamp':
        x, y = -(r + 1.5), leg + 1; c.tube([f(x, y + 3, 6), f(x, y - 3, 7)], [.9 * S], 'dark'); c.hull(f(x, y - 4, 7), drum(1 * S, 3.8 * S, 10, 2 * S), 'brass'); c.blob(f(x, y - 8.4, 7), 3.8 * S, 'pane'); c.hull(f(x, y - 13, 7), drum(1 * S, 3.8 * S, 10), 'brass')
    if gear == 'net':
        for j in range(5): c.tube([g(-13 * wide + 5.4 * j, 34 - 1.4 * j, 7), g(-11 * wide + 5.6 * j, 24 - 2.6 * j, 13.6 * wide + 2), g(-9 * wide + 5.4 * j, 14 - 1.6 * j, 13.6 * wide + 3)], [.7 * S], 'rope', new=j == 0)
        for j in range(4): c.tube([g(-12 * wide, 31 - 5.4 * j, 11), g(12 * wide, 25 - 5.4 * j, 12)], [.7 * S], 'rope', new=False)
        for j in range(3): c.blob(g(-9 + 8 * j, 11.5 - 1.5 * j, 15 * wide + 1.4), 2.3 * S, 'red' if j % 2 == 0 else 'white')
    if gear == 'buoy':
        for j in range(20): a = j / 20 * 2 * np.pi; e = (j + 1.04) / 20 * 2 * np.pi; p = lambda t: g((r + 5.4) * np.cos(t), 18 + 1.5 * np.sin(t), (r + 5.4) * np.sin(t)); c.tube([p(a), p(e)], [3.7 * S], 'red' if j % 5 < 3 else 'white', new=j % 5 in (0, 3))
    if gear == 'pail': x, y = r + 4, leg - 2; c.tube([f(x - 4, y + 4, 4), f(x, y + 11, 4), f(x + 4, y + 4, 4)], [.7 * S], 'dark'); c.hull(f(x, y, 4), drum(4.6 * S, 4.2 * S, 12, 5.4 * S), 'gold'); c.hull(f(x, y + 4.6, 4), drum(.6 * S, 5.8 * S, 12), 'white')
    if gear == 'rope':
        for j in range(3): c.tube([g(-12 * wide, 35, 4 + j), g(-2, 24 - 2.4 * j, 14 * wide + 2), g(13 * wide, 14 - 2.6 * j, 5)], [1.5 * S], 'rope')
    # the arms, last, because they reach over all of it
    for x, end in zip((1, -1), HANDS['lap' if sit and prop is None else prop]):
        if end[1] < 16 and prop is None and not sit: end = (end[0] * (.5 + .5 * wide) * (1.5 if gear == 'buoy' else 1), end[1] + (6 if gear == 'buoy' else 0), end[2])
        c.tube([g(11 * wide * x, 32, 1), g((15 if end[1] < 34 else 17) * wide * x + (x * 5 if gear == 'buoy' else 0), 25 if end[1] < 34 else 36, 6), g(*end)], [4.2 * wide ** .5 * S, 3.3 * S], coat); c.blob(g(*end), 3.4 * S, 'skin')
        if gear == 'fork' and x == (1 if prop != 'up' else -1): a = g(*end); u = S; c.tube([a - (0, 3 * u, 0), a + (0, 6 * u, 0)], [1.1 * S], 'silver'); [c.tube([a + (0, 6 * u, 0), a + (2.8 * e * u, 8 * u, 0), a + (2.8 * e * u, 17 * u, 0)], [1.1 * S], 'silver', new=False) for e in (-1, 1)]
    if prop == 'lamp': c.tube([g(22, 42, 13), g(22, 36, 13)], [.9 * S], 'dark'); c.hull(g(22, 35, 13), drum(1 * S, 4 * S, 10, 2 * S), 'brass'); c.blob(g(22, 30, 13), 4 * S, 'pane'); c.hull(g(22, 25, 13), drum(1 * S, 4 * S, 10), 'brass')
    if prop == 'bucket': c.hull(g(0, 13, 19), drum(6 * S, 6.6 * S, 14, 8.4 * S), 'red'); c.hull(g(0, 19.4, 19), drum(.7 * S, 8 * S, 14), 'ice')
    if prop == 'hat': c.hull(g(0, 22, 18), drum(1 * S, 15 * S, 18), hat); c.hull(g(0, 17.4, 18), drum(4 * S, 8 * S, 16, 10 * S), hat, new=False); c.hull(g(0, 20.6, 18), drum(1 * S, 10.6 * S, 16), 'red')
    if prop == 'cup': c.hull(g(9, 29, 19), drum(3.4 * S, 3 * S, 12, 4 * S), 'cream'); c.hull(g(9, 32.4, 19), drum(.5 * S, 3.6 * S, 12), 'ice')
    if prop == 'jersey':
        for j in range(6): c.tube([g(-12, 27 - 3.6 * j, 19), g(12, 27 - 3.6 * j, 19)], [2.2 * S], 'turq' if j % 2 else 'white', new=True)
    return c
