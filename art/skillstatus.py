"""The 16x16 status icons, set by hand. '.' is empty; the dark outline is added around every shape."""
import numpy as np
from PIL import Image
from skillpaint import hx

INK = (15, 10, 22, 255)

# id: (colours, rows). 'k' is a dark line inside a shape.
ART = {
'poison': ({'a': '1f6a34', 'b': '45b53f', 'c': '8ff05c', 'd': 'f2ffd0'}, '''
......c.......
......cb......
.....ccb......
.....cbbb..c..
....ccbbb.....
...ccbbbbb....
...cdbbbbba.cb
..cddbbbbba.ba
..cdbbbbbba...
..cbbbbbbba...
..bbbbbbbaa...
...bbbbbaa....
....aaaaa.....
'''),
'burn': ({'a': 'b52a18', 'b': 'ff6a1f', 'c': 'ffb52e', 'd': 'fff3a6'}, '''
.......b......
......bb......
......bbb.....
..b..bbbb.....
..b..bbcbb.b..
.bb.bbccbb.b..
.bbbbbccbbbbb.
.bbcbbcccbbbb.
abbcccccccbbba
abbccddcccbbba
abbccdddccbbaa
.abbcdddccbaa.
..aabcddcbaa..
....aaaaaa....
'''),
'bleed': ({'a': '8e1230', 'b': 'e2324a', 'c': 'ff8a8a', 'd': 'ffe0dc'}, '''
............dd
..........ddcb
........ddcbb.
......ddcbb...
....ddcbba....
..ddcbba......
ddcbba...c....
bba.....cb....
........cbb...
..c....ccbbb..
..cb...cbbbbb.
.cbba..cbbbba.
.bbba..bbbbaa.
..aa....aaaa..
'''),
'slow': ({'a': '1f4a86', 'b': '3f8fd6', 'c': '9adcff', 'd': 'e9f8ff', 'e': 'd9c6a0', 'f': 'a88a68'}, '''
...........e.e
...........e.e
....cccc...e.e
...cbbbbb..eee
..cbbcccbb.eke
..cbcbbbcb.eee
..cbcbabcba.ee
..cbcbbbbba.ee
..bbbcccbbaeee
..fbbbbbbaaeef
.ffeaaaaaeeeef
fffffffffffff.
'''),
'weak': ({'a': '6b7088', 'b': '9aa0b8', 'c': 'd5dbea', 'd': 'ffffff', 'e': 'c08a4a', 'f': 'f0c070'}, '''
...........dd.
..........dcca
.........dccba
.........ccba.
......d...ba..
.....dcd......
.f...dccb.....
.ff.dccba.....
..ffccba......
..fefba.......
...ffe........
..ef.ff.......
.ee...ff......
ee............
'''),
'cracked': ({'a': '4b4654', 'b': '8a8490', 'c': 'bdb8ba', 'd': 'f0ead8', 'e': 'ffca5a'}, '''
....cccddd....
..bcccekddd...
.bbccek.cddd..
.bbcccek.ccdd.
bbbbccckkeccd.
bbbkkccccekccc
bbkeekbccekccc
bke.kebbbbekcc
bbbbbbkebbbekc
abbbbbbkebbbbb
.abbbbbekbbbb.
.aabbbbbkebbb.
..aaabbbbkbb..
....aaaaaa....
'''),
'blind': ({'a': '6d5bd0', 'b': 'c9c4f0', 'c': 'ffffff', 'd': 'f2c14e', 'e': 'e03a50', 'f': '8f1c38'}, '''
...........ee.
..........eef.
.........eef..
....bbbbeef...
..bbcccceefb..
.bccceeef.ccb.
bcccaeef.accccb
bccaeef.kdacccb
.bceef.dkacccb.
..eefccaaccbb.
.eefbbccbbb...
eef...........
ef............
'''),
'hex': ({'a': '5a2090', 'b': 'a04ae0', 'c': 'd9a0ff', 'd': 'ffffff', 'e': 'ff7ae0'}, '''
.b..........b.
.cb.bccccb.bc.
..bbccddccbb..
...bcddddcb...
..bccccccccb..
..bckkcckkcb..
..bkekcckekb..
..bkkkcckkkb..
..abccckcccb..
...abckkcba...
....acccca....
....ackcka....
....abkbka....
.....aaaa.....
'''),
'shield': ({'a': '1d3f7a', 'b': '3b7fd0', 'c': '8fcaff', 'd': 'ffffff', 'e': 'f0c25a'}, '''
......dd......
...ddeccedd...
.dddccecccccd.
.dcccceccbbbb.
.dcccceccbbbb.
.dcccceccbbbb.
.eeeeeeeeeeee.
.ccbbbebbaaaa.
.ccbbbebbaaaa.
..cbbbebbaaa..
..bbbbebaaaa..
...bbbebaaa...
....bbebaa....
......ea......
'''),
'regen': ({'a': 'b99ac0', 'b': 'e9dcf0', 'c': 'ffffff', 'd': 'ffb52e', 'e': 'c0701a', 'f': '3fae3c', 'g': 'a6f56a'}, '''
....ccc.......
...bcccb......
.ccbcccbcc....
cccbbcbbccc...
ccccddeccca...
.bbbddebbb....
ccccdeecccc...
cccbbbbbcca...
.cbbccca.gg...
...bcccb.gg...
...aaba.gggggg
........ffggff
..........gg..
..........ff..
'''),
'haste': ({'a': 'c05a14', 'b': 'ffa437', 'c': 'ffe07a', 'd': 'ffffff'}, '''
.dcc...dcc....
..ccc...ccc...
...ccb...ccb..
....cbb...cbb.
.....bbb...bbb
......bbb...bbb
.....bbb...bbb
....bbb...bbb.
...bba...bba..
..bba...bba...
.aaa...aaa....
'''),
'rage': ({'a': '7d1024', 'b': 'd8283a', 'c': 'ff6a50', 'd': 'fff0c0', 'e': 'ffc23a'}, '''
d............d
dd..........dd
.dd.cccccc.dd.
.ddbccccccbdd.
..bbbbccbbbb..
..bkbbbbbbkb..
..bekkbbkkeb..
..bbeekkeebb..
..abbbbbbbba..
..abkkkkkkba..
..abkdkkdkba..
...akdkkdka...
...aabbbbaa...
.....aaaa.....
'''),
'veil': ({'a': '241c3c', 'b': '4a3c86', 'c': '9a8af0', 'd': 'f0ecff', 'e': 'ffd25a'}, '''
.....cddd.....
...bbbbcddd...
..bbbbbbbcdd..
.abbbaaabbcd..
.abbakkkabcdd.
.abakkkkkabcd.
.abakekekabcd.
.abakkkkkabcd.
..abakkkabbcd.
..aabaaabbbcd.
.aabbbbbbbbccd
aabbabbbabbbcd
aabbabbbabbbcd
'''),
'decoy': ({'a': '1f7a96', 'b': '4ad0ee', 'c': 'c6f6ff', 'd': 'ffffff', 'e': '6a3f9c', 'f': 'a070dc'}, '''
.......bccd...
.ff....bccd...
effff..bccc...
effff...bc....
......bbcccdd.
eefff.bbccccd.
eefff.bbccccd.
......bbccccd.
eefff.abbcccc.
eefff..bbccc..
.ef.f..bb.cc..
.......bb.cc..
.ef.f..bb.cc..
.......ab.bc..
'''),
'thorns': ({'a': '3a4a1c', 'b': '6f9a34', 'c': 'b9e060', 'd': 'fff0c0'}, '''
d.....d......d
.d....d.....d.
..dbbccccccd..
..bbbcccccccc.
..bba......cc.
.bba........ccd
dbb..........c.
.bb..........c.
.bb..........cd
dabb........bc.
..abb......bb..
..dabbbbbbbbd..
.d..aadabbb..d.
......d....d...
'''),
'ally': ({'a': '2c8a7c', 'b': '7fe0c3', 'c': 'd8fff0', 'd': 'ffffff', 'e': 'ffd25a'}, '''
...........e..
....bccd...e..
..bbccccdeeeee
.bbccccccd.e..
.bckkcckkd.e..
.bckkcckkcd...
.bckkcckkcd...
.bbccccccccd..
.bbcckkccccd..
.bbbcccccccc..
abbbbcccccccc.
.abbbbcccccca.
..aabb.bcc.a..
....a...b.....
'''),
}


def status(name):
    if name not in ART: return None
    cols, rows = ART[name]; rows = rows.strip('\n').split('\n')
    w, h = max(map(len, rows)), len(rows)
    if w > 16 or h > 16: raise ValueError(f'{name} is {w}x{h}')
    a = np.zeros((16, 16, 4), np.uint8); ox, oy = (16 - w) // 2, (16 - h) // 2
    for y, r in enumerate(rows):
        for x, k in enumerate(r):
            if k == '.': continue
            a[y + oy, x + ox] = INK if k == 'k' else (*hx(cols[k]), 255)
    m = a[..., 3] > 0; o = m.copy()
    o[1:] |= m[:-1]; o[:-1] |= m[1:]; o[:, 1:] |= m[:, :-1]; o[:, :-1] |= m[:, 1:]
    a[o & ~m] = INK
    return Image.fromarray(a, 'RGBA')


if __name__ == '__main__':
    import sys
    im = Image.new('RGBA', (8 * 140, 2 * 140 + 80), (18, 14, 24, 255))
    im.paste((74, 104, 48, 255), (0, 140, 1120, 280)); im.paste((74, 104, 48, 255), (560, 280, 1120, 360))
    for i, k in enumerate(ART):
        s = status(k); b = s.resize((128, 128), 0); im.paste(b, (i % 8 * 140 + 6, i // 8 * 140 + 6), b)
        for q, x in ((s, 6), (s, 566)): im.paste(q, (x + i * 22, 290), q)
        d = s.resize((32, 32), 0)
        for x in (6, 566): im.paste(d, (x + i * 34, 316), d)
    im.save(sys.argv[1])
