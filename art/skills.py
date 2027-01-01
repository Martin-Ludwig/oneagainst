"""Builds the skill icon atlas: python3 skills.py <skills.json> <output folder> [set ...]

Writes skills.png (48x48 cells, 12 columns, the 16x16 status icons below), skills_fine.png (the same in 96x96), icons.go and sheet.png.
With set names, only a contact sheet of these sets is written to check-<set>.png.
"""
import importlib, json, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import acts, skillpaint as sp

SETS = 'basic fire wild earth forest ritual frost shadow illusion storm clockwork mesmer neon square alley office parcel mail freight doors noses july kitchen crystal shore paint picnic fair jokes house post waiting lane noon supper shelf plot hedge hall pass'.split()
EXTRA = [('magpie_gavel', 2), ('magpie_auction', 1), ('magpie_shiny', 1), ('magpie_print', 1), ('diva_note', 1), ('hush_slipper', 1), ('hush_dust', 1), ('hush_may', 1), ('hush_lullaby', 1),
         ('captain_kite', 1), ('puddle_duck', 1), ('puddle_bubbles', 1), ('puddle_spoon', 1), ('puddle_water', 1),
         ('stamp_tick', 1), ('stamp_umbrella', 1), ('stamp_approved', 1), ('gavel_tap', 1), ('gavel_sale', 1), ('gavel_bang', 1),
         ('claimant_small', 1), ('claimant_august', 1), ('claimant_echo', 1), ('claimant_laugh', 1),
         ('shovel_pile', 1), ('dealer_kick', 1), ('dealer_carrot', 1), ('nana_needle', 1), ('nana_knit', 1), ('nana_sleeves', 1), ('nana_mitten', 1),
         ('oven_crust', 1), ('oven_steam', 1), ('oven_loaf', 1), ('echo_hum', 1), ('echo_first', 1), ('bat_sip', 1),
         ('painter_dab', 1), ('painter_coat', 1), ('painter_bucket', 1), ('bearer_salute', 1), ('bearer_leg', 1), ('blue_wave', 1), ('blue_wide', 1),
         ('ant_crumb', 1), ('ant_lift', 1), ('straight_line', 1), ('straight_bow', 1), ('laugh_ha', 1), ('laugh_old', 1),
         ('house_door', 1), ('house_tile', 1),
         ('mail_run', 1), ('mail_handcar', 1), ('string_ends', 2),
         ('small_torch', 1), ('small_awake', 1), ('prince_shovel', 1), ('prince_bucket', 1), ('cloth_fold', 1), ('cloth_smooth', 1), ('snail_postmark', 1), ('snail_sack', 1), ('undertow_fold', 1), ('undertow_tuck', 1), ('even_ovation', 1), ('topiary_fan', 1), ('topiary_pour', 1), ('twins_tug', 1), ('twins_sleeve', 1), ('speaker_bell', 1), ('speaker_motion', 1), ('nod_bob', 1), ('nod_agreement', 1),
         ('bolster_swing', 2), ('bolster_night', 1), ('bolster_fluff', 1), ('doorman_aside', 1), ('doorman_insist', 1)]    # of a single foe, not in the design
EXTRA += acts.all_of('MOVES')
COLS, FINE_COLS = 12, 42                                                        # FINE_COLS is fineRow in icon.go


def painters():
    out = {}
    for s in [*SETS, 'magpie', 'puddle', 'stamp', 'acres', 'claimant', 'yesterday', 'evenfield', 'bolster', 'queue']:
        try: m = importlib.import_module('skillicons_' + s)
        except ModuleNotFoundError as e:
            if e.name != 'skillicons_' + s: raise
            continue
        out.update(m.PAINT)
    for m in acts.all_of('ICONS'): out.update(m.PAINT)
    return out


def paint(P, skill, stage):
    """The picture of one stage; without a painter of its own it takes the one before."""
    while stage > 0 and (skill, stage) not in P: stage -= 1
    if (skill, stage) not in P: return None
    c = sp.Icon(); P[skill, stage](c)
    return c.done()


def contact(rows, name, scale=2, small=True, caption=None):
    """rows: list of lists of icons (None leaves a gap)."""
    c = 48 * scale + 8; w = max(len(r) for r in rows)
    im = Image.new('RGB', (w * c + 8 + (w * 54 + 8 if small else 0), len(rows) * c + 8), (18, 14, 24))
    for j, r in enumerate(rows):
        for i, k in enumerate(r):
            if k is None: continue
            im.paste(k.resize((48 * scale,) * 2, 0), (8 + i * c, 8 + j * c))
            if small: im.paste(k, (w * c + 16 + i * 54, 8 + j * c + 24 * scale - 24))
    im.save(name)


def main():
    src, out = sys.argv[1], sys.argv[2]; only = sys.argv[3:]
    d = json.load(open(src)); P = painters()
    os.makedirs(out, exist_ok=True)
    if only:
        for s in only:
            flat = [(k['id'], i) for k in d['skills'] if k['set'] == s for i in range(len(k['stages']))]
            ims = [paint(P, *q) for q in flat]
            contact([ims[i:i + 5] for i in range(0, len(ims), 5)], f'{out}/check-{s}.png', 4, True)
        return
    order = [(s['id'], k) for s in d['sets'] for k in d['skills'] if k['set'] == s['id']] + [('magpie', {'id': k, 'stages': [None] * n}) for k, n in EXTRA]
    total = sum(len(k['stages']) for _, k in order)
    top = -(-total // COLS) * 48
    st = d['vocabulary']['statuses']
    from skillstatus import status
    if sp.F > 1: return fine(P, [(k['id'], i) for _, k in order for i in range(len(k['stages']))], st, f'{out}/skills_fine.png')
    atlas = Image.new('RGBA', (COLS * 48, top + 16), (0, 0, 0, 0))
    cells, groups, n, missing = {}, {}, 0, []
    for s, k in order:
        cells[k['id']] = []; row = []
        for i in range(len(k['stages'])):
            im = paint(P, k['id'], i); x, y = n % COLS * 48, n // COLS * 48; n += 1
            if im is None: missing.append(k['id']); im = sp.Icon().done()
            elif (k['id'], i) not in P: missing.append(f"{k['id']}/{i}")
            atlas.paste(im, (x, y)); cells[k['id']].append((x, y)); row.append(im)
        groups.setdefault(s, []).append(row)
    pos = {}
    for i, q in enumerate(st):
        im = status(q['id']); pos[q['id']] = (i * 16, top)
        if im is None: missing.append('status ' + q['id']); continue
        atlas.paste(im, (i * 16, top))
    atlas.save(f'{out}/skills.tmp.png', optimize=True); os.replace(f'{out}/skills.tmp.png', f'{out}/skills.png')
    go = ['// Code generated by art/skills.py; DO NOT EDIT.', '', 'package main', '',
          '// skillIcons holds the cell of every stage in the atlas, by skill id.', 'var skillIcons = map[string][]cell{']
    go += ['\t"%s": {%s},' % (a, ', '.join('{%d, %d}' % q for q in b)) for a, b in cells.items()]
    go += ['}', '', '// statusIcons holds the 16x16 cell of every status in the atlas, by status id.', 'var statusIcons = map[string]cell{']
    go += ['\t"%s": {%d, %d},' % (a, *b) for a, b in pos.items()] + ['}', '']
    open(f'{out}/icons.go', 'w').write('\n'.join(go))
    try: subprocess.run(['gofmt', '-w', f'{out}/icons.go'], check=True)
    except FileNotFoundError: print('gofmt not found, icons.go is not formatted')
    owner_sheet(d, groups, st, status, f'{out}/sheet.png')
    subprocess.run([sys.executable, *sys.argv], env=os.environ | {'FINE': '2'}, check=True)
    print(total, 'pictures,', os.path.getsize(f'{out}/skills.png') // 1024, 'KB, missing:', missing or 'none')


def one(job): return paint(painters(), *job) or sp.Icon().done()


def fine(P, jobs, st, path):
    """The same pictures twice as fine, for the buttons of the fight: FINE_COLS in a row, and the statuses below them."""
    import xbr
    from concurrent.futures import ProcessPoolExecutor
    from skillstatus import status
    c = 48 * sp.F; top = -(-len(jobs) // FINE_COLS) * c; atlas = Image.new('RGBA', (FINE_COLS * c, top + 32), (0, 0, 0, 0))
    with ProcessPoolExecutor(4) as ex:
        for n, im in enumerate(ex.map(one, jobs, chunksize=12)): atlas.paste(im, (n % FINE_COLS * c, n // FINE_COLS * c))
    for i, q in enumerate(st):
        im = status(q['id'])
        if im is None: continue
        a = xbr.double(np.asarray(im) / 255.); a[..., 3] = a[..., 3] > .5; atlas.paste(Image.fromarray((a * 255).round().clip(0, 255).astype(np.uint8)), (i * 32, top))
    atlas.save(path + '.tmp', 'PNG', optimize=True)
    os.replace(path + '.tmp', path); print(path, atlas.size, os.path.getsize(path) // 1024, 'KB')


def owner_sheet(d, groups, st, status, name):
    """All icons at 2x, grouped by set, skills separated by a gap."""
    F = ImageFont.load_default(size=16); per = 13; c = 100
    names = {s['id']: s['name'] for s in d['sets']} | {'magpie': 'Finale'}
    lines = []
    for s, rows in groups.items():
        lines.append(names[s]); cur, x = [], 0
        for r in rows:
            wd = len(r) * c + 14
            if x + wd > per * c + 60: lines.append(cur); cur, x = [], 0
            cur.append((x, r)); x += wd
        lines.append(cur)
    h = sum(30 if isinstance(l, str) else c + 6 for l in lines) + 30 + 60
    im = Image.new('RGB', (per * c + 90, h), (18, 14, 24)); q = ImageDraw.Draw(im); y = 6
    for l in lines:
        if isinstance(l, str): q.text((14, y + 6), l.upper(), (242, 232, 213), F); y += 30; continue
        for x, r in l:
            for i, k in enumerate(r): im.paste(k.resize((96, 96), 0), (14 + x + i * c, y))
        y += c + 6
    q.text((14, y + 6), 'STATUS', (242, 232, 213), F); y += 32
    for i, s in enumerate(st):
        k = status(s['id'])
        if k is None: continue
        k = k.resize((32, 32), 0); im.paste(k, (14 + i * 44, y), k)
    im.save(name)


if __name__ == '__main__': main()
