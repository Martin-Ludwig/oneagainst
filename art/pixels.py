"""Checks the pixel rule of docs/pixel.md: a painted pixel is one pixel of the screen.

  python3 art/pixels.py            every picture of the game, and the signs that the code enlarges
  python3 art/pixels.py list       writes art/pixels.txt anew, only after something got finer

It measures how large the pixels of a picture are on the screen: how much the game enlarges it (KINDS), times how large they
are inside of the picture itself, because a coarse figure may be pasted into a fine still. What was there before the rule stands in
art/pixels.txt with its size. That list may only get shorter: a new picture, or one that got coarser, fails.
"""
import glob, os, re, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from PIL import Image

ART = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(ART); LIST = f'{ART}/pixels.txt'
SOFT = {'glow', 'shadow', 'ring', 'star', 'burst', 'slash', 'vignette', 'font'}          # light and letters have no grain
LAYERS = ('_far', '_rays', '_lava', '_cloud', '_drift', '_near')                         # light, and what is blurred
ONE = {'acres', 'acres_map', 'acres_things', 'acres_clouds', 'walkers', 'map_pair', 'map_signs', 'skills', 'skills_fine', 'gear_fine', 'gear', 'tin', 'ui', 'moods',
       'galley', 'gallery', 'house', 'mould', 'buckets', 'bigstamp', 'puddles', 'ambush_folk', 'ambush_wall', 'boat_menu', 'boat_chart', 'chart', 'chest', 'ship', 'parts'}
ATLAS = re.split(r'^\t"(\w+)": \{$', open(f'{ROOT}/atlas.go').read(), flags=re.M)
FIGURES = {n: int(re.search(r'(\d+)\},', rows)[1]) for n, rows in zip(ATLAS[1::2], ATLAS[2::2])}              # how many pixels one of their units has


def enlarged(name, w):
    """How many pixels of the screen the game makes from one of the picture, 0 if it has no grain."""
    if name in SOFT or name.endswith(LAYERS) or name.endswith('_feet'): return 0
    if name.startswith(('story_', 'town_', 'village_')): return 2 if w <= 320 else 1                     # they fill the screen
    if name.startswith('map_') or name in ONE or name.endswith(('_ground', '_mid')): return 1         # maps in the old size are smoothed while they are loaded
    return 2 // min(FIGURES.get(name.replace('_grey', ''), 1), 2)                           # figures and things, a unit is two pixels of the screen


def inside(a, tile=32):
    """The size of the pixels inside of a picture: 2 if a part of it was painted in pairs."""
    a = a.astype(np.int16); a[a[..., 3] < 8] = 0; coarse = busy = 0
    X, Y = (np.abs(np.diff(a, axis=i)).sum(-1) > 20 for i in (1, 0))
    for y in range(0, a.shape[0] - tile + 1, tile):
        for x in range(0, a.shape[1] - tile + 1, tile):
            e, f = X[y:y + tile, x:x + tile], Y[y:y + tile, x:x + tile]; n, m = e.sum(), f.sum()
            if n < 60 or m < 60: continue
            busy += 1; coarse += max(e[:, ::2].sum(), e[:, 1::2].sum()) > .97 * n and max(f[::2].sum(), f[1::2].sum()) > .97 * m
    return 2 if coarse and coarse >= .04 * busy else 1


def measure(path):
    name = os.path.basename(path)[:-4]
    with Image.open(path) as im:
        k = enlarged(name, im.size[0])
        return name, k and k * inside(np.asarray(im.convert('RGBA')))


def signs():
    """Signs that the code draws larger than they were painted, by file."""
    out = {}
    for path in glob.glob(f'{ROOT}/*.go'):
        n = len(re.findall(r'h\.(?:mark|stampMark|sign)\([^\n]*?, [2-9], ', open(path).read()))
        if n: out['code ' + os.path.basename(path)] = n
    return out


def known():
    return {k: int(v) for k, v in (line.rsplit(' ', 1) for line in open(LIST).read().splitlines() if line and line[0] != '#')} if os.path.exists(LIST) else {}


if __name__ == '__main__':
    paths = sorted(p for p in glob.glob(f'{ROOT}/assets/*.png') if not p.endswith('_light.png'))
    with ProcessPoolExecutor() as pool: now = {n: k for n, k in pool.map(measure, paths, chunksize=32) if k > 1} | signs()
    if sys.argv[1:] == ['list']:
        open(LIST, 'w').write('# Pictures from before the pixel rule (docs/pixel.md) and the size of their pixels on the screen, and how many signs a file of code enlarges.\n# Only art/pixels.py list writes this. It may only get shorter.\n' + ''.join(f'{k} {v}\n' for k, v in sorted(now.items())))
    old = known(); bad = {k: v for k, v in now.items() if v > old.get(k, 0)}
    for k in sorted(bad): print(f'{k}: {"enlarges " + str(bad[k]) + " signs" if k.startswith("code ") else "pixels of size " + str(bad[k])}, allowed {old.get(k, "1, paint it finer" if not k.startswith("code ") else 0)}')
    finer = [k for k in old if now.get(k, 0) < old[k]]
    print(f'grain: {len(paths)} pictures, {len(old)} known exceptions, {len(bad)} wrong' + (f', {len(finer)} got finer: run art/pixels.py list' if finer else ''))
    sys.exit(bool(bad))
