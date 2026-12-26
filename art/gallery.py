"""The audience of the finale in the opera: ten seats in a row behind a rail, each once asleep and once awake.
Writes assets/gallery.png: first row asleep, second row awake, third row the rail in front of one seat, fourth row
a jar with a sound, an empty one and a pillow to throw.
Run from anywhere: python3 art/gallery.py"""
import importlib, os
import numpy as np
from PIL import Image
from dusk import SOFT, R, drum
from raster import Canvas, rot

HERE = os.path.dirname(os.path.abspath(__file__))
W, H, RAIL = 42, 40, 18
# who sits there, and the middle of the upper edge of the head: asleep and awake
SEATS = [('partner', (83, 64), (75, 50)), ('nightmayor', (88, 56), (91, 45)), ('ringmaster', (100, 70), (112, 50)), ('sootowl', (82, 45), (82, 42)),
         ('lamplighter', (82, 42), (91, 33)), ('monkey', (69, 30), (69, 26)), ('ticketman', (77, 41), (77, 31)), ('usher', (89, 40), (92, 34)),
         ('prompter', (77, 36), (75, 40)), ('cardshark', (72, 40), (77, 28))]


def bust(name, pose, at):
    img = Image.fromarray(importlib.import_module(name).draw(pose)[0], 'RGBA'); x, y = at[0] - W // 2, at[1] - 2
    return img.crop((x, y, x + W, y + H))


def rail():
    """Velvet with a golden edge, the same for every seat, so that they join."""
    a = np.zeros((RAIL, W, 4), np.uint8); a[..., 3] = 255
    for y, c in enumerate(['1c1230', 'fff0b0', 'f0bc50', 'a86830', '4c2438']): a[y, :, :3] = [int(c[i:i + 2], 16) for i in (0, 2, 4)]
    x = np.arange(W); fold = .5 + .5 * np.cos(2 * np.pi * x / 14)
    deep = 5 + 7 + 4 * np.sin(np.pi * ((x + .5) % W) / W)         # it hangs in a bow from knob to knob
    for y in range(5, RAIL):
        t = np.clip(fold * .8 + .2 - (y - 5) * .03, 0, 1)[:, None]
        a[y, :, :3] = np.round((np.array([64, 22, 84]) * (1 - t) + np.array([150, 62, 168]) * t) / 6) * 6
        edge = (y >= deep - 1.6) & (y < deep); a[y, edge, :3] = (240, 188, 80); a[y, y >= deep, 3] = 0
    for x0 in (0, W - 1): a[1:9, x0, :3] = (240, 188, 80)
    return Image.fromarray(a, 'RGBA')


def small(draw):
    """Something that hangs or flies, in the middle of a cell."""
    c = Canvas(W, H, W // 2, 4, yaw=20, pitch=8); draw(c)
    return Image.fromarray(c.finish(SOFT | {'jar': (R('c88c38', 'ffe08c', 'ffffe0'), 'glow'), 'ice': (R('34386c', '545c98', '8490c8', 'c0ccf0'), .7)}, front=-1)[0], 'RGBA')


def jar(mat):
    def draw(c): c.hull((0, 14, 0), drum(11, 9, 14), mat); c.hull((0, 27, 0), drum(2.4, 7.4, 14), 'cap'); c.tube([(0, 29, 0), (0, 33, 0)], [1.2], 'gold')
    return small(draw)


def pillow(c):
    T = rot('z', 14); c.blob((0, 17, 0), (12, 8, 6), 'white', R=T)
    for x in (-1, 1):
        for y in (-1, 1): c.blob(np.array((0, 17, 0)) + T @ np.array((x * 11, y * 6, 0)), 2.6, 'fluff')


if __name__ == '__main__':
    out = Image.new('RGBA', (W * len(SEATS), 3 * H + RAIL))
    for i, (name, asleep, awake) in enumerate(SEATS):
        F = importlib.import_module(name).frames()
        out.paste(bust(name, F['down'][-1] | ({'sleep': -1.} if 'sleep' in F['down'][-1] else {}), asleep), (i * W, 0)); out.paste(bust(name, F['idle'][0], awake), (i * W, H)); out.paste(rail(), (i * W, 2 * H))
    for i, img in enumerate((jar('jar'), jar('ice'), small(pillow))): out.paste(img, (i * W, 2 * H + RAIL))
    out.save(os.path.join(HERE, '..', 'assets', 'gallery.png'))
