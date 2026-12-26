"""The reference sheets of the figures, taken from the models themselves: python3 art/artwork/sheet.py <folder> [tau|riva|act1] [-s samples]

Whoever draws Tau, Riva or a boss looks here first. After a change of a model run it again. Only the figures of the first
act are on the last page, because the owner of the game sees these sheets and does not want to be told what comes later.
"""
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import cv2
from model import ART, V
import rig
from people import RIVA, TAU, riva, tau
from act1 import STAND, stand
from sets import Scene, hx, shoot

W, H = 2560, 1800
PAPER, CARD, INK, SOFT, RED = 'f4ead6', 'fbf5e8', '2a1c34', '7c6478', 'b8323c'
font = lambda size, heavy=False: ImageFont.truetype(f'{ART}/fonts/eb-garamond-{"extra" if heavy else ""}bold.ttf', size)
rgb = lambda h: tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
SPP = 16


def shot(w, h, build, at, width, back=CARD, yaw=0.):
    """A picture of w by h pixels that shows width units of the world around at, nearly without perspective. Returns it and
    where the figure is."""
    sc = Scene(); build(sc); plate = np.ones((h, w, 3), np.float32) * np.array(hx(back), np.float32); far = 1400.; a = np.radians(yaw)
    img, dist, shine = shoot(sc, plate, (at[0] + far * np.sin(a), at[1] + 60, at[2] + far * np.cos(a)), at, np.degrees(2 * np.arctan(width / 2 / far)), SPP, sun=(-.45, .72, .72), sun_col=(1.45, 1.36, 1.2), sun_soft=.01, sky=(.72, .74, .86), ground=(.74, .68, .72), amb=.62, ao=9, rim_col=(0, 0, 0), line=2.6, cel=.8)
    return Image.fromarray((np.clip(img + shine * .1, 0, 1) * 255).round().astype(np.uint8)), dist < 5e4


class Page:
    def __init__(s, title, line):
        s.im = Image.new('RGB', (W, H), rgb(PAPER)); s.d = ImageDraw.Draw(s.im); s.text(60, 24, title, 92, heavy=True); x = 60 + s.d.textlength(title, font(92, True)); s.text(x + 34, 74, line, 38, SOFT); s.d.line((60, 146, W - 60, 146), rgb(INK), 4)

    def text(s, x, y, t, size=32, color=INK, heavy=False, mid=False): s.d.text((x, y), t, rgb(color), font(size, heavy), anchor='ma' if mid else 'la')

    def card(s, x, y, w, h): s.d.rounded_rectangle((x, y, x + w, y + h), 22, rgb(CARD), rgb('d8c8b0'), 3)

    def paste(s, im, x, y):
        m = Image.new('L', im.size, 0); ImageDraw.Draw(m).rounded_rectangle((3, 3, im.width - 4, im.height - 4), 19, 255); s.im.paste(im, (x, y), m)

    def wrap(s, x, y, w, t, size=31, color=INK, gap=1.22):
        """A paragraph. Returns where the next one starts."""
        line = ''
        for word in t.split():
            if s.d.textlength(f'{line} {word}', font(size)) > w and line: s.text(x, y, line, size, color); y += int(size * gap); line = word
            else: line = f'{line} {word}'.strip()
        s.text(x, y, line, size, color); return y + int(size * gap)

    def points(s, x, y, w, title, items, color):
        s.text(x, y, title, 42, color, True); y += 62
        for t in items: s.d.ellipse((x + 2, y + 16, x + 14, y + 28), rgb(color)); y = s.wrap(x + 32, y, w - 32, t) + 8
        return y

    def palette(s, x, y, w, rows, mats):
        """Every ramp from its shadow to its light, below it the middle tone in numbers."""
        s.text(x, y, 'Farben', 42, INK, True); y += 62; cw, ch = (w - 24) // 2, 84
        for i, (name, key) in enumerate(rows):
            X, Y = x + (i % 2) * (cw + 24), y + (i // 2) * (ch + 14); ramp = (rig.MATS | mats)[key][0]; n = len(ramp)
            for j, c in enumerate(ramp): s.d.rectangle((X + cw * j // n, Y, X + cw * (j + 1) // n - 1, Y + 38), tuple(int(q) for q in c))
            c = ramp[n // 2]; s.text(X, Y + 42, name, 27); h = '#%02x%02x%02x' % tuple(int(q) for q in c); s.text(X + cw - s.d.textlength(h, font(27)), Y + 42, h, 27, SOFT)


VIEWS = (('von vorn', -90), ('halb', -48), ('von der Seite', 0), ('von hinten', 90))


def person(make, page, body, faces, gear, colors, mats, texts, top):
    """The page of one of the two. top: the height of the head."""
    w = 440; page.card(60, 180, 4 * w, 760)
    for i, (name, yaw) in enumerate(VIEWS):
        im, _ = shot(w - 8, 690, lambda sc: make(**body).put(sc, (0, 0, 0), yaw), (0, 31, 0), 55); page.im.paste(im, (64 + i * w, 190)); page.text(60 + i * w + w // 2, 884, name, 32, SOFT, mid=True)
    n = len(faces); fw = (4 * w - 14 * (n - 1)) // n
    for i, (name, kw) in enumerate(faces):
        x = 60 + i * (fw + 14); page.card(x, 966, fw, 366); im, _ = shot(fw, 310, lambda sc: make(**(body | dict(nod=0) | kw)).put(sc, (0, 0, 0), -66), (0, top, 0), 27.5 * fw / 281); page.paste(im, x, 966); page.d.line((x + 8, 1276, x + fw - 8, 1276), rgb('d8c8b0'), 3); page.text(x + fw // 2, 1284, name, 30, SOFT, mid=True)
    X, w = 1870, 630; page.palette(X, 172, w, colors, mats)
    y = 172 + 62 + (len(colors) + 1) // 2 * 98 + 12; h = (1332 - y - 14 * (len(gear) - 1)) // len(gear)
    for name, kw, yaw, at, width in gear:
        page.card(X, y, w, h); im, _ = shot(w, h - 52, lambda sc: make(**(body | kw)).put(sc, (0, 0, 0), yaw), at, width); page.paste(im, X, y); page.d.line((X + 8, y + h - 52, X + w - 8, y + h - 52), rgb('d8c8b0'), 3); page.text(X + w // 2, y + h - 48, name, 30, SOFT, mid=True); y += h + 14
    foot = max([page.points(60 + i * 830, 1366, 770, *t) for i, t in enumerate(texts)]); return page.im.crop((0, 0, W, foot + 40))


def tau_page():
    body = STAND | dict(handR=(0, 19, 12.5), handL=(3, 20, -12.5), hold='both', aim=-72, blade=(0, -78, 0), wind=.2, tails=((22, -15, 3, 0., 4.4), (15, -20, -4, 1.9, 3.8)), mouth='smirk', twist=0, nod=0)
    faces = (('wie immer', dict(mouth='smirk')), ('freut sich', dict(mouth='grin', eye=dict(open_=.7))), ('im Kampf', dict(eyes='fierce', mouth='flat')), ('überrascht', dict(mouth='open', eye=dict(open_=1.05, brow_y=.7))), ('traurig', dict(mouth='sad', nod=-8, eye=dict(open_=.62, angry=-.5))), ('schläft', dict(eyes='shut', mouth='flat', nod=-12)))
    gear = (('Pistole links, Dolch rechts', dict(handR=(9, 19, 11), blade=(0, 12, 0), handL=(15, 31, -9), aim=4), 0, (18, 34, 0), 66),)
    colors = (('Haut', 'skin'), ('Haar', 'hair'), ('Mantel', 'coat'), ('Tuch', 'scarf'), ('Hemd', 'shirt'), ('Hose', 'pants'), ('Stiefel', 'boot'), ('Messing', 'trim'), ('Pistole', 'gun'), ('Griff', 'wood'))
    texts = (('Fehlt nie', ('Runder Afro, so breit wie die Schultern, mit zwei Patronen darin', 'Rotes Tuch: Farbe bleibt rötlich, Form und Ort dürfen wechseln', 'Pistole und Dolch', 'Goldener Ohrring und kurzer Bart am Kinn'), RED),
             ('Darf sich ändern', ('Schnitt und Farbe des Mantels, je nach Akt', 'Hose, Stiefel und Knöpfe', 'Form und Material der Waffen', 'Spuren von Reisen: Flicken, Nähte, Risse'), '2c60a8'),
             ('Gibt es nicht', ('Weiße Strähne im Haar', 'Dolch im Haar', 'Witze über die Haare'), SOFT))
    return person(tau, Page('Tau', 'er · Pistole, Dolch, rotes Tuch'), body, faces, gear, colors, TAU, texts, 47)


def riva_page():
    body = STAND | dict(pelvis=(0, 19, 0), handR=(2, 18, 13.5), handL=(3, 20, -12.5), wind=.3, flare=.1, mouth='smile', nod=0)
    faces = (('wie immer', dict(mouth='smile')), ('freut sich', dict(mouth='grin', eye=dict(open_=.7))), ('im Kampf', dict(eyes='fierce', mouth='flat')), ('überrascht', dict(mouth='open', eye=dict(open_=1.05, brow_y=.7))), ('traurig', dict(mouth='sad', nod=-8, eye=dict(open_=.62, angry=-.5))), ('schläft', dict(eyes='shut', mouth='flat', nod=-12)))
    chain = lambda a: [a, a + V(9, 3, 0), a + V(18, -1, 1), a + V(28, 2, 0), a + V(35, 1, 0)]
    gear = (('Echte Hand mit leuchtenden Spitzen', dict(handR=(17, 28, 8), open=True, worn=True), 0, (17, 29, 0), 46), ('Der Unterarm selbst wird zur Kette', dict(handR=(12, 29, 8), whip=1., chain=chain, worn=True, eyes='fierce', mouth='flat'), 0, (28, 30, 0), 70))
    colors = (('Haut', 'skin'), ('Haar', 'hair'), ('Umhang', 'scarf'), ('Hose', 'pants'), ('Hemd', 'shirt'), ('Hand', 'fist'), ('Armplatten', 'plate'), ('Ringe', 'teal'), ('Leuchten', 'lamp'), ('Messing', 'trim'))
    texts = (('Fehlt nie', ('Blonder Pferdeschwanz mit Pony', 'Rechter Arm aus Stahl mit einer echten Hand', 'Runder Schild am linken Arm, sonst auf dem Rücken', 'Roter Umhang mit leuchtender Spange'), RED),
             ('Darf sich ändern', ('Hemd, Hose und Stiefel, je nach Akt', 'Länge und Saum des Umhangs', 'Bemalung und Beulen am Schild', 'Einzelne Teile des Arms'), '2c60a8'),
             ('Gibt es nicht', ('Kanone am Arm', 'Weit gespreizte Finger', 'Eine lose Kette', 'Brille auf dem Kopf, Scannen'), SOFT))
    return person(riva, Page('Riva', 'sie · Arm aus Stahl, Schild, roter Umhang'), body, faces, gear, colors, RIVA, texts, 45)


def act1_page():
    import hopper, keeper, lich, magpie, mainframe, mantis, mother
    I = lambda m, i=1: m.frames()['idle'][i]
    bosses = (('Locust', 'Green Meadow', 'Schultern wie ein Türsteher, Beine wie ein Sprungbrett', lambda sc: stand(sc, hopper, None, (0, 0, 0), True, 34, call=lambda: hopper.draw(hopper.frames('locust')['idle'][1]), mats=hopper.KINDS['locust']['mats'])),
              ('Foundry Mother', 'Cinder Works', 'Schmelztiegel, die Ofentür ist ihr Mund', lambda sc: stand(sc, mother, I(mother) | dict(lids=.1), (0, 0, 0), True, 34)),
              ('Mantis', 'Jungle', 'Wartet reglos, die Sicheln angewinkelt', lambda sc: stand(sc, mantis, I(mantis), (0, 0, 0), True, 34)),
              ('Lich', 'Graveyard', 'König, der sich nicht hinlegen will, sein Licht brennt immer', lambda sc: stand(sc, lich, I(lich), (0, 0, 0), True, 34)),
              ('Timekeeper', 'Clockwork Tower', 'Standuhr mit Beinen, nie zu spät', lambda sc: stand(sc, keeper, I(keeper), (0, 0, 0), True, 34)),
              ('Mainframe', 'Neon Alley', 'Turm aus weggeworfenen Bildschirmen, einer davon sieht', lambda sc: stand(sc, mainframe, I(mainframe), (0, 0, 0), True, 34)),
              ('Baron Magpie', 'Midnight Tower', 'Kugel auf dünnen Beinen, Schwanz aus Preisschildern, ein Knopf aus Holz', lambda sc: stand(sc, magpie, I(magpie), (0, 0, 0), True, 34)))
    page = Page('Akt 1', 'die Bosse und alle Größen im Vergleich'); w = (W - 120 - 14 * 3) // 4
    for i, (name, area, line, build) in enumerate(bosses):
        x, y = 60 + (i % 4) * (w + 14), 176 + (i // 4) * 566; page.card(x, y, w, 552)
        im, m = shot(300, 225, build, (0, 60, 0), 240); v, u = np.nonzero(m); k = 240 / 300; wide, high = (np.ptp(u) + 1) * k, (np.ptp(v) + 1) * k; mid = ((u.min() + u.max()) / 2 - 150) * k, 60 - ((v.min() + v.max()) / 2 - 112.5) * k     # first small, to see how large it is
        im, _ = shot(w, 400, build, (mid[0], mid[1], 0), max(wide * 1.10, high * 1.10 * w / 400)); page.paste(im, x, y); page.text(x + 24, y + 404, name, 40, INK, True); a = f'{area}'; page.text(x + w - 24 - page.d.textlength(a, font(28)), y + 414, a, 28, SOFT); page.wrap(x + 24, y + 456, w - 48, line, 28)
    # all of them side by side in the size that they have in the game
    x, y = 60 + 3 * (w + 14), 176 + 566; page.card(x, y, w, 552)
    def pair(sc): tau(**STAND, handR=(0, 19, 12.5), handL=(3, 20, -12.5), hold='none', wind=.2).put(sc, (-19, 0, 0), -78); riva(**STAND | dict(pelvis=(0, 19, 0)), handR=(2, 18, 13.5), handL=(3, 20, -12.5), worn=True, flare=.1, wind=.3).put(sc, (19, 0, 0), -102)
    im, m = shot(w, 400, pair, (0, 34, 0), 128); page.paste(im, x, y); half = m[:, :w // 2], m[:, w // 2:]; tall = [np.ptp(np.nonzero(h)[0]) + 1 for h in half]
    page.text(x + 24, y + 404, 'Tau und Riva', 40, INK, True); page.wrap(x + 24, y + 456, w - 48, f'Riva misst mit Haaren {round(100 * tall[1] / tall[0])} % von Tau, der Afro macht den Unterschied', 28)
    page.card(60, 1308, W - 120, 444); k = 2.65; cells = []                                # pixels for one unit, the same for all
    solo = lambda make, **kw: lambda sc: make(**STAND | dict(handR=(0, 19, 12.5), handL=(3, 20, -12.5), wind=.2) | kw).put(sc, (0, 0, 0), -60)
    for name, build in (('Tau', solo(tau, hold='none')), ('Riva', solo(riva, worn=True, pelvis=(0, 19, 0), flare=.1)), *((q[0], q[3]) for q in bosses)):
        im, m = shot(580, 380, build, (0, 66, 0), 580 / k); u = np.nonzero(m.any(0))[0]; cells.append((name, im.crop((max(u[0] - 4, 0), 0, u[-1] + 5, 380))))
    gap = (W - 160 - sum(c.width for _, c in cells)) / (len(cells) + 1); x = 80 + gap
    for name, im in cells: page.im.paste(im, (int(x), 1318)); page.text(x + im.width / 2, 1702, name, 30, SOFT, mid=True); x += im.width + gap
    return page.im


def main():
    global SPP
    a = sys.argv[1:]; SPP = int(a.pop(a.index('-s') + 1)) if '-s' in a else SPP; a = [q for q in a if q[0] != '-']; out = a[0]; os.makedirs(out, exist_ok=True)
    for n in a[1:] or ('tau', 'riva', 'act1'): globals()[n + '_page']().save(f'{out}/{n}.png'); print(n, flush=True)


if __name__ == '__main__': main()
