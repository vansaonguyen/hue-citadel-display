"""Fuller joint of V and Y, chosen by Sao 2026-12-30: shallower opening, arms that keep their weight, slightly wider. Point count and order do not change."""
import copy
OUTER={'V':((0,12,13,11),(5,6,7,8)),'Y':((10,11,12,13),(4,5,6,7))}      # upper points, left and right
FLOOR={'V':(10,9),'Y':(9,8)}
# e: arms move out | fl: floor of the opening | hw: half its width | sho: height where the arms of Y meet the stem | arm: inner edge moves in at the top | foot: foot or stem wider on each side
VALUES={('V','light'):dict(e=4,fl=254,hw=6,arm=2,foot=3),('V','bold'):dict(e=7,fl=290,hw=19,arm=3,foot=9),
        ('Y','light'):dict(e=4,fl=464,hw=6,sho=270,arm=2,foot=1),('Y','bold'):dict(e=8,fl=494,hw=18,sho=260,arm=4,foot=3)}
def apply(n,d,master):
    v=VALUES[n,master]; d=copy.deepcopy(d); c=d[0]; P=lambda i:c[i][1][-1]
    def S(i,x,y): c[i][1][-1]=(x,y)
    i,j=FLOOR[n]; m=(P(i)[0]+P(j)[0])/2; L,R=OUTER[n]
    for q in L: S(q,P(q)[0]-v['e'],P(q)[1])
    for q in R: S(q,P(q)[0]+v['e'],P(q)[1])
    for q in ((11,12) if n=='V' else (10,11)): S(q,P(q)[0]+v['arm'],P(q)[1])
    for q in ((8,7) if n=='V' else (7,6)): S(q,P(q)[0]-v['arm'],P(q)[1])
    for q,z in ((1,-1),(2,-1),(3,1),(4,1)) if n=='V' else ((0,-1),(14,-1),(15,-1),(1,1),(2,1),(3,1)): S(q,P(q)[0]+z*v['foot'],P(q)[1])
    S(i,m-v['hw'],v['fl']); S(j,m+v['hw'],v['fl'])
    if 'sho' in v:
        for q in (14,3): S(q,P(q)[0],v['sho'])
    return d

def w(d,lo=274,up=412,into=8):
    """W in the Bold (Sao, 2026-12-30): the three openings end earlier, along Sao's own edges. 
    Then each outer arm, with its half of the foot, slides in by `into`: the floor of the upper openings goes from 44 to 36, as in A and Y (Sao, 2026-12-30)"""
    d=copy.deepcopy(d); c=d[0]; P=[s[1][-1] for s in c]; n=len(P)
    for i in range(n):
        for j,o in(((i+1)%n,i-1),(i-1,(i+1)%n)):
            if abs(P[i][1]-P[o][1])<1 and 200<P[i][1]<500:
                a,b=P[i],P[j]; y=lo if b[1]<100 else up; c[i][1][-1]=(a[0]+(b[0]-a[0])*(y-a[1])/(b[1]-a[1]),y)
    Q=[s[1][-1] for s in c]; f=sorted(x for x,y in Q if abs(y-up)<1); assert len(f)==4,f
    for i,(x,y) in enumerate(Q):
        if x<(f[0]+f[1])/2: c[i][1][-1]=(x+into,y)
        elif x>(f[2]+f[3])/2: c[i][1][-1]=(x-into,y)
    return d
