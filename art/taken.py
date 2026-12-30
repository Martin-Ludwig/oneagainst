"""Finds out which souvenirs are hidden in which still of the galley: python3 art/taken.py  writes taken.go

The game hangs them on the wall of the finished still, so whoever sits in front of that wall would
wear them on the face. A still is compared with the room as it looks when nobody is there: where something else stands behind
a souvenir, it is left out. Run it after painting a still of the galley or adding a souvenir."""
import os, re, subprocess, sys
import numpy as np
from PIL import Image
ART = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(ART); sys.path.insert(0, os.path.join(ART, 'concept')); sys.path.insert(0, ART)
SHARE, OFF = .08, 30  # so much of it may be covered, and a pixel counts from so much difference on
EMPTY = 'stove_smith', 'stove_trader', 'stove_anvil', 'stove_dog', 'served'  # stills in which nobody sits at the wall


def read(name): return open(os.path.join(ROOT, name), encoding='utf-8').read()


def picture(slide):
    im = Image.open(os.path.join(ROOT, 'assets', f'story_{slide}.png')).convert('RGB'); return np.asarray(im.resize((320, im.height * 320 // im.width), Image.NEAREST), np.float32)[:240]


def places(keys):
    """Where the game hangs them, from the files of the display."""
    at = {}
    for f in sorted(os.listdir(ROOT)):
        if not f.endswith('.go') or f.endswith('_test.go') or f in ('taken.go', 'atlas.go'): continue
        text = read(f)
        if 'souvenirsAt = ' not in text and 'hangs:' not in text: continue
        named = {n: (int(x), int(y)) for n, x, y in re.findall(r'(\w+) :?= rl\.Vector2\{X: (\d+), Y: (\d+)\}', text)}; text = text[max(text.find('souvenirsAt = '), text.find('hangs:')):]
        for k in keys:
            if m := re.search(rf'"{k}": +(?:\{{X: (\d+), Y: (\d+)|(\w+))', text): at[k] = named[m[3]] if m[3] else (int(m[1]), int(m[2]))
    return at


def order():
    """The keys in the order of the sheet, which the game knows best."""
    test = os.path.join(ROOT, 'core', 'zz_taken_test.go')
    with open(test, 'w') as f: f.write('package core\n\nimport ("fmt"; "testing")\n\nfunc TestZZ(*testing.T) { for _, s := range Souvenirs { fmt.Println("KEY", s.Key) } }\n')
    try: return re.findall(r'KEY (\w+)', subprocess.run(['go', 'test', './core', '-run', 'TestZZ$', '-v'], cwd=ROOT, capture_output=True, text=True).stdout)
    finally: os.remove(test)


def main():
    room = np.median([picture(n) for n in EMPTY], axis=0); sheet = np.asarray(Image.open(os.path.join(ROOT, 'assets', 'galley.png')).convert('RGBA'))
    keys, out = order(), {}; at = places(keys)
    slides = re.findall(r'"(\w+)": +(?:rl\.White|\{)', read('galley.go').split('galleyLight = ')[1].split('\n}')[0]) + [k for f in os.listdir(ROOT) if f.startswith('look_') and f.endswith('.go') for k in re.findall(r'galleyLight\["(\w+)"\]', read(f))]
    for slide in sorted(set(slides)):
        still = picture(slide)
        for i, k in enumerate(keys):
            solid = np.kron(sheet[:24, 24 * i:24 * i + 24, 3] > 100, np.ones((2, 2), bool)); x, y = at[k][0] // 2 - 24, at[k][1] // 2; ys, xs = np.nonzero(solid); ys, xs = ys + y, xs + x; ok = (xs >= 0) & (xs < 320) & (ys < 240); a, b = still[ys[ok], xs[ok]], room[ys[ok], xs[ok]]
            light = np.clip(np.median(a / (b + 8), axis=0), .35, 1.6)
            if (np.abs(a - b * light).max(1) > OFF).mean() > SHARE: out.setdefault(slide, []).append(k)
    with open(os.path.join(ROOT, 'taken.go'), 'w', encoding='utf-8') as f:
        f.write('package main\n\n// Written by art/taken.py, do not edit.\n\n// taken are the souvenirs that somebody or something hides in a still of the galley.\nvar taken = map[string][]string{\n' + ''.join(f'\t"{s}": {{' + ', '.join(f'"{k}"' for k in ks) + '},\n' for s, ks in out.items()) + '}\n')
    subprocess.run(['gofmt', '-w', 'taken.go'], cwd=ROOT); print(len(keys), 'souvenirs,', len(slides), 'stills'); return keys, at, out


if __name__ == '__main__':
    keys, at, out = main()
    if len(sys.argv) > 1:  # a sheet to look at
        sheet = Image.open(os.path.join(ROOT, 'assets', 'galley.png')).convert('RGBA'); names = sorted(set(re.findall(r'"(\w+)": +(?:rl\.White|\{)', read('galley.go').split('galleyLight = ')[1].split('\n}')[0]))); big = Image.new('RGB', (4 * 320, -(-len(names) // 4) * 240))
        for n, s in enumerate(names):
            im = Image.open(os.path.join(ROOT, 'assets', f'story_{s}.png')).convert('RGB').resize((320, 240))
            for i, k in enumerate(keys):
                if k not in out.get(s, []) and k not in ('kept_spoon', 'kept_bell'): c = sheet.crop((24 * i, 0, 24 * i + 24, 24)).resize((48, 48), 0); im.paste(c, (at[k][0] // 2 - 24, at[k][1] // 2), c)
            big.paste(im, (n % 4 * 320, n // 4 * 240))
        big.save(sys.argv[1])
