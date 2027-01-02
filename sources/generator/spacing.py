"""Letter spacing of 1.002. Each number is the free space, in units, from the outermost point of a letter to the edge of its box:
name: (Light left, Light right, Bold left, Bold right). Regular is the interpolation. Accented letters follow their plain letter.
Sao's principle (2026-12-30): a flat, straight end needs more space, a flared or slanted back needs less, because the flare already
holds the neighbour off. Agreed order, measured from the wall: one unbroken wall (H N I) most, then rounds, then a flat side broken by openings (E F L), then slants.
So the E has the same space in front as behind it (40 and 40 in the Bold; it was 55 behind, 28 in front)."""
ST=(45,40); RD=(51,46)
def s(l,r):
    f=lambda v:v if isinstance(v,tuple) else (v,v)
    l,r=f(l),f(r); return l[0],r[0],l[1],r[1]
SPACE=dict(
 A=s((17,19),(17,19)),B=s(ST,(44,37)),C=s(RD,(42,40)),D=s(ST,RD),Dcroat=s((22,22),RD),E=s(ST,(38,40)),F=s(ST,(32,33)),G=s(RD,(50,45)),
 H=s(ST,ST),I=s(ST,ST),J=s((21,22),ST),K=s(ST,(18,20)),L=s(ST,(24,26)),M=s(ST,ST),N=s(ST,ST),O=s(RD,RD),Q=s(RD,RD),P=s(ST,(38,34)),R=s(ST,(20,20)),
 S=s((46,44),(46,44)),T=s((17,20),(17,20)),U=s((44,39),(44,39)),V=s((19,20),(19,20)),W=s((19,20),(19,20)),X=s((18,20),(18,20)),Y=s((16,18),(16,18)),Z=s((29,29),(29,29)),
 Ohorn=s(RD,(20,20)),Uhorn=s((44,39),(20,20)),
 zero=s(RD,RD),one=s((21,22),ST),two=s((47,43),(43,41)),three=s((38,35),(46,42)),four=s((20,22),(36,28)),five=s((48,44),(44,41)),
 six=s(RD,(47,44)),seven=s((21,21),(24,24)),eight=s((51,46),(51,46)),nine=s((47,44),RD),
 colon=s((28,26),(28,26)),semicolon=s((27,25),(27,25)),question=s((33,34),(36,38)),slash=s((22,18),(22,18)),
 parenleft=s((34,30),(19,19)),parenright=s((19,19),(34,30)))
