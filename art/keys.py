"""Paints the buttons of the RG 35 into devices/rg35/keys.png, one below the other in the
order of `padKeys` in keys_rg35.go. Only the build for the handheld carries them.
Run from anywhere: python3 art/keys.py
"""
import math, os
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 32, 16  # of a cell, the button lies in its middle
INK, IVORY = (18, 13, 26), (255, 250, 240)
# light, face, shade and side of the plastic
RED, YELLOW = ((255, 150, 130), (222, 62, 66), (176, 36, 60), (104, 18, 48)), ((255, 240, 160), (250, 196, 62), (222, 146, 40), (136, 74, 28))
BLUE, GREEN = ((156, 206, 255), (62, 118, 224), (42, 82, 182), (26, 42, 108)), ((176, 240, 150), (58, 160, 84), (36, 122, 76), (18, 70, 56))
GRAY = ((255, 255, 255), (206, 204, 218), (166, 162, 186), (92, 86, 116))

LARGE = dict(A='.###. ##.## ##.## ##### ##.## ##.## ##.##', B='####. ##.## ##.## ####. ##.## ##.## ####.',
             X='##.## ##.## .###. ..#.. .###. ##.## ##.##', Y='##.## ##.## ##.## .###. ..#.. ..#.. ..#..',
             L='##... ##... ##... ##... ##... ##... #####', R='####. ##.## ##.## ####. ##.## ##.## ##.##')
LARGE['1'], LARGE['2'] = '.##. ###. .##. .##. .##. .##. ####', '###. ..## ..## .##. ##.. ##.. ####'
SMALL = dict(S='### #.. ### ..# ###', T='### .#. .#. .#. .#.', A='### #.# ### #.# #.#', R='### #.# ##. #.# #.#',
             E='### #.. ##. #.. ###', L='#.. #.. #.. #.. ###', C='### #.. #.. #.. ###')

def button(name, inside, w, h, deep, colors, letters, color):
    """A button of w x h whose face stands `deep` pixels above its foot."""
    cell = np.zeros((H, W, 4), np.uint8)
    left, top = (W - w) // 2, (H - h) // 2
    face = np.zeros((H, W), bool)
    for y in range(h - 2 - deep):
        for x in range(w - 2):
            face[top + 1 + y, left + 1 + x] = inside(x, y, w - 2, h - 2 - deep)
    body = face.copy()
    for d in range(1, deep + 1): body |= np.roll(face, d, 0)
    edge = body.copy()
    for axis, d in ((0, 1), (0, -1), (1, 1), (1, -1)): edge |= np.roll(body, d, axis)
    light, plain, shade, side = colors
    cell[edge], cell[body], cell[face] = (*INK, 255), (*side, 255), (*plain, 255)
    cell[face & ~np.roll(face, -1, 0)] = (*shade, 255)
    cell[face & ~np.roll(face, 1, 0)] = (*light, 255)
    glyphs = [[row for row in letters[c].split()] for c in name]
    across = sum(len(g[0]) for g in glyphs) + len(glyphs) - 1
    x0, y0 = left + (w - across) // 2, top + 1 + (h - 2 - deep - len(glyphs[0]) + 1) // 2
    for g in glyphs:
        for y, row in enumerate(g):
            for x, dot in enumerate(row):
                if dot == '#': cell[y0 + y, x0 + x] = (*color, 255)
        x0 += len(g[0]) + 1
    return cell

def circle(x, y, w, h):
    return math.hypot((x + .5) * 2 / w - 1, (y + .5) * 2 / h - 1) < 1.02
def pill(x, y, w, h):
    return math.hypot(max(h / 2 - x - .5, x + .5 - w + h / 2, 0), y + .5 - h / 2) < h / 2
def shoulder(flip, cut):  # the outer corner is round, as on the edge of the case
    def inside(x, y, w, h):
        if flip: x = w - 1 - x
        if x + y < 1 or (w - 1 - x) + y < 1 or x + h - 1 - y < 1 or (w - 1 - x) + h - 1 - y < 1: return False
        return x >= cut or y >= cut or math.hypot(cut - x - .5, cut - y - .5) < cut
    return inside

BUTTONS = [button(name, circle, 15, 16, 1, colors, LARGE, color)
           for name, colors, color in (('A', RED, IVORY), ('B', YELLOW, INK), ('X', BLUE, IVORY), ('Y', GREEN, IVORY))]
BUTTONS += [button(name, shoulder(name[0] == 'R', 5), 18, 13, 1, GRAY, LARGE, INK) for name in ('L1', 'R1')]
BUTTONS += [button('START', pill, 27, 12, 1, GRAY, SMALL, INK)]
BUTTONS += [button(name, shoulder(name[0] == 'R', 5), 18, 16, 4, GRAY, LARGE, INK) for name in ('L2', 'R2')]  # the tall ones behind
BUTTONS += [button('SELECT', pill, 31, 12, 1, GRAY, SMALL, INK)]
def up():
    """The d-pad, whose upper arm is pressed."""
    cell, n = np.zeros((H, W, 4), np.uint8), 15
    light, plain, shade, side = GRAY
    cross = np.array([[5 <= x < 10 or 5 <= y < 10 for x in range(n)] for y in range(n)])
    inner = np.array([[0 < x < n - 1 and 0 < y < n - 1 and (5 < x < 9 or 5 < y < 9) for x in range(n)] for y in range(n)])
    part = cell[:n, (W - n) // 2:(W - n) // 2 + n]
    part[cross], part[inner] = (*INK, 255), (*shade, 255)
    part[1:6, 6:9] = (*RED[1], 255)
    part[1, 6:9] = (*RED[0], 255)
    return cell
BUTTONS += [up()]
Image.fromarray(np.vstack(BUTTONS), 'RGBA').save(os.path.join(HERE, '..', 'devices', 'rg35', 'keys.png'), optimize=True)
