"""The shadow of the broom on the ring: first the shadow, then the wind. near: 1 to 3, three stages in three seconds."""
import numpy as np

W, H, OX, OY = 208, 52, 104, 26


def draw(p):
    a = np.zeros((H, W, 4), np.uint8); Y, X = np.mgrid[0:H, 0:W].astype(float); X -= 104; Y -= 26; n = p['near']; w, h = (58, 74, 94)[n - 1], (9, 15, 21)[n - 1]; saw = (1.5, 2.4, 3.4)[n - 1] * np.abs(((X + 400) % 12) - 6) / 3 * (Y > 0)
    m = (np.abs(X / w) ** 5 + np.abs((Y + saw) / h) ** 3) < 1; a[m] = (24, 16, 48, (84, 126, 172)[n - 1])
    if n > 1: q = (np.abs(X / (w - 9)) ** 5 + np.abs((Y + saw + 2) / (h - 5)) ** 3) < 1; a[q] = (16, 10, 36, (0, 160, 206)[n - 1])
    return a, None, None


def frames(): return dict(far=[dict(near=1)], near=[dict(near=2)], here=[dict(near=3)])
