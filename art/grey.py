"""Pales figures for the place that lost its colors: python3 art/grey.py

Writes <figure>_grey.png and <figure>_grey_light.png next to the originals, their frames
lie in the same places. The names are repeated in greys (world.go)."""
import os
import numpy as np
from PIL import Image

ASSETS = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets')
for name in ('scrapcat', 'patchwork', 'doorman'):
    for part in ('', '_light'):
        a = np.array(Image.open(f'{ASSETS}/{name}{part}.png').convert('RGBA')).astype(float); g = (a[..., :3] * (.3, .5, .2)).sum(-1, keepdims=True)
        a[..., :3] = g * (.94, .95, 1.) + (a[..., :3] - g) * .07; path = f'{ASSETS}/{name}_grey{part}.png'
        Image.fromarray(a.round().astype(np.uint8)).quantize(128, method=Image.Quantize.FASTOCTREE, dither=Image.Dither.NONE).save(path, optimize=True); print(name + '_grey' + part, os.path.getsize(path) // 1024, 'KB')
