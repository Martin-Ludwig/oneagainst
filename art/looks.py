"""Finds figures that look the wrong way, faces that something covers, eyes that lie at the edge of a face, and
whoever sits on nothing.

  python3 art/looks.py                    every still and figure that differs from origin/dev
  python3 art/looks.py quarrel puddle     only these stills and figures
  python3 art/looks.py all                every still and figure

A still fails if somebody looks out of it: nobody and nothing large in front, and somebody or something behind. A figure fails if an
arm, a weapon or anything else lies in front of an eye, for the eyes are painted over everything and shine through.
Tau and Riva sit on nothing if neither a thing lies under them nor anything in the picture ends or begins there, for example
the edge of a jetty. An eye has to have skin on both sides, or it looks glued onto the face.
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
    def __array_finalize__(self, other): self.who, self.way, self.hip, self.F = getattr(other, 'who', None), getattr(other, 'way', 0), getattr(other, 'hip', None), getattr(other, 'F', 1)


def named(img, who, way): img = np.asarray(img).view(Drawn); img.who, img.way = who, way; return img


def naming(fn, who):
    @functools.wraps(fn)
    def draw(*a, **kw):
        out = fn(*a, **kw)
        if not isinstance(out, tuple): return out
        img = named(out[0], who, 1); p = a[0] if a and isinstance(a[0], dict) else {}; x, y = p.get('pelvis', (0, 99, 0))[:2]
        if 8 < y < 17 and max(p[f][1] for f in ('footR', 'footL')) < 4: img.hip = x, y - 1.5                   # what is under it, from between the feet
        return img, *out[1:]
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
    for x, y, w, h, _ in () if self.sunk else self.dots:
        if w < 2 or h < 3 or (x, y) not in self.eyes: continue
        z = self.z[y * raster.SS:(y + h) * raster.SS, x * raster.SS:(x + w) * raster.SS]
        if z.size and np.median(z) - self.eyes[x, y] > DEEP: covered.append((x, y))
    for x, y, w, h, *_, shut in self.sockets:
        z = self.z[y * raster.SS:(y + h) * raster.SS, x * raster.SS:(x + w) * raster.SS]
        if not shut and w > 2 and z.size and np.median(z) - self.eyes[x, y] > DEEP: covered.append((x, y))
    if only_eyes: raise Seen
    if rough:                                                # where something is, without its colours, which take long
        img = np.zeros((self.h, self.w, 4), np.uint8); img[(self.m >= 0).reshape(self.h, len(self.m) // self.h, self.w, -1).any((1, 3))] = 255; out = img, img.copy()
    else: out = finish(self, *a, **kw)
    if self.mirrored: out = (named(out[0], 'somebody', -1), *out[1:])
    return out
raster.Canvas.finish = finished

hanging, settle = [], raster.Canvas.settle
def settled(self, MM):
    """Looks at every dark eye, as it is painted, for the skin to its left and right."""
    h, w = MM.shape
    for spots, c in settle(self, MM):
        if not spots: yield spots, c; continue                                        # something lies over all of it
        xs, ys = [s[0] for s in spots], [s[1] for s in spots]; x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
        if max(c) < 90 and y1 - y0 >= 5:
            sides = [sum(0 <= X < w and 0 <= Y < h and MM[Y, X] >= 0 for Y in range(y0, y1 + 1)) / (y1 - y0 + 1) for X in (x0 - 1, x1 + 1)]
            if min(sides) < .5: hanging.append((x0 // self.F, y0 // self.F))
        yield spots, c
raster.Canvas.settle = settled

begin, dot = raster.Canvas.__init__, raster.Canvas.dot
def init(self, *a, mirror=False, **kw): begin(self, *a, mirror=mirror, **kw); self.mirrored, self.eyes = mirror, {}
def dotted(self, p, *a, **kw): dot(self, p, *a, **kw); self.eyes[self.dots[-1][:2]] = self.view(p)[2]
eye = raster.Canvas.eye
def looked(self, p, *a, **kw): eye(self, p, *a, **kw); self.eyes[self.sockets[-1][:2]] = self.view(p)[2]
raster.Canvas.__init__, raster.Canvas.dot, raster.Canvas.eye = init, dotted, looked

placed, seats, sprite = [], [], stage.Stage.sprite
def edge(a, x, y, k):
    """Whether anything in the picture so far ends right under somebody who sits at x, y."""
    x, y, q = int(x), int(y), int(3.5 * k); part = a[max(y - q, 0):y + q, max(x - 20, 0):x + 20].mean(1)
    return len(part) > 2 and np.abs(np.diff(part, axis=0)).sum(1).max() > .45


def under(img, ox, oy, x, y, k, flip, at):
    """Whether the picture has something right under the point at of the screen."""
    a = np.asarray(img)[..., 3]; a = a[:, ::-1] if flip else a; u, v = (at[0] - x) / k + (img.shape[1] - ox if flip else ox), (at[1] - y) / k + oy
    return bool((a[max(int(v) - 2, 0):max(int(v) + 5, 0), max(int(u) - 3, 0):max(int(u) + 4, 0)] > 0).mean() > .3) if a.size and v > -5 and u > -4 and v < a.shape[0] and u < a.shape[1] else False


def put(s, img, ox, oy, x, y, k=2, flip=False, **kw):
    who, hip, this = getattr(img, 'who', None), getattr(img, 'hip', None), (img, ox, oy, x, y, k, flip)
    for q in seats: q[1] |= not who and under(*this, q[0])                                      # something in front of them, like a table
    if hip: at = x + hip[0] * k * (-1 if flip else 1), y - hip[1] * k; seats.append([at, edge(s.a, *at, k) or any(under(*q, at) for w, *_, q in placed if not w), who])
    placed.append((who, getattr(img, 'way', 0) * (-1 if flip else 1), x, img.shape[0] * k, this)); return sprite(s, img, ox, oy, x, y, k, flip, **kw)
stage.Stage.sprite = put

import story                                                 # not before everything above is in place


def still(name):
    only_eyes.clear(); rough[:] = [1]; placed.clear(); seats.clear()
    try:
        try: story.one(name, keep=False)
        except Exception: rough.clear(); placed.clear(); seats.clear(); story.one(name, keep=False)      # some look at the colours
    except Exception as e: return name, [f'cannot be painted any more, {type(e).__name__} {e}']
    people = [p for p in placed if p[0] and -20 < p[2] < 660]; bad = []
    for who, way, x, *_ in people:
        ahead = any((q[2] - x) * way > NEAR and (q[0] or q[3] >= TALL) for q in placed)
        behind = any((x - q[2]) * way > NEAR and (q[0] or q[3] >= TALL) for q in placed)
        if who != 'somebody' and behind and not ahead: bad.append(f'{who} at {x} looks out of the picture to the {"right" if way > 0 else "left"}, away from everything')
    return name, bad + [f'{who} sits on nothing at {at[0]:.0f}, {at[1]:.0f}' for at, held, who in seats if not held and not (name in story.STOOLS and who in ('Tau', 'Riva'))]


def body(name):
    """The eyes in every frame of a figure."""
    parts = name.split('_'); module = next((m for m in ('_'.join(parts[:i]) for i in range(len(parts), 0, -1)) if os.path.exists(f'{ART}/{m}.py')), None)
    m = importlib.import_module(module) if module else None
    if not hasattr(m, 'frames') or not hasattr(m, 'draw'): return name, []
    bad = []; rough.clear(); only_eyes.append(1)                       # what comes after them takes long
    try: poses = m.frames()
    except TypeError: poses = {}
    for anim, frames in poses.items():
        for i, p in enumerate(frames):
            covered.clear()
            if anim not in ('idle', 'talk', 'rest'): continue       # in a move an arm may pass, the eye goes behind it
            try: m.draw(p)
            except (Seen, KeyError, TypeError): pass                    # some are only drawn with more than their pose
            if covered: bad.append(f'something lies in front of an eye in {anim} {i}')
    only_eyes.clear(); hanging.clear()
    if poses:
        with raster.fine(2):
            try: m.draw(next(iter(poses.values()))[0])
            except (KeyError, TypeError): pass
    return name, bad + [f'an eye lies at the edge of the face in its first frame, at {x}, {y}' for x, y in hanging]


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
