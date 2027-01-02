"""New in 1.014. GOPT: '' as 1.013, open:W,U = W wider and the top stroke U shorter, short:N = bar of the Bold G starts N units further right, wide:N = G N units wider.
DBAR: how far the bar of the Bold D with stroke runs into the counter. TONE: free space between a tone and the circumflex or breve under it."""
import os
from shapely.geometry import Polygon
GOPT=os.environ.get('GOPT','open:10,23'); DBAR=int(os.environ.get('DBAR','26')); TONE=os.environ.get('TONE','28,28')
TONE=tuple(float(x) for x in TONE.split(',')) if TONE else None
def _map(d,f): return [[(v,[f(x,y) for x,y in a]) for v,a in c] for c in d]
def g(b):
    if not GOPT: return b
    k,n=GOPT.split(':')
    if k=='both': s,w=map(int,n.split(',')); return _g(_g(b,'short',s),'wide',w)      # bar s units shorter, letter w units wider
    if k=='open':      # letter w units wider, the top stroke ends up units higher: a wider opening above the bar
        w,up=map(int,n.split(',')); return _map(_g(b,'wide',w),lambda x,y:(x,y+up) if abs(y-462)<1 else (x,y))
    return _g(b,k,int(n))
def _g(b,k,n):
    if k=='short':
        P=[a[-1] for c in b for v,a in c]; x=min(q[0] for q in P if 380<q[1]<395)        # left end of the bar
        return _map(b,lambda X,y:(X+n,y+(n*31/38 if y<300 else 0)) if abs(X-x)<1 and 200<y<395 else (X,y))
    return _map(b,lambda x,y:(x+n,y) if x>226 else (x,y))
def dcroat(b): return b     # drawn in bold_master.EDITS
EDIT=dict(G=g) if GOPT else {}
def _poly(d):
    out=Polygon()
    for c in d:
        p=[c[0][1][0]]
        for v,a in c[1:]:
            if v=='lineTo': p.append(a[0]); continue
            P=[p[-1],*a]; p+=[tuple((1-t)**3*P[0][j]+3*(1-t)**2*t*P[1][j]+3*(1-t)*t*t*P[2][j]+t**3*P[3][j] for j in(0,1)) for t in[i/12 for i in range(1,13)]]
        out=out.symmetric_difference(Polygon(p).buffer(0))
    return out
def lift(under,mark,o,low,m,i):
    "move the tone until TONE units are free: straight up over the breve and for the tilde, up and right along the slope of the circumflex otherwise"
    from shapely.affinity import translate
    want=TONE[i]; A=_poly([c for c in under if min(y for v,a in c for x,y in a)>715]); B=_poly(mark); d=(0,1) if low=='breve' or m=='tilde' else (.7071,.7071)
    s=0
    while A.distance(translate(B,d[0]*s,d[1]*s))<want and s<60: s+=.5
    return o[0]+round(d[0]*s),o[1]+round(d[1]*s)
FOUR=tuple(int(x) for x in os.environ.get('FOUR','10,16').split(','))      # 1.015, Sao: longer terminal at the right of the 4 (Light, Bold)
def four(d,i):
    X=max(x for c in d for v,a in c for x,y in a); return _map(d,lambda x,y:(x+FOUR[i],y) if abs(x-X)<1 else (x,y))
