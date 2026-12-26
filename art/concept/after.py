"""The short scenes after the acts, each in color and in grey: python3 art/concept/after.py <folder> [scene ...]"""
import os, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from stage import *
from shelf import grey
import story_after as A

OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/after'
SCENES = tuple(A.NAMES.values()); ACT = {n: i + 1 for i, n in enumerate(SCENES)}; ACT['flat'] = 16                                    # the fifteenth act has its scene already


def one(n):
    a = getattr(A, n)().a; q = np.concatenate([a, grey(a)], 1); s = Stage(1280, 480); s.a = q.astype(np.float32); s.save(f'{OUT}/akt-{ACT[n]:02d}-{n.replace("_", "-")}.png', 1)


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    with ProcessPoolExecutor(4) as ex: list(ex.map(one, sys.argv[2:] or SCENES))
