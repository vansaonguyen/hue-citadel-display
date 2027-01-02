"""Plain round corners in place of the small stepped ones, for the parts that are too small to show a step from far away.
Sao, 2026-12-30: the horn of Ư and Ơ. And, chosen the same day, dots, commas, quotes and the dot below (PLAINDOTS=0 for the old ones)."""
import os,math
K=.5523
def _closed(c):
    "contour as closed list of [start, op, points]"
    p=c[0][1][0]; out=[]
    for v,a in c[1:]:
        if v=='closePath' : continue
        out.append([p,v,list(a)]); p=a[-1]
    if math.dist(p,c[0][1][0])>.01: out.append([p,'lineTo',[c[0][1][0]]])
    return out
def _axis(p,q): return (1 if q[0]>p[0] else -1,0) if abs(q[0]-p[0])>=abs(q[1]-p[1]) else (0,1 if q[1]>p[1] else -1)
def steps(c,y0=-1e9,big=30):
    "indexes i where the segments i and i+1 make one small stepped corner"
    s=_closed(c); n=len(s); r=[]
    for i in range(n):
        a,b=s[i],s[(i+1)%n]
        if a[1]!='curveTo' or b[1]!='curveTo': continue
        p,q=a[0],b[2][-1]; u,v=_axis(p,a[2][0]),_axis(b[2][1],q)
        w=_axis(a[2][1],a[2][2])       # a step: the first curve arrives across, the second leaves along the first direction
        if u[0]*v[0]+u[1]*v[1]==0 and max(abs(p[0]-q[0]),abs(p[1]-q[1]))<=big*2 and w==v and _axis(b[0],b[2][0])==u and min(p[1],q[1])>=y0: r.append(i)
    return r
def smooth(c,idx,r):
    "the corners idx of contour c redrawn as one quarter round of radius r"
    s=_closed(c); n=len(s); drop=set()
    for i in idx:
        a,b=s[i],s[(i+1)%n]; p,q=a[0],b[2][-1]; u,v=_axis(p,a[2][0]),_axis(b[2][1],q)
        k=(p[0],q[1]) if u[0]==0 else (q[0],p[1])
        A=(k[0]-u[0]*r,k[1]-u[1]*r); B=(k[0]+v[0]*r,k[1]+v[1]*r)
        s[i]=[A,'curveTo',[(A[0]+u[0]*r*K,A[1]+u[1]*r*K),(B[0]-v[0]*r*K,B[1]-v[1]*r*K),B]]
        s[i-1][2][-1]=A; s[(i+2)%n][0]=B; drop.add((i+1)%n)
    s=[z for i,z in enumerate(s) if i not in drop]
    return [('moveTo',[s[0][0]])]+[(v,a) for _,v,a in s]
def both(l,b,rl,rb,y0=-1e9,pick=None):
    L,B=[],[]
    for i,(c,d) in enumerate(zip(l,b)):
        if pick is None or i in pick:
            x,y=steps(c,y0),steps(d,y0); assert x==y,(i,x,y)
            if x: c,d=smooth(c,x,rl),smooth(d,x,rb)
        L.append(c); B.append(d)
    return L,B
HORN=(18,25)      # radius in Light and Bold: about a quarter of the horn's height, measured from Sao's drawing
DOT=(23,34); LOW=(20,34)      # the same share of the dot's height
def inner(c):
    "the horn meets the roof of the O with the same small round as on the U (it was one curve with both handles in the corner)"
    out=[]
    for v,a in c:
        if v=='curveTo' and math.dist(a[0],a[1])<1 and out:
            p=out[-1][1][-1]; k=a[0]; q=a[2]; r=abs(p[1]-k[1])
            out+=[(v,[(k[0],k[1]+r*(1-K)),(k[0]-r*(1-K),k[1]),(k[0]-r,k[1])]),('lineTo',[q])]
        else: out.append((v,a))
    return out
def plain(n,l,b):
    if n in('Uhorn','Ohorn'):
        l,b=both(l,b,*HORN,y0=715)
        if n=='Ohorn': l,b=[inner(c) for c in l],[inner(c) for c in b]
    elif os.environ.get('PLAINDOTS','1')=='1' and n!='J':
        l,b=both(l,b,*(LOW if n=='dotbelowcomb' else DOT),pick=[1] if n in('exclam','question') else None)
    return l,b
