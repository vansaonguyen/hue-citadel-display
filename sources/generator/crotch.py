"""1.019: deeper crotches of Y M W V, after Sao's white-letter reference. In the Bold the inner cuts of V and W reach y=252, the floor of the
counter of A, which stays as it is. Only the two points at the bottom of the cut move, straight up or down.
The accented letters and the yen follow, because they are made from Y and W."""
#        Light: from, to   Bold: from, to
DEPTH=dict(Y=((464,447),(494,464)),M=((168,183),(389,416)),W=((381,363),(284,252)),V=((254,233),(290,252)))
def crotch(n,d,i):
    if n not in DEPTH: return d
    old,new=DEPTH[n][i]; hit=[a for c in d for v,a in c if round(a[-1][1])==old]; assert len(hit)==2,(n,i,len(hit))
    return [[(v,[(x,new if round(y)==old else y) for x,y in a]) for v,a in c] for c in d]
