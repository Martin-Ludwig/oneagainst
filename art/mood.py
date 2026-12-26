"""The sign of a mood beside the HP of a foe: a small face of 24 pixels, each as large as a pixel of the figures. The three have different outlines, so that they can be told apart without colour:
a plain disc, a disc with rays that bounces, and a flat disc below a cloud of steam."""
import numpy as np

HEX = lambda s: tuple(int(s[i:i + 2], 16) for i in (0, 2, 4)) + (255,)
SKIN = dict(calm=('8c84a4', 'd8d0dc', 'f8f4f0'), half=('8c84a4', 'd8d0dc', 'f8f4f0'), glad=('b87818', 'f8c838', 'fff0a0'), sour=('4c4090', '8c84d8', 'c4c0f8'))
INK = '181122'


def face(mood):
    """24 by 24 pixels, RGBA. half is calm with one corner of the mouth up: one more hit is needed."""
    a = np.zeros((24, 24, 4), np.uint8); y, x = np.mgrid[0:24, 0:24] + .5; dark, mid, lite = SKIN[mood]; cy, rx, ry = dict(calm=(12, 10, 10), half=(12, 10, 10), glad=(13.4, 9.6, 9.6), sour=(15, 11, 8.4))[mood]
    d = np.hypot((x - 12) / rx, (y - cy) / ry); a[d < 1] = HEX(INK); inner = np.hypot((x - 12) / (rx - 1.6), (y - cy) / (ry - 1.6)); a[inner < 1] = HEX(mid); a[(inner < 1) & (np.hypot((x - 13.6) / rx, (y - cy - 2) / ry) > .84)] = HEX(lite); a[(inner < 1) & (np.hypot((x - 10.6) / rx, (y - cy + 2) / ry) > .92)] = HEX(dark)
    p = lambda rows, u, v, col=INK: [a.__setitem__((v + j, u + i), HEX(dict(W='ffffff', T='e08898').get(k, col))) for j, r in enumerate(rows) for i, k in enumerate(r) if k != ' ']
    if mood in ('calm', 'half'): p(['## ', '## ', '## '], 7, 8); p(['##', '##', '##'], 15, 8); p(['##########', '##########'] if mood == 'calm' else ['        ##', '       ###', '######### ', '#######   '], 7, 15 if mood == 'calm' else 13)
    if mood == 'glad':
        p([' ## ', '#  #', '#  #'], 6, 8); p([' ## ', '#  #', '#  #'], 14, 8); p(['############', '#WWWWWWWWWW#', ' #TTTTTTTT# ', '  ##TTTT## ', '    ####   '], 6, 13)
        for q in ([(0, 5), (1, 5), (1, 6), (2, 6)], [(0, 13), (1, 13)], [(4, 1), (5, 2), (5, 1), (6, 2)]):
            for u, v in q: [a.__setitem__((slice(v, v + 2), slice(w, w + 1)), HEX('d87410')) for w in (u, 23 - u)]
        p(['##', '##', '##'], 11, 0, 'd87410')
    if mood == 'sour':
        for u, v, r in ((6, 4.4, 3.4), (10.6, 3, 3), (15.2, 4, 3.6), (19, 6, 2.4)): m = np.hypot(x - u, y - v) < r + 1.; a[m & (a[..., 3] == 0)] = HEX(INK)
        for u, v, r in ((6, 4.4, 3.4), (10.6, 3, 3), (15.2, 4, 3.6), (19, 6, 2.4)): a[(np.hypot(x - u, y - v) < r) & (y < 8)] = HEX('ffffff'); a[(np.hypot(x - u, y - v) < r) & (y > v + r * .3) & (y < 8)] = HEX('b8c0dc')
        p(['##   ', '#### ', ' ####', '  ## '], 5, 10); p(['   ##', ' ####', '#### ', ' ##  '], 14, 10); p(['   ####  ', '######## ', '##    ###', '       ##'], 7, 16)
    return a


if __name__ == '__main__':                                                      # all four in a row, in the order of moodSigns in mood.go
    import os
    from PIL import Image
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'moods.png'); Image.fromarray(np.concatenate([face(m) for m in ('calm', 'half', 'glad', 'sour')], 1)).save(path, optimize=True)
