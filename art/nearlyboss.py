"""Nearly on the day when he is almost ready: the same bird, somewhat larger, in front of his own midnight.

shut_: his door is closed, somebody has to knock. puff: he takes a deep breath, and only half a word comes out."""
import nearly
from nearly import *

W, H, OX, OY = SIZE = (270, 236, 146, 16)
REST = nearly.REST | dict(la=(-26, 40), ra=(20, 40), puff=0., bare=0., shut=0., glow=0.)


def draw(p):
    size, nearly.SIZE, st = nearly.SIZE, SIZE, nearly.stand; nearly.stand = lambda q, s, k, tip=0: st(q, SIZE, 1.7, tip=tip)
    try: return nearly.draw(p | dict(shut=p['shut'] > .5, glow=p['glow'] > .5))
    finally: nearly.SIZE, nearly.stand = size, st


def frames():
    """shut: he is inside. knock: it rattles. out: he comes back out. throws: a jar flies. breath: he fills himself up. cuh: only half a word. cough. bare: without his house."""
    s = lambda t: np.sin(6.283 * t); P = lambda **k: REST | k
    F = acts(REST, dict(lean=-7, la=(-18, 62), ra=(20, 60), eyes='fierce', pos=(8, 0, 0), out=.7), dict(lean=12, la=(-48, 44), eyes='fierce', pos=(-14, 0, 0), step=1., mouth=.6, out=1.4), dict(la=(-36, 78), ra=(26, 78), hop=5., eyes='wide', mouth=.8, out=1.2), dict(lean=16, hop=5., la=(-44, 34), ra=(18, 70), eyes='shut', mouth=1., pos=(-14, 0, 0), step=1., out=1.6), dict(lean=-9, eyes='shut', mouth=.4, out=.6), (dict(la=(-22, 44), ra=(6, 44), eyes='shut'), dict(la=(-16, 48), ra=(-2, 48), eyes='glad')), dict(lean=-6, squash=.9, eyes='shut', nod=14, la=(-24, 18), ra=(18, 18)), lambda t: dict(nod=3 * s(t), out=1 + .06 * s(t)))
    F['shut'] = [P(shut=1.)]; F['knock'] = [P(shut=1., lean=a) for a in (-4, 4, -3, 2)]; F['out'] = [P(out=o, eyes='wide', mouth=.4) for o in (.2, 1.5, 1.)]; F['throws'] = [P(la=(-14, 74), glow=1., mouth=.3), P(la=(-48, 60), lean=8, mouth=.5)]
    F['breath'] = [P(puff=a, nod=-5 - 9 * a, eyes='shut', out=1.1, la=(-30, 44 + 8 * a), ra=(24, 44 + 8 * a)) for a in (0., .2, .4, .6, .8, 1.)]; F['cuh'] = [P(mouth=1., nod=-4, eyes='wide', out=1.4, la=(-34, 50), ra=(26, 50)), P(mouth=.3, eyes='wide', out=1.2)]; F['cough'] = [P(lean=a, nod=12, eyes='shut', mouth=m, la=(-20, 48)) for a, m in ((9, .8), (4, .2))]; F['open'] = [P(eyes='wide', mouth=.2, la=(-24, 30), ra=(18, 30), nod=4), P(eyes='shut', la=(-24, 30), ra=(18, 30), nod=7)]; F['talk'] = [P(mouth=.8, la=(-32, 48)), P(mouth=.1)]; F['reads'] = [P(nod=10, la=(-22, 46), ra=(-6, 46), eyes='shut')]; F['bare'] = [P(bare=1., nod=2 * s(i / 6)) for i in range(6)]; return F
