"""Pictures of the two heroes to look at: python3 art/concept/heroes.py <folder>"""
import sys
from stage import *
from story import dark, place
import hero, partner
from PIL import ImageDraw, ImageFont

OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
OX, OY = hero.OX, hero.H - hero.OY
HF, PF = hero.frames(), partner.poses()
him = lambda a, i=0: hero.draw(HF[a][i]); her = lambda a: partner.draw(PF[a])


def put(sheet, img, x, y, k, black=False):
    img = img.copy()
    if black: img[..., :3] = (22, 16, 28)
    im = Image.fromarray(img).resize((img.shape[1] * k, img.shape[0] * k), 0); layer = Image.new('RGBA', sheet.size); layer.paste(im, (x - OX * k, y - OY * k)); sheet.alpha_composite(layer)


def fight(area, foe, me, mate=None, shot=None, hit=False, y=290):
    s = place(area); dark(s)
    if mate: s.sprite(mate[0], OX, OY, 82, y - 6, 2, tint=np.array([.84, .84, .92]), shadow=.3)
    s.sprite(*figure(foe, 'hurt' if hit else 'idle'), 455, y, 2, shadow=.4); s.sprite(me[0], OX, OY, 185, y, 2, shadow=.4); X, Y = 185 + me[2]['off'][0] * 2, y + me[2]['off'][1] * 2
    if shot == 'gun':
        s.glow(X, Y, 90, 70, 'ffb040', 1.); s.glow(X, Y, 34, 26, 'fff0c0', 1.); r = slice(int(Y) - 3, int(Y) + 3), slice(int(X) + 14, 420); s.a[r] = np.minimum(s.a[r] + hx('ffc860') * np.linspace(.15, 1, r[1].stop - r[1].start)[None, :, None], 1); s.glow(422, Y, 80, 80, 'ffb040', 1.)
    if shot == 'scan':
        yy, xx = np.mgrid[0:s.h, 0:s.w].astype(np.float32); t = np.clip((xx - X) / (400 - X), 0, 1); a, b = Y + (176 - Y) * t, Y + (300 - Y) * t; m = (xx > X) & (xx < 440) & (yy > a) & (yy < b)
        v = np.where(m & ((np.abs(yy - a) < 3) | (np.abs(yy - b) < 3)), .6, m * (.13 + .22 * ((yy // 4) % 3 == 0)) * (1 - .35 * t)); s.a = np.minimum(s.a + v[..., None] * hx('5cf0d8').astype(np.float32), 1)
    return Image.fromarray((np.clip(s.a, 0, 1) * 255).astype(np.uint8)).crop((0, 90, 640, 330))


if __name__ == '__main__':
    BACK, PALE = (74, 64, 82, 255), (226, 216, 208, 255); font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 20)
    S = Image.new('RGBA', (1600, 1230), BACK); d = ImageDraw.Draw(S); d.rectangle((0, 960, 1600, 1230), fill=PALE)
    put(S, him('idle')[0], 420, 540, 6); put(S, her('idle')[0], 1180, 540, 6)
    for x, a, t in ((130, him('shoot'), 'schießt'), (380, him('stab'), 'sticht zu'), (640, him('rest'), 'Dolch steckt'), (850, her('shoot'), 'Hand mit Lichtfäden'), (1030, her('block'), 'Schild'), (1210, her('whip'), 'Kette'), (1480, her('rest'), 'Kette umgehängt')):
        put(S, a[0], x, 880, 3); d.text((x, 910), t, font=font, fill=(255, 244, 220, 255), anchor='ma')
    for x, a in ((280, him('idle')), (560, him('shoot')), (1000, her('idle')), (1240, her('whip'))): put(S, a[0], x, 1200, 3, True)
    S.convert('RGB').save(f'{OUT}/duo-4.png')
    S = Image.new('RGB', (1290, 490), PALE[:3])
    for i, im in enumerate((fight('meadow', 'hopper', him('shoot'), her('idle'), 'gun', True), fight('graveyard', 'zombie', her('shoot'), him('idle'), 'scan'), fight('cinder', 'wick', him('stab'), her('idle')), fight('jungle', 'ape', her('block'), him('idle')))): S.paste(im, (i % 2 * 650, i // 2 * 250))
    S.save(f'{OUT}/duo-4-im-kampf.png')
