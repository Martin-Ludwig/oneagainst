"""What every act brings along for the scripts here. An act is one file, act_<name>.py, and
nothing else has to be registered. It has any of these names, each a value or a function
without arguments that returns it (a function keeps slow imports away until they are needed):

FOES    modules of usual foes, each drawn small and, for the champions of the nights, with big=1.
BOSSES  modules of bosses, or (module, ending, frames, keywords) for one of several forms
FIGURES (name, frames, draw, ox, oy, h) of everything else that moves in a fight
HERO    names of new clothes, drawn by hero.draw_<name>; PARTNER the same for Riva
ICONS   modules with PAINT, besides skillicons_<set>.py of its sets
MOVES   (id, stages) of moves that are not in the design
STILLS  modules with ALL, the keys of the pictures they paint
TOWNS   {spot: painter}
MAPS    {world: module} with paint(open), wheel(size, turn), AXLE and FINDS
OVER    {world: painter} the map after the end, paint(open)
LATER   {map: (world, painter)} a map after an act that leads back, e.g. smooth_2, see steps in act.go
PLANETS {key: painter}
LIDS    {set: (colors of the tin, rim)} and STICKERS {set: painter}
GEMS    {stone: ramp}, SHINE {stone: 0 to 1}, GROWN {stone: painter}
POSES   {figure: {pose: changes of idle}} for guests from older acts, e.g. label=dict(shy=dict(eyes='shut'))
PARTS   {key: picture} of what is found
SOUVENIRS {key: painter} for the wall of the galley, at most 24 wide, its place is hangs in look_<name>.go
"""
import glob, importlib, os

HERE = os.path.dirname(os.path.abspath(__file__))


def order(path):
    """The place of an act in the story, as in core/acts.go: sheets of pictures go on in this order."""
    name = os.path.basename(path)[4:-3]; story = open(f'{HERE}/../core/acts.go', encoding='utf-8').read(); at = story.find(name + 'Act')
    return (at < 0, at, name)


def modules():
    """An act that core/acts.go does not list yet is left out: the artist is ahead of the story."""
    return [importlib.import_module(os.path.basename(p)[:-3]) for p in sorted(glob.glob(f'{HERE}/act_*.py'), key=order) if not order(p)[0]]


def value(module, name, empty):
    v = getattr(module, name, empty)
    return v() if callable(v) else v


def all_of(name):
    """What the acts have under this name, one after the other."""
    return [x for m in modules() for x in value(m, name, ())]


def merged(name):
    """The same for names that hold a dict."""
    return {k: v for m in modules() for k, v in value(m, name, {}).items()}


def built(keys):
    """Those of the keys that the game knows by now. The artist is ahead of the builders, and nobody shall find later acts in the files."""
    text = ''.join(open(f, encoding='utf-8').read() for f in glob.glob(f'{HERE}/../core/content*.go') + [f'{HERE}/../core/skills.json']).lower()
    return [k for k in keys if not k or f'"{k}"' in text or f'"{k.rsplit("_", 1)[0]}"' in text]


def big(frames):
    return {a: [p | dict(big=1.) for p in ps] for a, ps in frames.items()}


def taught(name, frames):
    """The frames of a figure, and what POSES says that it has learned for a later act."""
    more = {}
    for m in modules(): more |= value(m, 'POSES', {}).get(name, {})
    still = frames.get('idle') or [{}]
    return frames | {a: [still[min(1, len(still) - 1)] | p] * 4 for a, p in more.items() if a not in frames}


def states():
    """The foes and bosses as build.py wants them: (module, ending, frames, keywords)."""
    foes = [s for m in all_of('FOES') for s in ((m, '', m.frames(), {}), (m, '_big', big(m.frames()), {}))]
    return foes + [b if isinstance(b, tuple) else (b, '', b.frames(), {}) for b in all_of('BOSSES')]
