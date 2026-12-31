"""Concept drawings of the acts 34 to 41 (SPOILER for Martin): python3 art/concept/golden.py <folder> <act or picture ...>"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import acts
acts.order = lambda path, order=acts.order: (False, *order(path)[1:])      # also what the story does not list yet
import quiet
from quiet import *
from passage import riva as riva_, tau as tau_

CALM = dict(sheathed=True, bare=True)
tau, riva = functools.partial(tau_, look='bigbow'), functools.partial(riva_, look='sash')
OWN = {"34": "skillicons_bill", "35": "skillicons_piggy", "36": "skillicons_ball", "37": "skillicons_jail", "38": "skillicons_beak", "40": "skillicons_cabinet", "41": "skillicons_sale", "42": "skillicons_spoon", "43": "skillicons_sink", "44": "skillicons_rusk", "45": "skillicons_title", "46": "skillicons_sock", "47": "skillicons_crank", "48": "skillicons_broom", "49": "skillicons_sunrise", "50": "skillicons_minute", "51": "skillicons_scarf", "52": "skillicons_plank", "53": "skillicons_shoes", "54": "skillicons_jar", "55": "skillicons_knock", "56": "skillicons_cherry", "57": "skillicons_twelve", "58": "skillicons_course", "59": "skillicons_ladle", "60": "skillicons_pinch", "61": "skillicons_lemon"}
def sets(act, which, name, names): SKILLS.extend((i, 0, t) if len(q) == 0 else (i, q[0], t) for i, t, *q in names); K = __import__(OWN[act]); sugar.round_icons(K.OWN, [(i, n, t) for i, n, t in SKILLS if i.split('_')[0] in which], f'{OUT}/{name}.png')


# ---------------------------------------------------------------- the look of the saga

MOVES = (('at rest', 'idle', 0), ('strike', 'slash', 1), ('big, start', 'raise', 3), ('big', 'final', 1), ('hit', 'hurt', 0), ('beaten', 'down', 3))
def look34():
    line_up(f'{OUT}/kleidung-tau.png', [[('until now', tau_('rest', 1, 'nest', **CALM)), ('with a hat', tau_('rest', 1, 'hat', **CALM)), ('look of the saga', tau('rest', 1, **CALM)), ('sits', tau('sit', **CALM)), ('the bow from near by', tau('idle', 2)), ('in the wind', tau('idle', 4))], [(t, tau(a, i)) for t, a, i in MOVES], [('with a hat, ' + t, tau_(a, i, 'hat')) for t, a, i in MOVES[:3]] + [(t, tau(a, i)) for t, a, i in (('aims', 'aim', 3), ('shoots', 'shoot', 1), ('kicks', 'kick', 0))]], k=3, back=BACK, width=2500)
    line_up(f'{OUT}/kleidung-riva.png', [[('until now', riva_('rest', 1, 'nest', tool=False)), ('look of the saga', riva('rest', 1, tool=False)), ('sits', riva('sit', tool=False)), ('the sash', riva('idle', 2)), ('in the wind', riva('idle', 4)), ('beside him', riva('rest', 3, tool=False)), ('beside her', tau('rest', 3, **CALM))], [(t, riva(a, i)) for t, a, i in MOVES], [(t, riva(a, i)) for t, a, i in (('open hand', 'cast', 0), ('guard', 'guard', 1), ('shield', 'shield', 3), ('kicks', 'kick', 0), ('thumb', 'thumb', 1))]], k=3, back=BACK, width=2500)


# ---------------------------------------------------------------- a bill for a childhood

BILL = (('Price Gun', 'pricegun', ''), ('Hard Hat', 'tinhelmet', 'Oldest Hard Hat'), ('Fine Print', 'fineprint', 'Smallest Print'))
def foes34(): rows(BILL, 'gegner', 2700)
def tidy34(): boss('The Repossessor', 'repossessor', [('bows to it', 'bows', 1), ('looks up', 'bows', 2), ('takes it', 'takes', 0), ('in the sack', 'takes', 1), ('picks up a spoon', 'spoons', 0), ('somebody\'s hat', 'suits', 0), ('it suits him', 'suits', 1)], 3500)
def carat34(): boss('Uncle Carat', 'unclecarat', [('dull', 'dull', 0), ('polishes', 'polish', 1), ('shines again', 'polish', 3)], 2900)
def arm34(): boss('The Long Arm', 'grabarm', [('holds the chain', 'holds', 0), ('it jolts', 'jolt', 1), ('lifts', 'lifts', 1)], 3300)
def tare34(): line_up(f'{OUT}/mr-tare.png', [[('Mr. Tare', of('mrtare')), ('weighs', of('mrtare', 'weighs', 0)), ('exactly', of('mrtare', 'weighs', 2)), ('reads it out', of('mrtare', 'reads', 1)), ('bows', of('mrtare', 'bows', 0)), ('very low', of('mrtare', 'bows', 1)), ('without his hat', of('mrtare', 'bare', 0))], [(t, of('mrtare', a, i)) for t, a, i in USUAL]], k=2, back=BACK, width=3000)
def shapes34(): shapes_([(n, m) for n, m, _ in BILL], 'silhouetten'); line_up(f'{OUT}/silhouetten-bosse.png', [[('The Repossessor', black(of('repossessor'))), ('Uncle Carat', black(of('unclecarat'))), ('The Long Arm', black(of('grabarm'))), ('Mr. Tare', black(of('mrtare')))]], k=2, back=BACK, width=2100)

def old(**kw): return tau_(look='hat', **kw), riva_(look='nest', **kw)
def places34():
    a, b = old(); mid = tau_(look='nest'), riva_(look='nest')
    sheet_of([fight29('drop', of('pricegun'), him=a, her=b), fight29('drop', of('repossessor'), him=a, her=b), fight29('ledger', of('fineprint'), him=mid[0], her=mid[1]), fight29('ledger', of('unclecarat'), him=tau(), her=riva())], 'orte')
    sheet_of([fight29('appraisal', of('grabarm'), him=tau(), her=riva()), fight29('appraisal', of('grabarm', 'jolt', 1), far='appraisal_1_far', him=tau(), her=riva()), fight29('appraisal', of('grabarm', 'lifts', 1), far='appraisal_2_far', him=tau(), her=riva())], 'ort-finale')

BILLS = [('drop_crowbar', 0, 'Crowbar'), ('drop_crowbar', 1, 'It Gives'), ('drop_shower', 0, 'Spoon Shower'), ('drop_bucket', 0, 'Bucket of Tea'), ('drop_piano', 0, 'Half a Piano'), ('drop_helmet', 0, 'Fork Helmet'), ('ledger_gloves', 0, 'White Gloves'), ('ledger_tab', 0, 'Open Tab'), ('ledger_interest', 0, 'Interest'), ('ledger_handprint', 0, 'Large Print'), ('ledger_nightdress', 0, 'Night Dress')]
def icons34(): SKILLS.clear(); sets('34', ('drop', 'ledger'), 'skills', [(i, t, n) for i, n, t in BILLS])
def map34(): import map_nestborough as m; world(('nestborough', 'nestborough_1', 'nestborough_5'), m.paint, tuple(((True, i), t) for i, t in ((1, 'nestborough_1, act 34'), (2, 'nestborough_2, act 35'), (3, 'nestborough_3, act 39'), (4, 'nestborough_4, act 40'), (5, 'nestborough_5, act 41'))))
def rule34():
    """The last third of a big move is golden. Who hits there gets a card with that move, and it lies on the weapon. A tag makes a skill dearer."""
    import story_bill as S, skillicons_bill as K; N = (('drop_crowbar', '80c880'), ('drop_shower', '70b8d0'), ('drop_bucket', 'e8b050'), ('drop_helmet', '70b8d0'))
    def look(t, card=False, tag_=None):
        def e(s):
            s.a = s.a.astype(np.float32); S.bar(s, 388, 34, 200, t)
            for i, (k, ring) in enumerate(N): button(s, 92 + 152 * i, 404, face_of(K, k), ring)
            s.a = s.a.astype(np.float32)
            if card: x, y = 126, 366; S.rect(s, x - 21, y - 27, x + 21, y + 27, '3c2030'); S.rect(s, x - 18, y - 24, x + 18, y + 24, 'e0ac40'); S.rect(s, x - 14, y - 20, x + 14, y + 20, 'fff8dc'); yy, xx = np.mgrid[0:480, 0:640]; h = (np.abs(xx - x) + np.abs(yy - y) < 11); s.a[h] = hx('7c4c98'); s.a[(np.abs(xx - x) + np.abs(yy - y) < 5)] = hx('fff4b0')
            if tag_ is not None: x = 92 + 152 * tag_ + 30; S.tag(s, x, 368, 1.25, a=-8); S.rect(s, x - 12, 360, x + 24, 378, 'fff4d8'); s.a[363:375, x - 4:x] = hx('5c3c6c'); s.a[367:371, x - 8:x + 4] = hx('5c3c6c'); s.a[361:377, x + 12:x + 16] = hx('5c3c6c'); s.a[363:367, x + 8:x + 12] = hx('5c3c6c')
        return e
    a, b = old(); sheet_of([fight29('drop', of('tinhelmet', 'raise', 1), him=a, her=b, extra=look(.80)), fight29('drop', of('tinhelmet', 'hurt', 0), him=a, her=b, extra=look(.80, True)), fight29('drop', of('pricegun'), him=a, her=b, extra=look(.30, False, 2))], 'regel')


def small34():
    import story_bill as S
    small([('drop', 'The Drop'), ('ledger', 'Ledger Lane')], [('heliodor', 'Heliodor'), ('bronzite', 'Bronzite')], [(cut_out(lambda s: S.envelope(s, 110, 80, 168, 96, 3), (18, 18, 206, 142)), 'the bill', 1), (cut_out(lambda s: S.parcel(s, 60, 110, 54, 52, 'teal', 1), (22, 30, 100, 114)), 'one of fourteen', 1), (S.half_piano()[0], 'half a piano', 2), (S.prop(S.SB.tray, 1)[0], 'what fell today', 2)], 'kleines')
    import map_nestborough as m; im = m.bucket_(); line_up(f'{OUT}/loeffeleimer.png', [[('on the map', im)]], k=6, back=BACK, width=360)


# ---------------------------------------------------------------- the small room

ROOM = (('Tin Soldier', 'tinsoldier', 'Bravest Soldier'), ('Jack-in-the-Box', 'jackinthebox', ''))
def pig(full, a='idle', i=0): import clink; q = clink.draw(clink.level(clink.frames(), full)[a][i])[0]; return q, clink.OX, clink.H - clink.OY
def foes35(): rows(ROOM, 'gegner', 2700, dict(jackinthebox=[('shut', 'raise', 2)]))
def pig35():
    boss('Clink', 'clink', [('is shaken', 'shaken', 0), ('and again', 'shaken', 1), ('says no', 'tells', 1), ('the last thing in it', 'spools', 0)], 3300)
    line_up(f'{OUT}/boss-clink-fuellstand.png', [[('full', pig(1.)), ('at half', pig(.5)), ('last quarter', pig(.2, 'idle', 1)), ('empty', pig(0., 'idle', 1)), ('empty, strike', pig(0., 'slash', 0)), ('empty, big', pig(0., 'final', 1))]], k=2, back=BACK, width=2600)
def bo35(): line_up(f'{OUT}/bo.png', [[('Bo', of('bo')), ('says something', of('bo', 'talk', 0)), ('glad', of('bo', 'glad', 0)), ('hugs', of('bo', 'hugs', 0)), ('waits', of('bo', 'waits', 0)), ('walks', of('bo', 'walk', 0)), ('only his head', of('bo', 'peeks', 0)), ('beside Tau', tau())]], k=3, back=BACK, width=2300)
def shapes35(): shapes_([(n, m) for n, m, _ in ROOM] + [('Clink', 'clink'), ('Bo', 'bo')], 'silhouetten')
def places35(): sheet_of([fight29('nursery', of('tinsoldier'), him=tau(), her=riva()), fight29('nursery', of('jackinthebox'), him=tau(), her=riva()), fight29('nursery', pig(1.), him=tau(), her=riva()), fight29('nursery', pig(0., 'idle', 1), far='nursery_home_far', him=tau(), her=riva())], 'ort')

def rule35():
    Q = []
    for lost, a, i in ((0, 'idle', 0), (7, 'shaken', 0), (13, 'idle', 1)):
        s = fight29('nursery', pig(1 - lost / 14, a, i), him=tau(), her=riva()); Q.append(coins(s, lost))
    sheet_of(Q, 'regel')
def coins(s, n):
    """What has been shaken out of it lies in front of it, one coin for every hit."""
    Y, X = np.mgrid[0:s.a.shape[0], 0:s.a.shape[1]]; X, Y = X // 2 * 2, Y // 2 * 2; r = np.random.default_rng(5)
    for i in range(n):
        x, y = 296 + 26 * (i % 9) + int(r.integers(-6, 7)), 300 + 12 * (i // 5) + int(r.integers(-4, 5))
        for a, b, d, c in ((11, 7, 0, '5c3414'), (9, 5, -1, 'e0ac40'), (5, 2.6, -2, 'fce08c')): s.a[np.hypot((X - x) / a, (Y - y - d) / b) < 1] = hx(c)
    return s
def small35(): 
    import story_piggy as S; small([('nursery', 'The Small Room')], [('chrysoprase', 'Chrysoprase')], [(S.prop(S.SN.horse)[0], 'eleven coins', 1), (cut_out(lambda s: S.postboat(s, 130, 130, 1), (60, 10, 210, 140)), 'the post boat', 1)], 'kleines')
def icons35(): SKILLS.clear(); sets('35', ('nursery',), 'skills', [('nursery_marbles', 'Marbles'), ('nursery_milk', 'Cup of Cocoa'), ('nursery_lid', 'Surprise'), ('nursery_horse', 'Rocking Horse'), ('nursery_fort', 'Pillow Fort'), ('nursery_lamp', 'Night Light')])


# ---------------------------------------------------------------- the guessing ball

BALL = (('Canape', 'canape', 'Finest Canape'), ('Dance Card', 'dancecard', 'Fullest Card'), ('Chandelier Arm', 'chandelierarm', 'Brightest Arm'))
def foes36(): rows(BALL, 'gegner', 2700)
def wall36(): boss('The Wallflower', 'wallflower', [('to the wall', 'turned', 0), ('dances', 'dances', 0), ('and', 'dances', 2)], 3000)
def bidder36(): boss('The Highest Bidder', 'bidder', [('bids', 'bids', 0), ('and more', 'bids', 1)], 3300)
def lady36(): line_up(f'{OUT}/alte-dame.png', [[('Old Lady', of('grandma')), ('asks', of('grandma', 'asks', 0)), ('talks', of('grandma', 'talk', 0)), ('dances', of('grandma', 'dances', 0)), ('dances', of('grandma', 'dances', 2)), ('reads', of('grandma', 'reads', 0)), ('beside Tau', tau())]], k=3, back=BACK, width=2300)
def hat36(): line_up(f'{OUT}/hut.png', [[(str(n), of('hat', f'coins{n}')) for n in range(5)] + [('wobbles', of('hat', 'wobbles', 0)), ('tips', of('hat', 'tips', 1)), ('five', of('hat', 'tips', 2))]], k=3, back=BACK, width=2300)
def shapes36(): shapes_([(n, m) for n, m, _ in BALL] + [('Wallflower', 'wallflower'), ('Highest Bidder', 'bidder'), ('Old Lady', 'grandma')], 'silhouetten')
def with_hat(place, foe_, n, an=None, far=None):
    from story_ball import pic
    s = fight29(place, foe_, far=far, him=tau(), her=riva()); s.a = s.a.astype(np.float32); pic(s, of('hat', an or f'coins{n}', 0), 306, 312, 1); return s
def places36(): sheet_of([with_hat('cheapfloor', of('canape'), 0), with_hat('cheapfloor', of('wallflower'), 2), with_hat('gallery', of('chandelierarm'), 1), with_hat('gallery', of('bidder'), 3)], 'orte')
def rule36(): sheet_of([with_hat('cheapfloor', of('dancecard'), 2), with_hat('cheapfloor', of('dancecard', 'raise', 0), 4, 'wobbles'), with_hat('cheapfloor', of('dancecard', 'hurt', 0), 5, 'tips')], 'regel')

def icons36(): SKILLS.clear(); sets('36', ('cheapfloor', 'gallery'), 'skills', [('cheapfloor_cane', 'Dancing Cane', 0), ('cheapfloor_cane', 'And Two', 1), ('cheapfloor_cane', 'And Turn', 2), ('cheapfloor_shoes', 'Wrong Foot'), ('cheapfloor_punch', 'Bowl of Punch'), ('cheapfloor_waltz', 'Slow Waltz'), ('gallery_fan', 'Paper Fan'), ('gallery_bid', 'Higher Bid'), ('gallery_canape', 'Canape Plate'), ('gallery_sash', 'Long Sash'), ('gallery_chandelier', 'Chandelier')])
def map36(): import map_favours as m; world(('favours', 'favours_1', 'favours_4'), m.paint, tuple(((True, i), t) for i, t in ((1, 'favours_1, act 36'), (2, 'favours_2, act 37'), (3, 'favours_3, act 38'), (4, 'favours_4, the pier stands'))))
def small36():
    import story_ball as S; small([('cheapfloor', 'The Cheap Floor'), ('gallery', 'The Gallery')], [('kunzite', 'Kunzite'), ('benitoite', 'Benitoite')], [(S.prop(S.SA.buffet)[0], 'the buffet', 1), (S.prop(S.SA.candles)[0], 'five candles', 1)], 'kleines')


# ---------------------------------------------------------------- the unbreakable jail

JAIL = (('Door Knob', 'doorknob', 'Reddest Knob'), ('Ball and Chain', 'ballchain', 'Heaviest Pair'), ('Master Key', 'masterkey', 'Master Key'))
def foes37(): rows(JAIL, 'gegner', 2700, dict(doorknob=[('blushes', 'blushes', 1)]))
def warden37(): boss('Warden Wicket', 'wardenwicket', [('opens', 'opens', 0), ('and more', 'opens', 1), ('open', 'stands', 0)], 3300)
def ball_of(n, a='idle', i=0): import tumbler as t; return t.draw(t.locked(t.frames(), n)[a][i])[0], t.OX, t.H - t.OY
def tumbler37():
    boss('Tumbler', 'tumbler', [('breaks out', 'bang', 0)], 3000); line_up(f'{OUT}/tumbler-schloesser.png', [[(f'{n} locks', ball_of(n)) for n in range(6)]], k=2, back=BACK, width=2900)
    line_up(f'{OUT}/tumbler-in-zivil.png', [[('Tumbler', of('tumbler', 'home', 0)), ('says something', of('tumbler', 'home_talk', 0)), ('beside Tau', tau())]], k=3, back=BACK, width=1200)
def shapes37(): shapes_([(n, m) for n, m, _ in JAIL] + [('Warden Wicket', 'wardenwicket'), ('Tumbler', 'tumbler')], 'silhouetten')
def places37(): sheet_of([fight29('outerdoors', of('ballchain'), him=tau(), her=riva()), fight29('outerdoors', of('wardenwicket'), him=tau(), her=riva()), fight29('innercell', of('masterkey'), him=tau(), her=riva()), fight29('innercell', ball_of(4), him=tau(), her=riva())], 'orte')

def rule37():
    """Two cells above the ring: empty, one filled, both filled."""
    import skillicons_jail as K, story_jail as S; Q = []
    for full in (0, 1, 2):
        s = fight29('outerdoors', of('doorknob', *(('idle', 0), ('hurt', 0), ('blushes', 1))[full]), him=tau(), her=riva()); s.a = s.a.astype(np.float32)
        for j, n in enumerate(('outerdoors_knocker', 'outerdoors_chain')):
            x = 280 + 84 * j; S.pic(s, of('jailcell'), x, 100, 2)
            if j < full: S.pic(s, (cut_icon(K.OWN[n, 0]), 13, 13), x, 62, 2); S.pic(s, of('jailcell', 'bars'), x, 100, 2)
        Q.append(s)
    sheet_of(Q, 'regel')
def cut_icon(f):
    import skills; return np.asarray(skills.paint({('x', 0): f}, 'x', 0).convert('RGBA').resize((26, 26), Image.BOX))
def icons37(): SKILLS.clear(); sets('37', ('outerdoors', 'innercell'), 'skills', [('outerdoors_knocker', 'Door Knocker'), ('outerdoors_lunch', 'Picnic Cake'), ('outerdoors_bars', 'Behind Bars'), ('outerdoors_chain', 'Iron Ball'), ('innercell_hairpin', 'Hairpin'), ('innercell_oil', 'Lock Oil'), ('innercell_tea', 'Tea in Jail'), ('innercell_bolt', 'Double Bolt'), ('innercell_breakout', 'Breakout')])
def small37():
    import story_jail as S; small([('outerdoors', 'The Outer Doors'), ('innercell', 'The Innermost Cell')], [('aventurine', 'Aventurine'), ('astrophyllite', 'Astrophyllite')], [(S.prop(S.SJ.picnic)[0], 'since lunch', 1), (S.prop(S.SJ.lockpile, 2)[0], 'not good enough', 1)], 'kleines')


# ---------------------------------------------------------------- the harbour without a pier

HARBOUR = (('Buoy', 'buoy', 'Buoy'), ('Fish Crate', 'fishcrate', 'Ripest Crate'))
def foes38(): rows(HARBOUR, 'gegner', 2700)
def bill38():
    boss('Captain Bill', 'captainbill', [('swallows Tau', 'tau_in', 0), ('swallows Riva', 'riva_in', 0), ('sneezes', 'sneeze', 2)], 3300); line_up(f'{OUT}/captain-bill-schnabel.png', [[('full', of('captainbill')), ('empty', of('captainbill', 'empty')), ('open', of('captainbill', 'opens', 1)), ('about to sneeze', of('captainbill', 'sneeze', 1)), ('empty and glad', of('captainbill', 'empty_glad')), ('holds still', of('captainbill', 'write'))]], k=2, back=BACK, width=3000)
def shapes38(): shapes_([(n, m) for n, m, _ in HARBOUR] + [('Captain Bill', 'captainbill')], 'silhouetten')
def places38(): sheet_of([fight29('pier', of('fishcrate'), him=tau(), her=riva()), fight29('pier', of('captainbill'), him=tau(), her=riva()), fight29('pier', of('buoy'), far='pier_back_far', him=tau(), her=riva()), fight29('pier', of('captainbill', 'empty_glad'), far='pier_night_far', him=tau(), her=riva())], 'orte')
def icons38(): SKILLS.clear(); sets('38', ('pier',), 'skills', [('pier_oar', 'Harbour Pole'), ('pier_oar', 'Shove', 1), ('pier_herring', 'Cold Herring'), ('pier_chowder', 'Fish Soup'), ('pier_tuba', 'Tuba'), ('pier_plank', 'Whole Pier'), ('pier_ferry', 'Noon Ferry')])
def small38():
    import story_beak as S; small([('pier', 'The Missing Pier')], [('hemimorphite', 'Hemimorphite')], [(S.tuba_()[0], 'a little damp', 1), (S.prop(S.SB.gap_sign)[0], 'mind the gap', 1), (S.kiosk_()[0], 'the kiosk', 1)], 'kleines')


# ---------------------------------------------------------------- the plan, as he tells it

def told_of(n, a='idle', i=0):
    import act_told; _, F, d, ox, oy, h = next(q for q in act_told.FIGURES() if q[0] == n); return d(F[a][i])[0], ox, h - oy
def told_two(): import hero, partner; return (hero.draw_told(hero.frames()['idle'][0])[0], hero.OX, hero.H - hero.OY), (partner.draw_told(partner.frames()['idle'][0])[0], partner.OX, partner.H - partner.OY)
def foes39():
    T, V = told_two(); line_up(f'{OUT}/buntstift.png', [[('Tau', T), ('Riva', V), ('Night Porter', told_of('told_porter')), ('Velvet Rope', told_of('told_rope')), ('Applause', told_of('told_applause'))], [('Tiny Uncle Carat', told_of('told_carat'))] + [(t, told_of('told_carat', a, i)) for t, a, i in (('strike', 'slash', 1), ('big, start', 'raise', 3), ('big', 'final', 1), ('hit', 'hurt', 0), ('trips', 'trips', 1), ('lies there', 'trips', 3))]], k=2, back='f4ecd8', width=2500)
def places39(): T, V = told_two(); sheet_of([fight29('toldplan', told_of('told_porter'), far='toldplan_asleep_far', him=T, her=V), fight29('toldplan', told_of('told_rope'), far='toldplan_nobells_far', him=T, her=V), fight29('toldplan', told_of('told_applause'), far='toldplan_nochair_far', him=T, her=V), fight29('toldplan', told_of('told_carat'), far='toldplan_nochair_far', him=T, her=V)], 'orte')


# ---------------------------------------------------------------- the cabinet

def coats40(): import hero, partner; return (hero.draw_cloak(hero.frames()['idle'][0])[0], hero.OX, hero.H - hero.OY), (partner.draw_cloak(partner.frames()['idle'][0])[0], partner.OX, partner.H - partner.OY)
def tare40(an='idle', i=0): import mrtare as m; return m.draw(m.frames()[an][i] | dict(big=.70))[0], m.OX, m.H - m.OY
def scale40(an='idle', i=0): import bigscale as b; return b.draw(b.frames()[an][i] | dict(big=.72))[0], b.OX, b.H - b.OY
def foes40(): line_up(f'{OUT}/gegner.png', [[(t if a == 'idle' else a, of(m, a, i)) for a, i in (('idle', 0), ('slash', 1), ('final', 1), ('hurt', 0), ('ovation', 1), ('down', -1))] for t, m in (('Night Porter', 'nightporter'), ('Display Light', 'displaylight'), ('Favourite Toy', 'favouritetoy'), ('Glass Pane', 'glasspane'))], k=2)
def bosses40():
    boss('The Cloakroom Attendant', 'cloakroom', [('takes a skill', 'takes', 1), ('holds the number', 'holds', 1)]); boss('Grandfather Clause', 'grandfatherclause', [('points at a rule', 'points', 1), ('lets them pass', 'aside', 2)]); boss('The Cabinet Door', 'cabinetdoor', [('stands', 'stands', 0), ('opens', 'opens', 2)])
    line_up(f'{OUT}/boss-weighed.png', [[('Mr. Tare', tare40()), ('strike', tare40('slash', 1)), ('big', tare40('final', 1)), ('hat off', tare40('bare', 1))], [('the ship is heavier', scale40('ship', 2)), ('the Baron is heavier', scale40('baron', 2)), ('exactly the same', scale40('level'))]], k=2)
def rule40(): line_up(f'{OUT}/klingeln-und-schilder.png', [[(t, of('callbell', a, i)) for t, a, i in (('quiet', 'idle', 0), ('rings', 'rings', 1), ('stopped', 'stopped', 0), ('on an empty place', 'tag', 0))], [(t, of('callbell', a, 0)) for t, a in (('rule 1', 'rule1'), ('rule 2', 'rule2'), ('rule 3', 'rule3'), ('exception used', 'rule1_gold'))]], k=3)
def clothes40():
    import story_cabinet as S; T, V = coats40(); line_up(f'{OUT}/dunkle-maentel.png', [[('Tau', T), ('Riva', V), ('Baron Magpie', S.baron_c('idle')), ('Tumbler', S.tum()), ('in her armchair', S.old('sits', 0)), ('she speaks', S.old('sits_talk', 0)), ('standing', S.old('home', 0))]], k=2)
def places40():
    T, V = coats40(); q = dict(him=T, her=V); sheet_of([fight29('coatcheck', of('nightporter'), **q), fight29('favourites', of('displaylight'), **q), fight29('topshelf', of('glasspane'), **q), fight29('weighed', tare40(), extra=lambda s: s.sprite(*scale40("ship", 1), 344, 286, 2), **q)], 'orte')
def small40():
    import story_cabinet as S; small([('coatcheck', 'The Coat Check'), ('favourites', 'The Hall of Favourites'), ('topshelf', 'The Top Shelf')], [('sugilite', 'Sugilite'), ('morganite', 'Morganite'), ('danburite', 'Danburite')], [(S.prop(S.SC.showcase, 1)[0], 'somebody liked it', 1), (S.prop(S.SC.cases, 1)[0], 'not picked up yet', 1)], 'kleines')
def icons40(): SKILLS.clear(); sets('40', ('coatcheck', 'favourites', 'topshelf'), 'skills', [('coatcheck_hook', 'Coat Hook'), ('coatcheck_lining', 'Warm Lining'), ('coatcheck_number', 'Number Nine'), ('coatcheck_avalanche', 'Coat Mountain'), ('favourites_spot', 'Limelight'), ('favourites_bear', 'One-Eared Bear'), ('favourites_ribbon', 'Velvet Ribbon'), ('favourites_train', 'Toy Train'), ('topshelf_cutter', 'Glass Cutter'), ('topshelf_ladder', 'Last Ladder'), ('topshelf_flask', 'Thursday Soup'), ('topshelf_collapse', 'Falling Shelf')])


# ---------------------------------------------------------------- the auction

def at41(m, F, an='idle', i=0): return m.draw(F[an][i])[0], m.OX, m.H - m.OY
def carat41(an='idle', i=0): import unclecarat as u; return at41(u, u.real(), an, i)
def lady41(an='idle', i=0): import grandma as g; return at41(g, g.boss(), an, i)
def both41(): import hero, partner; return dict(him=(hero.draw_bigbow(hero.frames()['idle'][0])[0], hero.OX, hero.H - hero.OY), her=(partner.draw_sash(partner.frames()['idle'][0])[0], partner.OX, partner.H - partner.OY))
def foes41(): line_up(f'{OUT}/gegner.png', [[(t if a == 'idle' else a, of(m, a, i)) for a, i in (('idle', 0), ('slash', 1), ('raise', 3), ('final', 1), ('hurt', 0), ('ovation', 1), ('down', -1))] for t, m in (('Late Fee', 'latefee'), ('Abacus', 'abacus'))], k=2)
def bosses41():
    line_up(f'{OUT}/boss-real-carat.png', [[(t, carat41(a, i)) for t, a, i in (('The Real Uncle Carat', 'idle', 0), ('strike', 'slash', 1), ('big', 'final', 1), ('dull', 'dull', 0))], [(t, carat41(a, i)) for t, a, i in (('trips 1', 'trips', 0), ('trips 2', 'trips', 1), ('trips 3', 'trips', 2), ('proud', 'proud', 0), ('beaten', 'down', -1))]], k=2)
    line_up(f'{OUT}/boss-exact-change.png', [[(t, of('exactchange', a, i)) for t, a, i in (('The Exact Change', 'idle', 0), ('left speaks', 'left', 0), ('right speaks', 'right', 0), ('left strikes', 'slash', 1))], [(t, of('exactchange', a, i)) for t, a, i in (('right strikes', 'slash_right', 0), ('left knocked', 'knocked_left', 0), ('right knocked', 'knocked_right', 0), ('both knocked', 'knocked', 0))], [(t, of('exactchange', a, i)) for t, a, i in (('big, start', 'raise', 3), ('big', 'final', 1), ('hit', 'hurt', 0), ('beaten', 'down', -1))]], k=2)
    line_up(f'{OUT}/boss-grandmother.png', [[(t, lady41(a, i)) for t, a, i in (('Grandmother Magpie', 'idle', 0), ('strike', 'slash', 1), ('big, start', 'raise', 3), ('big', 'final', 1), ('takes 1', 'takes', 0), ('takes 2', 'takes', 1))], [(t, lady41(a, i)) for t, a, i in (('writes', 'writes', 0), ('only a pencil', 'idle_bare', 0), ('strike', 'slash_bare', 1), ('sits down', 'sits', 0), ('counts', 'counts', 0))]], k=2)
def penny41(): line_up(f'{OUT}/penny.png', [[(t, of('penny', a, i)) for t, a, i in (('Penny, cold', 'idle', 0), ('speaks', 'talk', 0), ('paints', 'paints', 0), ('her bill', 'bill', 0))], [(t, of('penny', a, i)) for t, a, i in (('with a button', 'warm', 0), ('looks at it', 'looks', 0), ('eats', 'eats', 0), ('waves', 'waves', 1))], [(t, of('gift', 'idle', i)) for i, t in enumerate(('gift', 'gift 2', 'gift 3'))]], k=4)
def places41(): q = both41(); sheet_of([fight29('longreceipt', of('latefee'), **q), fight29('longreceipt', carat41(), far='longreceipt_torn_far', **q), fight29('counting', of('abacus'), **q), fight29('counting', of('exactchange'), far='counting_ship_far', **q)], 'orte'); sheet_of([fight29('notforsale', lady41(), **q), fight29('notforsale', lady41('idle_bare'), far='notforsale_slid_far', **q)], 'ort-finale')
def small41():
    import story_sale as S; k = S.keepsake; small([('longreceipt', 'The Long Receipt'), ('counting', 'The Counting House')], [('ulexite', 'Ulexite'), ('rutile_quartz', 'Rutile Quartz')], [(S.made(56, h, f, 0, 10)[0], t, 1) for t, f, h in (('kept: mitten', k.mitten, 58), ('kept: spoon', k.spoon, 70), ('kept: bell', k.bell, 44))], 'kleines')
def icons41(): SKILLS.clear(); sets('41', ('longreceipt', 'counting'), 'skills', [('longreceipt_wrap', 'Paper Wrap'), ('longreceipt_sticker', 'Half Price'), ('longreceipt_milk', 'Midnight Milk'), ('longreceipt_unrolled', 'Unrolled Bill'), ('counting_beads', 'Loose Beads'), ('counting_thread', 'Golden Stitch'), ('counting_button', 'Wooden Button'), ('counting_plate', 'Fifteen Plates'), ('counting_gavel', 'Sold')])


# ---------------------------------------------------------------- behind the stove

def both42(rider='ember'): import hero, partner; return dict(him=(hero.draw_hood(hero.frames()['idle'][0])[0], hero.OX, hero.H - hero.OY), her=(partner.draw_thimble(partner.frames()['idle'][0], rider=rider)[0], partner.OX, partner.H - partner.OY))
def look42():
    import hero, partner, riders; HF, PF = hero.frames(), partner.frames(); T = lambda a, i: (hero.draw_hood(HF[a][i])[0], hero.OX, hero.H - hero.OY); V = lambda a, i, r=None: (partner.draw_thimble(PF[a][i], rider=r)[0], partner.OX, partner.H - partner.OY)
    line_up(f'{OUT}/neuer-look.png', [[(t, T(a, i)) for t, a, i in (('Tau', 'idle', 0), ('strike', 'slash', 1), ('big', 'final', 2), ('calm', 'rest', 1))], [(t, V(a, i, r)) for t, a, i, r in (('Riva, Ember', 'idle', 0, 'ember'), ('Dot', 'rest', 1, 'dot'), ('Bobbin', 'idle', 0, 'bobbin'), ('Old Tack', 'rest', 1, 'old_tack'), ('Hush-Hush', 'idle', 0, 'hush'))]], k=3); line_up(f'{OUT}/mitfahrer.png', [[(t, at41(riders, riders.frames(), w, 0)) for t, w in zip(('Ember', 'Dot', 'Bobbin', 'Old Tack', 'Hush-Hush'), riders.NAMES)]], k=5)
def smalls42():
    import smalls as S; L = [(t, w, a) for t, w, a in (('Captain Speck', 'speck', 'idle'), ('she shouts', 'speck', 'calls'), ('Harbour Child', 'child', 'glad'), ('Old Small', 'old', 'idle'), ('Farmer Small', 'farmer', 'holds'), ('Countess Crumb', 'countess', 'holds'))]; line_up(f'{OUT}/die-smalls.png', [[(t, at41(S, S.frames(w), a, 0)) for t, w, a in L], [('', at41(S, S.frames(w), 'hands', 0)) for w in 'abcde'] + [('Hopper, one shoe', of('bighopper', 'idle', 0))]], k=3)
def foes42(): line_up(f'{OUT}/gegner.png', [[(t if a == 'idle' else a, of(m, a, i)) for a, i in (('idle', 0), ('slash', 1), ('raise', 3), ('final', 1), ('hurt', 0), ('ovation', 1), ('down', -1))] for t, m in (('Pepper Guard', 'pepperguard'), ('Harbour Pin', 'harbourpin'), ('Lamp Reader', 'lampreader'))], k=2)
def bosses42():
    boss('The Dockmaster', 'dockmaster', [('opens', 'clamp', 0), ('holds a skill', 'holds', 0), ('lets go', 'lets_go', 1)]); boss('Lord Matchbox', 'lordmatchbox', [('a match burns', 'lit', 1), ('three left', 'idle_3', 0), ('no light', 'no_light', 0)])
    line_up(f'{OUT}/boss-the-wheel.png', [[(t, of('kickwheel', a, i)) for t, a, i in (('The Wheel', 'idle', 0), ('rolls', 'roll', 3), ('jolts', 'hurt', 0))], [(t, of('kickwheel', a, 0)) for t, a in (('one rope', 'held_1'), ('two', 'held_2'), ('four', 'held_4'))]], k=2)
def places42(): q = both42(); sheet_of([fight29('sootport', of('pepperguard'), **q), fight29('sootport', of('dockmaster'), **q), fight29('match', of('lampreader'), **q), fight29('match', of('lordmatchbox', 'lit', 0), far='match_3_far', **q)], 'orte'); sheet_of([fight29('kick', of('kickwheel'), **q), fight29('kick', of('kickwheel', 'held_4', 0), far='kick_foot_far', **q)], 'ort-finale')
def small42(): small([('sootport', 'Soot Harbour'), ('match', 'Match Street')], [('dumortierite', 'Dumortierite'), ('vesuvianite', 'Vesuvianite')], [], 'kleines')
def icons42(): SKILLS.clear(); sets('42', ('sootport', 'match'), 'skills', [('sootport_oar', 'Spoon Oar'), ('sootport_knot', 'Pier Knot'), ('sootport_soup', 'Thimble Soup'), ('sootport_pepper', 'Pepper Cloud'), ('sootport_leaf', 'Leaf Sail'), ('match_strike', 'Quick Match'), ('match_cup', 'Hot Tea Egg'), ('match_box', 'Whole Matchbox'), ('match_lit', 'Lit Window'), ('match_ember', 'Pocket Spark')])
def map42(name='stove', steps=(1, 2, 3, 4, 5, 'lit'), balls=('stove', 'stove_1', 'stove_5', 'stove_lit'), act='act_spoon'):
    import importlib; M = importlib.import_module(f'map_{name}'); A = importlib.import_module(act).PLANETS(); L = [Image.fromarray(np.uint8(np.clip(M.paint(True, max(M.UNTIL), True) if i == 'lit' else M.paint(True, i), 0, 1) * 255)).convert('RGB') for i in steps]; w, h = L[0].size; s = Image.new('RGB', (w * 4, h * 2 * ((len(L) + 1) // 2))); [s.paste(q.resize((w * 2, h * 2), 0), (i % 2 * w * 2, i // 2 * h * 2)) for i, q in enumerate(L)]; s.save(f'{OUT}/karte.png')
    P = [Image.fromarray(np.asarray(f[0] if isinstance(f, tuple) else f).astype(np.uint8)).convert('RGBA') for f in (A[b]() for b in balls)]; s = Image.new('RGBA', (sum(p.width * 3 + 24 for p in P), max(p.height for p in P) * 3 + 24), '#14142c'); x = 12
    for p in P: q = p.resize((p.width * 3, p.height * 3), 0); s.paste(q, (x, 12), q); x += q.width + 24
    s.convert('RGB').save(f'{OUT}/planet.png')


def rows42(L, poses=(('idle', 0), ('slash', 1), ('raise', 3), ('final', 1), ('hurt', 0), ('ovation', 1), ('down', -1))): line_up(f'{OUT}/gegner.png', [[(t if a == 'idle' else a, of(m, a, i)) for a, i in poses] for t, m in L], k=2)
def foes43(): rows42((('Soap Bubble', 'soapbubble'), ('Fork Pirate', 'forkpirate'), ('Bottle Brush', 'bottlebrush')))
def bosses43():
    boss('The Sponge', 'spongeboss', [('wrings', 'wrings', 2), ('swallows', 'swallows', 1), ('light', 'light', 0)]); line_up(f'{OUT}/schwamm-fuenf-dicken.png', [[(str(n), of('spongeboss', f'fat_{n}', 0)) for n in range(5)]], k=2)
    boss('The Plug', 'plugboss', [('rises', 'rises', 2), ('stands', 'stands', 0), ('stands, strike', 'stands_slash', 0)]); line_up(f'{OUT}/hopper-auf-der-seife.png', [[('', of('bighopper', 'surfs', i)) for i in range(4)]], k=4)
def places43(): q = both42(); sheet_of([fight29('plates', of('forkpirate'), **q), fight29('plates', of('spongeboss', 'fat_2', 0), far='plates_down_far', **q), fight29('whirl', of('bottlebrush'), **q), fight29('whirl', of('plugboss', 'stands', 0), far='whirl_low_far', **q)], 'orte')
def small43(): small([('plates', 'The Plate Islands'), ('whirl', 'The Whirl')], [('chrysocolla', 'Chrysocolla'), ('andalusite', 'Andalusite')], [], 'kleines')
def icons43(): SKILLS.clear(); sets('43', ('plates', 'whirl'), 'skills', [('plates_grease', 'Gravy Spill'), ('plates_bath', 'Warm Suds'), ('plates_wave', 'Dish Wave'), ('plates_foam', 'Foam Collar'), ('plates_saucer', 'Flying Saucer'), ('whirl_hose', 'Scrub'), ('whirl_rust', 'Rusty Spot'), ('whirl_breath', 'Deep Breath'), ('whirl_scrub', 'Spin Cycle'), ('whirl_spin', 'Life Ring')])

def foes44(): rows42((('Raisin', 'raisin'), ('Crust', 'crustfoe')))
def bosses44(): boss('King Ant', 'kingantbig', [('throws', 'throws', 1), ('on his head', 'drops', 0), ('talks', 'talk', 0)]); line_up(f'{OUT}/king-ant-hebt.png', [[(t, of('kingantbig', a, i)) for t, a, i in (('lifts', 'lifts_crumb', 1), ('a crumb', 'holds_crumb', 0), ('a sugar cube', 'holds_cube', 0), ('Riva', 'holds_riva', 0))]], k=2); line_up(f'{OUT}/hopper-mit-ohr.png', [[('', of('bighopper', 'ear', i)) for i in range(2)]], k=4)
def places44(): q = both42(); sheet_of([fight29('crumbs', of('raisin'), **q), fight29('crumbs', of('kingantbig', 'holds_cube', 0), far='crumbs_snow_far', **q)], 'orte')
def small44(): small([('crumbs', 'Table Below')], [('magnesite', 'Magnesite')], [], 'kleines')
def icons44(): SKILLS.clear(); sets('44', ('crumbs',), 'skills', [('crumbs_jam', 'Sticky Jam'), ('crumbs_roll', 'Fresh Roll'), ('crumbs_loaf', 'Whole Loaf'), ('crumbs_spread', 'Butter Slide'), ('crumbs_sugar', 'Sugar Rush')])


def foes45(): rows42((('Needle Guard', 'needleguard'), ('Hook and Eye', 'hookandeye'), ('Ribbon', 'ribbonfoe'))); line_up(f'{OUT}/verbeugen.png', [[(t, of(m, a, i)) for t, m, a, i in (('salutes', 'needleguard', 'salutes', 0), ('dance', 'hookandeye', 'dances', 0), ('dance', 'hookandeye', 'dances', 2), ('bows', 'ribbonfoe', 'bows', 0))]], k=2)
def bosses45():
    boss('Duke Bodkin', 'dukebodkin', [('gives one', 'gives', 0), ('talks', 'talk', 0), ('two left', 'two_idle', 0)]); line_up(f'{OUT}/duke-schaerpen.png', [[(t, of('dukebodkin', a, 0)) for t, a in (('three', 'idle'), ('two', 'two_idle'), ('one', 'one_idle'), ('none', 'none_idle'))]], k=2); boss('Madam Pinking', 'madampinking', [('cuts', 'cuts', 1), ('misses', 'misses', 0), ('talks', 'talk', 0)])
    import titlesash as T; line_up(f'{OUT}/titel-schaerpen.png', [[(t, (T.draw(dict(title=t))[0], T.OX, T.H)) for t in ('unmoved', 'served', 'punctual', 'wellfed')]], k=4)
def places45(): q = both42(); sheet_of([fight29('pins', of('needleguard'), **q), fight29('pins', of('dukebodkin'), far='pins_dark_far', **q), fight29('ribbons', of('ribbonfoe'), **q), fight29('ribbons', of('madampinking'), **q)], 'orte')
def small45(): small([('pins', 'The Pincushion Gate'), ('ribbons', 'The Ribbon Room')], [('epidote', 'Epidote'), ('pietersite', 'Pietersite')], [], 'kleines')
def icons45(): SKILLS.clear(); sets('45', ('pins', 'ribbons'), 'skills', [('pins_button', 'Loose Button'), ('pins_tea', 'Tea at Four'), ('pins_cushion', 'Pincushion'), ('pins_thimble', 'Thimble Vest'), ('pins_curtain', 'Deep Bow'), ('ribbons_ruler', 'Yardstick'), ('ribbons_loop', 'Tied Bow'), ('ribbons_lace', 'Lace Hanky'), ('ribbons_shears', 'Pinking Shears'), ('ribbons_bow', 'Velvet Cloak')])


def foes46(): rows42((('Dust Bunny', 'dustbunny'), ('Loose Thread', 'loosethread'))); line_up(f'{OUT}/staubhase-rennt.png', [[('', of('dustbunny', 'runs', i)) for i in range(4)]], k=2)
def bosses46(): boss('Old Fluff', 'oldfluff', [('talks', 'talk', 0), ('his children', 'hugs', 0), ('rolls aside', 'rolls', 2)]); line_up(f'{OUT}/old-fluff-vier-groessen.png', [[(str(n), of('oldfluff', f's{n}_idle' if n != 2 else 'idle', 0)) for n in (1, 2, 3, 4)]], k=2); line_up(f'{OUT}/hopper-im-knopfloch.png', [[('', of('bighopper', 'peeps', i)) for i in range(3)]], k=4)
def places46(): q = both42(); sheet_of([fight29('rug', of('dustbunny'), **q), fight29('rug', of('loosethread'), **q), fight29('rug', of('oldfluff'), **q), fight29('rug', of('oldfluff', 's4_idle', 0), far='rug_edge_far', **q)], 'orte')
def small46(): small([('rug', 'The Rug')], [('seraphinite', 'Seraphinite')], [], 'kleines')
def icons46(): SKILLS.clear(); sets('46', ('rug',), 'skills', [('rug_lasso', 'Wool Lasso'), ('rug_nap', 'Fluffy Nap'), ('rug_gallop', 'Hopper Ride'), ('rug_sock', 'Odd Sock'), ('rug_static', 'Woolly Shock')])


def foes47(): rows42((('Battery', 'battery'), ('Dried Pen', 'driedpen'), ('Old Manual', 'oldmanual')))
def bosses47():
    boss('The Knot of Bands', 'knotofbands', [('thin', 'stretches', 1), ('open', 'opens', 0), ('lets go', 'lets_go', 0)]); boss('Spare Key', 'sparekey', [('turns', 'turns', 1), ('her bit', 'her_idle', 0), ('no bit left', 'bare_idle', 0)]); boss('Sugar Coach', 'sugarcoach', [('the lid jumps', 'gap_idle', 0), ('stands', 'stands', 1), ('talks', 'talk', 0)])
    line_up(f'{OUT}/bueroklammern.png', [[(t, of('coachclip', a, i)) for t, a, i in (('pulls', 'runs', 0), ('knocked off', 'off', 0), ('free', 'free', 2))]], k=3); line_up(f'{OUT}/kurbel.png', [[(t, of('brasscrank', a, i)) for t, a, i in (('the crank', 'idle', 0), ('one end', 'one_end', 1), ('both', 'both', 0))]], k=2)
    import ringband as T; line_up(f'{OUT}/band-am-ring.png', [[(t, (T.draw(T.frames()[t][i])[0], T.OX, T.H - T.OY)) for t, i in (('calm', 0), ('tight', 1), ('trembles', 0), ('snaps', 0))]], k=4)
def places47(): q = both42(); sheet_of([fight29('bands', of('battery'), **q), fight29('bands', of('knotofbands'), **q), fight29('keys', of('oldmanual'), **q), fight29('keys', of('sparekey'), far='keys_crank_far', **q)], 'orte'); sheet_of([fight29('coach', of('sugarcoach'), **q), fight29('coach', of('sugarcoach', 'stands', 0), far='coach_shut_far', **q)], 'ort-finale')
def small47(): small([('bands', 'Rubber Bands'), ('keys', 'Lost Keys')], [('scapolite', 'Scapolite'), ('staurolite', 'Staurolite')], [], 'kleines')
def icons47(): SKILLS.clear(); sets('47', ('bands', 'keys'), 'skills', [('bands_tangle', 'Rubber Tangle'), ('bands_plaster', 'Elastic Wrap'), ('bands_charge', 'Full Battery'), ('bands_ink', 'Final Ink'), ('bands_belt', 'Stretchy Belt'), ('keys_bunch', 'Jingle'), ('keys_scratch', 'Scratched Lock'), ('keys_oil', 'Spare Part'), ('keys_manual', 'Heavy Manual'), ('keys_ring', 'Key Coat')])
def map47(): map42('oldsun', (1, 2, 3, 'lit'), ('oldsun', 'oldsun_1', 'oldsun_3', 'oldsun_lit'), 'act_crank')
def foes48(): rows42((('Splinter', 'splinter'),))
def bosses48():
    boss('The Broom', 'thebroom', [('one bristle bent', 'b1_idle', 0), ('two bent', 'b2_idle', 0), ('rests', 'rests', 0), ('falls', 'falls', 3)])
    line_up(f'{OUT}/schatten.png', [[(t, of('broomshadow', t, 0)) for t in ('far', 'near', 'here')]], k=2); line_up(f'{OUT}/hopper-am-besen.png', [[('holds on', of('bighopper', 'rides', 0)), ('faster', of('bighopper', 'rides', 2))]], k=2)
def places48(): q = both42(); sheet_of([fight29('floor', of('splinter'), **q), fight29('floor', of('thebroom', 'raise', 1), far='floor_fenna_far', **q), fight29('floor', of('thebroom', 'rests', 0), far='floor_kneel_far', **q)], 'orte')
def small48(): small([('floor', 'The Long Floor')], [('goshenite', 'Goshenite')], [], 'kleines')
def icons48(): SKILLS.clear(); sets('48', ('floor',), 'skills', [('floor_nail', 'Bent Nail'), ('floor_dust', 'Dust Bath'), ('floor_plank', 'Loose Plank'), ('floor_gust', 'Broom Gust'), ('floor_board', 'Deep Gap')])
def foes49(): rows42((('Match Guard', 'matchguard'), ('Soot Mite', 'sootmite')))
def bosses49():
    boss('Captain Flint', 'captainflint', [('talks', 'talk', 0), ('no helmet', 'bare_idle', 0), ('strikes', 'bare_slash', 1), ('the ladder', 'ladder', 0)]); boss('The Soot King', 'sootking', [('daylight', 'day_idle', 0), ('peeks', 'peeks', 2), ('sorry', 'sorry', 0), ('smiles', 'smiles', 0)]); boss('Countess Crumb', 'crumbboss', [('blows it out', 'blows', 1), ('dark', 'dark_idle', 0), ('small', 'tiny_idle', 0), ('do not look', 'tiny_shy', 0)])
def lamps49():
    import lampbits as L
    q = {n: (f, F, ox, h - oy) for n, f, F, w, h, ox, oy in L.ALL}; one = lambda n, a, i=0: (q[n][0](q[n][1][a][i])[0], q[n][2], q[n][3] or 84)
    line_up(f'{OUT}/lampe.png', [[('heroes', one('swing_lamp', 'heroes')), ('middle', one('swing_lamp', 'idle', 2)), ('foe', one('swing_lamp', 'foe')), ('light', one('lamp_cone', 'idle'))], [('on', one('ring_lamp', 'idle')), ('out', one('ring_lamp', 'out')), ('awake', one('glow_eyes', 'idle')), ('soon', one('glow_eyes', 'glows')), ('now', one('glow_eyes', 'bright'))]], k=2); line_up(f'{OUT}/zweite-tuer.png', [[(a, one('second_door', a)) for a in ('shut', 'cake', 'dance', 'lamps', 'hopper')]], k=4)
def places49():
    q = both42(); F = fight29; sheet_of([F('ovendoor', of('matchguard'), **q), F('ovendoor', of('captainflint'), **q), F('flue', of('sootmite'), **q), F('flue', of('sootking'), **q)], 'orte'); sheet_of([F('flue', of('sootking', 'day_idle', 0), far='flue_day_far', **q), F('hob', of('crumbboss'), **q), F('hob', of('crumbboss', 'dark_idle', 0), far='hob_lights_far', **q)], 'orte-licht'); sheet_of([F('hob', of('crumbboss', 'tiny_idle', 0), far='hob_red_far', **q), F('hob', of('crumbboss', 'tiny_idle', 0), far='hob_gold_far', **q)], 'ort-finale')
def small49(): small([('ovendoor', 'The Oven Door'), ('flue', 'The Chimney')], [('sphene', 'Sphene'), ('schorl', 'Schorl')], [], 'kleines')
def icons49(): SKILLS.clear(); sets('49', ('ovendoor', 'flue'), 'skills', [('ovendoor_sparks', 'Flint Sparks'), ('ovendoor_pie', 'Oven Pie'), ('ovendoor_berries', 'Berry String'), ('ovendoor_mitten', 'Hot Handle'), ('ovendoor_ladder', 'Long Ladder'), ('flue_brush', 'Chimney Brush'), ('flue_cough', 'Black Cloud'), ('flue_warmth', 'Warm Pipe'), ('flue_echo', 'Echo'), ('flue_handprint', 'Sooty Coat')])

def both50(pose='idle', i=0): import hero, partner; H, P = hero.frames(), partner.frames(); return dict(him=(hero.draw_thursday(H[pose][i])[0], hero.OX, hero.H - hero.OY), her=(partner.draw_thursday(P[pose][i])[0], partner.OX, partner.H - partner.OY))
def look50(): L = (('idle', 0), ('slash', 1), ('final', 2), ('rest', 1), ('down', -1)); line_up(f'{OUT}/neuer-look.png', [[('Tau' if a == 'idle' else a, both50(a, i)['him']) for a, i in L], [('Riva' if a == 'idle' else a, both50(a, i)['her']) for a, i in L]], k=3)
def foes50(): line_up(f'{OUT}/gegner.png', [[(t if a == 'idle' else a, of(m, a, i)) for a, i in (('idle', 0), ('slash', 1), ('raise', 3), ('final', 1), ('hurt', 0), ('ovation', 1), ('down', -1))] for t, m in (('Egg Timer', 'eggtimer'), ('Loose Spring', 'loosespring'), ('Stagehand', 'stagehand'), ('Second Thought', 'secondthought'))], k=2)
def bosses50():
    boss('The Millstone', 'themillstone', [('rolls', 'rolls', 1), ('the wall', 'wall', 0), ('stops', 'stops', 0)]); boss('The Prompter', 'theprompter', [('card: Tau', 'tau_idle', 0), ('card: Riva', 'riva_idle', 0), ('lost page', 'lost', 1), ('whispers', 'whispers', 0)]); boss('Auntie Once', 'auntieonce', [('forgets', 'forgets', 0), ('half empty', 'half_idle', 0), ('filled up', 'pours', 1), ('greets', 'greets', 1)])
    line_up(f'{OUT}/nearly.png', [[(a, of('nearly', a, 0)) for a in ('idle', 'talk', 'points', 'shrugs', 'locks', 'holds')], [(a, of('nearly', a, i)) for a, i in (('spills', 2), ('sorry', 0), ('glad', 0), ('listens', 0), ('peeps', 0), ('shut', 0))]], k=3)
def bits(module, L, name='regelbilder', k=3):
    import importlib; q = {n: (f, F, ox, h - oy) for n, f, F, w, h, ox, oy in importlib.import_module(module).ALL}; line_up(f'{OUT}/{name}.png', [[(t, (q[n][0](q[n][1][a][i])[0], q[n][2], q[n][3])) for t, n, a, i in r] for r in L], k=k)
def bits50(): bits('boardbits', [[('second 6', 'jump_clock', 'idle', 6), ('jump', 'jump_clock', 'jumps', 1), ('notches 0', 'notches', 'idle', 0), ('3', 'notches', 'idle', 3), ('5', 'notches', 'idle', 5), ('back door', 'back_door', 'idle', 0), ('open', 'back_door', 'open', 0)], [('behind the sun', 'sunseat', 'idle', 0)]])
def places50(): q = both50(); F = fight29; sheet_of([F('millworks', of('eggtimer'), **q), F('millworks', of('themillstone'), **q), F('backmeadow', of('stagehand'), **q)], 'orte'); sheet_of([F('backmeadow', of('theprompter', 'tau_idle', 0), **q), F('goodevening', of('auntieonce'), **q), F('goodevening', of('auntieonce', 'half_idle', 0), **q)], 'orte-2')
def small50(): small([('millworks', 'The Millworks'), ('backmeadow', 'Behind the Meadow')], [('bloodstone', 'Bloodstone'), ('hiddenite', 'Hiddenite')], [], 'kleines')
def icons50(): SKILLS.clear(); sets('50', ('millworks', 'backmeadow'), 'skills', [('millworks_scoop', 'Flour Scoop'), ('millworks_flour', 'Flour Cloud'), ('millworks_bread', 'Thursday Bread'), ('millworks_turn', 'Full Turn'), ('millworks_cog', 'Spare Cog'), ('backmeadow_tree', 'Painted Tree'), ('backmeadow_rope', 'Sun Rope'), ('backmeadow_tea', 'Stage Tea'), ('backmeadow_sun', 'Falling Sun'), ('backmeadow_cue', 'Whispered Cue')])
def map50(): map42('backstage', (1,), ('backstage',), 'act_minute')

def foes51(): rows42((('Punch Card', 'punchcard'), ('Lunch Pail', 'lunchpail')))
def bosses51(): boss('Overtime', 'overtime', [('coal 2', 'c2_idle', 0), ('coal 5', 'c5_idle', 0), ('one more', 'shovels', 0), ('whistles', 'whistles', 1), ('goes home', 'home', 0)]); bits('boardbits', [[('already in it', 'mouldseat', 'idle', 0), ('moves over', 'mouldseat', 'moves', 3)]], 'hopper')
def places51(): q = both50(); F = fight29; sheet_of([F('shifts', of('punchcard'), **q), F('shifts', of('lunchpail'), **q), F('shifts', of('overtime', 'c5_idle', 0), **q)], 'orte')
def small51(): small([('shifts', 'Between Shifts')], [], [], 'kleines')
def icons51(): SKILLS.clear(); sets('51', ('shifts',), 'skills', [('shifts_shovel', 'Coal Shovel'), ('shifts_lunch', 'Full Lunch'), ('shifts_whistle', 'Steam Whistle'), ('shifts_apron', 'Leather Apron'), ('shifts_coffee', 'Night Shift')])
def map51(): map42('backstage', (2,), ('backstage_2',), 'act_scarf')

def foes52(): rows42((('Lifebuoy', 'lifebuoy'), ('Ticket Gull', 'ticketgull'), ('Bucket', 'slosh')))
def bosses52():
    boss('The Tide Table', 'thetidetable', [('two crossed out', 'off2_idle', 0), ('writes anew', 'writes', 1), ('rocks', 'rocks', 0), ('raise', 'raise', 3)]); boss('Loudest Gull', 'loudestgull', [('shouts', 'shouts', 1), ('claps', 'claps', 0)])
    boss('The Bucket Chain', 'bucketchain', [('passed on', 'pass3', 0), ('stands still', 'still', 1), ('empty bucket', 'empty_raise', 3), ('dominoes', 'domino', 2)]); bits('plankbits', [[('high tide', 'tide_sign', 'high', 0), ('low tide', 'tide_sign', 'low', 0), ('crossed out', 'crossed_out', 'idle', 1), ('the dot', 'pass_dot', 'idle', 0), ('full', 'pail', 'full', 0), ('empty', 'pail', 'empty', 0), ('first row', 'hatseat', 'idle', 0)]], 'zeichen')
def places52(): q = both50(); F = fight29; sheet_of([F('fullharbour', of('ticketgull'), **q), F('fullharbour', of('thetidetable'), **q), F('frontseats', of('slosh'), **q), F('frontseats', of('loudestgull'), **q), F('bucketchain', of('bucketchain'), **q)], 'orte')
def small52(): small([('fullharbour', 'The Full Harbour'), ('frontseats', 'The Front Seats')], [], [], 'kleines')
def icons52(): SKILLS.clear(); sets('52', ('fullharbour', 'frontseats'), 'skills', [('fullharbour_plank', 'Wet Plank'), ('fullharbour_spray', 'Sea Spray'), ('fullharbour_wave', 'High Tide'), ('fullharbour_net', 'Fishing Net'), ('fullharbour_raincape', 'Oilskin'), ('frontseats_bread', 'Stale Bread'), ('frontseats_cushion', 'Seat Cushion'), ('frontseats_bucket', 'Full Bucket'), ('frontseats_program', 'Front Row'), ('frontseats_ices', 'Lemon Ice')])
def map52(): map42('backstage', (3,), ('backstage_3',), 'act_plank')

def foes53(): rows42((('Dropped Fork', 'droppedfork'), ('Table Leg', 'tableleg')))
def bosses53(): boss('The Hour Candle', 'hourcandle', [('two hours left', 'b2_idle', 0), ('ten minutes', 'b3_idle', 0), ('bends', 'bends', 2), ('enjoys it', 'enjoys', 0)]); bits('shoebits', [[('fifteenth pair', 'shoeseat', 'idle', 0), ('all evening', 'hours', 'idle', 0), ('nearly gone', 'hours', 'idle', 7)]], 'hopper')
def places53(): q = both50(); F = fight29; sheet_of([F('underneath', of('droppedfork'), **q), F('underneath', of('tableleg'), **q), F('underneath', of('hourcandle'), **q)], 'orte')
def small53(): small([('underneath', 'The Underneath')], [], [], 'kleines')
def icons53(): SKILLS.clear(); sets('53', ('underneath',), 'skills', [('underneath_crumbs', 'Table Crumbs'), ('underneath_shoe', 'Lost Shoe'), ('underneath_feast', 'Whole Feast'), ('underneath_wax', 'Candle Wax'), ('underneath_cloth', 'Table Hem')])
def map53(): map42('backstage', (4,), ('backstage_4',), 'act_shoes')


def foes54(): rows42((('Jam Jar', 'jamjar'),))
def bosses54(): boss('The Fullest Jar', 'fullestjar', [('open', 'open_idle', 0), ('hugs', 'hugs', 0), ('talks', 'talk', 0)]); boss('Nearly', 'nearlyboss', [('shut', 'shut', 0), ('knocked out', 'out', 0), ('throws', 'throws', 1), ('breath', 'breath', 4), ('Cu-', 'cuh', 0), ('cough', 'cough', 0), ('open', 'open', 0), ('reads', 'reads', 0)]); boss('Rush Hour', 'rushhour', [('gets up', 'up', 2), ('me first', 'shouts', 0), ('now', 'now0', 0), ('and now', 'now1', 0), ('also now', 'now2', 0)]); bits('jarbits', [[('unscrews', 'jarseat', 'idle', 0), ('nearly out', 'jarseat', 'idle', 3)], [('one', 'borrowed', 'idle', 1), ('glows', 'borrowed', 'idle', 3), ('no sound', 'hushjar', 'idle', 0), ('thank-you', 'hushjar', 'gone', 0)]], 'kleinteile')
def places54(): q = both50(); F = fight29; sheet_of([F('cuckoohouse', of('jamjar'), **q), F('cuckoohouse', of('fullestjar'), **q), F('notneeded', of('nearlyboss'), **q), F('towerdoor', of('rushhour'), **q)], 'orte')
def small54(): small([('cuckoohouse', 'The Cuckoo House')], [('rhodochrosite', 'Rhodochrosite'), ('tektite', 'Tektite'), ('lazulite', 'Lazulite'), ('phenakite', 'Phenakite'), ('wulfenite', 'Wulfenite')], [], 'kleines')
def icons54(): SKILLS.clear(); sets('54', ('cuckoohouse',), 'skills', [('cuckoohouse_hammer', 'Little Hammer'), ('cuckoohouse_lid', 'Loose Lid'), ('cuckoohouse_jam', 'Birthday Jam'), ('cuckoohouse_shelf', 'Whole Shelf'), ('cuckoohouse_label', 'Kind Label')])
def map54(): map42('littledoor', (1,), ('littledoor',), 'act_jar')


def foes55(): rows42((('Floorboard', 'floorboard'), ('Soup Pot', 'souppot')))
def bosses55(): boss('The Night Light', 'nightlight', [('hush', 'hush', 0), ('nobody moves', 'still', 0), ('talks', 'talk', 0), ('on tiptoe', 'tiptoe', 0)]); bits('knockbits', [[('in a slipper', 'slipperride', 'idle', 0), ('thirteen parts', 'drawing', 'idle', 0)], [('none', 'windows', 'idle', 0), ('two', 'windows', 'idle', 2), ('three', 'windows', 'idle', 3)]], 'kleinteile')
def places55(): q = both50(); F = fight29; sheet_of([F('sleepingship', of('floorboard'), **q), F('sleepingship', of('souppot'), **q), F('sleepingship', of('nightlight'), **q)], 'orte')
def small55(): small([('sleepingship', 'The Sleeping Ship')], [('dioptase', 'Dioptase')], [], 'kleines')
def icons55(): SKILLS.clear(); sets('55', ('sleepingship',), 'skills', [('sleepingship_candle', 'Night Candle'), ('sleepingship_soup', 'Midnight Soup'), ('sleepingship_snore', 'Loud Snore'), ('sleepingship_tiptoe', 'On Tiptoe'), ('sleepingship_quilt', 'Folded Quilt')])
def map55(): map42('littledoor', (2,), ('littledoor_2',), 'act_knock')


def foes56(): rows42((('Bunting', 'bunting'), ('Rolling Pin', 'rollingpin'), ('Bench', 'bench'), ('Cheer', 'cheer')))
def bosses56(): boss('The First Rule', 'firstrule', [('one is dry', 'r1_idle', 0), ('writes', 'w2', 1), ('wiped', 's2', 1), ('all three', 'r3_idle', 0), ('dries', 'dries', 0)]); boss('The Crowd', 'thecrowd', [('on their side', 'here', 0), ('on its own', 'there', 0), ('hoarse', 'hoarse', 0), ('moves over', 'moves', 1)]); bits('cherrybits', [[('eats already', 'cakeseat', 'idle', 0), ('his', 'barhead', 'idle', 0), ('hers', 'barhead', 'hers', 0)], [('not yet', 'fists', 'idle', 0), ('at once', 'fists', 'ready', 0), ('new', 'fresh', 'idle', 0), ('used', 'fresh', 'used', 0), ('wet', 'rowsign', 'idle', 0), ('dry', 'rowsign', 'dry', 0), ('spark', 'spark', 'lit', 0), ('none', 'spark', 'idle', 0)]], 'kleinteile')
def places56(): q = both50(); F = fight29; sheet_of([F('villagebefore', of('bunting'), **q), F('villagebefore', of('firstrule'), **q), F('firstrow', of('bench'), **q), F('firstrow', of('thecrowd'), **q), F('notmet', of('auntieonce'), **q)], 'orte')
def small56(): small([('villagebefore', 'The Village Before'), ('firstrow', 'The First Row')], [('cuprite', 'Cuprite'), ('diopside', 'Diopside')], [], 'kleines')
def icons56(): SKILLS.clear(); sets('56', ('villagebefore', 'firstrow'), 'skills', [('villagebefore_line', 'Chalk Line'), ('villagebefore_ribbon', 'First Ribbon'), ('villagebefore_slice', 'Cherry Slice'), ('villagebefore_pin', 'Rolled Flat'), ('villagebefore_fence', 'Low Fence'), ('firstrow_cheer', 'Early Cheer'), ('firstrow_hats', 'Forty Hats'), ('firstrow_seat', 'Shared Bench'), ('firstrow_water', 'Glass of Water'), ('firstrow_chair', 'Second Chair')])
def map56(): map42('littledoor', (3,), ('littledoor_3',), 'act_cherry')

def foes57(): rows42((('Snooze', 'snooze'), ('Leftover Minute', 'leftoverminute')))
def bosses57(): boss('Eleven Fifty-Nine', 'elevenfiftynine', [('somebody looks', 'held', 0), ('behind me?', 'behind', 0), ('bows', 'bow', 1), ('they touch', 'touch', 2)]); boss('The Pile', 'thepile', [('doors', 'opens', 1), ('all open', 'opens', 3), ('stumbles', 'trips', 0), ('whose turn', 'asks', 0), ('after you', 'after', 0)]); boss('Rush Hour', 'rushhour', [('no rain', 'm1_idle', 0), ('no breakfast', 'm2_idle', 0), ('no landing', 'm3_idle', 0), ('one minute', 'little', 0)]); bits('twelvebits', [[('on the hour hand', 'handseat', 'idle', 0), ('a door', 'weddingdoor', 'idle', 0), ('afterwards', 'weddingdoor', 'after', 0)], [('hot', 'hottea', 'idle', 0), ('drunk', 'hottea', 'after', 0), ('two eyes', 'clockeyes', 'idle', 0), ('salt', 'oldsalt', 'idle', 0)], [('strike', 'turn', 'idle', 0), ('big', 'turn', 'big', 0), ('rest', 'turn', 'rest', 0), ('two alike', 'turn', 'idle_x', 0), ('breakfast', 'moment', 'idle', 0), ('rain', 'moment', 'rain', 0), ('landing', 'moment', 'landing', 0), ('fetched', 'moment', 'rain_gone', 0)], [('landing', 'minutetwice', 'idle', 0), ('breakfast', 'minutetwice', 'breakfast', 0), ('feast', 'minutetwice', 'feast', 0)]])
def places57(): q = both50(); F = fight29; sheet_of([F('lastminute', of('snooze'), **q), F('lastminute', of('elevenfiftynine'), **q), F('timepile', of('leftoverminute'), **q), F('timepile', of('thepile'), **q), F('rushhour', of('rushhour'), **q)], 'orte')
def small57(): small([('lastminute', 'Eleven Fifty-Nine'), ('timepile', 'The Pile')], [('barite', 'Barite'), ('enstatite', 'Enstatite')], [], 'kleines')
def icons57(): SKILLS.clear(); sets('57', ('lastminute', 'timepile'), 'skills', [('lastminute_hands', 'Two Hands'), ('lastminute_five', 'Five Minutes'), ('lastminute_alarm', 'Morning Alarm'), ('lastminute_twelve', 'Twelve Strokes'), ('lastminute_gown', 'Dressing Gown'), ('timepile_umbrella', 'Found Umbrella'), ('timepile_snow', 'Sudden Snow'), ('timepile_luggage', 'Lost Luggage'), ('timepile_egg', 'Egg on Toast'), ('timepile_queue', 'Short Line')])
def map57(): map42('littledoor', (4,), ('littledoor_4',), 'act_twelve')

def both58(pose='idle', i=0): import hero, partner; H, P = hero.frames(), partner.frames(); return dict(him=(hero.draw_course(H[pose][i])[0], hero.OX, hero.H - hero.OY), her=(partner.draw_course(P[pose][i])[0], partner.OX, partner.H - partner.OY))
def look58(): L = (('idle', 0), ('slash', 1), ('final', 2), ('rest', 1), ('down', -1)); line_up(f'{OUT}/neuer-look.png', [[('Tau' if a == 'idle' else a, both58(a, i)['him']) for a, i in L], [('Riva' if a == 'idle' else a, both58(a, i)['her']) for a, i in L]], k=3)
def foes58(): rows42((('Runner-Up Radish', 'radish'), ('Price Sticker', 'pricesticker'), ('Stall Awning', 'stallawning'), ('Glass Bell', 'glassbell'), ('Prize Pea', 'prizepea')))
def bosses58(): boss('Old Onion', 'oldonion', [('five coats', 'c4_idle', 0), ('three', 'c2_idle', 0), ('none', 'c0_idle', 0), ('sheds', 'sheds_2', 1), ('bows', 'bows', 0)]); boss('The Crust', 'thecrust', [('cold', 'cold_idle', 0), ('golden', 'gold_idle', 0), ('poses', 'poses', 0)]); boss('Miss Thyme', 'missthyme', [('reads', 'reads', 0), ('crosses out', 'crosses', 1), ('turns it up', 'turns', 1), ('stands still', 'stops', 0), ('no list', 'n_idle', 0), ('folds it', 'folds', 0)]); bits('coursebits', [[('step 1', 'stove', 'idle', 0), ('2', 'stove', 'n2', 0), ('3', 'stove', 'n3', 0), ('4', 'stove', 'n4', 0), ('boils over', 'stove', 'over', 1), ('her list', 'threelines', 'idle', 0)], [('blow', 'listrow', 'idle', 0), ('big', 'listrow', 'big', 0), ('rest', 'listrow', 'rest', 0), ('done', 'listrow', 'idle_x', 0), ('done', 'listrow', 'big_x', 0), ('done', 'listrow', 'rest_x', 0)], [('under glass', 'bellseat', 'idle', 0), ('a word missing', 'thebest', 'idle', 0), ('afterwards', 'thebest', 'after', 0), ('empty', 'emptycushion', 'idle', 0), ('asleep', 'emptycushion', 'after', 0)]], 'kleinteile')
def dishes58(): D = ('idle', 'radish', 'pea', 'crust', 'noodles', 'toast', 'lemon', 'stew', 'pudding', 'chew', 'cherry', 'salad', 'pickle', 'pocket'); bits('coursebits', [[('nothing' if k == 'idle' else k, 'dish', k, 0) for k in D[:7]], [(k, 'dish', k, 0) for k in D[7:]], [('sweet', 'taste', 'idle', 0)] + [(k, 'taste', k, 0) for k in ('salty', 'bitter', 'hot', 'sour')]], 'gericht-des-tages')
def places58(): q = both58(); F = fight29; sheet_of([F('tasteless', of('radish'), **q), F('tasteless', of('oldonion'), **q), F('larder', of('glassbell'), **q), F('larder', of('thecrust'), **q), F('somebodytoeatit', of('missthyme'), **q)], 'orte')
def small58(): small([('tasteless', 'Old Onion'), ('larder', 'The Crust')], [('thulite', 'Thulite'), ('taaffeite', 'Taaffeite')], [], 'kleines')
def icons58(): SKILLS.clear(); sets('58', ('tasteless', 'larder'), 'skills', [('tasteless_apple', 'Honest Apple 1', 0), ('tasteless_radish', 'Second Prize'), ('tasteless_price', 'Marked Down'), ('tasteless_awning', 'Dry Spot'), ('tasteless_coats', 'Five Coats'), ('larder_cushion', 'Prize Cushion'), ('larder_cover', 'Glass Cover'), ('larder_minute', 'Golden Minute'), ('larder_list', 'One Line Less'), ('larder_jar', 'Rolling Jar')])
def map58(): map42('sevencourses', (0, 1), ('sevencourses', 'sevencourses_1'), 'act_course')

def foes59(): rows42((('Second Spoon', 'secondspoon'), ('Bread Heel', 'breadheel')))
def bosses59(): boss('The Critic', 'thecritic', [('writes', 'writes', 0), ('at the pot', 'sniffs', 0), ('five stars', 'drops', 0), ('one more', 'asks', 0), ('in line', 'b_idle', 0), ('his oldest one', 'reads', 0)]); bits('ladlebits', [[('missing', 'fivestars', 'idle', 0), ('there', 'fivestars', 'full', 0), ('all five', 'fivestars', 'five', 0), ('lost', 'fivestars', 'falls', 0)], [('third in line', 'bigbowl', 'idle', 0), ('third', 'thirdchair', 'idle', 0)]], 'kleinteile')
def places59(): q = both58(); F = fight29; sheet_of([F('queueup', of('breadheel'), **q), F('queueup', of('thecritic'), **q)], 'orte')
def small59(): small([('queueup', 'The Critic')], [('petalite', 'Petalite')], [], 'kleines')
def icons59(): SKILLS.clear(); sets('59', ('queueup',), 'skills', [('queueup_bowl', 'Empty Bowl'), ('queueup_bread', 'Dipped Bread'), ('queueup_pot', 'Bottom of Pot'), ('queueup_place', 'My Place'), ('queueup_review', 'Sharp Pencil')])
def map59(): map42('sevencourses', (2,), ('sevencourses_2',), 'act_ladle')

def foes60(): rows42((('Sunk Buoy', 'sunkbuoy'), ('Grain', 'grain'), ('Dry Cough', 'drycough')))
def bosses60(): boss('Salt Cellar', 'saltcellar', [('counts', 'counts', 0), ('trickles', 'trickles', 1), ('half empty', 'l_idle', 0), ('thank you', 'thanks', 0)]); boss('The Big Lump', 'thebiglump', [('they let go', 'breaks', 1), ('all of them', 'breaks', 3)]); boss('The Catch', 'thecatch', [('on himself', 'idle', 0), ('on you', 'f_idle', 0), ('floats', 'floats', 0), ('it is out', 'd_idle', 0), ('anybody there?', 'looks', 0), ('bows', 'bows', 1), ('his chair', 'tells', 0)]); bits('pinchbits', [[('none', 'saltgrains', 'n0', 0), ('one', 'saltgrains', 'idle', 0), ('three', 'saltgrains', 'n3', 0), ('five carry', 'saltgrains', 'n5', 0), ('on somebody', 'onegrain', 'idle', 0), ('with five', 'onegrain', 'shine', 0)], [('reads', 'floathopper', 'idle', 0), ('bales', 'wetboat', 'idle', 0), ('afterwards', 'wetboat', 'after', 0)], [('counted', 'tally', 'idle', 0), ('enough', 'tally', 'after', 0), ('one pinch', 'onepinch', 'idle', 0), ('open', 'opennet', 'idle', 0)]], 'kleinteile')
def places60(): q = both58(); F = fight29; sheet_of([F('lowwater', of('sunkbuoy'), **q), F('lowwater', of('saltcellar'), **q), F('saltworks', of('grain'), **q), F('saltworks', of('thebiglump'), **q), F('catchoftheday', of('thecatch'), **q)], 'orte')
def small60(): small([('lowwater', 'Salt Cellar'), ('saltworks', 'The Big Lump')], [('wavellite', 'Wavellite'), ('halite', 'Halite')], [], 'kleines')
def icons60(): SKILLS.clear(); sets('60', ('lowwater', 'saltworks'), 'skills', [('lowwater_teacup', 'Bailing Teacup'), ('lowwater_boots', 'Wet Boots'), ('lowwater_fish', 'Dried Fish'), ('lowwater_ladder', 'Rising Boat'), ('lowwater_line', 'Tight Rope'), ('saltworks_grains', 'Thrown Salt'), ('saltworks_sneeze', 'Dry Sneeze'), ('saltworks_crust', 'Salt Crust'), ('saltworks_shaker', 'Good Shake'), ('saltworks_wash', 'Quick Rinse')])
def map60(): map42('sevencourses', (3,), ('sevencourses_3',), 'act_pinch')

def foes61(): rows42((('Small Cube', 'smallcube'), ('Cold Spoon', 'coldspoon')))
def bosses61(): boss('Brain Freeze', 'brainfreeze', [('waits', 'waits', 0), ('opens the door', 'opens', 0), ('practises', 'practises', 0), ('smaller', 'w1_idle', 0), ('nearly gone', 'w2_idle', 0), ('small bites', 'w2_waves', 0)]); bits('lemonbits', [[('calm spot', 'calmring', 'idle', 0), ('cold fingers', 'calmring', 'cold', 0), ('full', 'lemoncup', 'idle', 0), ('empty', 'lemoncup', 'empty', 0), ('a spoon', 'lemonspoon', 'idle', 0)], [('his own bowl', 'lemonhopper', 'idle', 0), ('handle inside', 'insidedoor', 'idle', 0), ('not a sound', 'insidedoor', 'open', 0)]], 'kleinteile')
def places61(): q = both58(); F = fight29; sheet_of([F('icebox', of('smallcube'), **q), F('icebox', of('coldspoon'), **q), F('icebox', of('brainfreeze'), **q)], 'orte')
def small61(): small([('icebox', 'Brain Freeze')], [('cryolite', 'Cryolite')], [], 'kleines')
def icons61(): SKILLS.clear(); sets('61', ('icebox',), 'skills', [('icebox_cube', 'Cube Down the Neck'), ('icebox_spoonful', 'One Spoonful'), ('icebox_lemon', 'Bitten Lemon'), ('icebox_door', 'Frosty Door'), ('icebox_shiver', 'Cold Shiver')])
def map61(): map42('sevencourses', (4,), ('sevencourses_4',), 'act_lemon')


ACTS = {'61': [foes61, bosses61, places61, small61, icons61, map61],
        '60': [foes60, bosses60, places60, small60, icons60, map60],
        '59': [foes59, bosses59, places59, small59, icons59, map59],
        '58': [look58, foes58, bosses58, dishes58, places58, small58, icons58, map58],
        '57': [foes57, bosses57, places57, small57, icons57, map57],
        '56': [foes56, bosses56, places56, small56, icons56, map56],
        '55': [foes55, bosses55, places55, small55, icons55, map55],
        '54': [foes54, bosses54, places54, small54, icons54, map54],
        '53': [foes53, bosses53, places53, small53, icons53, map53],
        '52': [foes52, bosses52, places52, small52, icons52, map52],
        '51': [foes51, bosses51, places51, small51, icons51, map51],
    '50': [look50, foes50, bosses50, bits50, places50, small50, icons50, map50],
    '49': [foes49, bosses49, lamps49, places49, small49, icons49],
    '48': [foes48, bosses48, places48, small48, icons48],
    '47': [foes47, bosses47, places47, small47, icons47, map47],
    '46': [foes46, bosses46, places46, small46, icons46],
    '45': [foes45, bosses45, places45, small45, icons45],
    '44': [foes44, bosses44, places44, small44, icons44],
    '43': [foes43, bosses43, places43, small43, icons43],
    '42': [look42, smalls42, foes42, bosses42, places42, small42, icons42, map42],
    '41': [foes41, bosses41, penny41, places41, small41, icons41],
    '40': [foes40, bosses40, rule40, clothes40, places40, small40, icons40],
    '39': [foes39, places39],
    '38': [foes38, bill38, shapes38, places38, icons38, small38],
    '37': [foes37, warden37, tumbler37, shapes37, places37, icons37, small37, rule37],
    '36': [foes36, wall36, bidder36, lady36, hat36, shapes36, places36, rule36, icons36, map36, small36],
    '35': [foes35, pig35, bo35, shapes35, places35, rule35, icons35, small35],
    '34': [look34, foes34, tidy34, carat34, arm34, tare34, shapes34, places34, icons34, map34, rule34, small34]}
STILLS = {'34': 'story_bill', '35': 'story_piggy', '36': 'story_ball', '37': 'story_jail', '38': 'story_beak', '39': 'story_told', '40': 'story_cabinet', '41': 'story_sale', '42': 'story_spoon', '43': 'story_sink', '44': 'story_rusk', '45': 'story_title', '46': 'story_sock', '47': 'story_crank', '48': 'story_broom', '49': 'story_sunrise', '50': 'story_minute', '51': 'story_scarf', '52': 'story_plank', '53': 'story_shoes', '54': 'story_jar', '55': 'story_knock', '56': 'story_cherry', '57': 'story_twelve'}
JOBS = {f.__name__: f for q in ACTS.values() for f in q}
for a_, m_ in STILLS.items():
    if os.path.exists(f"{os.path.dirname(os.path.dirname(os.path.abspath(__file__)))}/{m_}.py"): JOBS |= scenes(m_, a_)      # only what is painted already


def run(n): JOBS[n](); return n


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True); want = []
    for a in sys.argv[2:]: want += [f.__name__ for f in ACTS[a]] + [n for n in JOBS if n.startswith(a + '_')] if a in ACTS else [a]
    with ProcessPoolExecutor(4) as ex:
        for n in ex.map(run, want): print(n)
