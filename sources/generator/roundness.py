"""1.009: in the Bold, the big round corners of O C G Q S 2 5 6 9 had radius 63 on some sides and 70 on others (0, 3 and 8 have 70 everywhere). All get 70 x 71.
Left over from the first drawing; the Light has 64 everywhere. The step beside a corner moves with it and keeps its size."""
import os,math
K=.5523; RX,RY=70,71; ON=os.environ.get('ROUND70','1')=='1'
def even(d):
    if not ON: return d
    out=[]
    for c in d:
        P=[list(c[0][1][0])]+[list(a[-1]) for v,a in c[1:]]; V=[v for v,a in c]; H=[None]+[[list(z) for z in a[:-1]] for v,a in c[1:]]; n=len(P)
        closed=math.dist(P[0],P[-1])<.6      # last point repeats the first
        new=[list(p) for p in P]; touched=set()
        def mv(i,dx=0,dy=0):
            new[i][0]+=dx; new[i][1]+=dy
            if closed and i in(0,n-1): j=n-1-i; new[j][0]+=dx; new[j][1]+=dy
        def segs_at(i): return [k for k in(i,i+1 if i+1<n else (1 if closed else None)) if k]
        for i in range(1,n):
            if V[i]!='curveTo': continue
            a,b=P[i-1],P[i]; w,h=abs(b[0]-a[0]),abs(b[1]-a[1])
            if not(61<=w<=66 and 61<=h<=66): continue
            vert=abs(H[i][0][0]-a[0])<1.5      # leaves the wall
            wall,notch=(i-1,i) if vert else (i,i-1); W,N=P[wall],P[notch]; sx=1 if N[0]>W[0] else -1; sy=1 if W[1]>N[1] else -1
            dx,dy=sx*(RX-w),sy*(RY-h); mv(wall,0,dy); mv(notch,dx,0)
            k=i+1 if vert else i-1
            if vert and i==n-1 and closed: k=1
            if not vert and i==1 and closed: k=n-1
            if k and k<n and V[k]=='curveTo':
                far=k if vert else k-1; q=P[far]; s=math.dist(q,N)
                if s<40: mv(far,dx,0); touched.add(k)
            touched.add(i)
        r=[(V[0],[tuple(new[0])])]
        for i in range(1,n):
            if V[i]=='curveTo' and i in touched:
                a,b=new[i-1],new[i]; vert=abs(H[i][0][0]-P[i-1][0])<1.5
                h1=(a[0],a[1]+K*(b[1]-a[1])) if vert else (a[0]+K*(b[0]-a[0]),a[1]); h2=(b[0]-K*(b[0]-a[0]),b[1]) if vert else (b[0],b[1]-K*(b[1]-a[1])); r.append((V[i],[h1,h2,tuple(b)]))
            else: r.append((V[i],[tuple(z) for z in (H[i] or [])]+[tuple(new[i])]))
        out.append(r)
    return out
def roof(d):
    "the step of the roof of Ơ beside the horn moves in with that of the O (333 -> 326)"
    m=lambda p:(p[0]-7,p[1]) if 676<=p[1] and 300<=p[0]<=334 and p[1]<=701 else p
    return [[(v,[m(p) for p in a]) for v,a in c] for c in d] if ON else d
