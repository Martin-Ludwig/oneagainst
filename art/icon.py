"""The app icon: Tau and Riva before the morning sun, and the red cloth that flies behind them.

python3 art/icon.py            writes web/icons
python3 art/icon.py <picture>  a sheet to look at: how phones cut it, and how it looks when small
"""
import os, sys
import numpy as np
from PIL import Image, ImageDraw
import hero, partner, rig
from raster import Canvas, hexc

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'web', 'icons')
ROOM = 80       # the whole picture, for phones that cut a shape out of it: what matters lies in a circle of 64
TIGHT = 64      # the middle of it, for all others
SUN = (43, 33)
SKY = ((15, 'fff0b8'), (20, 'ffdc8c'), (25, 'fcc078'), (30, 'e8a48c'), (36, '9c8cb0'), (43, '6478a8'), (51, '485c90'), (99, '384878'))

TAU = rig.pose(lean=0, pelvis=(0, 19.8, 0), handR=(-2, 18.5, 11), handL=(-9, 24, -6), aim=-170, sheathed=True, wind=.1)
RIVA = partner.IDLE | dict(handL=(17, 23, -5), handR=(3, 18, 12), wind=.1)


def sky():
    """The sun and rings of light around it."""
    y, x = np.mgrid[:ROOM, :ROOM] + .5; far = np.hypot(x - SUN[0], y - SUN[1]); img = np.zeros((ROOM, ROOM, 4), np.uint8)
    for r, color in reversed(SKY): img[far < r] = (*hexc(color), 255)
    return Image.fromarray(img)


def cloth():
    """A wide cloth from the shoulders on the right to its two ends on the left, in slow waves."""
    c = Canvas(ROOM, ROOM, 0, 0, yaw=0, pitch=0); c.new()
    for v in np.linspace(0, 1, 60):
        end = -6 + 9 * (1 - abs(2 * v - 1)); pts = []                               # the notch between the ends
        for t in np.linspace(0, 1, 22):
            wave = np.sin(t * 7.5 - v * 1.6)
            pts.append((50 + (end - 50) * t, 27 + 11 * t + wave * 3.4 * t - (v - .5) * (12 + 24 * t), 7 * np.cos(t * 7.5 - v * 1.6) * (.3 + t)))
        c.tube(pts, [2.6], 'scarf', new=False)
    return Image.fromarray(c.finish(rig.MATS, front=1, crisp=True)[0])


def icon():
    img = sky(); img.alpha_composite(cloth())
    for who, pose, x, y in ((hero, TAU, -30, -28), (partner, RIVA, -48, -24)):
        layer = Image.new('RGBA', img.size); layer.paste(Image.fromarray(who.draw(pose)[0]), (x, y)); img.alpha_composite(layer)
    return img.convert('RGB')


def tight(img, size=TIGHT):
    a = (ROOM - size) // 2; return img.crop((a, a, a + size, a + size))


def larger(img, k): return img.resize((img.width * k, img.height * k), Image.NEAREST)


def sheet(img, path):
    """The square, the circle some phones cut out, small sizes and grey."""
    S = Image.new('RGB', (1120, 680), (44, 44, 52)); big, room = larger(tight(img), 8), larger(img, 6)
    hole = Image.new('L', room.size); ImageDraw.Draw(hole).ellipse((0, 0, 479, 479), fill=255)
    S.paste(big, (20, 20)); S.paste(room, (580, 20), hole); x = 20
    for n in (96, 60, 48, 32, 16): S.paste(big.resize((n, n), Image.LANCZOS), (x, 560)); x += n + 20
    S.paste(big.resize((96, 96), Image.LANCZOS).convert('L'), (x, 560)); S.save(path)


if __name__ == '__main__':
    img = icon()
    if len(sys.argv) > 1: sheet(img, sys.argv[1]); sys.exit()
    for name, part, k in (('icon-512', tight(img), 8), ('icon-192', tight(img), 3), ('icon-180', tight(img, 60), 3), ('icon-maskable', img, 8)):
        larger(part, k).quantize(256, dither=Image.Dither.NONE).save(f'{OUT}/{name}.png', optimize=True)
