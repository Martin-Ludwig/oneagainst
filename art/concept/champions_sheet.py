"""The pictures to choose a new hero from: python3 art/concept/champions_sheet.py <folder>"""
import os, sys
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import champions as ch
from champions import *
from stage import figure, hx
from story import place, dark
from PIL import Image, ImageDraw, ImageFont

OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
KINDS = ('bull', 'heron', 'cloud', 'wave'); NAMES = ('A  Breite Schultern', 'B  Lang und dünn', 'C  Wolkenhaar', 'D  Wellentolle')
FOES = (('hopper', 'meadow'), ('zombie', 'graveyard'), ('wick', 'cinder'), ('ape', 'jungle'))
FONT = lambda n: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', n)
F = hero.frames(); BACK, PALE = (74, 64, 82, 255), (226, 216, 208, 255)


def put(sheet, img, ox, oy, x, y, k, black=False):
    img = img.copy()
    if black: img[..., :3] = (22, 16, 28)
    im = Image.fromarray(img).resize((img.shape[1] * k, img.shape[0] * k), 0); layer = Image.new('RGBA', sheet.size); layer.paste(im, (int(x - ox * k), int(y - oy * k))); sheet.alpha_composite(layer)


def scene(kind, foe, area):
    s = place(area); dark(s); me = draw(F['idle'][1], kind)[0]
    s.sprite(me, OX, H - OY, 185, 290, 2, shadow=.4); s.sprite(*figure(foe, 'idle'), 455, 290, 2, shadow=.4)
    return Image.fromarray((np.clip(s.a, 0, 1) * 255).astype(np.uint8)).crop((40, 90, 600, 330))


if __name__ == '__main__':
    poses = [F['idle'][0], F['slash'][1], F['kick'][0], F['raise'][3]]; old = hero.draw(poses[0])[0]
    with ProcessPoolExecutor(4) as ex:
        pics = {k: list(ex.map(draw, poses, [k] * 4)) for k in KINDS}
        scenes = list(ex.map(scene, KINDS, *zip(*FOES)))
    # one: large, three moves, silhouette
    cw = 480; S = Image.new('RGBA', (cw * 4, 1130), BACK); d = ImageDraw.Draw(S)
    d.rectangle((0, 830, cw * 4, 1130), fill=PALE)
    for i, k in enumerate(KINDS):
        a = [p[0] for p in pics[k]]; x = i * cw
        d.text((x + 24, 20), NAMES[i], font=FONT(30), fill=(255, 244, 220, 255))
        put(S, a[0], OX, H - OY, x + 230, 520, 5)
        for j, q in enumerate(a[1:]): put(S, q, OX, H - OY, x + 90 + j * 150, 790, 2)
        put(S, a[0], OX, H - OY, x + 230, 1100, 3, True)
        if i: d.line((x, 0, x, 1130), fill=(50, 42, 58, 255), width=3)
    S.convert('RGB').save(f'{OUT}/entwuerfe.png')
    # two: at the size of the fight, and all as shadows
    S = Image.new('RGBA', (1130, 490 + 260), PALE); d = ImageDraw.Draw(S)
    for i, im in enumerate(scenes): S.paste(im, ((i % 2) * 570, (i // 2) * 250)); d.text(((i % 2) * 570 + 12, (i // 2) * 250 + 8), NAMES[i], font=FONT(18), fill=(255, 244, 220, 255))
    xs = [70, 200, 340, 465, 590]; put(S, old, hero.OX, hero.H - hero.OY, xs[0], 710, 2, True); d.text((xs[0] - 30, 718), 'heute', font=FONT(16), fill=(90, 70, 90, 255))
    for i, k in enumerate(KINDS): put(S, pics[k][0][0], OX, H - OY, xs[i + 1], 710, 2, True); d.text((xs[i + 1] - 8, 718), 'ABCD'[i], font=FONT(16), fill=(90, 70, 90, 255))
    d.line((672, 510, 672, 740), fill=(170, 156, 160, 255), width=2)
    for i, (f, _) in enumerate(FOES): put(S, *figure(f, 'idle'), 750 + i * 100 + (12 if i == 3 else 0), 710, 2, True)
    d.text((850, 718), 'Gegner aus Akt 1', font=FONT(16), fill=(90, 70, 90, 255)); S.convert('RGB').save(f'{OUT}/kampfgroesse.png')
    for i, im in enumerate(scenes): im.crop((0, 0, 300, 240)).resize((900, 720), 0).save(f'{OUT}/option-{'abcd'[i]}.png')
