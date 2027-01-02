"""Smaller dots. Sao, 2026-12-30: without the stepped corners the dots look heavier.
DOTS=now (1.011), narrow (dot below, width only), below (dot below, both ways), all (every dot, comma and curly quote)."""
import os
MODE=os.environ.get('DOTS','below')
#            Light              Bold             : width, height
SIZE=dict(narrow=((78,79),(132,129)),below=((78,72),(132,114)),all=((78,72),(132,114)))
MARK=((93,81),(132,114))      # . : ; ! ? and the middle dot, when all follow
def _ext(c): q=[z for v,a in c for z in a]; xs=[x for x,_ in q]; ys=[y for _,y in q]; return min(xs),min(ys),max(xs),max(ys)
def box(c,W,H,y):
    "a round-cornered dot redrawn W x H round its own middle; y = 'top', 'foot' or 'mid' keeps that height. The corners shrink with it, the points stay"
    x0,y0,x1,y1=_ext(c); w,h=x1-x0,y1-y0; k=min(W/w,H/h) if abs(W/w-H/h)<.2 else 1; cx=(x0+x1)/2
    X0=cx-W/2; Y0={'top':y1-H,'foot':y0,'mid':(y0+y1-H)/2}[y]
    fx=lambda x:X0+(x-x0)*k if x<cx else X0+W-(x1-x)*k
    fy=lambda v:Y0+(v-y0)*k if v<(y0+y1)/2 else Y0+H-(y1-v)*k
    return [(v,[(fx(p),fy(q)) for p,q in a]) for v,a in c]
def grow(d,k,y): return [[(v,[(p*k,y+(q-y)*k) for p,q in a]) for v,a in c] for c in d]
def dots(n,l,b):
    if MODE=='now': return l,b
    if n=='dotbelowcomb': return tuple([box(d[0],*SIZE[MODE][i],'top')] for i,d in enumerate((l,b)))
    if MODE!='all': return l,b
    out=[]
    for i,d in enumerate((l,b)):
        W,H=MARK[i]; x0,y0,x1,y1=_ext(d[-1]); 
        if n=='period': d=[box(d[0],W,H,'foot')]
        elif n=='periodcentered': d=[box(d[0],W,H,'mid')]
        elif n=='colon': d=[box(c,W,H,'mid') for c in d]
        elif n=='semicolon': k=W/(x1-x0); d=[grow([d[0]],k,0)[0],box(d[1],W,H,'mid')]; e=_ext(d[0]); dx=(_ext(d[1])[0]-e[0]); d[0]=[(v,[(p+dx,q) for p,q in a]) for v,a in d[0]]
        elif n in('exclam','question'):      # the stem follows the dot down, so the gap stays the same
            drop=y1-y0-H; foot=min(q for v,a in d[0] for p,q in a); d=[[(v,[(p,q-drop if abs(q-foot)<1 else q) for p,q in a]) for v,a in d[0]],box(d[1],W,H,'foot')]
        elif n in('comma','quoteright','quoteleft','quotedblright','quotedblleft'): d=grow(d,W/(x1-x0),0 if n=='comma' else 700)
        out.append(d)
    return tuple(out)
