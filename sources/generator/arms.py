"""1.023 (Sao, 2027-01-02, after Sao's redraw of A and M in Light).
Arms: in the Light the strokes of A V Y X and the A half of Æ got thicker toward the joint. The inner points move, so the arms are even or get a little
thinner there. The Bold never had this, so it stays, and the change fades out toward it.
Ends: where a diagonal meets a stem, the free side of the stem end of M and N opens by 7 units in the Light and 10 in the Bold (before: upright).
Outer shapes, widths, spacing and kerning stay. The accented letters and the yen follow. Values are those of the drawn Light (wall 80), see lighter()."""
#   glyph: (moves in Light, moves in Bold), each {point: new point}
MOVES=dict(
 A=({(131,239):(127,239),(176,499):(175,543),(190,499):(189,543),(234,239):(238,239)},{}),
 V=({(169,233):(169,189),(157,233):(157,189)},{}),
 Y=({(169,447):(169,421),(157,447):(157,421)},{}),
 X=({(157,222):(157,241),(169,222):(169,241),(169,478):(169,459),(157,478):(157,459)},{}),
 AE=({(143,239):(138,239),(214,560):(212,584),(240,560):(240,584)},{}),
 M=({(86,700):(93,700),(328,700):(321,700)},{(263,700):(273,700),(368,700):(358,700)}),
 N=({(82,700):(89,700),(245,0):(238,0)},{(211,700):(221,700),(307,0):(297,0)}))
def arms(n,d,i):
    if n not in MOVES: return d
    m=MOVES[n][i]; near=lambda x,y:next((k for k in m if abs(k[0]-x)<=.51 and abs(k[1]-y)<=.51),None); hit=[near(*a[-1]) for c in d for v,a in c if a]
    assert set(hit)-{None}==set(m),(n,i,set(m)-set(hit))
    return [[(v,[m.get(near(x,y),(x,y)) for x,y in a]) for v,a in c] for c in d]
