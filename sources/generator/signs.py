"""New in 1.014: + - x = degree # ellipsis bullet copyright [ ]. b=0 Light, b=1 Bold, point for point the same.
MATH: plain (straight bars, as the hyphen and the slash) or flare (ends widen as on I, * and the arrows)."""
import os,math
from light_master import Pen
MATH=os.environ.get('MATH','plain')
V=lambda b,l,B:B if b else l
def poly(*cs): return [[('moveTo',[c[0]])]+[('lineTo',[q]) for q in c[1:]] for c in cs]
def _ring(g,x0,x1,y0,y1,R,S=0):
    import symbols; symbols.ring(g,x0,x1,y0,y1,R,S)
def _hole(g,*a):
    import symbols; symbols.hole(g,*a)
MW=(330,372); HB=(72,116); VB=(76,122); FL,FH=(14,15),46      # length, bar, upright, flare
def bar(x0,x1,y0,y1,f):
    "a level bar, counter-clockwise; f>0 opens both ends"
    if not f: return [(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
    return [(x0,y0-f),(x0+FH,y0),(x1-FH,y0),(x1,y0-f),(x1,y1+f),(x1-FH,y1),(x0+FH,y1),(x0,y1+f)]
def plus(b,_=None,h=None,v=None,L=None,turn=0):
    f=FL[b] if MATH=='flare' else 0; h=h or HB[b]; v=v or VB[b]; r=(L or MW[b])/2; h/=2; v/=2; F=r-FH
    up=[(v,h),(v,r)] if not f else [(v,h),(v,F),(v+f,r)]          # right side of the upper arm
    rt=[(r,h),(v,h)] if not f else [(r,h+f),(F,h),(v,h)]           # top side of the right arm
    q=rt[:-1]+up                                                   # one quarter, counter-clockwise
    q2=[(-x,y) for x,y in reversed(q)]; p=q+q2; p+=[(-x,-y) for x,y in p]
    a=math.radians(turn); c,s=math.cos(a),math.sin(a)
    return poly([(r+x*c-y*s,350+x*s+y*c) for x,y in p])
def minus(b,_=None): h=HB[b]/2; return poly(bar(0,MW[b],350-h,350+h,FL[b] if MATH=='flare' else 0))
def equal(b,_=None):
    h,g=V(b,68,104),V(b,92,82); f=V(b,9,10) if MATH=='flare' else 0
    return poly(bar(0,MW[b],350-g/2-h,350-g/2,f),bar(0,MW[b],350+g/2,350+g/2+h,f))
def multiply(b,_=None): t=V(b,74,117); return plus(b,h=t,v=t,L=V(b,364,408),turn=45)
def degree(b,_=None):      # Sao, 2026-12-31: twice the counter and 1.5 times the size, so it stays open when small
    w,h,s,t=V(b,246,306),V(b,240,294),V(b,59,77),V(b,52,67); g=Pen(); _ring(g,0,w,700-h,700,V(b,80,94)); _hole(g,s,w-s,700-h+t,700-t,V(b,36,44)); return g.d
def numbersign(b,_=None):
    k=.16; t,c,o=V(b,(64,122,46),(100,88,44)); h,gap=V(b,(60,150),(90,116)); a1=o; a2=o+t+c; a3=a2+t+o; b1=350-gap/2-h; b2=350+gap/2; e=lambda X,y:(X+k*y,y)
    P=[(a1,0),(a1+t,0),(a1+t,b1),(a2,b1),(a2,0),(a2+t,0),(a2+t,b1),(a3,b1),(a3,b1+h),(a2+t,b1+h),(a2+t,b2),(a3,b2),(a3,b2+h),(a2+t,b2+h),(a2+t,700),(a2,700),(a2,b2+h),(a1+t,b2+h),(a1+t,700),(a1,700),(a1,b2+h),(0,b2+h),(0,b2),(a1,b2),(a1,b1+h),(0,b1+h),(0,b1),(a1,b1)]
    return poly([e(*q) for q in P],[e(*q) for q in((a1+t,b1+h),(a1+t,b2),(a2,b2),(a2,b1+h))])
def ellipsis(b,_=None):
    W,H,R=V(b,(100,88,23),(149,129,34)); s=W+V(b,52,47); g=Pen()
    for i in range(3): _ring(g,i*s,i*s+W,0,H,R)
    return g.d
def bullet(b,_=None):
    W,H=V(b,(160,144),(206,184)); g=Pen(); _ring(g,0,W,350-H/2,350+H/2,.23*W); return g.d
def copyright(b,_=None):
    t,h=V(b,(54,50),(80,74)); gx,gy=V(b,(62,62),(60,60)); s,hh,c=V(b,(64,60,78),(98,86,70)); R,S=V(b,(64,21),(70,23)); g=Pen()
    a=t+gx; w=2*s+c; z=a+w; W=z+gx+t; y0,y1=h+gy,700-h-gy; r=V(b,42,44); i=V(b,6,10); m=V(b,60,52); d=.25*s
    _ring(g,0,W,0,700,R,S); _hole(g,t,W-t,h,700-h,V(b,36,36))
    g.m(a+r,y0); g.l((z-r,y0)); g.q(z,y0+r,True); g.l((z,350-m+d),(z-s,350-m-d),(z-s,y0+hh+i)); g.q(z-s-i,y0+hh,False); g.l((a+s+i,y0+hh)); g.q(a+s,y0+hh+i,True)
    g.l((a+s,y1-hh-i)); g.q(a+s+i,y1-hh,False); g.l((z-s-i,y1-hh)); g.q(z-s,y1-hh-i,True); g.l((z-s,350+m-d),(z,350+m+d),(z,y1-r)); g.q(z-r,y1,False); g.l((a+r,y1)); g.q(a,y1-r,True); g.l((a,y0+r)); g.q(a+r,y0,False); return g.d
def bracketleft(b,_=None):
    s,h,w=V(b,(80,74,158),(112,109,194)); return poly([(0,-62),(w,-62),(w,-62+h),(s,-62+h),(s,763-h),(w,763-h),(w,763),(0,763)])
def bracketright(b,_=None):
    w=V(b,158,194); return [[(v,[(w-x,y) for x,y in a]) for v,a in c] for c in [_rev(bracketleft(b)[0])]]
def _rev(c): p=[a[-1] for v,a in c]; p=[p[0]]+p[:0:-1]; return [('moveTo',[p[0]])]+[('lineTo',[q]) for q in p[1:]]
SYM=dict(plus=plus,minus=minus,equal=equal,multiply=multiply,degree=degree,numbersign=numbersign,ellipsis=ellipsis,bullet=bullet,copyright=copyright,bracketleft=bracketleft,bracketright=bracketright)
CODE=dict(plus=0x2B,minus=0x2212,equal=0x3D,multiply=0xD7,degree=0xB0,numbersign=0x23,ellipsis=0x2026,bullet=0x2022,copyright=0xA9,bracketleft=0x5B,bracketright=0x5D)
_w=lambda b:max(p[0] for c in multiply(b) for v,a in c for p in a)-min(p[0] for c in multiply(b) for v,a in c for p in a)
_x=[(MW[b]-_w(b))/2 for b in(0,1)]
SIDE=dict(plus=(38,38,34,34),minus=(38,38,34,34),equal=(38,38,34,34),multiply=(round(38+_x[0]),)*2+(round(34+_x[1]),)*2,degree=(28,28,26,26),numbersign=(30,30,26,26),
 ellipsis=(26,26,23,24),bullet=(38,38,34,34),copyright=(48,48,44,44),bracketleft=(38,19,34,19),bracketright=(19,38,19,34))
