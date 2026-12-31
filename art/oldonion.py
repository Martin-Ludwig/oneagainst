"""Old Onion: an onion in five coats, one over the other, and very proud. He is the best, and nobody ever clapped."""
from kitchenfolk import *

W, H, OX, OY = SIZE = (270, 220, 144, 12)
MATS = FOOD
REST = BASE | dict(lean=0, la=(-48, 38), ra=(48, 38), step=0., coats=5, sheds=0., wag=0.)


def draw(p):
    """coats: how many he still wears (5 to 0), sheds: how far the next one has come off (0 to 1)."""
    f, c, T, g = stand(p, SIZE, 1.24, tip=-10); D = T @ rot('z', p['lean']); q = p['squash']; n = int(round(p['coats'])); k = lambda x, y, z=0.: g(0, p['hop']) + D @ np.array([x, y * q, z], float); r = 21 + 3.4 * n; m = f'on{n}'; cy = 18 + r * .84
    feet(c, k, g, p, 'woo_', 9, 16, 3.); [c.tube([k(x, 14), k(x * 1.5, 8), k(x * 1.9, 5 + abs(x) * .2, 2)], [1.4, .8], 'pale') for x in (-8, -4, 0, 4, 8)]
    hi = 2.25 * r * .86; Y = lambda t: cy - r * .84 + hi * t
    c.blob(k(0, cy), (r, r * .84 * q, r * .92), m); [c.blob(k(0, cy + r * u), (r * v, r * e * q, r * v * .92), m, new=False) for u, v, e in ((.24, .88, .74), (.46, .68, .70), (.72, .44, .60), (.98, .24, .46))]
    prof = lambda t: r * max(v * np.sqrt(max(0., 1 - ((t * 2.25 * .86 - .84 - u) / e) ** 2)) for u, v, e in ((0, 1., .84), (.24, .88, .74), (.46, .68, .70), (.72, .44, .60), (.98, .24, .46)))
    for a in np.arange(-1.3, 1.4, .43): c.tube([k((prof(t) + .2) * np.sin(a), Y(t), (prof(t) * .92 + .2) * np.cos(a)) for t in np.linspace(.08, .88, 17)], [.7], f'on{max(n - 1, 0)}', new=False)
    # the coats end at the top, one collar in the other, and out of them grows a green tuft
    top = Y(.95)
    for j in range(n + 1): [c.tube([k(0, top - 3 + 2 * (n - j)), k((3 + 1.6 * j) * np.cos(a), top + 5 + 2.4 * (n - j), (3 + 1.6 * j) * np.sin(a)), k((6 + 2.6 * j) * np.cos(a), top + 8 + 2 * (n - j), (6 + 2.6 * j) * np.sin(a))], [2.6, 2.2, .7], f'on{j}', new=a == .3) for a in np.arange(.3, 6.4, 1.05)]
    for x, l in ((-7, 17), (1, 23), (9, 15)): c.tube([k(0, top + 2 * n), k(x * .4, top + 2 * n + l * .6), k(x + 3 * p['wag'], top + 2 * n + l)], [2.6, 2.2, .7], 'herb')
    if p['sheds']:
        u = p['sheds']
        for s in (-1, 1):
            for i in range(4): x = s * (r * .7 + 5 * i + 24 * u); c.blob(k(x, cy + 14 - 9 * i - 26 * u * u, 10 - 4 * i), (7, 12, 2.6), f'on{min(n + 1, 5)}', R=D @ rot('z', s * (18 + 60 * u)), new=i == 0)
    h = lambda x, y: k(-2 + x, cy + 2 + y, r * .94 - .012 * x * x); look(c, h, p, 0, 5, 3.6, 10, -.2); lips(c, h, p, -1, -7, 4.2, -.05); [c.tube([h(s * 4, 12.4) + D @ np.array([0, 0, .6]), h(s * 13, 15.4 if p['eyes'] != 'fierce' else 18) + D @ np.array([0, 0, -.4])], [1.4], 'woo_') for s in (-1, 1)]
    H_ = arms(c, k, g, p, m, r * .86, cy - 2, 8, (3.2, 2.9, 2.7), rh=5.4, far=26); p['sleep'] >= 0 and sleepy(c, k(20, top + 18, 4), p['sleep']); return f.finish(MATS, H_[0], H_[1], h(0, 0))


def frames():
    """c4_ to c0_: as many coats are left. sheds_4 to sheds_0: the coat above it flies off. bows: proudly. hurry: he has to go home."""
    F = moves(REST, 70, 92, 40, sway=lambda t: dict(wag=np.sin(6.283 * t))); base = {a: F[a] for a in ('idle', 'wind', 'slash', 'raise', 'final', 'hurt', 'down')}
    for n in range(5): F |= {f'c{n}_{a}': [q | dict(coats=n) for q in v] for a, v in base.items()}; F[f'sheds_{n}'] = [REST | dict(coats=n, sheds=u, eyes='wide', la=(-44, 62), ra=(44, 62)) for u in (.15, .45, .8)]
    F['bows'] = [REST | dict(lean=l, eyes='shut', la=(-26, 32)) for l in (6, 14)]; F['talk'] = [REST | dict(mouth=.5), REST]; return F
