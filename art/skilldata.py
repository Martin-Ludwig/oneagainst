"""Turns the skill design into core/skills.json, which holds only what the
game needs. Usage: python3 art/skilldata.py docs/skills/skills.json
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(sys.argv[1], encoding='utf-8'))

# The light and the sparks of each set, out of its palette.
COLORS = {'basic': (1, 0), 'forest': (1, 3), 'frost': (1, 0), 'shadow': (1, 3), 'earth': (0, 3), 'wild': (0, 2), 'clockwork': (0, 3)}
# Basic skills keep the colors they had before there were sets.
OWN = {'basic_poison': '#7BE35A', 'basic_breather': '#7BE35A', 'basic_recovery': '#7BE35A', 'basic_blood': '#FF6AC1'}
# Moves are struck with the weapon in hand or cast from afar. Without damage or
# with healing they are cast, and so is everything of these skills.
CAST = set('''fire_kindling fire_flash fire_haze fire_sunfall wild_roar ritual_bell ritual_call ritual_howl ritual_urn
    earth_slide forest_spores forest_roots forest_oak frost_breath frost_icicle frost_cube frost_snowball frost_heart
    shadow_smoke illusion_shard illusion_glass illusion_door illusion_mirage illusion_cards
    storm_bolt storm_kite storm_eye clock_cuckoo mesmer_hush mesmer_echo mesmer_debt mesmer_calm
    neon_pistol neon_emp neon_rail neon_glitch'''.split())
STRUCK = {'wild_bear'}

# Numbers that the simulation in core/balance_test.go asked to change, as
# paths into the design.
TUNE = {
    ('ape', 'power'): 32, ('spider', 'power'): 32, ('mantis', 'power'): 34,
    # Their burn hurts on top of what they strike for.
    ('wick', 'power'): 26, ('bellows', 'power'): 27, ('slagback', 'power'): 27, ('foundry_mother', 'power'): 31,
    ('windup', 'power'): 42, ('cuckoo_bird', 'power'): 42, ('polisher', 'power'): 43, ('timekeeper', 'power'): 48,
    ('scrapcat', 'power'): 46, ('doorman', 'power'): 49, ('patchwork', 'power'): 49, ('mainframe', 'power'): 55,
    # HP carries over from fight to fight, so hiding was worth more than striking.
    # A shield mostly runs out before it is used up: only the time matters.
    ('wild_shell', 'cooldown'): 14,
    ('wild_shell', 'stages', 0, 'energy'): -3,
    ('fire_ash', 'cooldown'): 13,
    ('ritual_ward', 'cooldown'): 11,
    ('basic_breather', 'cooldown'): 17,
    # And paying with HP was worth less.
    ('basic_blood', 'stages', 2, 'effects', 1, 'amount'): 18,
    ('basic_blood', 'stages', 2, 'energy'): -2,
    ('basic_blood', 'text'): 'Cut, bleed, drain: the last stage hits for 14 and heals 18.',
    ('ritual_call', 'stages', 0, 'effects', 0, 'amount'): 2,
    ('ritual_call', 'stages', 1, 'effects', 0, 'amount'): 2,
    ('ritual_call', 'stages', 2, 'effects', 0, 'amount'): 2,
    ('ritual_call', 'stages', 0, 'energy'): -1,
    ('ritual_call', 'stages', 2, 'energy'): -2,
    ('ritual_call', 'text'): 'Each use costs 2 HP and calls a Helper, up to 3.',
    ('ritual_pact', 'stages', 0, 'effects', 0, 'amount'): 5,
    ('ritual_pact', 'text'): 'Lose 5 HP. Gain 5 energy and 1 Rage.',
}


def stage(s, st):
    does = {e['do'] for e in st['effects']}
    out = {k: st[k] for k in ('name', 'chargeMs', 'energy') if st[k]}
    if st['big']:
        out['big'] = True
    if s['id'] not in STRUCK and (s['id'] in CAST or 'damage' not in does or 'heal' in does):
        out['cast'] = True
    out['effects'] = st['effects']
    if st['bonus']:
        out['bonus'] = st['bonus']
    return out


def skill(s):
    out = {k: s[k] for k in ('id', 'set', 'name', 'slot', 'text')}
    if s['id'] in OWN:
        out['color'] = OWN[s['id']]
    if s['cooldown']:
        out['cooldown'] = s['cooldown']
    if s['combo'] == 'hold':
        out['hold'] = True
    if s['passive']:
        out['passive'] = {k: v for k, v in s['passive'].items() if v}
    out['stages'] = [stage(s, st) for st in s['stages']]
    return out


def enemy(e):
    return {k: e[k] for k in ('id', 'name', 'hp', 'power', 'pauseMs', 'skills')}


def group(t):
    light, spark = COLORS.get(t['id'], (0, 1))
    return {'id': t['id'], 'name': t['name'], 'color': t['palette'][light], 'spark': t['palette'][spark],
            'area': t['area']['name'], 'enemies': [enemy(e) for e in t['enemies']], 'boss': enemy(t['boss'])}


by_id = {s['id']: s for s in D['skills']} | {e['id']: e for t in D['sets'] for e in t['enemies'] + [t['boss']]}
for (who, *way, last), value in TUNE.items():
    at = by_id[who]
    for step in way:
        at = at[step]
    at[last] = value

line = lambda x: json.dumps(x, ensure_ascii=False)
with open(os.path.join(HERE, '..', 'core', 'skills.json'), 'w', encoding='utf-8') as f:
    f.write('{\n"sets": [\n' + ',\n'.join(line(group(t)) for t in D['sets']) + '\n],\n')
    f.write('"skills": [\n' + ',\n'.join(line(skill(s)) for s in D['skills']) + '\n]\n}\n')
