"""What sceneries with real depth share: things that stand at their own distance."""
import os
import numpy as np
from PIL import Image
from build import HERE, crop, pack, sharp, save as save_sprite
from scene import clamp

HORIZON, LINE = 212, 290


def misty(img, k, near, far, dark, shade, most=.90, power=.48):
    """The air between: what is far takes on the colour of the light and loses its contrast, what is
    close to the viewer stands in the shade. The fighters in between keep the strongest colours."""
    c = img[..., :3] / 255.; t = most * clamp(1 - k / .90) ** power; close = clamp((k - .58) / .2); mist = far + (near - far) * clamp((k - .2) / .3)
    c = np.maximum(c, dark * (1 - .3 * close))                                   # no black lines but those of the fighters
    c = c * (1 - close * (1 - shade))
    grey = .18 * (1 - close); c = c.mean(-1, keepdims=True) * grey + c * (1 - grey)
    out = img.copy(); out[..., :3] = np.clip((c * (1 - t) + mist * t) * 255, 0, 255) * (img[..., 3:] > 0); return out


def write(name, items, script):
    """Packs all that stands into <name>_mid and writes where it stands to stands_<name>.go.
    items: (x on the screen, scale, scale at its foot, sways, picture, column and row of its foot). A unit is two pixels of
    the screen, so the pictures are painted with raster.fine(2), and here and in the game only their pixels count."""
    items = sorted([(*s[:4], sharp(s[4]), 2 * s[5], 2 * s[6]) for s in items], key=lambda s: s[1]); W = 1024
    boxes = [crop(s[4]) for s in items]; at, H = pack([(b[2] - b[0], b[3] - b[1]) for b in boxes], W)
    sheet = np.zeros((H, W, 4), np.uint8); rows = []
    for (x, k, foot, sways, img, ox, oy), b, (u, v) in zip(items, boxes, at):
        w, h = b[2] - b[0], b[3] - b[1]; sheet[v:v + h, u:u + w] = img[b[1]:b[3], b[0]:b[2]]
        rows.append(f'\t{{{u}, {v}, {w}, {h}, {round(b[0] - ox)}, {round(b[1] - oy)}, {x:.0f}, {k:.3f}, {foot:.3f}, {str(sways).lower()}}},')
    pal = Image.fromarray(sheet[..., :3]).quantize(250, dither=Image.Dither.NONE)
    sheet[..., :3] = np.array(pal.convert('RGB')) * (sheet[..., 3:] > 0)
    save_sprite(sheet, name + '_mid')
    with open(os.path.join(HERE, '..', f'stands_{name}.go'), 'w') as f:
        f.write(f'package main\n\n// Written by art/{script}.\n\nvar {name}Stands = []stand{{\n' + '\n'.join(rows) + '\n}\n')
