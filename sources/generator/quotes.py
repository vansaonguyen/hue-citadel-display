"""The straight quotes " and ' with the plain round corners of the dots, commas and curly quotes.
Sao, 2026-12-30: keep the wedge, round its corners (QUOTES=now for the sharp ones of 1.011)."""
import os,math
MODE=os.environ.get('QUOTES','round'); K=.5523
SHARE=.23      # radius as a share of the width of the end it sits on: the same share as on the dot (34 of 149, 23 of 100)
def wedge(p,share):
    "p: top left, foot left, foot right, top right"
    n=len(p); wt=p[3][0]-p[0][0]; wf=p[2][0]-p[1][0]; r=[share*wt,share*wf,share*wf,share*wt]; out=[]
    for i in range(n):
        a,k,b=p[i-1],p[i],p[(i+1)%n]; u=[(k[j]-a[j])/math.dist(a,k) for j in(0,1)]; v=[(b[j]-k[j])/math.dist(b,k) for j in(0,1)]
        A=(k[0]-u[0]*r[i],k[1]-u[1]*r[i]); B=(k[0]+v[0]*r[i],k[1]+v[1]*r[i])
        out.append(('lineTo' if out else 'moveTo',[A])); out.append(('curveTo',[(A[0]+u[0]*r[i]*K,A[1]+u[1]*r[i]*K),(B[0]-v[0]*r[i]*K,B[1]-v[1]*r[i]*K),B]))
    return out
def quotes(n,l,b):
    if n not in('quotesingle','quotedbl') or MODE=='now': return l,b
    res=[]
    for i,d in enumerate((l,b)):
        o=[]
        for j,c in enumerate(d):
            p=[a[-1] for v,a in c if a][:4]; q=sorted(p,key=lambda z:(-z[1],z[0])); q=[q[0],q[2],q[3],q[1]]      # top left, foot left, foot right, top right
            o.append(wedge(q,SHARE))
        res.append(o)
    return tuple(res)
