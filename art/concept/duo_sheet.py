"""The pictures of the two heroes for Martin: python3 art/concept/duo_sheet.py <folder>"""
from champions_sheet import *
import duo
from duo import GUN, WORK
from stage import gf

FR = {k: duo.frames(k) for k in (GUN, WORK)}


def who(kind, anim, i=0): return duo.draw(FR[kind][anim][i], kind)


def scan(s, x, y, to, top, low):
    """A fan of light with lines that run over whatever stands in it."""
    yy, xx = np.mgrid[0:s.h, 0:s.w].astype(np.float32); t = np.clip((xx - x) / (to - x), 0, 1); a, b = y + (top - y) * t, y + (low - y) * t
    m = (xx > x) & (xx < to + 40) & (yy > a) & (yy < b); v = m * (.13 + .22 * ((yy // 4) % 3 == 0)) * (1 - .35 * t); edge = m & ((np.abs(yy - a) < 3) | (np.abs(yy - b) < 3)); v = np.where(edge, .6, v)
    s.a = np.minimum(s.a + v[..., None] * hx('5cf0d8').astype(np.float32), 1)


def fight(area, foe, me=None, mate=None, shot=None, hit=False, y=290):
    s = place(area); dark(s)
    if mate:
        img, _, _ = who(*mate[0]); s.sprite(img, OX, H - OY, mate[1], mate[2], 2, tint=np.array(mate[3]), shadow=.3)
    fi, fx, fy = figure(foe, 'hurt' if hit else 'idle'); s.sprite(fi, fx, fy, 455, y, 2, shadow=.4)
    img, _, (mx, my) = who(*me); s.sprite(img, OX, H - OY, 185, y, 2, shadow=.4); X, Y = 185 + mx * 2, y + my * 2
    if shot == 'gun':
        s.glow(X, Y, 90, 70, 'ffb040', 1.); s.glow(X, Y, 34, 26, 'fff0c0', 1.); s.a[int(Y) - 3:int(Y) + 3, int(X) + 20:420] = np.minimum(s.a[int(Y) - 3:int(Y) + 3, int(X) + 20:420] + hx('ffc860') * np.linspace(.15, 1, 400 - int(X))[None, :, None], 1); s.glow(422, Y, 80, 80, 'ffb040', 1.)
    if shot == 'arm': s.glow(X, Y, 100, 80, '3cd8c8', 1.); s.a[int(Y) - 5:int(Y) + 5, int(X):420] = hx('9cf8e8'); s.a[int(Y) - 2:int(Y) + 2, int(X):420] = 1; s.glow(420, Y, 110, 110, '5cf0d8', 1.)
    if shot == 'scan': scan(s, X, Y, 400, 176, 300)
    return Image.fromarray((np.clip(s.a, 0, 1) * 255).astype(np.uint8)).crop((0, 90, 640, 330))


if __name__ == '__main__':
    S = Image.new('RGBA', (1600, 1150), BACK); d = ImageDraw.Draw(S); d.rectangle((0, 880, 1600, 1150), fill=PALE)
    text = lambda x, y, t, n=20, c=(255, 244, 220, 255): d.text((x, y), t, font=FONT(n), fill=c, anchor='ma')
    put(S, who(GUN, 'idle')[0], OX, H - OY, 420, 460, 5); put(S, who(WORK, 'idle')[0], OX, H - OY, 1160, 460, 5)
    for x, k, a, t in ((130, GUN, 'shoot', 'schießt'), (320, GUN, 'stab', 'Dolch'), (530, GUN, 'rest', 'Dolch in der Scheide'),
                       (790, WORK, 'shoot', 'Arm als Kanone'), (980, WORK, 'block', 'Schild'), (1160, WORK, 'whip', 'Kette'), (1420, WORK, 'rest', 'Kette umgehängt')):
        put(S, who(k, a)[0], OX, H - OY, x, 800, 3); text(x + 10, 826, t)
    for x, k, a in ((320, GUN, 'idle'), (560, GUN, 'shoot'), (1000, WORK, 'idle'), (1240, WORK, 'whip')): put(S, who(k, a)[0], OX, H - OY, x, 1120, 3, True)
    S.convert('RGB').save(f'{OUT}/duo.png')
    wait = (.62, .62, .74)
    pics = [fight('meadow', 'hopper', (GUN, 'shoot'), shot='gun', hit=True), fight('graveyard', 'zombie', (WORK, 'scan'), shot='scan'), fight('cinder', 'wick', (GUN, 'stab')), fight('jungle', 'ape', (WORK, 'block'))]
    S = Image.new('RGB', (1290, 490), PALE[:3])
    for i, im in enumerate(pics): S.paste(im, (i % 2 * 650, i // 2 * 250))
    S.save(f'{OUT}/duo-im-kampf.png')
    small = dict(a=fight('meadow', 'hopper', (GUN, 'idle'), ((WORK, 'rest'), 64, 272, wait)), b=fight('meadow', 'hopper', (GUN, 'idle')), c=fight('meadow', 'hopper', (GUN, 'idle'), ((WORK, 'idle'), 84, 296, (1, 1, 1))))
    for k, im in small.items(): im.crop((0, 0, 540, 240)).resize((1080, 480), 0).save(f'{OUT}/wechsel-{k}.png')
