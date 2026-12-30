"""The pictures of the act "gong". acts.py says what may stand here."""
import numpy as np


def FOES():
    import skippingrope
    return [skippingrope]


def BOSSES():
    import thegong
    return [thegong]


def ICONS():
    import skillicons_gong
    return [skillicons_gong]


def STILLS():
    import story_gong
    story_gong.ALL = tuple(story_gong.SCENES)
    return [story_gong]


def LATER():
    """Step 3 of the map: a door beside the ship and the room with the ring behind it."""
    import map_quietside
    return dict(quietside_3=('quietside', lambda open_way: map_quietside.paint(open_way, 3)))


def PARTS():
    """The chalk list with its one small heart, as in concept/quiet.py."""
    from story_giant import Stage, f32, rect

    def list_(s):
        rect(s, 20, 20, 130, 170, '3c2c48'); rect(s, 24, 24, 126, 166, '4c5468'); r = np.random.default_rng(2)
        for j in range(6):
            for i in range(4 if j < 5 else 2): x, y = 34 + 22 * i, 36 + 21 * j; [rect(s, x + 4 * q, y + int(r.integers(2)), x + 4 * q + 2, y + 13, 'f0ecf4') for q in range(4)]; [rect(s, x - 1 + 2 * q, y + 11 - q, x + 1 + 2 * q, y + 13 - q, 'f0ecf4') for q in range(9)]
        [rect(s, 92 + 3 * i, 142 + 3 * j, 95 + 3 * i, 145 + 3 * j, 'f0a0c0') for j, q in enumerate(('0110110', '1111111', '1111111', '0111110', '0011100', '0001000')) for i, on in enumerate(q) if on == '1']

    # painted on black and on white: the difference says where nothing is
    a, b = f32(Stage()), f32(Stage()); a.a[:] = 0; b.a[:] = 1; list_(a); list_(b); al = 1 - np.abs(b.a - a.a).mean(-1)
    return dict(chalk_list=np.dstack([np.clip(a.a, 0, 1) * 255, np.where(al > .9, 255, 0)]).astype(np.uint8)[18:172:2, 18:132:2])


def LIDS():
    from tin import R
    return {'ringroom': ('1c2448 34487c 5c7cb0 94b4d8 d0e4f4 fcffff', R('6c4414 a87424 dcac48 f8d888 fcf4cc ffffff'))}


def STICKERS():
    from tin import rounded

    def round_one(u, v):
        """A gong in its frame, and it is in a good mood."""
        v = -v; d = np.hypot(u, v + 1); L = [((np.abs(np.abs(u) - 12.6) < 1.3) & (v > -14) & (v < 11), 'a87050'), (rounded(u, v, 0, 12, 15.6, 1.7, .8) > 0, 'c89068'), ((np.abs(np.abs(u) - 5) < .8) & (v > 7) & (v < 11), 'fcfcff'), (d < 10.6, 'a87424'), (d < 9.2, 'fcd068')]
        for s in (-1, 1): L += [(np.hypot((u - 3.6 * s) / 1.3, (v - 1) / 1.8) < 1, '241c34')]
        return 'dce4f4', L + [((np.abs(v + 4.6 - .10 * u * u) < .9) & (np.abs(u) < 4), '241c34')]

    return dict(ringroom=round_one)


def GEMS():
    from gear import ramp
    return {'marcasite': ramp('3c3420', '7c6c3c', 'c4ac64', 'e8d490', 'f8f0c4')}


SHINE = {'marcasite': .45}
