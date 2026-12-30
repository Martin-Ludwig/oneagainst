"""The pictures of the act "told". acts.py says what may stand here. Everything in it is drawn with coloured pencils (pencil.py)."""
HERO = ['told']
PARTNER = ['told']


def FIGURES():
    """The three guards as the Baron draws them, and his uncle, who is tiny."""
    import applause, doorman, nightporter, pencil, tinycarat as t
    return [(f'told_{n}', m.frames(), pencil.drawn(m.draw, i), m.OX, m.OY, m.H) for i, (n, m) in enumerate((('porter', nightporter), ('rope', doorman), ('applause', applause)))] + [('told_carat', t.frames(), t.draw, t.OX, t.OY, t.H)]


def LATER():
    """Step 3 of the map of the tree: a window of the room is lit."""
    import map_nestborough as m
    return {'nestborough_3': ('nestborough', lambda o: m.paint(o, 3))}


def STILLS():
    """The stills of the act, under the keys of the game."""
    from types import SimpleNamespace
    import story_told as S
    paint = {n: getattr(S, f) for n, f in S.NAMES.items()}
    return [SimpleNamespace(ALL=tuple(paint), NAMES={n: n for n in paint}, **paint)]
