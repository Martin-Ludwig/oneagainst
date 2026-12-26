"""The Flag Bearer: a flamingo that went grey when the blue was lost, for pink needs it. The town gave it a flag, and it has stood under it on one leg ever since.

flag, 1 to 0: up, or on the ground. It blows behind the bird, so that all of it is seen above the fight. pink: one feather, at the very end of the story."""
from bay import BAY
from snow import *

MATS = WINTER | BAY | {'grey': (R('4c4450', '7c7480', 'aca4a8', 'd8d0cc', 'f4ece4'), .1, .04), 'dim': (R('38303c', '5c545f', '847c84', 'aca4a4'), .1), 'legs': (R('5c4c50', '8c787c', 'b8a4a0'), .1), 'bill': (R('4c4448', '948880', 'dccfb8'), .3), 'tipc': (R('18141c', '2c2630', '4c4450'), .3), 'cloth': (BAY['almost'][0], .1, -.16), 'hem': (BAY['deep'][0], .1, -.10), 'sign': (BAY['pale'][0], .1, -.02), 'pink': (R('b84c84', 'f088b4', 'ffc0d8'), .2, .1), 'pole': (R('4c3830', '7c6048', 'b49468', 'e4cc98'), .2, .05)}
SIZE = W, H, OX, OY = 340, 252, 136, 14
REST = BASE | dict(handN=(15, 66, 17), handF=(17, 58, -13), lean=0, flag=1., pink=0, eyes='tired')


def draw(p):
    f = Figure(p | dict(lean=p['lean'] * .5), SIZE, 1.14); c, o = f.c, f.o; t = p['phase'] * 6.283; B = rot('z', -p['lean'] * .8) @ rot('y', p['twist'] * .5); u = p['flag']; hip = V(0, 47, 0) + o; at = lambda *v: hip + B @ (V(*v) * (f.w, f.q, f.w)); air = max(o[1], 0)
    foot = V(0, 2 + air, 2); knee = V(-3, 25, 3) + o * .5; c.tube([at(0, -4, 3), knee, foot], [2.2, 1.6, 1.4], 'legs'); c.blob(knee, 2.5, 'legs', new=False); [c.tube([foot, foot + (8 * np.cos(a), -1, 8 * np.sin(a))], [1.5, .9], 'legs', new=a == 0) for a in (0, .7, -.7, 3.1)]
    c.tube([at(2, -4, -4), at(15, -9, -5), at(3, -17, -5)], [2.2, 1.7, 1.4], 'legs'); c.tube([at(3, -17, -5), at(-2, -20, -5)], [1.6, .8], 'legs')
    # the pole and its flag, held out in front, the cloth blows back over its bearer
    a = np.radians(90 - 101 * (1 - u) ** 1.2 - p['lean'] * .5); P = V(np.cos(a), np.sin(a), 0); grip = V(32 - 5 * (1 - u), 60 - 32 * (1 - u), 10) + o; low_ = grip - P * (56 * u + 16 * (1 - u)); tip = grip + P * 57; tip[1] = max(tip[1], 5)
    c.tube([low_, grip, tip], [1.7, 1.6, 1.4], 'pole'); c.blob(tip, 3.2, 'lit'); c.tube([tip, tip + P * 6], [1.6, .5], 'lit')
    n, m = 24, 14; LONG, TALL = 84, 42; wave = lambda i, j: 5.4 * np.sin(i * .48 - t - j * .14) * (i / n) ** .7
    def pt(i, j):                                                                                        # i along the cloth, j down from the tip
        up = tip - P * (4 + TALL * j / m) + V(-LONG * i / n * (.97 + .03 * np.cos(t)), -9 * (i / n) ** 1.5 + .5 * wave(i, j), wave(i, j) - 26 * min(1, 2.4 * i / n))
        s = i / n; g = tip - P * (4 + TALL * j / m); hang = max(g[1], 2) * (1 - min(1, 2.6 * s)); g = g + V(-22 * s + 4 * np.sin(j * .9 + 7 * s) * min(1, 3 * s), 0, 6 * np.sin(3 * s) + 34 * s ** 1.4); g[1] = hang + (3 + 11 * np.sin(5.2 * s + .55 * j) ** 2 * (1 - s)) * min(1, 3 * s) + 1.4
        return lerp(g, up, np.clip(u, 0, 1)) - (0, 0, 30 * np.sin(np.pi * u) * min(1, 3 * i / n) if 0 < u < 1 else 0)            # on its way it swings behind the bird
    for i in range(n):
        for j in range(m):
            q = [pt(i, j), pt(i + 1, j), pt(i + 1, j + 1), pt(i, j + 1)]; N = np.cross(q[1] - q[0], q[3] - q[0]); N = N / (np.linalg.norm(N) + 1e-6); N = N * np.sign(N[2] + .01) + (0, .3, .1); mat = 'hem' if j in (0, m - 1) or i == n - 1 else 'cloth'
            c.poly(q, mat, normal=N, new=(i, j) == (0, 0))
    for x in np.arange(-24, 24.1, .4):                                                                   # half a sun over two waves
        for y in np.arange(-15, 14.1, .4):
            r_ = np.hypot(x, y); ray = 10.6 < r_ < 14.4 and y < -1.2 and abs((np.degrees(np.arctan2(-y, x)) + 11) % 30 - 15) < 5.4; w_ = any(abs(y - y0 - 1.5 * np.sin(x / 2.6 + y0)) < 1.1 and abs(x) < l for y0, l in ((3.6, 22), (8.6, 16)))
            if r_ < 8.4 and y < 0 or ray or w_: c.mark(pt(n * (x + 56) / LONG, m * (y + 22) / TALL) + (0, 0, .8), BAY['pale'][0][4 if ray or w_ else 5], 5)
    for j in (0, 6, 12): c.tube([pt(0, j + .5), pt(0, j + .5) + P * .1 + V(2.6, 0, 0)], [.8], 'rope')
    for x in (5, 17): q = pt(x, 11.6); [c.mark(q + V(k * 1.5, (-1) ** k, 1.6), 2, 6) for k in range(-3, 4)]                                                    # mended more than once
    for k in range(5): c.tube([at(-12, 2 + 2 * k, (k - 2) * 2.4), at(-25 - 2 * (k % 2), -6 + 3 * k, (k - 2) * 3)], [2.8, 1.2], 'dim' if k % 2 else 'grey')
    c.blob(at(-1, 4, 0), (14, 13, 11), 'grey', R=B @ rot('z', 38)); c.blob(at(4, 11, 0), (9, 11, 9), 'grey', R=B, new=False)
    def wing(s):
        h0 = at(3, 14, 9 * s); hand = grip + P * (-7 if s < 0 else 4) if s < 0 or p['hold'] else np.array(p['handN'], float) + o; el, hand = ik(h0, hand, 16, 16, (-.6, -.7, .7 * s)); c.tube([h0, el, hand], [4.4, 3.8, 2.4], 'grey')
        for i in range(6): q = lerp(h0, el, i / 5) if i < 3 else lerp(el, hand, (i - 3) / 3); c.tube([q, q + B @ V(-5, -9 - (i % 2), 1.6 * s)], [2.4, .9], 'pink' if p['pink'] and s > 0 and i == 3 else 'dim' if i % 2 else 'grey', new=True)
        return hand
    far = wing(-1); look = -34 * (1 - u); hd = at(8 + 3 * (1 - u), 48 - 5 * (1 - u), 0) + V(.5 * np.sin(t), 0, 0); c.tube(bezier([at(9, 14, 0), at(19, 22, 0), at(-8, 34, 0), hd + V(-2, 0, 0)], 13), [5, 3.7, 3.2, 3.2], 'grey'); F = rot('y', -30 + p['turn']) @ rot('z', -p['nod'] + look); h = lambda *v: hd + F @ V(*v)
    c.blob(h(0, 1, 0), (7, 6.4, 6), 'grey', R=F); c.tube([h(4, 0, 0), h(11, -1, 0), h(14.4, -5, 0)], [3.7, 3, 2.4], 'bill'); c.tube([h(14, -4, 0), h(13.6, -10, 0)], [2.6, 1], 'tipc', new=False); p['mouth'] > .4 and c.tube([h(5, -4, 0), h(9, -7, 0), h(10.6, -11, 0)], [1.8, 1.4, .7], 'bill')
    [c.tube([h(-3 - k, 6, 1.4 * (k - 1)), h(-7 - 2 * k, 11 - k, 2 * (k - 1))], [1.4, .5], 'dim') for k in range(3)]; c.tube([at(9.6, 21, 0) + V(4.6 * np.cos(b), 0, 4.6 * np.sin(b)) for b in np.linspace(0, 6.283, 15)], [1.6], 'sign')                                  # a collar, for it is on duty
    e = 'wide' if u < .5 and p['eyes'] not in ('shut',) else p['eyes']
    for s in (-1, 1): eye(c, h(4.6, 2, 4.2 * s), e, 4, 5); c.tube([h(5, 5.4 + (1.4 if u < .5 else 0), 2 * s), h(3.4, 5.4, 6 * s)], [.8], 'dim')
    near = wing(1)
    if p['glow'] > 0: [c.blob(at(24 * np.cos(i * .8 + 2 * p['glow']), 12 + 20 * np.sin(i * 1.9), 22 * np.sin(i * .8 + 2 * p['glow'])), 1.1 + p['glow'], 'sign') for i in range(9)]
    if p['sleep'] >= 0: sleepy(c, h(0, 16, 8), p['sleep'])
    return f.finish(MATS, grip, tip, far, ember=hexc('cce0b8'))


def V(*v): return np.array(v, float)


def frames(flag=1.):
    b = REST | dict(flag=flag, hold=1); F = moves(b, reach=30, top=84, low=36, step=8, jump=9, heavy=.6, sink=0, down=dict(flag=0.))
    for k in ('wind', 'slash', 'stab', 'cast', 'final'): F[k] = [x | dict(hold=0) for x in F[k]]
    F['salute'] = [b | dict(hold=0, handN=(10 + 2 * i, 78 + 8 * i, 12), nod=-6 * i, eyes='shut' if i == 2 else 'open') for i in range(3)]
    F['drop'] = [b | dict(flag=k, eyes='wide', mouth=1., lean=4) for k in (.7, .3, 0., 0.)]; F['pull'] = [b | dict(flag=k, eyes='fierce', lean=-5, twist=-10 * (i % 2)) for i, k in enumerate((.1, .25, .4, .55, .7, .85))]; return F
