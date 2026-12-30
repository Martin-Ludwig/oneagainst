"""The pictures of the act "told". acts.py says what may stand here. Everything in it is drawn with coloured pencils (pencil.py)."""
HERO = ['told']
PARTNER = ['told']


def FIGURES():
    """The three guards as the Baron draws them, and his uncle, who is tiny."""
    import applause, doorman, nightporter, pencil, tinycarat as t
    return [(f'told_{n}', m.frames(), pencil.drawn(m.draw, i), m.OX, m.OY, m.H) for i, (n, m) in enumerate((('porter', nightporter), ('rope', doorman), ('applause', applause)))] + [('told_carat', t.frames(), t.draw, t.OX, t.OY, t.H)]
