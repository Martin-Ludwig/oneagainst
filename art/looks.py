"""Finds figures that look the wrong way and faces that something covers.

  python3 art/looks.py                    every still and figure that differs from origin/dev
  python3 art/looks.py quarrel puddle     only these stills and figures
  python3 art/looks.py all                every still and figure

A still fails if somebody looks out of it: nobody and nothing large in front, and somebody or something behind. A figure fails if an
arm, a weapon or anything else lies in front of an eye, for the eyes are painted over everything and shine through.
Whoever is meant to stand like that goes into art/looks.txt, with the reason.
"""
import functools, importlib, os, re, subprocess, sys, warnings
from concurrent.futures import ProcessPoolExecutor, as_completed
import numpy as np
warnings.simplefilter('ignore')
ART = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(ART); sys.path[:0] = [ART, ART + '/concept']
import raster
import hero, partner, stage

NEAR, TALL, DEEP = 50, 90, 4.      # pixels to the next one, height of what one can look at, how far in front of an eye something has to be


class Drawn(np.ndarray):
    """A picture that knows who is on it and where they look: 1 to the right, -1 to the left."""
    def __array_finalize__(self, other): self.who, self.way = getattr(other, 'who', None), getattr(other, 'way', 0)


def named(img, who, way): img = np.asarray(img).view(Drawn); img.who, img.way = who, way; return img


def naming(fn, who):
    @functools.wraps(fn)
    def draw(*a, **kw): out = fn(*a, **kw); return (named(out[0], who, 1), *out[1:]) if isinstance(out, tuple) else out
    return draw


for module, who in ((hero, 'Tau'), (partner, 'Riva')):       # before the stills are loaded, which keep some of these
    for name in [n for n in vars(module) if n == 'draw' or n.startswith('draw_')]: setattr(module, name, naming(getattr(module, name), who))

cut = stage.figure
def figure(name, *a):
    img, ox, oy = cut(name, *a); ours = {'hero': 'Tau', 'partner': 'Riva'}.get(name.split('_')[0])
    return named(img, ours or name, 1 if ours else -1), ox, oy
stage.figure = figure

finish, covered, only_eyes, rough = raster.Canvas.finish, [], [], []
class Seen(Exception): pass
def finished(self, *a, **kw):
    for x, y, w, h, _ in self.dots:
        if w < 2 or h < 3 or (x, y) not in self.eyes: continue
        z = self.z[y * raster.SS:(y + h) * raster.SS, x * raster.SS:(x + w) * raster.SS]
        if z.size and np.median(z) - self.eyes[x, y] > DEEP: covered.append((x, y))
    for x, y, w, h, *_, shut in self.sockets:
        z = self.z[y * raster.SS:(y + h) * raster.SS, x * raster.SS:(x + w) * raster.SS]
        if not shut and w > 2 and z.size and np.median(z) - self.eyes[x, y] > DEEP: covered.append((x, y))
    if only_eyes: raise Seen
    if rough:                                                # where something is, without its colours, which take long
        img = np.zeros((self.h, self.w, 4), np.uint8); img[(self.m >= 0).reshape(self.h, raster.SS, self.w, raster.SS).any((1, 3))] = 255; out = img, img.copy()
    else: out = finish(self, *a, **kw)
    if self.mirrored: out = (named(out[0], 'somebody', -1), *out[1:])
    return out
raster.Canvas.finish = finished

begin, dot = raster.Canvas.__init__, raster.Canvas.dot
def init(self, *a, mirror=False, **kw): begin(self, *a, mirror=mirror, **kw); self.mirrored, self.eyes = mirror, {}
def dotted(self, p, *a, **kw): dot(self, p, *a, **kw); self.eyes[self.dots[-1][:2]] = self.view(p)[2]
eye = raster.Canvas.eye
def looked(self, p, *a, **kw): eye(self, p, *a, **kw); self.eyes[self.sockets[-1][:2]] = self.view(p)[2]
raster.Canvas.__init__, raster.Canvas.dot, raster.Canvas.eye = init, dotted, looked

placed, sprite = [], stage.Stage.sprite
def put(s, img, ox, oy, x, y, k=2, flip=False, **kw):
    placed.append((getattr(img, 'who', None), getattr(img, 'way', 0) * (-1 if flip else 1), x, img.shape[0] * k)); return sprite(s, img, ox, oy, x, y, k, flip, **kw)
stage.Stage.sprite = put

import story                                                 # not before everything above is in place


def still(name):
    only_eyes.clear(); rough[:] = [1]; placed.clear()
    try:
        try: story.one(name, keep=False)
        except Exception: rough.clear(); placed.clear(); story.one(name, keep=False)      # some look at the colours
    except Exception as e: return name, [f'cannot be painted any more, {type(e).__name__} {e}']
    people = [p for p in placed if p[0] and -20 < p[2] < 660]; bad = []
    for who, way, x, _ in people:
        ahead = any((q[2] - x) * way > NEAR and (q[0] or q[3] >= TALL) for q in placed)
        behind = any((x - q[2]) * way > NEAR and (q[0] or q[3] >= TALL) for q in placed)
        if who != 'somebody' and behind and not ahead: bad.append(f'{who} at {x} looks out of the picture to the {"right" if way > 0 else "left"}, away from everything')
    return name, bad


def body(name):
    """The eyes in every frame of a figure."""
    parts = name.split('_'); module = next((m for m in ('_'.join(parts[:i]) for i in range(len(parts), 0, -1)) if os.path.exists(f'{ART}/{m}.py')), None)
    m = importlib.import_module(module) if module else None
    if not hasattr(m, 'frames') or not hasattr(m, 'draw'): return name, []
    bad = []; only_eyes.append(1)                            # what comes after them takes long
    try: poses = m.frames()
    except TypeError: poses = {}
    for anim, frames in poses.items():
        for i, p in enumerate(frames):
            covered.clear()
            try: m.draw(p)
            except (Seen, KeyError): pass                    # some are only drawn with more than their pose
            if covered: bad.append(f'something lies in front of an eye in {anim} {i}')
    only_eyes.clear(); return name, bad


def changed():
    out = subprocess.run('git diff --name-only $(git merge-base origin/dev HEAD) -- assets; git ls-files -o --exclude-standard assets', shell=True, cwd=ROOT, text=True, capture_output=True).stdout.split()
    return [os.path.basename(f)[:-4] for f in out]


def known(): return {l.split()[0] for l in open(f'{ART}/looks.txt') if l.strip() and l[0] != '#'}


def main(names):
    every = names == ['all']; figures = re.findall(r'^\t"(\w+)": \{$', open(f'{ROOT}/atlas.go').read(), re.M)
    if every: names = [f[:-4] for f in sorted(os.listdir(f'{ROOT}/assets')) if f.startswith('story_')] + figures
    names = [n for n in dict.fromkeys(names or changed()) if n.removeprefix('story_') not in known()]
    stills = [n.removeprefix('story_') for n in names if n.startswith('story_') or os.path.exists(f'{ROOT}/assets/story_{n}.png')]
    bodies = [n for n in names if n in figures and n.split('_')[0] not in ('hero', 'partner')]
    wrong = 0
    with ProcessPoolExecutor(4) as ex:
        for f in as_completed([ex.submit(still, n) for n in stills] + [ex.submit(body, n) for n in bodies]):
            name, bad = f.result(); wrong += len(bad) > 0
            for b in bad: print(f'{name}: {b}', flush=True)
    print(f'{len(stills)} stills and {len(bodies)} figures, {wrong} to look at' + (': turn them, or write the reason into art/looks.txt' if wrong else ''))
    return wrong


if __name__ == '__main__': sys.exit(main(sys.argv[1:]) > 0)
