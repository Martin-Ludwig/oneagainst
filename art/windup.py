"""Windup: a tin soldier who has guarded the stairs of the tower ever since somebody last turned his key."""
import numpy as np
from raster import Canvas, ik, mix, rot, slab, hexc, lerp
from clock import GLOW, METAL, R, axes, disc, drum, key, pose as make, sheet, spring

MATS = METAL | {
    'coat':  (R('2c0c28', '641a34', 'ac2c3c', 'e4584c', 'ffb08c'), .6),
    'pants': (R('1c1c3c', '343c6c', '5868a4', '8ca4d4', 'd4e8fc'), .4),
    'face':  (R('6c3c40', 'b0705c', 'eab088', 'ffdcb0', 'fff6dc'), .4, .04),
    'hat':   (R('12122a', '20244a', '343c70', '545ea0', '98a4dc'), .6),
    'plume': (R('6c6480', 'a8a8c0', 'dce0e8', 'ffffff', 'ffffff'), .1),
}
W, H, OX, OY = 156, 122, 74, 12
SCALE = 1.1
SIZE = (W, H, OX, OY)
BASE = dict(pos=(0, 0, 0), lean=0, twist=0, tip=0, handN=(9, 20, 17), handF=(14, 24, -15), footN=(0, 0, 6), footF=(2, 0, -6),
            turn=0.0, jaw=0.0, nod=0, eyes='open', body=0, pop=0.0, phase=0.0)


def pose(**kw): return make(BASE, **kw)


def draw(p):
    c = Canvas(W, H, OX, OY, yaw=34, pitch=9, mirror=True)
    c.world = rot('z', p['body']) * SCALE; c.stretched = True
    if p['body']: c.shift = np.array([.34, .07, 0]) * abs(p['body'])   # he falls, but stays in the picture
    B = rot('x', p['tip']) @ rot('z', -p['lean'])
    o = np.array(p['pos'], float) + (0, 17, 0)
    at = lambda v: o + B @ np.array(v, float)
    T = B @ rot('y', p['twist']); tw = lambda v: o + T @ np.array(v, float)

    for foot, s in ((p['footF'], -1), (p['footN'], 1)):      # stiff legs, no knees
        foot = np.array(foot, float); hip = at((0, 1, 5 * s))
        c.tube([hip, foot + (0, 4, 0)], [4.4, 3.8], 'pants')
        c.blob(foot + (1.8, 2.4, 0), (6.4, 3.2, 4.4), 'black')

    def arm(hand, s):
        sh = tw((0, 21, 14 * s)); hand = o + B @ (np.array(hand, float) - (0, 17, 0))
        el, hand = ik(sh, hand, 12, 13, (-.5, -.8, .4 * s))
        c.blob(sh, (4.8, 4.8, 4.4), 'brass')
        c.tube([sh, el, hand], [3.8, 3.4, 3.4], 'coat')
        d = hand - el; d /= np.linalg.norm(d) + 1e-6
        c.tube([hand - d * 3.4, hand - d * 2.2], [4.3], 'brass')
        c.blob(hand + d * 1.8, (5.0, 4.8, 4.8), 'enamel')
        return hand + d * 2
    key(c, tw((-10, 13, 0)), T, p['turn'], 1.12)
    far = arm(p['handF'], -1)

    # a drum for a chest
    c.hull(tw((0, 2, 0)), drum(3, 10.5), 'pants', R=T)
    c.hull(tw((0, 14, 0)), drum(10.5, 12, 16, 14.2), 'coat', R=T)
    c.hull(tw((0, 5, 0)), drum(1.5, 12.2, 16), 'black', R=T)
    c.hull(tw((11.6, 5, 0)), slab(1.4, 2.4, 2.8, .8), 'brass', R=T)
    c.hull(tw((0, 24.6, 0)), drum(1.2, 12.4, 16), 'brass', R=T)
    for y in (10, 15, 20):                                   # cords across the coat
        for s in (-1, 1): c.tube([tw((14.0, y, 0)), tw((12.4, y + .8, 6 * s))], [.9], 'brass')
        c.blob(tw((14.2, y, 0)), 1.5, 'brass')

    # the head sits on a spring, which shows when he loses it
    k = p['pop']; base = tw((0, 25, 0)); lift = np.array([2, 22, 0]) * k
    if k > 0: spring(c, base, base + lift + (0, 2, 0), 3.4, 4)
    N = T @ rot('y', -16) @ rot('z', -p['nod']); hd = base + lift + N @ np.array([0, 9, 0]); h = lambda v: hd + N @ np.array(v, float)
    c.hull(h((0, 1, 0)), drum(8, 9.2, 16), 'face', R=N)
    j = p['jaw']
    c.hull(h((3.4, -5.4 - 3.4 * j, 0)), slab(7, 2.7, 5.2, 1.4), 'face', R=N)      # the jaw of a nutcracker
    if j > .1: c.hull(h((3.4, -3.0 - 1.4 * j, 0)), slab(6.3, 1.2 + 1.2 * j, 4.8, .5), 'black', R=N)
    c.tube([h((10.0, -1.0, -5)), h((11.2, -.6, 0)), h((10.0, -1.0, 5))], [.9, 1.5, .9], 'black')
    c.blob(h((11, 2, 0)), 1.9, 'face')
    # the hat
    c.hull(h((0, 9.4, 0)), drum(1.5, 11.4, 16), 'black', R=N)
    c.hull(h((-.5, 18.4, 0)), drum(8.4, 9.4, 16, 11), 'hat', R=N)
    c.hull(h((-.5, 26.6, 0)), drum(1.1, 11.4, 16), 'brass', R=N)
    c.blob(h((10.2, 18, 0)), (1.6, 4.4, 4.0), 'brass', R=N)
    c.tube([h((4, 27, 0)), h((3, 33, 0)), h((-1, 37, 0))], [2.4, 3.3, 1.6], 'plume')
    ink, red = hexc('1c1430'), hexc('e87860')
    for z in (5.2, -3.6):
        e = h((np.sqrt(94 - z * z), 3.6, z))
        if p['eyes'] == 'shut': c.dot(e, 4, 1, ink)
        else:
            c.dot(e, 3, 5, ink); c.dot(e, 1, 2, hexc('ffffff'), dx=-1, dy=-1)
            if p['eyes'] == 'fierce': c.dot(e, 5, 1, ink, dy=-4)
    c.dot(h((7, 0, 7.4)), 3, 2, red)
    near = arm(p['handN'], 1)
    c.cut(H - OY + 4)
    img, twin = c.finish(MATS, front=-1, ember=GLOW)
    ax = axes(c, W, H, OX, OY)
    return img, twin, dict(hilt=ax(near), tip=ax(near + (5, 1, 0)), off=ax(tw((-22, 13, 0))))


def frames():
    F = {'idle': []}
    for i in range(6):      # he rocks from one foot to the other while the key runs down
        t = i / 6; s, k = np.sin(2 * np.pi * t), np.cos(2 * np.pi * t)
        F['idle'].append(pose(tip=4.5 * s, turn=-30 * i, footN=(0, 2.4 * max(s, 0), 6), footF=(2, 2.4 * max(-s, 0), -6), handN=(9 + 3 * k, 20, 17), handF=(14 - 3 * k, 24, -15)))
    idle = F['idle'][0]; go, back = sheet(idle, mix)
    a = pose(pos=(-4, 0, 0), lean=-8, twist=-30, handN=(-14, 34, 18), handF=(17, 28, -14), footN=(-6, 0, 6), eyes='fierce', turn=-80)
    F['wind'] = go(a)
    hit = pose(pos=(9, 0, 0), lean=12, twist=26, handN=(33, 38, 6), handF=(-2, 22, -18), footN=(-5, 0, 6), footF=(14, 0, -6), eyes='fierce', jaw=.7, turn=-150)
    F['slash'] = [hit, hit | dict(turn=-165)] + back(hit, eyes='fierce', jaw=0)
    b = pose(pos=(-4, 0, 0), lean=-14, twist=20, handN=(10, 58, 14), handF=(6, 58, -14), footF=(8, 3, -6), eyes='fierce', turn=-110)
    F['draw'] = go(b)
    chop = pose(pos=(10, -1, 0), lean=22, handN=(32, 17, 10), handF=(32, 20, -8), footN=(-4, 0, 6), footF=(16, 0, -6), eyes='fierce', jaw=1, turn=-220)
    F['stab'] = [chop, chop | dict(turn=-235)] + back(chop, eyes='fierce', jaw=0)
    # he winds himself up: a turn of the key for each frame
    w = pose(pos=(-1, -1, 0), lean=9, twist=-12, handN=(-16, 24, 17), handF=(-18, 30, -13), eyes='shut', nod=12)
    F['gather'] = [mix(idle, w, t) | dict(turn=70 * i, eyes='shut') for i, t in enumerate((.5, 1, 1, 1))]
    up = pose(pos=(0, 2, 0), lean=-5, handN=(12, 34, 20), handF=(14, 36, -18), eyes='fierce', jaw=.6, nod=-6, turn=20)
    F['cast'] = [up | dict(tip=5), up | dict(tip=-5, turn=60)] + back(up, jaw=0)
    # and lets go: he spins like a top
    r = pose(pos=(-5, -1.5, 0), lean=-10, twist=-70, handN=(-16, 40, 16), handF=(14, 34, -18), eyes='fierce', jaw=.5, turn=200)
    F['raise'] = [mix(idle, r, t) | dict(turn=60 * i, tip=3 * (-1) ** i, eyes='fierce') for i, t in enumerate((.35, .7, .92, 1))]
    s1 = pose(pos=(8, 2, 0), lean=10, twist=40, handN=(34, 40, 16), handF=(-22, 40, -14), footN=(4, 0, 4), footF=(12, 3, -4), eyes='fierce', jaw=1)
    F['final'] = [s1, s1 | dict(twist=150, turn=-90, handN=(-20, 40, -18), handF=(32, 40, 16)), s1 | dict(twist=370, turn=-180)] + back(s1 | dict(twist=30), eyes='fierce', jaw=0)
    hurt = pose(pos=(-7, 0, 0), lean=-20, handN=(12, 36, 20), handF=(16, 40, -17), footF=(8, 5, -6), eyes='shut', jaw=1, pop=.28, nod=-14, turn=-20)
    F['hurt'] = [hurt, mix(hurt, idle, .5) | dict(eyes='shut', jaw=0, pop=0)]
    d1 = pose(pos=(-4, 0, 0), lean=-12, body=26, handN=(8, 40, 20), handF=(10, 44, -17), eyes='shut', jaw=1, pop=.5, turn=-60)
    d2 = pose(pos=(-2, 0, 0), body=86, handN=(4, 42, 20), handF=(8, 46, -17), eyes='shut', jaw=1, pop=.75, nod=-20, turn=-70)
    F['down'] = [mix(hurt, d1, .6) | dict(eyes='shut'), d1, d2 | dict(body=62), d2]
    return F
