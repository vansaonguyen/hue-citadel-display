"""Light master of Hue Citadel Display, drawn point for point on the Bold (Draft 0.4).
Every contour has the same segments in the same order as the Bold, so any weight between can be made.
Units: 1000/em, y up, cap 700. x runs from the outside of the left stem (0); flares and bars may go below 0.
"""
import math,os
K=.5523
BASE=dict(wall=80,hor=75,width=.95,flare=14,fh=46,R=64,st=21,inner='round',sb=66,horn=790)

class Pen:
    def __init__(s): s.d=[]
    def m(s,x,y): s.d.append([('moveTo',[(x,y)])]); s.p=(x,y); return s
    def l(s,*pts):
        for q in pts: s.d[-1].append(('lineTo',[q])); s.p=q
        return s
    def c(s,a,b,e): s.d[-1].append(('curveTo',[a,b,e])); s.p=e; return s
    def q(s,x,y,horiz,k=K):
        "quarter arc from the current point; horiz: it leaves horizontally"
        x0,y0=s.p
        a,b=((x0+k*(x-x0),y0),(x,y-k*(y-y0))) if horiz else ((x0,y0+k*(y-y0)),(x-k*(x-x0),y))
        return s.c(a,b,(x,y))
    def line_c(s,x,y):
        x0,y0=s.p; return s.c((x0+(x-x0)/3,y0+(y-y0)/3),(x0+2*(x-x0)/3,y0+2*(y-y0)/3),(x,y))

def split(seg,t):
    p0,a,b,p3=seg; L=lambda u,v:(u[0]+(v[0]-u[0])*t,u[1]+(v[1]-u[1])*t)
    ab,bc,cd=L(p0,a),L(a,b),L(b,p3); x,y=L(ab,bc),L(bc,cd); z=L(x,y)
    return (p0,ab,x,z),(z,y,cd,p3)

def outer(g,x,y,dx,dy,R,st,vert):
    "Sao's panel corner: big arc, cusp, small step"
    if vert: g.q(x+dx*R,y+dy*st,False); g.q(x+dx*(R+st),y,False)
    else:    g.q(x+dx*R,y+dy*st,True);  g.q(x,y+dy*(st+R),True)

def inner_dims(p):
    "size of the inside corner: rx, ry of the big arc and s of the small step"
    w,h=p['wall'],p['hor']
    if p['inner']=='step': s=p['st']*.72; r=max(26,p['R']+p['st']-w*.86); return r,r,s
    if p['inner']=='round': r=max(24,p['R']+p['st']-w*.7); return r,r,0
    return 26,26,0
def inner(g,x,y,dx,dy,p,vert,n=2):
    """inside corner at (x,y), dx,dy pointing into the counter; n curves, as many as the Bold has there"""
    rx,ry,s=inner_dims(p); segs=[]
    if s:
        A=(x,y+dy*(ry+s)); B=(x+dx*rx,y+dy*s); C=(x+dx*(rx+s),y)
        a1=(A,(A[0],A[1]+K*(B[1]-A[1])),(B[0]-K*(B[0]-A[0]),B[1]),B)
        a2=(B,(B[0],B[1]+K*(C[1]-B[1])),(C[0]-K*(C[0]-B[0]),C[1]),C)
    else:
        A=(x,y+dy*ry); C=(x+dx*rx,y)
        a1,a2=split((A,(A[0],A[1]+K*(C[1]-A[1])),(C[0]-K*(C[0]-A[0]),C[1]),C),.5)
    segs=[a1,a2]
    if n==3: segs=[*split(a1,.55),a2]
    if n==4: u,v=split(a1,.12); segs=[u,*split(v,.86),a2]      # the Bold's foot curve is cut at the same places
    if not vert: segs=[tuple(reversed(z)) for z in reversed(segs)]
    d=math.dist(g.p,segs[0][0]); assert d<1e-6,(g.p,segs[0][0])
    for _,a,b,e in segs: g.c(a,b,e)
def iend(x,y,dx,dy,p,vert):
    "start point of inner()"
    rx,ry,s=inner_dims(p)
    return (x,y+dy*(ry+s)) if vert else (x+dx*(rx+s),y)

TOP,BOT=700,-3
def O_(p,g=None,horn=False):
    g=g or Pen(); w=round(332*p['width']); R,st,s,h=p['R'],p['st'],p['wall'],p['hor']
    g.m(R,BOT+st); g.q(R+st,BOT,False); g.l((w-R-st,BOT)); g.q(w-R,BOT+st,True); g.q(w,BOT+st+R,True)
    if not horn:
        g.l((w,TOP-st-R)); g.q(w-R,TOP-st,False)
    else: horn_(g,w,p,'O')
    g.q(w-R-st,TOP,False); g.l((R+st,TOP)); g.q(R,TOP-st,True); g.q(0,TOP-st-R,True); g.l((0,BOT+st+R)); g.q(R,BOT+st,False)
    ring(g,s,w-s,TOP-h,BOT+h,p); return g

def ring(g,a,b,t,u,p):
    "counter of O, same start and direction as the Bold"
    g.m(*iend(b,t,-1,-1,p,True)); g.l(iend(b,u,-1,1,p,True)); inner(g,b,u,-1,1,p,True,4)
    g.l(iend(a,u,1,1,p,False)); inner(g,a,u,1,1,p,False,2)
    g.l(iend(a,t,1,-1,p,True)); inner(g,a,t,1,-1,p,True,2)
    g.l(iend(b,t,-1,-1,p,False)); inner(g,b,t,-1,-1,p,False,2)

def horn_(g,w,p,kind):
    """right wall carries on into the horn. Tucked in, like the Bold's."""
    s=p['wall']; t=s*.8; out=34; x1=w+out; xi=x1-t; top=p.get('horn',821); hh=s*.84; L=xi-46; a=8.5; R,st=p['R'],p['st']
    y0=612 if kind=='O' else 634
    if kind=='O': g.l((w,y0-6),(w,y0))
    else: g.l((w,y0))
    yt=y0+62; g.c((w+20,y0+9),(x1,y0+32),(x1,yt)); g.l((x1,top-2*a)); g.q(x1-a,top-a,False); g.q(x1-2*a,top,False)
    g.l((L+2*a,top)); g.q(L+a,top-a,True); g.q(L,top-2*a,True); hb=top-hh
    g.l((L,hb+2*a)); g.q(L+a,hb+a,False); g.q(L+2*a,hb,False); g.l((xi,hb))
    if kind=='O':
        # runs level into the step of the O, as in the Bold
        g.l((xi,TOP-st+5)); g.c((xi,TOP-st+2),(xi-2,TOP-st),(xi-5,TOP-st)); g.line_c(w-R,TOP-st)
    else:
        g.l((xi,TOP+5)); g.c((xi,TOP+2),(xi-2,TOP),(xi-5,TOP))

def H_(p):
    g=Pen(); w=round(330*p['width']); s,f,F,h=p['wall'],p['flare'],p['fh'],p['hor']; y0=350-h/2; y1=350+h/2; a,b=s,w-s
    g.m(-f,0); g.l((a+f,0),(a,F),(a,y0),(b,y0),(b,F),(b-f,0),(w+f,0),(w,F),(w,700-F),(w+f,700),(b-f,700),(b,700-F),(b,y1),(a,y1),(a,700-F),(a+f,700),(-f,700),(0,700-F),(0,F)); return g

def U_(p,horn=False):
    g=Pen(); w=round(330*p['width']); s,f,F,h=p['wall'],p['flare'],p['fh'],p['hor']; R,st=p['R'],p['st']; a,b=s,w-s
    rx,ry,sp=inner_dims(p); u=BOT+h
    g.m(0,700-F); g.l((0,BOT+st+R+2),(0,BOT+st+R)); g.q(R,BOT+st,False); g.q(R+st,BOT,False); g.l((w-R-st,BOT)); g.q(w-R,BOT+st,True); g.q(w,BOT+st+R,True)
    if horn: horn_(g,w,p,'U')
    else: g.l((w,700-F),(w+f,700))
    g.l((b-f,700),(b,700-F)); ub(g,a,b,u,p)
    g.l((a,700-F),(a+f,700),(-f,700)); return g
def ub(g,a,b,u,p):
    g.l(iend(b,u,-1,1,p,True)); inner(g,b,u,-1,1,p,True,2); g.l(iend(a,u,1,1,p,False)); inner(g,a,u,1,1,p,False,2)

def E_(p):
    g=Pen(); w=round(272*p['width']); s,f,F,h=p['wall'],p['flare'],p['fh'],p['hor']; sp=26*p.get('spur',1); sl=24; mw=round(w-46); ms=12*p.get('spur',1); y0,y1=350-h/2,350+h/2
    g.m(-f,0); g.l((w,0),(w,h+sp),(w-sl,h),(s,h),(s,y0),(mw-18,y0),(mw,y0-ms),(mw,y1+ms),(mw-18,y1),(s,y1),(s,700-h),(w-sl,700-h),(w,700-h-sp),(w,700),(-f,700),(0,700-F),(0,F)); return g

def S_(p):
    g=Pen(); w=round(326*p['width']); R,st,s,h=p['R'],p['st'],p['wall'],p['hor']; a,b=s,w-s; cy=348.5; cx=w/2; m=.5425
    v=p['wall']*1.02*math.hypot(1,m)/2; t=TOP-h; u=BOT+h; ye=464
    up=lambda x:cy+v-m*(x-cx); dn=lambda x:cy-v-m*(x-cx); M=lambda q:(w-q[0],697-q[1]); rnd=44
    fr=lambda x:up(x)
    rx,ry,sp=inner_dims(p)
    # right shoulder of the spine: straight edge, then a curve into the right wall (Sao's S)
    xs=w-rnd; E1=(xs,up(xs)); W1=(w,up(xs)-rnd*1.15)
    g.m(0,BOT+st+R+4); g.line_c(0,BOT+st+R+2)
    g.l((0,BOT+st+R)); g.q(R,BOT+st,False); g.q(R+st,BOT,False); g.l((w-R-st,BOT)); g.q(w-R,BOT+st,True); g.q(w,BOT+st+R,True)
    g.l(W1); g.c((w,W1[1]+rnd*.62),(xs+rnd*.60,up(xs)-m*rnd*.60),E1); g.l((a,up(a)))
    g.l(iend(a,t,1,-1,p,True)); inner(g,a,t,1,-1,p,True,2)
    g.l(iend(b,t,-1,-1,p,False)); inner(g,b,t,-1,-1,p,False,2)
    g.l((b,ye+m*s),(w,ye),(w,TOP-st-R)); g.q(w-R,TOP-st,False); g.q(w-R-st,TOP,False); g.l((R+st,TOP)); g.q(R,TOP-st,True); g.q(0,TOP-st-R,True)
    g.l(M(W1)); q=[M(z) for z in ((w,W1[1]+rnd*.62),(xs+rnd*.60,up(xs)-m*rnd*.60),E1)]; g.c(*q); g.l((b,dn(b)))
    g.l(iend(b,u,-1,1,p,True)); inner(g,b,u,-1,1,p,True,4)
    g.l(iend(a,u,1,1,p,False)); inner(g,a,u,1,1,p,False,2)
    g.l(M((b,ye+m*s)),M((w,ye))); return g

def N_(p):
    # Sao, 2026-12-30: the inner edge of each stem and the upright end of the diagonal are ONE vertical line; the free stem ends keep a small flare inside (option A)
    g=Pen(); w=round(344*p['width']); f,F=p['flare'],p['fh']; a=p['wall']*1.03; b=w-a; fl=10; d=p['wall']*1.1
    k=(b-a+d)/(700-2*F); yA=700-F-(fl+d)/k; yB=700-yA
    g.m(-f,0); g.l((a+8,0),(a,F),(a,yA),(a+fl,yA),(b,F),(b,0),(w+f,0),(w,F),(w,700-F),(w+f,700),(b-8,700),(b,700-F),(b,yB),(b-fl,yB),(a,700-F),(a,700),(-f,700),(0,700-F),(0,F)); return g

def M_(p):
    g=Pen(); w=round(436*p['width']); s,f,F=p['wall']*.96,p['flare'],p['fh']; a,b=s,w-s; m=w/2; ft=s*.62; d=s*1.06; fl=6
    # one stroke of the V: outer edge from (e,700) to the foot, inner edge d to the right
    x0=s*.45; xb=m-ft; k=(xb-x0+d*.5)/700; lx=lambda y:x0-d*.5+(700-y)*k; ux=lambda y:lx(y)+d
    yA=700-(a+fl-lx(700))/k; yV=700-(m-fl-ux(700))/k
    R=lambda *q:[(w-x,y) for x,y in q]
    lo=[(a+f,0),(a,F),(a,yA),(a+fl,yA),(lx(F),F),(lx(F),0)]
    hi=[(ux(700-F),700),(ux(700-F),700-F),(m-fl,yV)]
    g.m(-f,0); g.l(*lo,*R(*lo[::-1]),(w+f,0),(w,F),(w,700-F),(w+f,700),*R(*hi),*hi[::-1],(-f,700),(0,700-F),(0,F)); return g

def P_(p):
    g=Pen(); w=round(318*p['width']); s,f,F,h=p['wall'],p['flare'],p['fh'],p['hor']; R,st=p['R']*.9,p['st']*.95; yb=246; q=dict(p,R=p['R']*.86)
    g.m(-f,0); g.l((s+f,0),(s,F),(s,yb),(w-R-st,yb)); g.q(w-R,yb+st,True); g.q(w,yb+st+R,True); g.l((w,700-st-R)); g.q(w-R,700-st,False); g.q(w-R-st,700,False); g.l((-f,700),(0,700-F),(0,F))
    t=700-h; u=yb+h; b=w-s
    g.m(s,u); g.l((s,t),iend(b,t,-1,-1,q,False)); inner(g,b,t,-1,-1,q,False,3); g.l(iend(b,u,-1,1,q,True)); inner(g,b,u,-1,1,q,True,3); return g

def D_(p,bar=False):
    g=Pen(); w=round(332*p['width']); s,f,F,h=p['wall'],p['flare'],p['fh'],p['hor']; R,st=p['R'],p['st']; y0,y1=350-h/2,350+h/2
    g.m(0,700-F)
    if bar: k=9; o=46; g.l((0,y1),(-o+22,y1),(-o,y1+k),(-o,y0-k),(-o+22,y0),(0,y0))
    g.l((0,F),(-f,0),(w-R-st,0)); g.q(w-R,st,True); g.q(w,st+R,True); g.l((w,700-st-R)); g.q(w-R,700-st,False); g.q(w-R-st,700,False); g.l((-f,700))
    t=700-h; u=h; b=w-s
    g.m(*iend(b,u,-1,1,p,False)); g.l((s,u))
    if bar: n=74; g.l((s,y0),(s+n-22,y0),(s+n,y0),(s+n,y1),(s+n-22,y1),(s,y1))
    g.l((s,t),iend(b,t,-1,-1,p,False)); inner(g,b,t,-1,-1,p,False,2); g.l(iend(b,u,-1,1,p,True)); inner(g,b,u,-1,1,p,True,2); return g

def I_(p):
    g=Pen(); s,f,F=p['wall'],p['flare'],p['fh']
    g.m(-f,0); g.l((s+f,0),(s,F),(s,700-F),(s+f,700),(-f,700),(0,700-F),(0,F)); return g

def A_(p):
    g=Pen(); w=round(384*p['width']); s,f,F,h=p['wall'],p['flare'],p['fh'],p['hor']; T=p['wall']*1.62; m=w/2; d=s*1.05
    f0=f*.9; e=f0+2                                    # outside of the leg at y=F
    k=(m-T/2-e)/(700-F-F); ox=lambda y:e+(y-F)*k; ix=lambda y:ox(y)+d
    y0,y1=164,164+h; fl=7; yT=F+(m-fl-d-e)/k; R=lambda q:(w-q[0],q[1])
    o=[(0-1,0),(ox(F),F),(ox(700-F),700-F),(ox(700-F)-3,700)]; i=[(ix(F)+f*.7,0),(ix(F),F),(ix(y0),y0)]
    g.m(*o[0]); g.l(*i,*[R(q) for q in i[::-1]],*[R(q) for q in o],*o[:0:-1])
    c=[(ix(y1),y1),(m-fl,yT)]; g.m(*c[0]); g.l(c[1],R(c[1]),R(c[0])); return g

def G_(p):
    g=Pen(); w=round(338*p['width']); R,st,s,h=p['R'],p['st'],p['wall'],p['hor']; a,b=s,w-s; t=TOP-h; u=BOT+h; y=376; tip=round(w*.5); ye=476
    g.m(w,y); g.l((tip,y),(tip,y-h-18),(b,y-h+2))
    g.l(iend(b,u,-1,1,p,True)); inner(g,b,u,-1,1,p,True,2); g.l(iend(a,u,1,1,p,False)); inner(g,a,u,1,1,p,False,2)
    g.l(iend(a,t,1,-1,p,True)); inner(g,a,t,1,-1,p,True,2); g.l(iend(b,t,-1,-1,p,False)); inner(g,b,t,-1,-1,p,False,2)
    g.l((b,ye),(w,ye),(w,TOP-st-R)); g.q(w-R,TOP-st,False); g.q(w-R-st,TOP,False); g.l((R+st,TOP)); g.q(R,TOP-st,True); g.q(0,TOP-st-R,True)
    g.l((0,BOT+st+R)); g.q(R,BOT+st,False); g.q(R+st,BOT,False); g.l((w-R-st,BOT)); g.q(w-R,BOT+st,True); g.q(w,BOT+st+R,True); return g

# ---- marks, x centred on 0, y from 735 (above) or hanging from -35 (below)
def circumflex(p):
    """Scales with the letter (3/4 of the O, like the Bold) and with the wall. Plain sloped underside."""
    g=Pen(); y=735; Y=lambda v:y+v; W=round(p['width']*332*.375); q=96; th=22+.36*p['wall']; leg=26+.45*p['wall']
    ux=W-leg; yu=82-th; xi=ux-yu*.74; f=0; s=lambda k:(ux-(ux-xi)*k,Y(f+(yu-f)*k))
    a,b=s(1/3),s(2/3); n=lambda z:(-z[0],z[1])
    g.m(-W,y); g.l((-ux,y),n(s(.08))); g.c(n(a),n(b),(-xi,Y(yu))); g.l((xi,Y(yu))); g.c(b,a,s(.08))
    g.l((ux,y),(W,y),(W,Y(18)),(W-57,Y(q)),(W-69,Y(q)),(W-88,Y(82)),(88-W,Y(82)),(69-W,Y(q)),(57-W,Y(q)),(-W,Y(18))); return g
def acute(p):
    g=Pen(); n=p['wall']/52; b,t=18*n,25*n; g.m(-34+b,735); g.l((28+t,835),(28-t,835),(-34-b,735),(-34+b,735)); return g
def hook(p):
    g=Pen(); s=float(os.environ.get('HOOK','48')) or 39*p['wall']/52; r=58; l=-58; f=-38; T=909; B=755
    g.m(f,B+s-15); g.l((f,735),(f+s,735),(f+s,B)); g.c((r-18,B),(r,B+15),(r,B+42)); g.l((r,T-42),(r-1,T-33)); g.c((r-2,T-28),(r-5,T-22),(r-9,T-17)); g.c((r-17,T-6),(r-28,T),(r-44,T))
    g.l((l+36,T)); g.c((l+26,T),(l+17,T-4),(l+10,T-11)); g.c((l+3,T-18),(l,T-26),(l,T-36)); g.l((l,T-72),(l+s,T-72),(l+s,T-s-8)); g.c((l+s,T-s-3),(l+s+3,T-s),(l+s+8,T-s)); g.l((r-s-8,T-s)); g.c((r-s-3,T-s),(r-s,T-s-3),(r-s,T-s-8))
    g.l((r-s,B+s+8)); g.c((r-s,B+s+3),(r-s-3,B+s),(r-s-8,B+s)); g.l((f+15,B+s)); g.c((f+6,B+s),(f,B+s-6),(f,B+s-15)); return g
def dot(p,y=-35):
    g=Pen(); n=.5+.5*p['wall']/52; W=33*n; H=62*n; a=8; b=8; t=y; B=y-H; 
    g.m(W-b,t-a); g.q(W-b-a,t,False); g.l((-W+b+a,t)); g.q(-W+b,t-a,True); g.q(-W,t-a-b,True); g.l((-W,B+a+b)); g.q(-W+b,B+a,False); g.q(-W+b+a,B,False); g.l((W-b-a,B)); g.q(W-b,B+a,True); g.q(W,B+a+b,True); g.l((W,t-a-b)); g.q(W-b,t-a,False); return g

DRAW=dict(H=H_,U=U_,E=E_,O=O_,S=S_,N=N_,G=G_,M=M_,P=P_,A=A_,D=D_,I=I_,Ohorn=lambda p:O_(p,horn=True),Uhorn=lambda p:U_(p,True),Dcroat=lambda p:D_(p,True),
          circumflexcomb=circumflex,acutecomb=acute,hookcomb=hook,dotbelowcomb=dot)
WD=dict(H=330,U=330,E=272,O=332,S=326,N=344,G=338,M=436,P=318,A=384,D=332,Ohorn=332,Uhorn=330,Dcroat=332)
def light(name,p): return DRAW[name](p).d
def width(name,p): return p['wall'] if name=='I' else round(WD[name]*p['width'])
