"""What the figures in the bottle have in common: brass, glue, green glass and sawdust. Nothing here is red, for the red belongs to the cloth."""
from mountain import *

BOTTLE = HUSH | {
    'glue':   (R('8c6c4c', 'c8a470', 'f0dca4', 'fff8d8', 'ffffff'), .9, .06),
    'glassg': (R('143c38', '246058', '4c9484', '90ccb4', 'dcf8e4'), 1.3, .05),
    'glasse': (R('0c2c2c', '184844', '30705f', '64a48c'), .8, .03),
    'crab':   (R('5c2c1c', '9c4c28', 'd88040', 'f8b468', 'ffe4a8'), .35, .05),
    'crabb':  (R('8c5c44', 'c89468', 'f0cc94', 'fff0c8', 'ffffff'), .1, .05),
    'corkm':  (R('5c3824', '94603c', 'c48c58', 'e4b880', 'f8dcac'), .05, .05),
    'nickel': (R('283048', '505c78', '8c9ab0', 'c8d4e0', 'ffffff'), 1.1, .05),
    'twine':  (R('6c5038', 'a88454', 'dcbc84', 'fce8b8'), .05, .02),
}


def tip(c, a, b, r0, r1, mat='nickel', bend=0., D=None):
    """One arm of a pair of tweezers from a to its point b."""
    a, b = np.array(a, float), np.array(b, float); m = lerp(a, b, .5) + (np.array([0, 0, 0.]) if D is None else D @ np.array([bend, 0, 0])); c.tube(bezier([a, m, m, b], 11), [r0, (r0 + r1) / 2 + .4, r1], mat)
