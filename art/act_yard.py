"""The pictures of the act "yard". acts.py says what may stand here."""
import os, sys
import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'concept'))         # the stills and the small things need the stage


def FOES():
    import offcut, tongs, sawhorse, knothole, sandbag
    return [offcut, tongs, sawhorse, knothole, sandbag]


def BOSSES():
    """Foundry Mother has her apron and her big ladle at home; her other frames stay as they were."""
    import clinker, blueprint, nightwatch, mother
    return [clinker, blueprint, nightwatch, (mother, '_at_home', mother.at_home(), {})]


def FIGURES():
    """Tau's apron with the burn hole is worn once the act has been told (outfit hero_apron). The two old foes
    of the yard come back as champions, drawn larger, from their own pictures."""
    import hero, bellows, wick
    champions = [(f'{m.__name__}_big', {a: [p | dict(big=1.) for p in ps] for a, ps in m.frames().items()}, m.draw, m.SIZE[2], m.SIZE[3], m.SIZE[1]) for m in (bellows, wick)]
    return [('hero_apron', hero.frames(), hero.draw_scorch, hero.OX, hero.OY, hero.H)] + champions


def ICONS():
    import skillicons_yard
    return [skillicons_yard]


def STILLS():
    import story_yard
    return [story_yard]


def GEMS():
    """The three stones of the yard, the same colours as in concept/casting.py."""
    from gear import ramp
    return dict(obsidian=ramp('08080f', '14121f', '2c2840', '5c5478', 'a89cd0'),
                petrified=ramp('4c2c20', '845034', 'bc7c4c', 'e4b47c', 'fce8c0'),
                hematite=ramp('181c24', '343844', '5c6070', '8c94a4', 'b8c0cc'))


SHINE = dict(obsidian=.3, petrified=.3, hematite=.3)


def PARTS():
    """The clay ship, the margin note and the night list that the three areas hide."""
    import story_yard
    return dict(clay_ship=story_yard.clay(6)[0], margin_note=story_yard.scrap_of_plan()[0], night_list=story_yard.list_()[0])


def SOUVENIRS():
    return dict(bent_spoon=spoon)


def spoon():
    """The bent spoon, small enough for the wall: at most 24 wide and 20 high."""
    from PIL import Image
    import story_yard
    im = Image.fromarray(np.asarray(story_yard.bent_spoon()[0])).convert('RGBA'); im = im.crop(im.getbbox())
    k = min(20 / im.height, 24 / im.width); size = (max(1, round(im.width * k)), max(1, round(im.height * k)))
    import raster; return raster.shrunk(im, size)


def MAPS():
    import map_yard
    return dict(yard=map_yard)


def OVER():
    """Both ships at home, and flowers in the moulds."""
    import map_yard
    return dict(yard=lambda open_way: map_yard.paint(open_way, 3, True))


def TOWNS():
    """The gate, at which the crane keeps a lamp lit."""
    def gate():
        import story_yard                                                                        # village needs town.py, so only when it is painted
        return story_yard.light_on()
    return dict(yardgate=gate)


def mould():
    """The mould of the screen in mould.go: with something in it, and empty. python3 art/act_yard.py paints assets/mould.png."""
    from PIL import Image
    import raster, story_yard
    with raster.fine(2): ims = [np.asarray(Image.fromarray(np.asarray(story_yard.form(2., full)[0])).convert('RGBA')) for full in (True, False)]
    x0, y0, x1, y1 = Image.fromarray(ims[0]).getbbox(); x0, y0 = x0 // 2 * 2, y0 // 2 * 2; x1, y1 = -(-x1 // 2) * 2, -(-y1 // 2) * 2; Image.fromarray(np.concatenate([a[y0:y1, x0:x1] for a in ims], 0)).save(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'mould.png'), optimize=True)


if __name__ == '__main__': mould()
