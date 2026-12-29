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
