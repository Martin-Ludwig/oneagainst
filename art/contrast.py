"""How light fighters are and what lies behind them, as L* from 0 (black) to 100 (white).

python3 art/contrast.py                      every figure, from its idle pose
python3 art/contrast.py <with> <without>     two films of one fight, see art/shots/contrast.sh
"""
import os, re, sys
import numpy as np
from PIL import Image

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')


def lightness(rgb):
    a = np.asarray(rgb, float) / 255; y = np.where(a <= .04045, a / 12.92, ((a + .055) / 1.055) ** 2.4) @ [.2126, .7152, .0722]
    return np.where(y > .008856, 116 * np.cbrt(y) - 16, 903.3 * y)


def figures():
    for name, *box in re.findall(r'\t"(\w+)": \{\n\t\t"idle": \{\n\t\t\t\{(\d+), (\d+), (\d+), (\d+)', open(f'{ROOT}/atlas.go').read()):
        x, y, w, h = map(int, box); s = np.asarray(Image.open(f'{ROOT}/assets/{name}.png').convert('RGBA'))[y:y + h, x:x + w]
        body = lightness(s[..., :3])[s[..., 3] > 0]; body = body[body > 16]      # without the outline
        print(f'{name:10} mean {body.mean():3.0f}   from {np.percentile(body, 20):3.0f} to {np.percentile(body, 80):3.0f}')


def seen(path):
    """The picture as the browser shows it: the canvas lets a little of the page through."""
    im = Image.open(path).convert('RGBA'); page = Image.new('RGBA', im.size, '#181818'); page.alpha_composite(im); return page.convert('RGB')


def fight(film, empty, name):
    from scipy.ndimage import binary_dilation as grow
    share = lambda v: np.histogram(v, 20, (0, 100))[0] / len(v)
    for who, (x0, x1) in (('hero', (110, 270)), ('foe', (350, 560))):
        rows = []
        for shot in sorted(os.listdir(film)):
            a, b = (lightness(seen(f'{d}/{shot}')) for d in (film, empty))
            m = np.zeros(a.shape, bool); m[125:300, x0:x1] = (abs(a - b) > 6)[125:300, x0:x1]
            ring = grow(m, iterations=14) & ~grow(m, iterations=2); ring[295:] = False; body = a[m]; body = body[body > 16]
            rows.append((body.mean(), b[ring].mean(), b[ring].std(), np.minimum(share(body), share(b[ring])).sum() * 100))
        print(f'{name} {who:4}  fighter %.0f   behind %.0f   spread %.0f   overlap %.0f %%' % tuple(np.mean(rows, 0)))


if __name__ == '__main__':
    if len(sys.argv) > 2: fight(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else '')
    else: figures()
