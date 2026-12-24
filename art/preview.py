"""Contact sheet of one figure, to look at while drawing: preview.py <module> <out.png> [scale] [anim ...]"""
import sys, importlib
from concurrent.futures import ProcessPoolExecutor
from PIL import Image

if __name__ == '__main__':
    mod, out, k = importlib.import_module(sys.argv[1]), sys.argv[2], int((sys.argv + ['3'])[3])
    only = sys.argv[4:]
    F = {a: f for a, f in mod.frames().items() if not only or a in only}
    with ProcessPoolExecutor(2) as ex: res = {a: list(ex.map(mod.draw, ps)) for a, ps in F.items()}
    h, w = next(iter(res.values()))[0][0].shape[:2]
    sheet = Image.new('RGBA', (max(map(len, res.values())) * w * k, len(res) * h * k), (92, 78, 88, 255))
    for y, rs in enumerate(res.values()):
        for x, r in enumerate(rs):
            sheet.alpha_composite(Image.fromarray(r[0], 'RGBA').resize((w * k, h * k), 0), (x * w * k, y * h * k))
    sheet.save(out); print(sheet.size, [len(v) for v in res.values()])
