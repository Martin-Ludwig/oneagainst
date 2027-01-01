"""The two heroes on a map, seen from four sides: small, with the bodies of art/hero.py and art/partner.py.

python3 walk.py     assets/walkers.png: a row for each hero and side (right, down, left, up), four steps in it
                    assets/map_pair.png: the two on the maps of the worlds, a row for each: two to stand, four to walk
"""
import numpy as np
from PIL import Image
import champion, hero, partner, rig
from build import save
from raster import Canvas, hexc, rot
from rig import pose

W, H, OX, OY = 56, 48, 28, 5    # a cell, and where the feet stand in it
SIZE = .47
SIDES = ((26, False), (74, False), (26, True), (-106, False))   # yaw, mirrored


def steps(worn):
    """Pass, right foot, pass, left foot."""
    out = []
    for i, k in enumerate((0, 1, 0, -1)):
        up = 1.4 if k == 0 else 0
        out.append(pose(pelvis=(0, 19.0 + up, 0), lean=4, wind=i / 4, sheathed=True, aim=-66, worn=worn,
                        footR=(7 * k, 0 if k else 1.5 * (i == 0), 4), footL=(-7 * k, 0 if k else 1.5 * (i == 2), -4), toeR=-14 * (k < 0), toeL=-14 * (k > 0),
                        handR=(-6 * k + 1, 19.5, 11), handL=(6 * k + 2, 20, -9), elbowR=(-1, -.2, .5), elbowL=(-1, -.2, -.5)))
    return out


def draw(p, who, yaw, mirror):
    c = Canvas(W, H, OX, OY, yaw=yaw, pitch=16, mirror=mirror); c.world = np.eye(3) * SIZE * rig.SIZE_UP; c.stretched = True
    s = rig.Rig(c, p, rig.BUILD | who.BUILD); eyes = []
    s.face = lambda e1, e2, *_, **__: eyes.extend((e1, e2))
    who.dress(s); c.dots = []
    if yaw > 0:
        for e in eyes: c.dot(e, 1, 2, hexc('fff8f0'), dx=-1); c.dot(e, 1, 2, hexc('1c1028'))
    return c.finish(rig.MATS | who.MATS, front=1)[0]


if __name__ == '__main__':
    sheet = np.zeros((H * 8, W * 4, 4), np.uint8)
    for j, (who, worn) in enumerate(((hero, False), (partner, True))):
        for k, (yaw, mirror) in enumerate(SIDES):
            for i, p in enumerate(steps(worn)): sheet[(j * 4 + k) * H:(j * 4 + k + 1) * H, i * W:(i + 1) * W] = draw(p, who, yaw, mirror)
    save(sheet, 'walkers')
    left, top, w, h = 40, 52, 76, 70                            # the part of a picture that they fill, see mapPair in map.go
    rows = []
    for who, worn in ((hero, False), (partner, True)):
        poses = [who.frames()['rest'][i] for i in (0, 2)] + steps(worn); row = []
        for p in poses:
            a = who.draw(p | dict(small=.8))[0]; a[..., 3] = np.where(a[..., 3] > 110, 255, 0); m = a[..., 3] > 0
            edge = (np.roll(m, 1, 0) | np.roll(m, -1, 0) | np.roll(m, 1, 1) | np.roll(m, -1, 1)) & ~m; a[edge] = (*hexc('fffbe8'), 255)
            row.append(a[top:top + h, left:left + w])
        rows.append(np.concatenate(row, 1))
    save(np.concatenate(rows), 'map_pair')
