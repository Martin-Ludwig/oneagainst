"""Fullest Jar: the largest jar on the shelf. A whole wedding dances in it, and it does not share the cake. Its lid is shut until the other one of the two knocks."""
from jamjar import *
import jamjar

W, H, OX, OY = SIZE = (280, 226, 150, 12)
REST = jamjar.REST | dict(la=(-36, 40), ra=(36, 40))


def draw(p): return paint(p, SIZE, 1.62, 'party')


def frames():
    """open_: the lid stands open. hugs: this is mine. talk."""
    F = moves(REST); F |= {f'open_{a}': [q | dict(lid=1., eyes='wide' if a in ('idle', 'hurt') else q['eyes']) for q in F[a]] for a in ('idle', 'wind', 'slash', 'raise', 'final', 'hurt')}; F['hugs'] = [REST | dict(la=(-20, 34), ra=(16, 34), eyes='fierce', turn=t) for t in (0., .5)]; F['talk'] = [REST | dict(mouth=.6, la=(-38, 56)), REST | dict()]; return F
