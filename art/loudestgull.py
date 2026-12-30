"""Loudest Gull: the largest gull on the pier, and her cap is too small. She sits in front, so she has to shout."""
from ticketgull import *
import ticketgull

W, H, OX, OY = SIZE = (290, 214, 154, 12)
REST = ticketgull.REST | dict(pliers=0., puff=1.)


def draw(p): return paint(p, SIZE, 1.36, True)


def frames():
    """shouts, claps."""
    F = moves(REST); F['shouts'] = [REST | dict(beak=1., la=(-46, 58), ra=(42, 58), puff=1. + .5 * i, nod=-6) for i in range(2)]; F['claps'] = [REST | q for q in (dict(la=(-18, 44), ra=(12, 44), eyes='glad'), dict(la=(-10, 48), ra=(6, 48), eyes='glad'))]; return F
