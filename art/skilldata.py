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
# with healing they are cast, and so is everything of these skills. A newer skill says it
# by itself with "cast": true.
CAST = set('''fire_kindling fire_flash fire_haze fire_sunfall wild_roar ritual_bell ritual_call ritual_howl ritual_urn
    earth_slide forest_spores forest_roots forest_oak frost_breath frost_icicle frost_cube frost_snowball frost_heart
    shadow_smoke illusion_shard illusion_glass illusion_door illusion_mirage illusion_cards
    storm_bolt storm_kite storm_eye clock_cuckoo mesmer_hush mesmer_echo mesmer_debt mesmer_calm
    neon_pistol neon_emp neon_rail neon_glitch
    square_weight alley_print office_staple office_form office_stamp
    doors_load noses_drop noses_pepper'''.split())
STRUCK = {'wild_bear'}

# Numbers that the simulation in core/balance_test.go asked to change, as
# paths into the design.
TUNE = {
    ('ape', 'power'): 23, ('spider', 'power'): 23, ('troll', 'power'): 40, ('mantis', 'power'): 25,
    # They burn only once the hero knows Burn. Then it hurts on top of what they strike for,
    # and until then they strike harder (Area.Cold).
    ('wick', 'power'): 28, ('bellows', 'power'): 29, ('slagback', 'power'): 29, ('foundry_mother', 'power'): 31,
    # A part of these two fights belongs to their surprise, see core/twist.go.
    ('foundry_mother', 'hp'): 225, ('timekeeper', 'hp'): 245,
    ('zombie', 'power'): 22, ('ghoul', 'power'): 24, ('phantom', 'power'): 24, ('lich', 'power'): 26,
    ('windup', 'power'): 27, ('cuckoo_bird', 'power'): 27, ('polisher', 'power'): 27, ('timekeeper', 'power'): 28,
    # Blind, Veil and Decoy are not known yet, so the thieves of the night do without them.
    ('pickpocket', 'skills'): ['shadow_dagger', 'shadow_knives'], ('soot_owl', 'skills'): ['basic_jab', 'shadow_smoke'],
    ('night_mayor', 'skills'): ['shadow_dagger', 'shadow_knives', 'shadow_sip', 'shadow_end'],
    ('pickpocket', 'power'): 22, ('soot_owl', 'power'): 31, ('lamplighter', 'power'): 31, ('night_mayor', 'power'): 30, ('night_mayor', 'hp'): 290,
    # And the fair does without Decoy and Haste.
    ('mirror_monkey', 'skills'): ['illusion_shard', 'illusion_tea'], ('ringmaster', 'skills'): ['illusion_shard', 'illusion_door', 'illusion_cards', 'illusion_mirage'],
    ('mirror_monkey', 'power'): 31, ('card_shark', 'power'): 27, ('ticket_man', 'power'): 31, ('ringmaster', 'power'): 32, ('ringmaster', 'hp'): 310,
    # The opera does without Hex and Slow.
    ('usher', 'skills'): ['mesmer_whip', 'basic_kick'], ('prompter', 'skills'): ['basic_jab', 'mesmer_hush', 'mesmer_sip'], ('diva', 'skills'): ['mesmer_whip', 'mesmer_hush', 'mesmer_sip', 'mesmer_fright'],
    ('usher', 'power'): 28, ('prompter', 'power'): 31, ('understudy', 'power'): 22, ('diva', 'power'): 26, ('diva', 'hp'): 285,
    ('scrapcat', 'power'): 31, ('doorman', 'power'): 33, ('patchwork', 'power'): 33, ('mainframe', 'power'): 33,
    # What it leaves behind is a Decoy, which nobody knows for a long time.
    ('illusion_mirage', 'stages', 0, 'follow'): {'on': 'hit', 'effects': [{'do': 'damage', 'amount': 10}], 'text': 'A hit does 10 more.'},
    ('mesmer_sip', 'stages', 0, 'follow'): {'on': 'hit', 'effects': [{'do': 'damage', 'amount': 6}], 'text': 'A hit does 6 more.'},
    # The forest does without Regen, Thorns and Slow, the quarry without Slow.
    ('forest_bloom', 'stages', 0, 'follow'): {'on': 'any', 'effects': [{'do': 'heal', 'amount': 8}], 'text': 'Any other skill heals 8.'},
    ('earth_slide', 'stages', 0, 'follow'): {'on': 'hit', 'effects': [{'do': 'damage', 'amount': 8}], 'text': 'A hit does 8 more.'},
    # The deckhand does without Haste. The captain keeps his kite for big moves (EnemyKind.answer).
    ('deckhand', 'skills'): ['basic_blade', 'basic_heavy'], ('old_captain', 'skills'): ['storm_spark', 'storm_rain', 'storm_bolt'],
    ('sprig', 'power'): 30, ('bristle', 'power'): 32, ('sporecap', 'power'): 32, ('old_stag', 'power'): 37, ('old_stag', 'hp'): 295,
    ('pebbler', 'power'): 31, ('mudling', 'power'): 31, ('quarry_king', 'power'): 37, ('quarry_king', 'hp'): 290,
    ('snowhare', 'power'): 26, ('ice_fisher', 'power'): 28, ('frozen_sailor', 'power'): 28, ('lake_queen', 'power'): 33, ('lake_queen', 'hp'): 275,
    ('sparkfly', 'power'): 25, ('deckhand', 'power'): 28, ('old_captain', 'power'): 29, ('old_captain', 'hp'): 286,
    # The bailiffs strike like the foes of the areas before them.
    ('tape_measure', 'power'): 21, ('clip', 'power'): 28, ('surveyor', 'power'): 25, ('surveyor', 'hp'): 180, ('paper_stack', 'power'): 39, ('miss_beige', 'power'): 64, ('archivist', 'power'): 49,
    # In the depot the last blow of the boss decided, and only slow players lost to it.
    ('packer', 'power'): 30, ('stopper', 'power'): 28,
    # Two places stood out where only those won who had looked after their equipment.
    ('glimmer', 'power'): 25, ('tuner_bat', 'power'): 25, ('paper_plane', 'power'): 34, ('glue_bug', 'power'): 33, ('night_mail', 'power'): 46,
    # HP carries over from fight to fight, so hiding was worth more than striking.
    # A shield mostly runs out before it is used up: only the time matters.
    ('wild_shell', 'cooldown'): 14,
    ('wild_shell', 'stages', 0, 'energy'): -3,
    ('fire_ash', 'cooldown'): 13,
    ('ritual_ward', 'cooldown'): 11,
    ('basic_breather', 'cooldown'): 13,
    # And paying with HP was worth less.
    ('ritual_pact', 'stages', 0, 'effects', 0, 'amount'): 2,
    ('ritual_pact', 'stages', 0, 'effects', 2, 'amount'): 2,
    ('ritual_pact', 'text'): 'Lose 2 HP to gain 5 energy and 2 Rage.',
}


def stage(s, st):
    does = {e['do'] for e in st['effects']}
    out = {k: st[k] for k in ('name', 'chargeMs', 'energy') if st[k]}
    if st['big']:
        out['big'] = True
    if s['id'] not in STRUCK and (s['id'] in CAST or s.get('cast') or 'damage' not in does or 'heal' in does):
        out['cast'] = True
    out['effects'] = st['effects']
    if st['bonus']:
        out['bonus'] = st['bonus']
    if st.get('link'):
        out['link'] = st['link']
    if st['follow']:
        out['follow'] = {k: v for k, v in st['follow'].items() if v}
    return out


def skill(s):
    out = {k: s[k] for k in ('id', 'set', 'name', 'slot', 'text')}
    if s['id'] in OWN:
        out['color'] = OWN[s['id']]
    if s['cooldown']:
        out['cooldown'] = s['cooldown']
    if s['combo'] == 'hold':
        out['hold'] = True
    for kind in ('passive', 'lasting'):
        if s[kind]:
            out[kind] = {k: v for k, v in s[kind].items() if v}
    if s.get('upgrade'):
        out['upgrade'] = s['upgrade']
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
