"""Fewest points, same count on the same curve (Sao, 2026-12-30). Works on Light and Bold together, so they stay compatible.
A point goes only if BOTH masters can do without it: points on a straight line, curves that are straight, and two curves that one curve can draw."""
import math
def _pts(p0,a,k=24):
    P=[p0,*a]; return [tuple((1-t)**3*P[0][j]+3*(1-t)**2*t*P[1][j]+3*(1-t)*t*t*P[2][j]+t**3*P[3][j] for j in(0,1)) for t in[i/k for i in range(k+1)]]
def _off(q,a,b):
    dx,dy=b[0]-a[0],b[1]-a[1]; n=dx*dx+dy*dy; t=0 if n==0 else max(0,min(1,((q[0]-a[0])*dx+(q[1]-a[1])*dy)/n)); return math.dist(q,(a[0]+t*dx,a[1]+t*dy))
def dev(A,B): return max(min(_off(q,B[i-1],B[i]) for i in range(1,len(B))) for q in A)
def _dir(a,b):
    n=math.dist(a,b); return None if n<1e-6 else ((b[0]-a[0])/n,(b[1]-a[1])/n)
def _ends(p0,s):
    P=[p0,*s]; t0=next((d for q in P[1:] if(d:=_dir(P[0],q))),None); t1=next((d for q in P[-2::-1] if(d:=_dir(q,P[-1]))),None); return t0,t1
def _snap(d):
    "a tangent within 3 degrees of level or upright is level or upright"
    if d is None: return d
    if abs(d[1])<.06: return (math.copysign(1,d[0]),0)
    if abs(d[0])<.06: return (0,math.copysign(1,d[1]))
    return d
def fit(p0,segs):
    "one cubic for a run of cubics, same end points and end directions; returns (curve, largest distance)"
    target=[];p=p0
    for s in segs: target+=_pts(p,s); p=s[-1]
    t0=_snap(_ends(p0,segs[0])[0]); q=segs[-2][-1] if len(segs)>1 else p0; t1=_snap(_ends(q,segs[-1])[1])
    if t0 is None or t1 is None: return None,1e9
    e=p; det=t0[0]*t1[1]-t0[1]*t1[0]
    if abs(det)<.02 or t0[0]*t1[0]+t0[1]*t1[1]<-.1: return None,1e9
    u=((e[0]-p0[0])*t1[1]-(e[1]-p0[1])*t1[0])/det; v=(t0[0]*(e[1]-p0[1])-t0[1]*(e[0]-p0[0]))/det
    if u<=0 or v<=0: return None,1e9
    best=(None,1e9); mk=lambda a,b:[(p0[0]+t0[0]*u*a,p0[1]+t0[1]*u*a),(e[0]-t1[0]*v*b,e[1]-t1[1]*v*b),e]
    a=b=.5523; step=.12
    best=(mk(a,b),dev(target,_pts(p0,mk(a,b))))
    if best[1]<=.9: return best       # a true quarter round, the same handles everywhere
    while step>.004:
        moved=False
        for da,db in((step,0),(-step,0),(0,step),(0,-step),(step,step),(-step,-step),(step,-step),(-step,step)):
            x,y=a+da,b+db
            if not(.1<x<1 and .1<y<1): continue
            c=mk(x,y); d=max(dev(target,_pts(p0,c)),dev(_pts(p0,c),target))
            if d<best[1]-1e-6: best=(c,d); a,b=x,y; moved=True; break
        if not moved: step/=2
    return best
def straight(p0,s): return dev(_pts(p0,s),[p0,s[-1]])<.6
def tidy(l,b,tol=1.3,log=None):
    out=([],[])
    for cl,cb in zip(l,b):
        cl,cb=[list(cl),list(cb)]; m=[cl,cb]
        P=lambda c,i:c[i%len(c)][1][-1]
        # drop the closing line that ends on the start point
        while len(cl)>2 and cl[-1][0]=='lineTo' and all(math.dist(P(c,-1),P(c,0))<.01 for c in m): [c.pop() for c in m]
        # the longest run of curves that one curve can draw, in both masters
        i=1
        while i<len(cl):
            j=i
            while j+1<len(cl) and cl[j+1][0]=='curveTo' and cl[i][0]=='curveTo': j+=1
            while j>i:
                r=[fit(P(c,i-1),[c[z][1] for z in range(i,j+1)]) for c in m]
                if all(e<=tol for _,e in r):
                    for c,(f,_) in zip(m,r): c[i:j+1]=[('curveTo',f)]
                    break
                j-=1
            i+=1
        for i in range(1,len(cl)):
            if cl[i][0]=='curveTo' and all(straight(P(c,i-1),c[i][1]) for c in m):
                for c in m: c[i]=('lineTo',[c[i][1][-1]])
        ch=True
        while ch:
            ch=False; n=len(cl)
            for i in range(1,n):
                # point i on a straight line between i-1 and i+1
                nx=(i+1)%n
                if cl[i][0]=='lineTo' and (nx==0 or cl[nx][0]=='lineTo') and all(_off(P(c,i),P(c,i-1),P(c,nx))<.6 for c in m):
                    for c in m: del c[i]
                    ch=True; break
            if not ch and len(cl)>3 and cl[1][0]=='lineTo' and all(_off(P(c,0),P(c,-1),P(c,1))<.6 for c in m) and (cl[-1][0]=='lineTo' or all(math.dist(P(c,0),P(c,-1))>.01 for c in m)):
                # the start point itself lies on a straight line
                for c in m: q=c[1][1][-1]; del c[1]; c[0]=('moveTo',[q])
                ch=True
        out[0].append(cl); out[1].append(cb)
    return out
